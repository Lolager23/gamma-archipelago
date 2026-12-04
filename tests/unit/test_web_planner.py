import pytest

from gamma_archipelago.configuration import OPTION_NAMES, build_configuration, defaults
from gamma_archipelago.content_progression import configured_item_ids
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.web_estimates import ASSUMPTIONS, estimate_playtime
from gamma_archipelago.web_planner import metadata, player_document, preview


def test_generator_has_explanations_for_all_options_and_retires_removed_controls():
    data = metadata()
    assert set(OPTION_NAMES) <= data["help"].keys()
    assert all(len(data["help"][key]) > 45 for key in OPTION_NAMES)
    assert "checks_shops" not in {row["key"] for row in data["checks"]}
    assert not {"random_starting_unlock", "starting_faction"} & {
        row["key"] for row in data["advanced"]
    }
    for row in data["checks"] + data["rewards"] + data["advanced"] + data["reward_quantities"]:
        assert row["description"] == data["help"][row["key"]]
    helmet = next(row for row in data["advanced"] if row["key"] == "initial_helmet_class")
    assert helmet["choices"][1] == "Novice / Light"
    assert "41–60" in data["help"]["artefact_extra_ceiling"]


def test_removed_features_are_off_in_fresh_yaml_and_preview_but_legacy_stays_readable():
    values = {
        **defaults(),
        "checks_shops": 1,
        "random_starting_unlock": 1,
        "starting_pda": 2,
        "rewards_starting_gear_unlocks": 1,
    }
    legacy = build_configuration(values)
    assert "checks_shops" in legacy.checks and legacy.option("random_starting_unlock") == 1
    result = preview(values, {})
    assert "checks_shops" not in result["check_counts"]
    assert result["configuration"]["random_starting_unlock"] == 0
    document = player_document("Owen", values)["S.T.A.L.K.E.R. GAMMA"]
    assert (
        not {
            "checks_shops",
            "random_starting_unlock",
            "supply_ammo_calibre",
            "artefact_overflow_count",
            "starting_faction",
        }
        & document.keys()
    )
    assert build_configuration(document).digest == result["digest"]


def test_fresh_goodwill_upgrades_all_eight_mode_but_old_configurations_keep_their_identity():
    values = {**defaults(), "shared_faction_goodwill": 1, "supply_ammo_calibre": 4}
    legacy = build_configuration(values)
    result = preview(values, {})
    assert legacy.option("shared_faction_goodwill") == 1
    assert legacy.option("supply_ammo_calibre") == 4
    assert result["configuration"]["shared_faction_goodwill"] == 2
    assert result["configuration"]["supply_ammo_calibre"] == 0
    assert (
        preview({**values, "shared_faction_goodwill": 0}, {})["configuration"][
            "shared_faction_goodwill"
        ]
        == 0
    )
    row = next(row for row in metadata()["advanced"] if row["key"] == "shared_faction_goodwill")
    assert row["choice_values"] == [0, 2]
    assert len(row["choices"]) == 2
    assert all(
        "legacy" not in label.lower()
        for row in metadata()["advanced"]
        for label in row["choices"] or []
    )


@pytest.mark.parametrize("value", [True, 1.0, "1", -1, 3, None])
def test_fresh_goodwill_normalization_never_bypasses_integer_validation(value):
    with pytest.raises(ValueError, match="shared_faction_goodwill"):
        preview({**defaults(), "shared_faction_goodwill": value}, {})


def test_skill_metadata_exposes_separate_reward_count_and_levels_controls():
    controls = {row["key"]: row for row in metadata()["reward_quantities"]}
    assert controls["stat_level_rewards"]["default"] == 4
    levels = controls["skill_reward_levels"]
    assert levels["default"] == 3 and levels["minimum"] == 1 and levels["maximum"] == 30
    assert levels["requires_quantities"] is False
    document = player_document(
        "Owen", {**defaults(), "skill_reward_levels": 7, "stat_level_rewards": 8}
    )
    assert document["S.T.A.L.K.E.R. GAMMA"]["skill_reward_levels"] == 7
    assert document["S.T.A.L.K.E.R. GAMMA"]["stat_level_rewards"] == 8


def test_metadata_and_all_presets_match_authoritative_catalogues():
    data = metadata()
    assert len(data["checks"]) == 22 and len(data["rewards"]) == 19
    assert len(data["gear"]) == 9 and len(data["quantities"]) == 4
    assert len(data["goals"]) == 9 and len(data["levels"]) == 33
    for values in presets().values():
        configuration = build_configuration(values)
        result = preview(values, {})
        assert {row["id"] for row in result["checks"]} == configured_location_ids(configuration)
        assert {row["id"] for row in result["rewards"]} == configured_item_ids(configuration)
        assert result["reward_slots"] == result["network_checks"]
        assert result["digest"] == configuration.digest
    full = preview(presets()["full_story"], {})
    # One combined skill type replaces the four named types in fresh worlds.
    assert (full["network_checks"], full["reward_types"]) == (250, 176)


def test_quick_pilot_estimates_goal_separately_from_optional_map_completion():
    result = preview(presets()["pilot"], {})
    assert result["estimates"]["breakdown_hours"]["goal_baseline"] == 0.1
    assert result["estimates"]["goal_hours"][1] < 1
    assert result["estimates"]["completion_hours"][0] > 1


