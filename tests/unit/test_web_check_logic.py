import copy
import re

import pytest

from gamma_archipelago.configuration import build_configuration
from gamma_archipelago.content_progression import configured_item_ids
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.web_check_access import class_clause, equipment, permission, workshop
from gamma_archipelago.web_check_logic import detection, explain_checks
from gamma_archipelago.web_check_practical import combat, economy, northern, practical
from gamma_archipelago.web_check_regions import context, regional
from gamma_archipelago.web_planner import catalogue, preview

DATA = catalogue()
ROWS = {row["name"]: row for row in DATA["locations"]}


def configuration(**changes):
    return build_configuration(presets()["living_legend"] | changes)


def text(parts):
    return " ".join(part["text"] for part in parts)


def test_full_story_display_separates_all_three_chains_without_changing_native_categories():
    result = preview(presets()["full_story"], {})
    expected = {"living_legend": 20, "mortal_sin": 22, "operation_afterglow": 10}
    for arc, count in expected.items():
        key = "checks_story_milestones" if arc == "living_legend" else "checks_" + arc
        assert result["check_display_counts"][key] == count
        rows = [row for row in result["checks"] if row.get("story_arc") == arc]
        assert len(rows) == count
        assert all(row["category"] == "checks_story_milestones" for row in rows)
        assert all(row["display_category"] == key for row in rows)
    assert result["check_counts"]["checks_story_milestones"] == sum(expected.values())
    assert sum(result["check_display_counts"].values()) == result["network_checks"]
    living = preview(presets()["living_legend"], {})
    assert living["check_display_counts"]["checks_mortal_sin"] == 0
    assert living["check_display_counts"]["checks_operation_afterglow"] == 0


def test_knife_completion_explains_active_item_and_weapon_condition_threshold():
    row = next(row for row in DATA["locations"] if row["category"] == "checks_knife_tiers")
    explanation = detection(
        configuration(weapon_check_condition=25, armour_check_condition=90), row
    )
    assert "active item" in explanation
    assert "at least 25%" in explanation
    assert "90%" not in explanation
    assert "lower" in explanation


@pytest.mark.parametrize(
    "category", ["checks_weapon_tiers", "checks_armour_tiers", "checks_knife_tiers"]
)
def test_condition_explanations_follow_native_legacy_fallback(category):
    row = next(row for row in DATA["locations"] if row["category"] == category)
    inherited = configuration(
        weapon_check_condition=101, armour_check_condition=101, equipment_check_condition=80
    )
    assert re.search(r"at least 80%", detection(inherited, row))
    old_contract = configuration(
        equipment_class_progression=0, weapon_check_condition=25, armour_check_condition=90
    )
    assert re.search(r"at least 0%", detection(old_contract, row))
    if category == "checks_weapon_tiers":
        assert "native weapon condition" in detection(old_contract, row)
        assert "average part condition" not in detection(old_contract, row)


@pytest.mark.parametrize("preset", presets())
def test_every_enabled_check_has_structured_settings_logic_without_changing_catalogue(preset):
    before = copy.deepcopy(DATA)
    result = preview(presets()[preset], {}, allow_invalid_budget=True)
    c = build_configuration(result["configuration"])
    assert {row["id"] for row in result["checks"]} == configured_location_ids(c)
    assert {row["id"] for row in result["rewards"]} == configured_item_ids(c)
    assert result["pool_budget"]["filler_only_checks"] == sum(
        row["logic_details"]["placement"]["filler_only"] for row in result["checks"]
    )
    regions = result["logic_context"]["regions"]
    assert len(regions) == 33
    for row in result["checks"]:
        details = row["logic_details"]
        assert details["detection"]
        if details["placement"]["filler_only"]:
            assert details["placement"]["reasons"]
        for entry in details["requirements"]:
            assert set(entry) == {"text", "items", "regions"}
            assert set(entry["regions"]) <= regions.keys()
        original = next((x for x in DATA["locations"] if x["id"] == row["id"]), None)
        if original:
            assert row.get("logic") == original.get("logic")
    assert before == DATA


def test_class_d_explains_tools_receipts_and_route_alternatives():
    c = configuration(initial_firearm_class=1)
    row = ROWS["Use Firearm Repair Class: D"]
    parts = equipment(c, row) + practical(c, row, DATA)
    explanation = text(parts)
    assert "Class D" in explanation and "3 additional" in explanation
    assert "Class A or better" not in explanation
    assert "Expert Tools" in explanation
    assert "Red Forest" in explanation and "OR at least 2,000" in explanation
    assert "Tools" not in text(equipment(c, ROWS["Use Firearm Repair Class: A"]))
    assert "65%" in detection(c, row) and "average part condition" in detection(c, row)
    assert "also enforces" in detection(c, row)
    assert "also enforces" not in detection(configuration(playability_logic=0), row)
    assert "20%" in detection(configuration(weapon_check_condition=20), row)


