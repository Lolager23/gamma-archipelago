import pytest

from gamma_archipelago.configuration import ConfigurationError, build_configuration, defaults
from gamma_archipelago.discovery import (
    GROUPS,
    MISSABLE_IDS,
    QUOTAS,
    SOURCES,
    TOKENS,
    configured_location_ids,
    normalize_exclusions,
)
from gamma_archipelago.web_planner import preview


@pytest.mark.parametrize("group", GROUPS)
def test_new_defaults_use_generic_checks_and_named_types_remain_opt_in(group):
    values = {**defaults(), "checks_maps": 0, GROUPS[group]: 1}
    assert values[f"{group}_discovery_mode"] == 1
    generic = build_configuration(values)
    count = 40 if group == "artefact" else 18 if group == "mutant" else 13
    assert configured_location_ids(generic) == frozenset(QUOTAS[group][:count])
    named = build_configuration({**values, f"{group}_discovery_mode": 0})
    assert configured_location_ids(named) == frozenset(
        id_ for token, id_ in SOURCES[group].items() if token not in generic.discovery_exclusions
    )
    assert generic.digest != named.digest


@pytest.mark.parametrize("group", GROUPS)
def test_quota_selects_fixed_milestones_and_exclusions_reduce_roster(group):
    token, source = next(iter(SOURCES[group].items()))
    values = {
        **defaults(),
        "checks_maps": 0,
        GROUPS[group]: 1,
        f"{group}_discovery_mode": 1,
        f"{group}_discovery_count": 3,
        "discovery_exclusions": [token],
    }
    configuration = build_configuration(values)
    assert configured_location_ids(configuration) == frozenset(QUOTAS[group][:3])
    assert {row["id"] for row in preview(values, {})["checks"]} == set(QUOTAS[group][:3])
    all_types = build_configuration({**values, f"{group}_discovery_count": 0})
    assert len(configured_location_ids(all_types)) == (
        40 if group == "artefact" else len(SOURCES[group]) - 1
    )
    per_type = build_configuration({**values, f"{group}_discovery_mode": 0})
    assert source not in configured_location_ids(per_type)
    assert len(configured_location_ids(per_type)) == len(SOURCES[group]) - 1
    with pytest.raises(ConfigurationError, match="roster"):
        build_configuration(
            {**values, f"{group}_discovery_count": len(SOURCES[group]), "content_progression": 0}
        )


@pytest.mark.parametrize(
    "value", [None, 0, "mutant:dog", ["unknown"], [True], ["mutant:dog", "mutant:dog"], ["x"] * 105]
)
def test_invalid_exclusion_lists_refuse_before_mutation(value):
    with pytest.raises(ConfigurationError, match="exclusion"):
        build_configuration({**defaults(), "discovery_exclusions": value})


def test_empty_roster_and_omitted_only_pool_refuse():
    with pytest.raises(ConfigurationError, match="no checks"):
        build_configuration(
            {**defaults(), "checks_maps": 0, "checks_shops": 1, "optional_check_policy": 1}
        )


def test_retired_mutants_are_excluded_for_new_seeds_without_redefining_old_saves():
    from gamma_archipelago.configuration import legacy_defaults
    from gamma_archipelago.discovery import DEFAULT_EXCLUSIONS
    from gamma_archipelago.presets import presets

    assert set(defaults()["discovery_exclusions"]) == set(DEFAULT_EXCLUSIONS)
    assert all(
        set(p["discovery_exclusions"]) == set(DEFAULT_EXCLUSIONS) for p in presets().values()
    )
    settings = defaults() | {"checks_maps": 0, "checks_mutant_first_kills": 1}
    fresh = build_configuration(settings)
    assert configured_location_ids(fresh) == frozenset(QUOTAS["mutant"][:18])
    for count in (23, 24, 25):
        with pytest.raises(ConfigurationError, match="roster"):
            build_configuration(settings | {"mutant_discovery_count": count})
    # Compatibility defaults and explicit saved [] retain all 25 sources and IDs.
    assert legacy_defaults()["discovery_exclusions"] == []
    old = build_configuration(settings | {"discovery_exclusions": [], "mutant_discovery_count": 0})
    omitted = dict(old.to_values())
    omitted.pop("discovery_exclusions")
    assert build_configuration(omitted).digest == old.digest
    assert configured_location_ids(old) == frozenset(QUOTAS["mutant"])
    named = build_configuration(old.to_values() | {"mutant_discovery_mode": 0})
    assert set(SOURCES["mutant"].values()) == set(configured_location_ids(named))
    with pytest.raises(ConfigurationError, match="roster"):
        build_configuration(
            {
                **defaults(),
                "checks_mutant_first_kills": 1,
                "mutant_discovery_mode": 1,
                "discovery_exclusions": list(SOURCES["mutant"]),
            }
        )


def test_optional_policy_exclusion_normalization_and_legacy_identity():
    values = defaults()
    legacy = {
        key: value
        for key, value in values.items()
        if not key.endswith(("_discovery_mode", "_discovery_count"))
        and key not in {"discovery_exclusions", "optional_check_policy"}
    }
    explicit_legacy = {
        **values,
        "discovery_exclusions": [],
        **{
            name: 0
            for group in GROUPS
            for name in (f"{group}_discovery_mode", f"{group}_discovery_count")
        },
    }
    assert build_configuration(explicit_legacy).digest == build_configuration(legacy).digest
    assert build_configuration(values).digest != build_configuration(legacy).digest
    assert normalize_exclusions(frozenset(TOKENS)) == tuple(sorted(TOKENS))
    assert normalize_exclusions(set()) == ()
    included = build_configuration(
        {
            **values,
            "checks_shops": 1,
            "checks_shop_purchases": 1,
            "checks_faction_standing": 1,
            "playability_logic": 0,
        }
    )
    assert configured_location_ids(included) >= MISSABLE_IDS
    omitted = build_configuration({**included.to_values(), "optional_check_policy": 1})
    assert not MISSABLE_IDS & configured_location_ids(omitted)


def test_vehicle_retirement_preserves_legacy_identity_and_published_id():
    from gamma_archipelago.catalog import ALL_LOCATION_IDS, LOCATION_NAMES
    from gamma_archipelago.configuration import encode_configuration
    from gamma_archipelago.web_planner import metadata

    values = {**defaults(), "checks_maps": 0, "checks_quest_types": 1}
    current = build_configuration(values)
    legacy_values = {key: value for key, value in values.items() if key != "quest_type_roster"}
    legacy = build_configuration(legacy_values)
    explicit_legacy = build_configuration({**values, "quest_type_roster": 0})
    assert len(configured_location_ids(current)) == 11
    assert configured_location_ids(legacy) == configured_location_ids(current) | {28052513}
    assert legacy.digest == explicit_legacy.digest != current.digest
    assert "option|quest_type_roster|" not in encode_configuration("a" * 64, legacy)
    assert LOCATION_NAMES["Complete Quest Type: Vehicle"] == 28052513
    assert 28052513 in ALL_LOCATION_IDS
    assert (
        next(row for row in metadata()["checks"] if row["key"] == "checks_quest_types")["count"]
        == 12
    )
    assert "quest_type_roster" not in {row["key"] for row in metadata()["advanced"]}
