import pytest

from gamma_archipelago.configuration import (
    CHECK_OPTIONS,
    GEAR_OPTIONS,
    GOALS,
    OPTION_NAMES,
    QUANTITY_OPTIONS,
    REWARD_OPTIONS,
    ConfigurationError,
    build_configuration,
    defaults,
    encode_configuration,
)
from gamma_archipelago.protocol import ProtocolError
from gamma_archipelago.session import SessionCoordinator


@pytest.mark.parametrize("revision", [-1, 2, True, None, "1", 1.0])
def test_shop_catalogue_revision_is_validated_before_fresh_normalization(revision):
    from gamma_archipelago.configuration import build_generation_configuration

    with pytest.raises(ConfigurationError, match="shop_contract_revision"):
        build_generation_configuration(defaults() | {"shop_contract_revision": revision})


def test_tracker_defaults_preserve_legacy_digest_and_nondefault_choice_is_bound():
    values = defaults()
    legacy = {key: value for key, value in values.items() if key != "pda_tracker"}
    assert build_configuration(legacy).digest == build_configuration(values).digest
    assert (
        build_configuration({**values, "pda_tracker": 0}).digest
        != build_configuration(values).digest
    )
    for invalid in (True, -1, 2, "1"):
        with pytest.raises(ConfigurationError, match="pda_tracker"):
            build_configuration({**values, "pda_tracker": invalid})


@pytest.mark.parametrize("levels", [0, -1, 31, 2.5, True, "3"])
def test_skill_levels_reject_invalid_counts(levels):
    with pytest.raises(ConfigurationError, match="skill_reward_levels"):
        build_configuration({**defaults(), "skill_reward_levels": levels})


def test_skill_setting_roundtrip_and_missing_legacy_fields_preserve_identity():
    values = defaults()
    values.update(skill_reward_levels=1, combined_skill_rewards=0)
    legacy = {
        key: value
        for key, value in values.items()
        if key not in {"skill_reward_levels", "combined_skill_rewards"}
    }
    old = build_configuration(legacy)
    assert old.digest == build_configuration(values).digest
    wire = encode_configuration("a" * 64, old, expanded=True)
    assert "option|skill_reward_levels|" not in wire
    assert "option|combined_skill_rewards|" not in wire
    new = build_configuration({**values, "skill_reward_levels": 7, "combined_skill_rewards": 1})
    assert new.digest != old.digest
    assert build_configuration(new.to_values()) == new
    assert "option|skill_reward_levels|7\n" in encode_configuration("a" * 64, new, expanded=True)


def test_default_configuration_is_immutable_and_deterministically_serialized():
    values = defaults()
    configuration = build_configuration(values)
    assert configuration.checks == {"checks_maps"} and not configuration.rewards
    assert configuration.goal == "pilot_tour"
    assert configuration.kill_milestones == (10, 25, 50, 100)
    assert set(values) == set(OPTION_NAMES)
    assert configuration.to_values() == values
    assert build_configuration(configuration.to_values()).digest == configuration.digest
    values["kill_milestones"].append(200)
    assert configuration.kill_milestones == (10, 25, 50, 100)
    assert len(configuration.digest) == 64


def test_option_lookup_cache_preserves_copy_and_seed_identity():
    import pickle
    from dataclasses import replace

    configuration = build_configuration(defaults())
    digest = configuration.digest
    assert configuration.option("equipment_class_progression") == 1
    options = dict(configuration.expansion)
    options["equipment_class_progression"] = 0
    changed = replace(configuration, expansion=tuple(options.items()))
    assert changed.option("equipment_class_progression") == 0
    assert (
        configuration.option("equipment_class_progression") == 1 and configuration.digest == digest
    )
    assert changed.digest != digest
    restored = pickle.loads(pickle.dumps(configuration))
    assert restored == configuration and restored.digest == digest
    assert restored.option("equipment_class_progression") == 1