def test_outfit_or_helmet_and_exoskeleton_two_regions_are_explicit_planning_only():
    c = configuration(armour_check_condition=80)
    row = ROWS["Reach Armour Tier: Exoskeleton / Nosorog"]
    explanation = text(equipment(c, row) + northern(c, row))
    assert "outfit OR helmet" in explanation
    assert "4 additional Progressive Outfit Class" in explanation
    assert "3 additional Progressive Helmet Class" in explanation
    assert "at least TWO" in explanation and "Brain Scorcher Disabled" in explanation
    assert "2,000" not in explanation  # Goodwill does not bypass the exoskeleton route.
    assert "80%" in detection(c, row) and "outfit OR helmet" in detection(c, row)
    assert northern(configuration(playability_logic=0, regional_progression=0), row) == []


def test_discovery_sources_explain_diversity_budget_and_remove_excluded_unreliable_types():
    c = configuration(discovery_exclusions=["mutant:dog", "faction:bandit", "artefact:af_medusa"])
    row = ROWS["Discovery: 11 Distinct Mutant Types"]
    assert "3 types in the starting region, +2" in text(regional(c, row, DATA))
    assert "Advanced Tools" in text(equipment(c, row))
    assert "Class B" in text(equipment(c, row))
    sources = context(c, DATA)["sources"]
    assert not {"Blind Dog", "Dog"} & {row["name"] for row in sources["mutant"]}
    assert "Bandits" not in {row["name"] for row in sources["faction"]}
    assert "Medusa" not in {row["name"] for row in sources["artefact"]}
    assert all(row["regions"] for group in sources.values() for row in group)
    assert "5 types in the starting region" in text(
        regional(configuration(starting_location=1), row, DATA)
    )
    assert "Diversity budget" not in text(
        regional(configuration(regional_progression=0), row, DATA)
    )


def test_artefact_second_band_needs_recipe_and_melter_only_when_their_options_apply():
    row = ROWS["Discovery: 21 Distinct Artefact Types"]
    explanation = text(equipment(configuration(), row))
    assert "Recipe Access: Artefacts" in explanation and "Melter" in explanation
    assert "Equipment Unlock: Detector" in explanation
    assert "Recipe Access" not in text(equipment(configuration(rewards_recipe_access=0), row))
    assert "Melter" not in text(equipment(configuration(rewards_artefact_melter=0), row))
    assert "Equipment Unlock: Tools" in text(
        equipment(
            configuration(equipment_class_progression=0, tool_use_permissions=0, starting_tools=2),
            row,
        )
    )


def test_workshop_and_device_crafting_rules_describe_exact_permissions():
    c = configuration()
    row = ROWS["Install 5 Firearm Upgrades"]
    assert "Basic Tools" in text(workshop(c, row))
    assert "Workshop Access: Upgrades" in text(workshop(c, row))
    assert "chevrons" in detection(c, row)
    assert "first scan" in detection(c, row)
    device = next(row for row in DATA["locations"] if row.get("device_craft_tier"))
    assert "Workshop Access: Crafting" in text(equipment(c, device))
    assert "Recipe Access: General" in text(workshop(c, device))
    assert not workshop(
        configuration(
            rewards_workshop_access=0, rewards_recipe_access=0, rewards_progressive_tools=0
        ),
        device,
    )
    investigation = ROWS["Complete Quest Type: Investigation"]
    assert "Utilities" in text(equipment(c, investigation))


def test_class_aliases_explain_additional_receipts_from_baseline():
    assert permission(configuration(initial_firearm_class=0), "firearms")[0]["items"] == [
        "Progressive Firearm Class"
    ]
    assert (
        "0 additional"
        in class_clause(configuration(initial_firearm_class=4), "firearms", 4)["text"]
    )
    legacy = configuration(equipment_class_progression=0, starting_firearms=2)
    assert permission(legacy, "firearms")[0]["items"] == ["Equipment Unlock: Firearms"]
    assert "requires Equipment Unlock: Firearms" in class_clause(legacy, "firearms", 1)["text"]
    assert (
        "available from start"
        in class_clause(
            configuration(
                rewards_starting_gear_unlocks=0,
                **{
                    key: 0
                    for key in presets()["living_legend"]
                    if key.startswith("starting_")
                    and key not in {"starting_location", "starting_faction"}
                },
            ),
            "helmet",
            2,
        )["text"]
    )
    assert not permission(configuration(starting_pda=0), "pda")
    assert not permission(configuration(), "tools")


def test_local_event_guide_explains_calibration_and_optional_story_logic():
    fresh = context(configuration(psi_helmet_revision=1, starting_pda=0), DATA)["events"]
    assert "Sakharov" in text(fresh["Calibrated Psi Protection"])
    assert "Uncalibrated" in text(fresh["Calibrated Psi Protection"])
    assert "Advanced Tools" in text(fresh["Brain Scorcher Disabled"])
    assert "Lab X16" in text(fresh["Miracle Machine Disabled"])
    legacy = context(configuration(psi_helmet_revision=0), DATA)["events"]
    assert "Sakharov" not in text(legacy["Calibrated Psi Protection"])
    off = context(configuration(quest_zone_logic=0, regional_progression=0), DATA)["events"]
    assert "Advanced Tools" not in text(off["Brain Scorcher Disabled"])
    assert "Reach Lab X19" in text(off["Brain Scorcher Disabled"])


