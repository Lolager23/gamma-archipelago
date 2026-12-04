"""Equipped device generations are distinct from inventory and repair condition."""

import pytest

from gamma_archipelago.configuration import build_configuration, defaults, encode_configuration

from .test_equipment_checks import equipment_game, gear, poll, progress
from .test_tracker import state_for, view


@pytest.mark.parametrize(
    "group,slot,section,expected",
    [
        ("detector", 9, "detector_simple", range(28052761, 28052762)),
        ("detector", 9, "detector_advanced", range(28052761, 28052763)),
        ("detector", 9, "detector_elite", range(28052761, 28052764)),
        ("detector", 9, "detector_grizzly", range(28052761, 28052764)),
        ("detector", 9, "detector_scientific", range(28052761, 28052765)),
        ("nvg", 10, "device_torch_nv_1", range(28052771, 28052772)),
        ("nvg", 10, "device_torch_nv_2", range(28052771, 28052773)),
        ("nvg", 10, "device_torch_nv_3", range(28052771, 28052774)),
    ],
)
def test_equipping_each_tier_credits_only_it_and_lower_tiers_and_survives_reload(
    lua, group, slot, section, expected
):
    game, engine, _ = equipment_game(
        lua,
        checks_detector_tiers=1,
        checks_nvg_tiers=1,
    )
    item = gear(lua, section=section, kind="i_device", condition=0.1)
    lua.globals().db.actor.item_in_slot = lambda actor, index: item if index == slot else None
    state = progress(lua, game)
    module = lua.globals().gamma_ap_equipment_checks
    assert module.poll(state, state.configuration) is True
    assert all(state.checks[i] for i in expected)
    limits = range(28052761, 28052765) if group == "detector" else range(28052771, 28052774)
    assert all(not state.checks[i] for i in limits if i not in expected)
    opposite = 28052771 if group == "detector" else 28052761
    assert not state.checks[opposite]
    # The existing save owns checks; no additional device-tier ledger is needed.
    snapshot = lua.table(gamma_archipelago_v1=state)
    game.load_state(snapshot)
    lua.globals().db.actor.item_in_slot = lambda actor, index: None
    poll(game, engine)
    assert all(progress(lua, game).checks[i] for i in expected)


@pytest.mark.parametrize(
    "group,slot,section,identity",
    [
        ("detector", 9, "detector_advanced", 28052762),
        ("nvg", 10, "device_torch_nv_2", 28052772),
    ],
)
def test_locked_carried_broken_and_disabled_devices_do_not_award_checks(
    lua, group, slot, section, identity
):
    permission = "detector" if group == "detector" else "utilities"
    game, engine, _ = equipment_game(
        lua,
        checks_detector_tiers=1,
        checks_nvg_tiers=1,
        rewards_starting_gear_unlocks=1,
        **{"starting_" + permission: 2},
    )
    game.on_game_start()
    engine.creation.new_game_faction = None
    poll(game, engine)
    item = gear(lua, section=section, kind="i_device")
    if group == "detector":
        engine.meta[section]["class"] = "DET_ADVA"
    state = progress(lua, game)
    assert state.configuration is not None
    module = lua.globals().gamma_ap_equipment_checks
    assert module.poll(state, state.configuration) is True
    assert not state.checks[identity]  # In the bag, not the device slot.
    lua.globals().db.actor.item_in_slot = lambda actor, index: item if index == slot else None
    assert module.poll(state, state.configuration) is True
    assert not state.checks[identity]
    state.unlocks["gear_" + permission] = True
    for health in (0, -1, 1.1, float("nan"), "invalid"):
        item.health = health
        assert module.poll(state, state.configuration) is True
        assert not state.checks[identity]
    item.health = 1
    category = "checks_" + group + "_tiers"
    state.configuration.options[category] = 0
    assert module.poll(state, state.configuration) is True
    assert not state.checks[identity]
    state.configuration.options[category] = 1
    assert module.poll(state, state.configuration) is True
    assert state.checks[identity]


