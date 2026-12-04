from Fill import distribute_items_restrictive
from test.general import setup_multiworld
from worlds.gamma import GammaWorld
from worlds.gamma.options import ArmourCheckCondition, WeaponCheckCondition

from gamma_archipelago.configuration import build_configuration
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.quest_types import QUEST_TYPES


def test_new_public_condition_options_remain_visible_and_bounded():
    for option in (ArmourCheckCondition, WeaponCheckCondition):
        assert option.visibility and option.range_start == 0 and option.range_end == 100
        assert option.default == 65


def test_independent_settings_roundtrip_through_actual_ap_generation_and_slot_manifest():
    values = presets()["living_legend"] | {
        "kill_grind_profile": 1,
        "side_task_grind_profile": 3,
        "weapon_check_condition": 50,
        "armour_check_condition": 80,
        "quest_type_exclusions": ["investigation", "donation"],
    }
    multi = setup_multiworld(GammaWorld, seed=20261204, options=values)
    distribute_items_restrictive(multi)
    world = multi.worlds[1]
    configuration = world.configuration
    assert configuration.kill_milestones == (5, 15, 30)
    assert configuration.side_task_milestones == (10, 25, 50, 75)
    assert configuration.option("weapon_check_condition") == 50
    assert configuration.option("armour_check_condition") == 80
    expected = configured_location_ids(configuration)
    assert not {QUEST_TYPES[key]["id"] for key in values["quest_type_exclusions"]} & expected
    data = world.fill_slot_data()
    assert set(data["location_ids"]) == expected
    assert build_configuration(data["configuration"]).digest == data["configuration_key"]
    assert multi.can_beat_game()
