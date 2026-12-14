"""Regressions for AP's index/core APIs, independent of our web generator."""

import json
from pathlib import Path

import pytest
from BaseClasses import CollectionState
from Options import Visibility, get_option_groups
from test.general import setup_multiworld
from test.general import test_items as core_item_tests
from worlds.AutoWorld import AutoWorldRegister
from worlds.gamma import GammaWorld
from worlds.gamma.options import GammaOptions

pytestmark = pytest.mark.integration
ROOT = Path(__file__).resolve().parents[2]


def test_core_option_template_keeps_every_visible_setting_with_typed_visibility():
    options = GammaOptions.type_hints
    assert all(isinstance(option.visibility, Visibility) for option in options.values())
    assert all(option.__doc__ for option in options.values())
    visible = {
        key: option for key, option in options.items() if Visibility.template in option.visibility
    }
    assert len(set(visible.values())) == len(visible)
    grouped = {key for group in get_option_groups(GammaWorld).values() for key in group}
    assert grouped == set(visible)
    assert {
        "starting_pda",
        "starting_detector",
        "starting_ammo",
        "starting_money",
        "mutant_discovery_mode",
        "faction_discovery_mode",
        "artefact_discovery_mode",
    } <= grouped


def test_pilot_goal_needs_a_swept_local_event_and_keeps_network_ids_unchanged():
    multiworld = setup_multiworld(GammaWorld, seed=143)
    world = multiworld.worlds[1]
    state = CollectionState(multiworld)
    assert not multiworld.completion_condition[1](state)
    event = multiworld.get_location("Complete Three-region Tour", 1)
    assert event.address is None and event.item.code is None
    assert event.item.name == "Three-region Tour Complete"
    state.sweep_for_advancements()
    assert multiworld.completion_condition[1](state)
    assert set(world.fill_slot_data()["location_ids"]) == {
        loc.address for loc in multiworld.get_locations(1) if loc.address is not None
    }


def test_item_links_work_with_and_without_group_filler(monkeypatch):
    # Exercise the real core item-link test, restricted to the owning world.
    monkeypatch.setattr(AutoWorldRegister, "testable_worlds", {GammaWorld.game: GammaWorld})
    core_item_tests.TestBase("test_item_links").test_item_links()


def test_source_manifest_has_no_archive_container_fields():
    manifest = json.loads((ROOT / "apworld/gamma/archipelago.json").read_text("utf-8"))
    assert "version" not in manifest and "compatible_version" not in manifest
    assert manifest["minimum_ap_version"] == "0.6.8"
