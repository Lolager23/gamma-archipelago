"""Device options, real solver requirements and filled seed compatibility."""

import pytest
from BaseClasses import CollectionState
from Fill import distribute_items_restrictive
from test.general import setup_multiworld
from worlds.gamma import GammaWorld
from worlds.gamma.analysis import CHAINS, analyse

from gamma_archipelago.configuration import build_configuration, defaults, encode_configuration
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.web_planner import metadata, preview

DETECTORS = {28052761, 28052762, 28052763, 28052764}
NVGS = {28052771, 28052772, 28052773}


@pytest.mark.parametrize("detector,nvg", [(0, 0), (1, 0), (0, 1), (1, 1)])
def test_each_device_category_is_independent_in_world_and_generator(detector, nvg):
    values = defaults() | {
        "ap_start": 1,
        "checks_detector_tiers": detector,
        "checks_nvg_tiers": nvg,
    }
    config = build_configuration(values)
    expected = (DETECTORS if detector else set()) | (NVGS if nvg else set())
    assert configured_location_ids(config) & (DETECTORS | NVGS) == expected
    multi = setup_multiworld(GammaWorld, options=values)
    assert {row.address for row in multi.get_locations()} & (DETECTORS | NVGS) == expected
    assert {row["id"] for row in preview(values, {})["checks"]} & (DETECTORS | NVGS) == expected
    labels = {row["key"]: row for row in metadata()["checks"]}
    assert labels["checks_detector_tiers"]["label"] == "Artefact detector tiers"
    assert labels["checks_nvg_tiers"]["label"] == "Night vision generations"


def test_device_permissions_are_real_ap_rules_and_cannot_be_placed_behind_themselves():
    options = presets()["living_legend"]
    multi = setup_multiworld(GammaWorld, options=options)
    world = multi.worlds[1]
    state = CollectionState(multi)
    checks = {row.address: row for row in multi.get_locations() if row.address in DETECTORS | NVGS}
    assert all(not row.can_reach(state) for row in checks.values())
    state.collect(world.create_item("Equipment Unlock: Detector"), True)
    assert checks[28052761].can_reach(state)
    assert all(not checks[i].can_reach(state) for i in DETECTORS - {28052761})
    assert all(not checks[i].can_reach(state) for i in NVGS)
    state.collect(world.create_item("Equipment Unlock: Utilities"), True)
    assert all(not checks[i].can_reach(state) for i in NVGS)
    state.collect(world.create_item("Recipe Access: General"), True)
    state.collect(world.create_item("Workshop Access: Crafting"), True)
    for tier in range(1, 4):
        state.collect(world.create_item("Progressive Tools"), True)
        state.sweep_for_advancements()
        for identity, row in checks.items():
            needed = identity - 28052761 if identity in DETECTORS else identity - 28052770
            assert row.can_reach(state) == (needed <= tier), row.name
    assert all(
        CHAINS[row.name] == ("checks_detector_tiers" if i in DETECTORS else "checks_nvg_tiers")
        for i, row in checks.items()
    )
    for permission in ("Recipe Access: General", "Workshop Access: Crafting"):
        missing = state.copy()
        while missing.count(permission, 1):
            missing.remove(world.create_item(permission))
        assert checks[28052761].can_reach(missing)
        assert all(not checks[i].can_reach(missing) for i in (DETECTORS | NVGS) - {28052761})
    distribute_items_restrictive(multi)
    assert multi.can_beat_game()
    for name, ids in [
        ("Equipment Unlock: Detector", DETECTORS),
        ("Equipment Unlock: Utilities", NVGS),
    ]:
        assert all(row.address not in ids for row in multi.find_item_locations(name, 1))


def test_legacy_off_settings_retain_digest_wire_and_locations():
    values = defaults()
    old = {
        key: value
        for key, value in values.items()
        if key not in {"checks_detector_tiers", "checks_nvg_tiers"}
    }
    config = build_configuration(values)
    assert build_configuration(old).digest == config.digest
    assert encode_configuration("a" * 64, config, expanded=True) == encode_configuration(
        "a" * 64, build_configuration(old), expanded=True
    )
    assert not configured_location_ids(config) & (DETECTORS | NVGS)


@pytest.mark.parametrize("category,count", [("checks_detector_tiers", 4), ("checks_nvg_tiers", 3)])
def test_device_tiers_advance_one_generation_per_paced_step(category, count):
    multi = setup_multiworld(GammaWorld, options={"checks_maps": 0, category: 1}, seed=35)
    distribute_items_restrictive(multi)
    result = analyse(multi.worlds[1], True, True)
    checks = [step["available_checks"] for step in result["steps"]]
    assert len(checks) == count and all(len(rows) == 1 for rows in checks)
    assert result["unreachable_checks"] == 0


def test_legacy_binary_tools_permission_is_required_for_crafting_but_not_echo():
    options = defaults() | dict(
        ap_start=1,
        checks_detector_tiers=1,
        starting_tools=2,
        rewards_starting_gear_unlocks=1,
        equipment_class_progression=0,
        tool_use_permissions=0,
        progressive_tool_receipts=0,
    )
    multi = setup_multiworld(GammaWorld, options=options)
    state = CollectionState(multi)
    checks = {row.address: row for row in multi.get_locations() if row.address in DETECTORS}
    assert checks[28052761].can_reach(state)
    assert not checks[28052762].can_reach(state)
    state.collect(multi.worlds[1].create_item("Equipment Unlock: Tools"), True)
    assert all(row.can_reach(state) for row in checks.values())