def test_all_requested_check_reward_and_goal_adapters_are_available():
    from gamma_archipelago.configuration import SUPPORTED_CHECKS, SUPPORTED_GOALS, SUPPORTED_REWARDS

    assert set(CHECK_OPTIONS) == SUPPORTED_CHECKS
    assert set(REWARD_OPTIONS) == SUPPORTED_REWARDS
    assert set(GOALS) == SUPPORTED_GOALS


@pytest.mark.parametrize(
    "change",
    [
        {"extra": 0},
        {"checks_maps": 0},
        {"checks_maps": True},
        {"checks_maps": -1},
        {"rewards_zone_keys": 2},
        {"goal": 9},
        {"no_starting_weapons": 2},
        {"starting_pda": 3},
        {"starting_money": 101},
    ],
)
def test_configuration_names_values_and_empty_pools_are_validated(change):
    with pytest.raises(ConfigurationError):
        build_configuration({**defaults(), **change})
    values = defaults()
    values.pop("goal")
    with pytest.raises(ConfigurationError):
        build_configuration(values)


@pytest.mark.parametrize("name", GEAR_OPTIONS + QUANTITY_OPTIONS + ("no_starting_weapons",))
def test_initial_omission_and_quantity_options_are_supported(name):
    configuration = build_configuration({**defaults(), "equipment_class_progression": 0, name: 1})
    assert configuration.to_values()[name] == 1


def test_ap_locked_equipment_requires_its_unlock_reward_pool():
    with pytest.raises(ConfigurationError, match="require rewards_starting_gear_unlocks"):
        build_configuration({**defaults(), "starting_pda": 2, "no_starting_weapons": 1})
    assert (
        dict(
            build_configuration(
                {**defaults(), "starting_pda": 2, "rewards_starting_gear_unlocks": 1}
            ).gear
        )["starting_pda"]
        == 2
    )


def test_unlock_rewards_require_a_selected_locked_start():
    with pytest.raises(ConfigurationError, match="at least one AP-locked"):
        build_configuration(
            {**defaults(), "equipment_class_progression": 0, "rewards_starting_gear_unlocks": 1}
        )


@pytest.mark.parametrize("thresholds", [None, [], [1] * 21, [True], [0], [10001], [2, 1], [1, 1]])
def test_milestones_are_bounded_finite_and_strictly_increasing(thresholds):
    with pytest.raises(ConfigurationError, match="[Mm]ilestone"):
        build_configuration({**defaults(), "kill_milestones": thresholds})


def test_session_configuration_cannot_change_without_changing_the_session():
    session = SessionCoordinator("a" * 64)
    session.bind_configuration(None)
    session.bind_configuration(None)
    with pytest.raises(ProtocolError, match="changed"):
        session.bind_configuration("b" * 64)
    configured = SessionCoordinator("a" * 64)
    configured.bind_configuration("b" * 64)
    with pytest.raises(ProtocolError):
        configured.bind_configuration("invalid")


def test_wire_configuration_is_deterministic_and_item_v2_references_its_identity(tmp_path):
    from gamma_archipelago.bridge import FileBridge
    from gamma_archipelago.protocol import encode_incoming

    configuration = build_configuration(
        {**defaults(), "equipment_class_progression": 0, "no_starting_weapons": 1}
    )
    assert dict(configuration.gear)["starting_firearms"] == 1
    assert dict(configuration.gear)["starting_melee"] == 1
    expected = encode_configuration("a" * 64, configuration)
    bridge = FileBridge(tmp_path, allowed_root=tmp_path)
    bridge.write_configuration("a" * 64, configuration)
    bridge.write_history("a" * 64, (), configuration.digest)
    assert (bridge.directory / "configuration.txt").read_text() == expected
    assert expected.startswith(
        f"GAMMA_AP_CONFIG|1\nsession|{'a' * 64}\ndigest|{configuration.digest}\n"
    )
    assert (bridge.directory / "incoming.txt").read_text().startswith("GAMMA_AP_IN|2\n")
    with pytest.raises(ProtocolError):
        encode_incoming("a" * 64, (), "bad")


def test_quest_key_seed_requires_checks_outside_the_locked_story():
    with pytest.raises(ConfigurationError, match="outside"):
        build_configuration(
            {**defaults(), "checks_maps": 0, "checks_story_milestones": 1, "rewards_quest_keys": 1}
        )


