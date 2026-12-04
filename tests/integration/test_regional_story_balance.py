import json
from importlib.resources import files

import pytest
from BaseClasses import CollectionState
from Fill import distribute_items_restrictive
from test.general import setup_multiworld
from worlds.gamma import GammaWorld
from worlds.gamma.analysis import analyse

from gamma_archipelago.catalog import POST_RED_FOREST_REGIONS
from gamma_archipelago.equipment_classes import GROUPS
from gamma_archipelago.presets import presets


def maximum(world, missing=(), counts=None):
    state = CollectionState(world.multiworld)
    special = {row["item_name"] for row in GROUPS.values()} | {"Progressive Tools"}
    network = world.multiworld.itempool + [
        row.item for row in world.multiworld.get_filled_locations() if row.address is not None
    ]
    for item in network:
        if item.name not in set(missing) and (counts is None or item.name not in special):
            state.collect(item, True)
    for name, count in (counts or {}).items():
        for _ in range(count):
            state.collect(world.create_item(name), True)
    state.sweep_for_advancements(
        locations=[row for row in world.multiworld.get_locations() if row.address is None]
    )
    return state


@pytest.mark.parametrize("name", ["Call North", "Breakthrough"])
def test_call_north_chain_requires_the_real_psi_capability_not_just_yantar(name):
    multi = setup_multiworld(GammaWorld, options=presets()["living_legend"])
    world = multi.worlds[1]
    reward = "Progression Stash: Calibrated Psi Helmet"
    state = maximum(world, {reward})
    check = multi.get_location("Story: Living Legend / " + name, 1)
    assert state.can_reach_region("l08_yantar", 1)
    assert not state.has("Calibrated Psi Protection", 1)
    assert not check.can_reach(state)
    assert not check.can_fill(state, world.create_item(reward))
    state.collect(world.create_item(reward), True)
    state.sweep_for_advancements()
    assert state.has("Calibrated Psi Protection", 1) and check.can_reach(state)


def test_story_checks_without_ap_psi_rewards_keep_the_normal_sakharov_route():
    options = {
        "checks_story_milestones": 1,
        "quest_zone_logic": 0,
        "regional_progression": 0,
        "playability_logic": 0,
    }
    multi = setup_multiworld(GammaWorld, options=options)
    state = CollectionState(multi)
    assert not state.has("Calibrated Psi Protection", 1)
    state.sweep_for_advancements()
    assert state.has("Calibrated Psi Protection", 1)
    assert multi.get_location("Story: Living Legend / Call North", 1).can_reach(state)


@pytest.mark.parametrize("seed", [1729, 8686])
def test_filled_living_legend_seed_cannot_hide_its_psi_reward_behind_its_own_story(seed):
    multi = setup_multiworld(GammaWorld, options=presets()["living_legend"], seed=seed)
    distribute_items_restrictive(multi)
    assert multi.can_beat_game()
    reward = "Progression Stash: Calibrated Psi Helmet"
    location = next(loc for loc in multi.get_filled_locations() if loc.item.name == reward)
    assert location.can_reach(maximum(multi.worlds[1], {reward}))


@pytest.mark.parametrize(
    "name", ["Progressive Firearm Class", "Progressive Outfit Class", "Progressive Tools"]
)
def test_scorcher_requires_advanced_medium_and_class_c_even_with_all_keys_and_goodwill(name):
    multi = setup_multiworld(GammaWorld, options=presets()["full_story"])
    world = multi.worlds[1]
    counts = {"Progressive Firearm Class": 2, "Progressive Outfit Class": 2, "Progressive Tools": 2}
    counts[name] = 1
    state = maximum(world, counts=counts)
    assert not multi.get_location("Story: Living Legend / Turn Off Brain Scorcher", 1).can_reach(
        state
    )
    assert not state.has("Brain Scorcher Disabled", 1)
    assert not state.can_reach_region("l13_generators", 1)
    state.collect(world.create_item(name), True)
    state.sweep_for_advancements()
    assert state.has("Brain Scorcher Disabled", 1)


@pytest.mark.parametrize(
    "name", ["Progressive Firearm Class", "Progressive Outfit Class", "Progressive Tools"]
)
def test_path_pripyat_requires_expert_heavy_and_class_d(name):
    multi = setup_multiworld(GammaWorld, options=presets()["full_story"])
    world = multi.worlds[1]
    counts = {"Progressive Firearm Class": 3, "Progressive Outfit Class": 3, "Progressive Tools": 3}
    counts[name] = 2
    state = maximum(world, counts=counts)
    assert state.has("Brain Scorcher Disabled", 1)
    check = multi.get_location("Story: Living Legend / Path Pripyat", 1)
    assert not check.can_reach(state) and not multi.can_beat_game(state)
    state.collect(world.create_item(name), True)
    state.sweep_for_advancements()
    assert check.can_reach(state) and multi.can_beat_game(state)