def test_reward_controls_publish_categories_real_limits_and_actual_spare_slot_choices():
    from gamma_archipelago.expansion_settings import EXPANSION_LIMITS
    from gamma_archipelago.filler_rewards import candidates

    data = metadata()
    categories = {row["key"] for row in data["rewards"]}
    for row in data["reward_quantities"]:
        assert row["category"] is None or row["category"] in categories
        assert (
            row["default"] <= row["suggested_max"] < row["maximum"] == EXPANSION_LIMITS[row["key"]]
        )
    values = presets()["living_legend"]
    result = preview(values, {})
    assert [(row["name"], row["weight"]) for row in result["filler_choices"]] == list(
        candidates(build_configuration(values))
    )
    assert not {"Bandage", "Medkit"} & {row["name"] for row in result["filler_choices"]}
    plan = result["pool_budget"]
    assert (
        plan["required_copies"] + sum(plan["guaranteed_useful"].values()) + plan["filler_slots"]
        == plan["network_checks"]
    )


def test_new_seed_exports_require_ap_start_and_random_preview_does_not_roll():
    values = {**defaults(), "starting_location": 3}
    result = preview(values, {})
    document = player_document("NewStart", values)
    configuration = build_configuration(document["S.T.A.L.K.E.R. GAMMA"])
    assert result["configuration"]["ap_start"] == 1
    assert result["configuration"]["starting_location"] == 3
    assert result["digest"] == configuration.digest
    assert any("Random native preset" in note for note in result["notes"])
    assert values["ap_start"] == 0


def test_custom_totals_and_insufficient_progression_slots():
    values = {**defaults(), "checks_kill_milestones": 1, "kill_milestones": [1, 500, 10000]}
    result = preview(values, {})
    assert result["check_counts"]["checks_kill_milestones"] == 3
    assert any(row["id"] == 28110000 for row in result["checks"])
    values.update(checks_maps=0, kill_milestones=[1], rewards_quest_keys=1)
    with pytest.raises(ValueError, match="cannot hold"):
        preview(values, {})


@pytest.mark.parametrize("name", [None, "", "   ", "../escape", "a" * 17, "name\nInjected", 123])
def test_player_names_cannot_be_invalid_or_inject_yaml(name):
    with pytest.raises(ValueError, match="name"):
        player_document(name, defaults())


def test_player_document_normalizes_starting_gear_without_mutating_inputs():
    values = {**defaults(), "no_starting_weapons": 1}
    result = player_document("Owen-AP_1", values)
    assert result["name"] == "Owen-AP_1"
    assert result[result["game"]]["starting_firearms"] == 1
    assert values["starting_firearms"] == 0


@pytest.mark.parametrize("name", ["Archipelago", "archipelago", " Archipelago "])
def test_reserved_server_name_is_rejected_before_upstream_generation(name):
    with pytest.raises(ValueError, match="reserved"):
        player_document(name, defaults())


def test_exported_name_matches_the_trimmed_upstream_slot_name():
    assert player_document(" Owen ", defaults())["name"] == "Owen"


@pytest.mark.parametrize("name", ASSUMPTIONS)
def test_playtime_assumptions_reject_invalid_types_and_bounds(name):
    configuration = build_configuration(defaults())
    for value in (True, "5", float("nan"), ASSUMPTIONS[name][1] - 1, ASSUMPTIONS[name][2] + 1):
        with pytest.raises(ValueError, match=name):
            estimate_playtime(configuration, {}, {name: value})


def test_estimates_are_scenarios_sensitive_to_goal_pace_totals_and_wait():
    values = presets()["full_story"]
    basic = preview(defaults(), {})["estimates"]
    full = preview(values, {})["estimates"]
    slower = preview(values, {"pace_percent": 200, "multiworld_wait_minutes": 120})["estimates"]
    assert basic["goal_hours"][0] < full["goal_hours"][0] < slower["goal_hours"][0]
    assert full["completion_hours"][0] >= full["goal_hours"][0]
    assert "not measured" in full["confidence"]
    assert full["breakdown_hours"]["rank_floor"] == 60
    totals = {**defaults(), "checks_side_task_milestones": 1, "side_task_milestones": [1000]}
    assert preview(totals, {})["estimates"]["breakdown_hours"]["tasks"] > 300
    with pytest.raises(ValueError, match="Unknown"):
        estimate_playtime(build_configuration(values), {}, {"invented": 1})


def test_psi_helmet_category_names_its_single_fresh_reward_and_hides_the_contract_revision():
    data = metadata()
    row = next(row for row in data["rewards"] if row["key"] == "rewards_progression_stashes")
    assert row["label"] == "Psi helmet (uncalibrated)" and row["count"] == 1
    assert "Sakharov" in row["description"] and "Tool rewards are separate" in row["description"]
    assert "psi_helmet_revision" not in {row["key"] for row in data["advanced"]}
    result = preview(presets()["living_legend"], {})
    assert [
        row["name"]
        for row in result["rewards"]
        if row.get("category") == "rewards_progression_stashes"
    ] == ["Psi Helmet: Uncalibrated"]
