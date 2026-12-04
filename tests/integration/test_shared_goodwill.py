from collections import Counter

import pytest
from BaseClasses import CollectionState
from Fill import distribute_items_restrictive
from test.general import setup_multiworld
from worlds.gamma import GammaWorld

from gamma_archipelago.goodwill import ALLIED_NAME, SHARED_NAME
from gamma_archipelago.presets import presets


@pytest.mark.parametrize("seed", [17, 118])
def test_new_all_eight_request_becomes_allied_without_bypassing_hostile_gates(seed):
    multi = setup_multiworld(
        GammaWorld, options=presets()["living_legend"] | {"shared_faction_goodwill": 1}, seed=seed
    )
    world = multi.worlds[1]
    assert world.configuration.option("shared_faction_goodwill") == 2
    hostile = {"Faction Goodwill: " + faction for faction in ("army", "bandit", "killer")}
    assert Counter(
        item.name for item in multi.itempool if item.name.startswith("Faction Goodwill:")
    ) == {ALLIED_NAME: 12, **dict.fromkeys(hostile, 5)}
    assert not any(item.name == SHARED_NAME for item in multi.itempool)
    state = CollectionState(multi)
    for item in multi.itempool:
        if not item.name.startswith("Faction Goodwill:"):
            state.collect(item, True)
    bases = [
        location
        for location in multi.get_locations()
        if location.address in {28052103, 28052106, 28052108, 28052112}
    ]
    for _ in range(4):
        for name in hostile:
            state.collect(world.create_item(name), True)
    assert all(not location.can_reach(state) for location in bases)
    for name in hostile:
        state.collect(world.create_item(name), True)
    assert all(location.can_reach(state) for location in bases)
    final = multi.get_location("Faction Standing: 3000 Goodwill", 1)
    assert not final.can_reach(state)
    for _ in range(11):
        state.collect(world.create_item(ALLIED_NAME), True)
    assert not final.can_reach(state)
    state.collect(world.create_item(ALLIED_NAME), True)
    assert final.can_reach(state)
    distribute_items_restrictive(multi)
    assert multi.can_beat_game()
    assert sum(len(sphere) for sphere in multi.get_spheres()) == len(multi.get_locations())
