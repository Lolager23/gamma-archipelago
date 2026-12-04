from collections import Counter
from types import SimpleNamespace

import pytest
from BaseClasses import LocationProgressType
from test.general import setup_multiworld
from worlds.gamma import GammaWorld

from gamma_archipelago.presets import presets
from gamma_archipelago.web_check_logic import explain_checks
from gamma_archipelago.web_planner import catalogue


@pytest.mark.parametrize(
    "preset,changes",
    [
        ("living_legend", {}),
        ("living_legend", {"progressive_tool_receipts": 0}),
        ("living_legend", {"playability_logic": 0, "content_progression": 0}),
        ("pilot", {}),
    ],
)
def test_explorer_static_policy_matches_real_world_rules_for_every_enabled_check_and_reward(
    preset,
    changes,
):
    multi = setup_multiworld(GammaWorld, options=presets()[preset] | changes, seed=173)
    world = multi.worlds[1]
    data = catalogue()
    definitions = {row["id"]: row for row in data["locations"]}
    locations = {row.address: row for row in multi.get_locations() if row.address}
    rows = []
    for identity, location in locations.items():
        row = definitions.get(identity)
        if row is None:
            category = (
                "checks_kill_milestones" if identity < 28120000 else "checks_side_task_milestones"
            )
            base = data["milestones"][category]["base_id"]
            row = dict(category=category, level="Menu", minimum=identity - base)
        rows.append(dict(row, id=identity, name=location.name))
    explain_checks(world.configuration, rows, data)
    for row in rows:
        policy = row["logic_details"]["placement"]
        location = locations[row["id"]]
        assert policy["filler_only"] == (location.progress_type == LocationProgressType.EXCLUDED)
        for name in {item.name for item in multi.itempool}:
            assert location.item_rule(world.create_item(name)) == (
                name not in policy["blocked_items"]
            ), (row["name"], name)


def test_explorer_class_d_and_exoskeleton_clauses_match_actual_access_predicates():
    multi = setup_multiworld(GammaWorld, options=presets()["living_legend"], seed=174)
    world = multi.worlds[1]
    counts = Counter({row["name"]: 10 for row in catalogue()["items"]})
    counts["Calibrated Psi Protection"] = counts["Brain Scorcher Disabled"] = 1
    reachable = set(row["id"] for row in catalogue()["levels"])
    state = SimpleNamespace(
        count=lambda name, player: counts[name],
        has=lambda name, player, count=1: counts[name] >= count,
        can_reach_region=lambda region, player: region in reachable,
    )
    weapon = multi.get_location("Use Firearm Repair Class: D", 1)
    counts["Progressive Tools"] = 0
    assert not weapon.access_rule(state)
    counts["Progressive Tools"] = 3
    assert weapon.access_rule(state)
    exo = multi.get_location("Reach Armour Tier: Exoskeleton / Nosorog", 1)
    from gamma_archipelago.catalog import POST_RED_FOREST_REGIONS

    reachable.difference_update(POST_RED_FOREST_REGIONS)
    reachable.add(POST_RED_FOREST_REGIONS[0])
    assert not exo.access_rule(state)
    reachable.add(POST_RED_FOREST_REGIONS[1])
    assert exo.access_rule(state)
    details = [
        dict(row) for row in catalogue()["locations"] if row["name"] in {weapon.name, exo.name}
    ]
    explain_checks(world.configuration, details, catalogue())
    assert "Expert Tools" in str(details[0:2])
    assert "at least TWO" in str(details)