def test_travel_configuration_preserves_old_default_digest_and_requires_zone_keys():
    import hashlib
    import json

    values = defaults()
    values.pop("zone_unlock_travel")
    values.pop("pda_tracker")
    from gamma_archipelago.expansion_settings import (
        EXPANSION_DEFAULTS,
        LEGACY_CHECK_DEFAULTS,
        LEGACY_REWARD_DEFAULTS,
    )

    values.pop("discovery_exclusions")
    for name in EXPANSION_DEFAULTS:
        values.pop(name)
    for name in LEGACY_REWARD_DEFAULTS:
        values.pop(name)
    for name in LEGACY_CHECK_DEFAULTS:
        values.pop(name)
    expected = hashlib.sha256(
        json.dumps(values, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    assert build_configuration(values).digest == expected
    with pytest.raises(ConfigurationError, match="requires zone keys"):
        build_configuration({**defaults(), "zone_unlock_travel": 1})
    enabled = build_configuration({**defaults(), "rewards_zone_keys": 1, "zone_unlock_travel": 1})
    assert enabled.zone_unlock_travel == 1 and enabled.digest != expected


def test_exclusive_psi_stash_and_zone_chain_need_early_unreserved_check_slots():
    with pytest.raises(ConfigurationError, match="require settlement checks"):
        build_configuration(
            {**defaults(), "rewards_zone_keys": 1, "rewards_progression_stashes": 1}
        )


@pytest.mark.parametrize("revision", [-1, 2, True, None, "1", 1.0])
def test_psi_helmet_revision_is_bounded_before_fresh_normalization(revision):
    from gamma_archipelago.configuration import build_generation_configuration

    with pytest.raises(ConfigurationError, match="psi_helmet_revision"):
        build_generation_configuration(defaults() | {"psi_helmet_revision": revision})


def test_old_psi_reward_configuration_keeps_its_identity_and_fresh_generation_uses_new_contract():
    from gamma_archipelago.configuration import build_generation_configuration
    from gamma_archipelago.content_progression import configured_item_ids, psi_reward

    values = defaults() | {"rewards_progression_stashes": 1}
    values.pop("psi_helmet_revision")
    old = build_configuration(values)
    explicit = build_configuration(values | {"psi_helmet_revision": 0})
    assert old == explicit and old.digest == explicit.digest
    assert "psi_helmet_revision" not in encode_configuration("a" * 64, old, expanded=True)
    assert 28051201 in configured_item_ids(old) and 28051205 not in configured_item_ids(old)
    assert psi_reward(old)["contents"] == ["good_psy_helmet"]
    fresh = build_generation_configuration(values)
    assert fresh.option("psi_helmet_revision") == 1 and fresh.digest != old.digest
    assert 28051205 in configured_item_ids(fresh) and 28051201 not in configured_item_ids(fresh)
    assert psi_reward(fresh)["contents"] == ["bad_psy_helmet"]
    assert "option|psi_helmet_revision|1" in encode_configuration("a" * 64, fresh, expanded=True)


def test_nine_shop_archive_keeps_its_published_configuration_digest_and_wire():
    import hashlib

    from gamma_archipelago.configuration import legacy_defaults
    from gamma_archipelago.discovery import configured_location_ids

    old_values = legacy_defaults() | {"checks_shop_purchases": 1}
    old_values.pop("shop_contract_revision")
    old = build_configuration(old_values)
    assert old.digest == "84d2da5de99c5418f687c760a7ca75465c6ecf5872c65675d2d4f26cdd989ce1"
    wire = encode_configuration("a" * 64, old, expanded=True)
    assert hashlib.sha256(wire.encode()).hexdigest() == (
        "3080a1faa474d6ae5aaedbff0856b930890cc6fbb1189a1bf78274cdef8cfc70"
    )
    assert "shop_contract_revision" not in wire
    assert len(configured_location_ids(old) & set(range(28052921, 28052933))) == 9
    explicit = build_configuration(old_values | {"shop_contract_revision": 0})
    assert explicit == old