@pytest.mark.parametrize(
    "slot,field,value,identity",
    [(9, "class", "DET_ELIT", 28052763), (10, "nv_effect", "nightvision_2", 28052772)],
)
def test_native_device_metadata_supports_variants_but_not_unrelated_devices(
    lua, slot, field, value, identity
):
    game, engine, _ = equipment_game(lua, checks_detector_tiers=1, checks_nvg_tiers=1)
    item = gear(lua, section="custom_device", kind="i_device")
    state = progress(lua, game)
    lua.globals().db.actor.item_in_slot = lambda actor, index: item if index == slot else None
    module = lua.globals().gamma_ap_equipment_checks
    assert module.poll(state, state.configuration) is True
    assert not state.checks[identity]
    engine.meta.custom_device[field] = value
    assert module.poll(state, state.configuration) is True
    assert state.checks[identity]


def test_old_wire_defaults_new_categories_to_off_and_tracker_gates_permissions(lua):
    config = build_configuration(defaults())
    wire = encode_configuration("a" * 64, config, expanded=True)
    assert "option|checks_detector_tiers|" not in wire and "option|checks_nvg_tiers|" not in wire
    parsed = lua.globals().gamma_ap_configuration.parse(wire, "a" * 64, config.digest)
    assert parsed.options.checks_detector_tiers == parsed.options.checks_nvg_tiers == 0
    state = state_for(
        lua,
        checks_detector_tiers=1,
        checks_nvg_tiers=1,
        starting_detector=2,
        starting_utilities=2,
        rewards_starting_gear_unlocks=1,
    )
    rows = {row.id: row for row in view(lua, state).rows.values()}
    assert "detector" in rows[28052761].reason and rows[28052761].status == "blocked"
    assert "utilities" in rows[28052771].reason and rows[28052771].status == "blocked"
    state.unlocks.gear_detector = state.unlocks.gear_utilities = True
    rows = {row.id: row for row in view(lua, state).rows.values()}
    assert all(
        rows[i].status == "available"
        for i in (*range(28052761, 28052765), *range(28052771, 28052774))
    )


def test_tracker_uses_reliable_crafting_gates_but_completed_checks_stay_complete(lua):
    state = state_for(
        lua,
        checks_detector_tiers=1,
        checks_nvg_tiers=1,
        rewards_progressive_tools=1,
        rewards_recipe_access=1,
        rewards_workshop_access=1,
        rewards_starting_gear_unlocks=1,
        starting_tools=2,
    )

    def rows():
        return {row.id: row for row in view(lua, state).rows.values()}

    assert rows()[28052761].status == "available"
    assert "Tools permission" in rows()[28052771].reason
    state.unlocks.gear_tools = True
    assert "Basic tools" in rows()[28052771].reason
    catalog = lua.globals().gamma_ap_catalog
    tools = next(i for i, effect in catalog.item_effects.items() if effect == "progressive_tools")
    state.applied_items = lua.table_from([tools] * 3)
    assert "Recipe Access" in rows()[28052771].reason
    state.unlocks.recipe_general = True
    assert "Workshop Access" in rows()[28052771].reason
    state.unlocks.workshop_craft = True
    assert rows()[28052773].status == "available"
    state.checks[28052773] = True
    state.applied_items = lua.table()
    assert rows()[28052773].status == "completed"


@pytest.mark.parametrize(
    "slot,section,identity",
    [(9, "detector_grizzly", 28052763), (10, "device_torch_nv_3", 28052773)],
)
def test_early_equipped_devices_complete_without_ap_crafting_permissions(
    lua, slot, section, identity
):
    equipment_game(lua, checks_detector_tiers=1, checks_nvg_tiers=1)
    state = state_for(
        lua,
        checks_detector_tiers=1,
        checks_nvg_tiers=1,
        rewards_progressive_tools=1,
        rewards_recipe_access=1,
        rewards_workshop_access=1,
    )
    item = gear(lua, section=section, kind="i_device")
    lua.globals().db.actor.item_in_slot = lambda actor, index: item if index == slot else None
    assert lua.globals().gamma_ap_equipment_checks.poll(state, state.configuration) is True
    assert state.checks[identity]
    assert not state.unlocks.recipe_general and not state.unlocks.workshop_craft
    assert not list(state.applied_items)
