from gamma_archipelago.configuration import build_configuration
from gamma_archipelago.presets import presets


def test_presets_are_independent_valid_configurations_with_safe_supply_defaults():
    first, second = presets(), presets()
    assert len(first) == 10
    for name, values in first.items():
        assert build_configuration(values).to_values() == values
        assert values["starting_food"] == 100
        assert second[name] == values
    first["mvp"]["goal"] = 5
    assert presets()["mvp"]["goal"] == 2


def test_mutating_one_presets_threshold_list_does_not_change_another():
    values = presets()
    values["full_story"]["kill_milestones"].append(500)
    assert values["full_labs"]["kill_milestones"] == [10, 25, 50, 100]


def test_pilot_uses_quick_dialogue_goal_without_changing_legacy_defaults():
    from gamma_archipelago.configuration import defaults

    assert build_configuration(presets()["pilot"]).goal == "talk_sidorovich"
    assert build_configuration(defaults()).goal == "pilot_tour"


def test_all_fresh_presets_default_to_generic_mutant_faction_and_artefact_checks():
    from gamma_archipelago.discovery import GROUPS
    from gamma_archipelago.web_planner import metadata

    for values in metadata()["presets"].values():
        assert all(values[f"{group}_discovery_mode"] == 1 for group in GROUPS)


def test_story_tiers_have_distinct_endings_and_optional_chains():
    from gamma_archipelago.discovery import configured_location_ids
    from gamma_archipelago.web_planner import catalogue, metadata, player_document

    data = catalogue()
    living, full = (
        build_configuration(presets()[name]) for name in ("living_legend", "full_story")
    )
    assert living.goal == "living_legend" and full.goal == "operation_afterglow"
    assert "checks_story_milestones" in living.checks & full.checks
    legacy = {identity for group in data["story_check_groups"] for identity in group["legacy_ids"]}
    assert legacy.isdisjoint(configured_location_ids(full))
    for arc in ("living_legend", "mortal_sin", "operation_afterglow"):
        ids = {
            row["id"]
            for row in data["locations"]
            if row.get("story_arc") == arc and row["id"] not in legacy
        }
        assert ids and ids <= configured_location_ids(full)
        if arc == "living_legend":
            assert ids <= configured_location_ids(living)
        else:
            assert not ids & configured_location_ids(living)
    for name in ("living_legend", "full_story"):
        values = presets()[name]
        assert metadata()["presets"][name] == values
        exported = player_document("StoryTier", values)[data["game"]]
        assert build_configuration(exported).to_values() == values
    values = presets()["living_legend"]
    values["checks_mortal_sin"] = 1
    values["checks_operation_afterglow"] = 1
    assert build_configuration(values).goal == "living_legend"
    assert presets()["living_legend"]["checks_mortal_sin"] == 0
    # A saved/exported former Full Story configuration keeps its original ending.
    old = presets()["full_story"] | {"goal": 4}
    assert build_configuration(old).goal == "living_legend"
    assert old["checks_mortal_sin"] == old["checks_operation_afterglow"] == 1


def test_scouting_is_off_in_every_fresh_preset_and_can_be_enabled_explicitly():
    from gamma_archipelago.configuration import defaults

    assert defaults()["scouting_mode"] == 0
    assert all(values["scouting_mode"] == 0 for values in presets().values())
    assert build_configuration(defaults() | {"scouting_mode": 2}).option("scouting_mode") == 2
