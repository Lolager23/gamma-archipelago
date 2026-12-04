import json
from importlib.resources import files

import pytest

from gamma_archipelago.configuration import (
    ConfigurationError,
    build_configuration,
    build_generation_configuration,
    defaults,
    encode_configuration,
    legacy_defaults,
)
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.pool_budget import PoolCapacityError
from gamma_archipelago.presets import presets
from gamma_archipelago.quest_types import QUEST_TYPES, normalize_quest_exclusions
from gamma_archipelago.web_discoveries import discovery_metadata
from gamma_archipelago.web_planner import metadata, preview


@pytest.mark.parametrize(
    "invalid",
    [
        None,
        "investigation",
        {},
        [False],
        ["vehicle"],
        ["unknown"],
        ["investigation", "investigation"],
        ["investigation"] * 30,
    ],
)
def test_quest_exclusions_reject_unknown_duplicates_and_bad_shapes(invalid):
    with pytest.raises(ValueError):
        normalize_quest_exclusions(invalid)
    with pytest.raises(ConfigurationError):
        build_configuration(defaults() | {"quest_type_exclusions": invalid})


def test_quest_exclusions_remove_only_selected_checks_and_preserve_old_manifests():
    assert normalize_quest_exclusions(frozenset(QUEST_TYPES)) == tuple(sorted(QUEST_TYPES))
    assert normalize_quest_exclusions([]) == ()
    values = defaults() | {"checks_quest_types": 1}
    configuration = build_configuration(values)
    investigation = QUEST_TYPES["investigation"]["id"]
    assert configuration.quest_type_exclusions == ("investigation",)
    assert investigation not in configured_location_ids(configuration)
    assert build_configuration(configuration.to_values()) == configuration
    old = build_configuration(legacy_defaults() | {"checks_quest_types": 1})
    assert investigation in configured_location_ids(old)
    assert "exclude|quest:investigation\n" in encode_configuration("a" * 64, configuration)
    assert "exclude|quest:" not in encode_configuration("a" * 64, old)
    missing = old.to_values()
    missing.pop("quest_type_exclusions")
    assert build_configuration(missing).digest == old.digest


def test_independent_profiles_and_conditions_keep_legacy_inheritance_and_zero():
    old = legacy_defaults() | {"grind_profile": 3, "equipment_check_condition": 80}
    for key in (
        "kill_grind_profile",
        "side_task_grind_profile",
        "weapon_check_condition",
        "armour_check_condition",
        "quest_type_exclusions",
    ):
        old.pop(key)
    configuration = build_configuration(old)
    assert configuration.kill_milestones == (25, 75, 150, 250)
    assert configuration.side_task_milestones == (10, 25, 50, 75)
    wire = encode_configuration("a" * 64, configuration, expanded=True)
    assert "option|weapon_check_condition|" not in wire
    assert "option|kill_grind_profile|" not in wire
    generated = build_generation_configuration(old)
    assert generated.option("weapon_check_condition") == 80
    assert generated.option("armour_check_condition") == 80
    assert generated.option("kill_grind_profile") == 3
    mixed = build_configuration(
        defaults()
        | {
            "kill_grind_profile": 1,
            "side_task_grind_profile": 3,
            "weapon_check_condition": 0,
            "armour_check_condition": 100,
        }
    )
    assert mixed.kill_milestones == (5, 15, 30)
    assert mixed.side_task_milestones == (10, 25, 50, 75)
    assert mixed.option("weapon_check_condition") == 0
    assert mixed.option("armour_check_condition") == 100
    assert build_configuration(mixed.to_values()) == mixed


@pytest.mark.parametrize(
    "key,maximum",
    [
        ("weapon_check_condition", 101),
        ("armour_check_condition", 101),
        ("kill_grind_profile", 4),
        ("side_task_grind_profile", 4),
    ],
)
@pytest.mark.parametrize("invalid", [True, -1, "1", 0.5, None, 102])
def test_new_scalars_are_validated(key, maximum, invalid):
    with pytest.raises(ConfigurationError, match=key):
        build_configuration(defaults() | {key: invalid})


def test_discovery_presentation_uses_names_and_factual_tiers_without_renaming_ids():
    data = metadata()
    assert all(row["mutant_discovery_count"] == 18 for row in data["presets"].values())
    rows = {row["token"]: row for row in data["discovery_types"]}
    assert rows["faction:dolg"]["name"] == "Duty"
    assert rows["faction:freedom"]["name"] == "Freedom"
    assert rows["artefact:af_blood"]["name"] == "Stone Blood"
    assert rows["artefact:af_blood"]["tier"] == 1
    assert rows["artefact:af_baloon"]["tier"] == 3
    assert all(
        type(row["spawn_weight"]) is int for row in rows.values() if row["group"] == "artefact"
    )
    catalogue = json.loads(files("gamma_archipelago").joinpath("catalog.json").read_text())
    assert discovery_metadata(catalogue) == data["discovery_types"]
    assert discovery_metadata({"locations": [], "discovery_display": {}}) == []


def test_overfull_preview_retains_math_without_weakening_strict_generation():
    values = presets()["living_legend"] | {"medical_packages": 500}
    with pytest.raises(PoolCapacityError) as caught:
        preview(values, {})
    diagnostic = preview(values, {}, allow_invalid_budget=True)
    assert diagnostic["validation_error"] == str(caught.value)
    budget = diagnostic["pool_budget"]
    assert budget == caught.value.budget.report()
    assert budget["useful_shortfall"] > 0 and budget["total_shortfall"] > 0
    assert budget["filler_only_checks"] > 0
    assert diagnostic["network_checks"] == budget["network_checks"]
    repaired = preview(presets()["living_legend"], {})
    assert repaired["validation_error"] == ""
    assert repaired["pool_budget"]["useful_shortfall"] == 0
    with pytest.raises(ValueError):
        preview(values | {"medical_packages": -1}, {}, allow_invalid_budget=True)


def test_one_extra_useful_reward_reports_shortfall_while_filler_slots_remain():
    values = presets()["living_legend"] | {"medical_packages": 95}
    valid = preview(values, {})
    assert valid["pool_budget"]["useful_requested"] == valid["pool_budget"]["eligible_checks"]
    result = preview(values | {"medical_packages": 96}, {}, allow_invalid_budget=True)
    assert result["pool_budget"]["filler_slots"] == 14
    assert result["pool_budget"]["useful_shortfall"] == 1
    assert result["pool_budget"]["total_shortfall"] == 0
    assert "Remove at least 1 guaranteed copy " in result["validation_error"]