def test_hostile_settlement_requires_matching_goodwill_for_placement_and_not_native_entry():
    row = next(
        row for row in DATA["locations"] if row.get("hostile_settlement_faction") == "killer"
    )
    parts = practical(configuration(), row, DATA)
    assert "5 × Faction Goodwill: Mercenaries" in text(parts)
    assert "while hostile" in text(parts)
    assert "Faction Goodwill: killer" in parts[0]["items"]
    assert "Hostility" in detection(configuration(), row)
    assert "Neutral access" not in text(
        practical(configuration(settlement_reputation_logic=0), row, DATA)
    )


def test_region_travel_details_explain_keys_calibration_and_both_native_shutdowns():
    regions = context(configuration(), DATA)["regions"]
    assert not regions["l01_escape"]["requirements"]
    assert "Zone Key: Rostok" in text(regions["l05_bar"]["requirements"])
    assert "Calibrated Psi Protection" in text(regions["l10_radar"]["requirements"])
    assert "Miracle Machine Disabled AND Brain Scorcher Disabled" in text(
        regions["l13_generators"]["requirements"]
    )
    no_keys = context(
        configuration(
            rewards_zone_keys=0,
            zone_unlock_travel=0,
            quest_zone_logic=0,
            rewards_progression_stashes=0,
        ),
        DATA,
    )["regions"]
    assert no_keys["l05_bar"]["requirements"] == []
    assert "Alternatively" in text(no_keys["l10_radar"]["requirements"])
    all_regions = regional(configuration(), ROWS["Complete Quest Type: Fetch"], DATA)
    assert all_regions[0]["regions"] == ["l01_escape"]


@pytest.mark.parametrize("mode", [0, 1, 2])
def test_combat_options_and_legacy_earning_alternatives(mode):
    c = configuration(
        equipment_class_progression=0,
        starting_firearms=2,
        starting_melee=2,
        starting_outfit=2,
        starting_helmet=2,
        combat_logic=mode,
    )
    mutant = ROWS["First Mutant Kill: Boar"]
    parts = combat(c, mutant)
    assert "EITHER firearm permission OR melee" in text(parts)
    assert ("Requires Equipment Unlock: Firearms" in text(parts)) == bool(mode)
    assert ("Requires Equipment Unlock: Outfit" in text(parts)) == (mode == 2)
    task = ROWS["Complete Quest Type: Hunting"]
    assert "Combat needs" in text(combat(c, task))
    rank = next(
        row
        for row in DATA["locations"]
        if row["category"] == "checks_rank_milestones" and row["minimum"]
    )
    assert "Reliable income route" in text(economy(c, rank, DATA))
    assert "Income route" in text(economy(c, rank, DATA))


@pytest.mark.parametrize(
    "changes",
    [
        {},
        {"playability_logic": 0},
        {"regional_progression": 0},
        {
            "content_progression": 0,
            "equipment_class_progression": 0,
            "starting_tools": 2,
            "starting_melee": 2,
        },
        {"rewards_faction_reputation": 0},
        {"rewards_quest_keys": 0},
        {"optional_check_policy": 2},
        {"optional_check_policy": 1},
        {"mutant_discovery_mode": 0, "artefact_discovery_mode": 0, "faction_discovery_mode": 0},
        {"progressive_tool_receipts": 0},
        {"tool_use_permissions": 0},
        {"starting_money": 0, "initial_firearm_class": 0},
        {"equipment_class_progression": 0, "starting_firearms": 2, "starting_melee": 2},
    ],
)
def test_policy_and_explanation_remain_total_across_supported_option_variants(changes):
    c = configuration(**changes)
    ids = configured_location_ids(c)
    rows = [dict(row) for row in DATA["locations"] if row["id"] in ids]
    result = explain_checks(c, rows, DATA)
    assert result["regions"]
    assert all(row["logic_details"]["detection"] for row in rows)
    assert all("blocked_items" in row["logic_details"]["placement"] for row in rows)


def test_northern_readiness_keeps_psi_route_without_goodwill():
    row = ROWS["Use Firearm Class: Machinegun"]
    assert "at least ONE region" in text(northern(configuration(), row))
    heavy = ROWS["Reach Armour Tier: Heavy"]
    assert "OR at least" not in text(northern(configuration(rewards_faction_reputation=0), heavy))
    standing = next(
        row for row in DATA["locations"] if row["category"] == "checks_faction_standing"
    )
    assert "ONE friendly faction" in text(economy(configuration(), standing, DATA))
    assert economy(configuration(playability_logic=0), standing, DATA) == []