def test_machinegun_keeps_red_forest_gate_while_exoskeleton_accepts_a_northern_detour():
    multi = setup_multiworld(GammaWorld, options=presets()["full_story"])
    world = multi.worlds[1]
    for missing in ({"Zone Key: Agroprom"}, {"Zone Key: Red Forest"}):
        state = maximum(world, missing)
        assert not multi.get_location("Use Firearm Class: Machinegun", 1).can_reach(state)
        assert multi.get_location("Reach Armour Tier: Exoskeleton / Nosorog", 1).can_reach(
            state
        ) is ("Zone Key: Red Forest" in missing)
    state = maximum(world)
    assert multi.get_location("Use Firearm Class: Machinegun", 1).can_reach(state)
    assert multi.get_location("Reach Armour Tier: Exoskeleton / Nosorog", 1).can_reach(state)


@pytest.mark.parametrize("practical,regional", [(1, 0), (0, 1), (1, 1)])
def test_exoskeleton_access_needs_two_distinct_northern_keys_not_goodwill(practical, regional):
    multi = setup_multiworld(
        GammaWorld,
        options=presets()["full_story"]
        | {"playability_logic": practical, "regional_progression": regional},
    )
    world = multi.worlds[1]
    catalog = json.loads(files("gamma_archipelago").joinpath("catalog.json").read_text())
    missing = {
        row["name"]
        for row in catalog["items"]
        if row.get("category") == "rewards_zone_keys"
        and row["level"] in set(POST_RED_FOREST_REGIONS) - {"l11_pripyat"}
    } | {"Zone Key: Red Forest"}
    state = maximum(world, missing)
    assert state.has("Brain Scorcher Disabled", 1)
    assert sum(state.can_reach_region(region, 1) for region in POST_RED_FOREST_REGIONS) == 1
    check = multi.get_location("Reach Armour Tier: Exoskeleton / Nosorog", 1)
    assert not check.can_reach(state)
    state.collect(world.create_item("Zone Key: CNPP South"), True)
    assert sum(state.can_reach_region(region, 1) for region in POST_RED_FOREST_REGIONS) == 2
    assert not state.can_reach_region("l10_red_forest", 1)
    assert check.can_reach(state)


def test_practical_only_exoskeleton_forecast_has_a_collectable_shutdown_event():
    multi = setup_multiworld(
        GammaWorld,
        options=presets()["full_story"]
        | {"goal": 0, "regional_progression": 0, "quest_zone_logic": 0},
    )
    state = maximum(multi.worlds[1])
    assert state.has("Brain Scorcher Disabled", 1)
    assert multi.get_location("Reach Armour Tier: Exoskeleton / Nosorog", 1).can_reach(state)


def test_recipe_permission_cannot_be_placed_behind_artefact_twenty_one():
    multi = setup_multiworld(GammaWorld, options=presets()["full_story"])
    state = maximum(multi.worlds[1], {"Recipe Access: Artefacts"})
    assert not state.has("Recipe Access: Artefacts", 1)
    check = multi.get_location("Discovery: 21 Distinct Artefact Types", 1)
    assert not check.can_reach(state)
    state.collect(multi.worlds[1].create_item("Recipe Access: Artefacts"), True)
    state.sweep_for_advancements()
    assert check.can_reach(state)


@pytest.mark.parametrize("seed", range(10))
def test_full_story_fills_under_all_new_requirements_and_paced_steps_finish(seed):
    multi = setup_multiworld(GammaWorld, options=presets()["full_story"], seed=seed)
    distribute_items_restrictive(multi)
    assert multi.can_beat_game()
    report = analyse(multi.worlds[1], True, True)
    assert report["goal_reachable"] and not report["unreachable_checks"]
    assert any(row.item.name.startswith("Artefact:") for row in multi.get_locations() if row.item)


@pytest.mark.parametrize("regional,tool_rewards", [(1, 1), (0, 1), (1, 0)])
def test_class_d_placement_requires_expert_tools_only_when_modeled(regional, tool_rewards):
    multi = setup_multiworld(
        GammaWorld,
        options=presets()["full_story"]
        | {
            "regional_progression": regional,
            "rewards_progressive_tools": tool_rewards,
            "playability_logic": 0,
        },
    )
    world = multi.worlds[1]
    counts = {"Progressive Firearm Class": 3, "Progressive Outfit Class": 3, "Progressive Tools": 0}
    state = maximum(world, counts=counts)
    check = multi.get_location("Use Firearm Repair Class: D", 1)
    for tier in range(4):
        assert check.can_reach(state) == (not regional or not tool_rewards or tier == 3)
        assert multi.get_location("Use Firearm Repair Class: A", 1).can_reach(state)
        assert multi.get_location("Use Firearm Repair Class: B", 1).can_reach(state)
        assert multi.get_location("Use Firearm Repair Class: C", 1).can_reach(state)
        if tier < 3:
            if regional and tool_rewards:
                assert not check.can_fill(state, world.create_item("Progressive Tools"))
            state.collect(world.create_item("Progressive Tools"), True)
            state.sweep_for_advancements()
