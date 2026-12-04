"""Fresh story manifests and actual AP rules model one achievable Free Stalker route."""

import json
from pathlib import Path

import pytest
from BaseClasses import CollectionState
from Fill import distribute_items_restrictive
from test.general import setup_multiworld
from test_client import connected_context, run_async
from worlds.gamma import GammaWorld

from gamma_archipelago.activity_requirements import regional_requirement
from gamma_archipelago.configuration import build_configuration, defaults, encode_configuration
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.web_planner import metadata, preview

OLD = {28052603, 28052604}
NEW = 28052680
CATALOG = json.loads(
    (Path(__file__).parents[2] / "src/gamma_archipelago/catalog.json").read_text(encoding="utf-8")
)
ROWS = {r["id"]: r for r in CATALOG["locations"]}


@pytest.mark.parametrize("combined", [0, 1])
@run_async
async def test_world_generator_and_client_share_exact_old_or_combined_story_manifest(combined):
    values = presets()["living_legend"] | {"combined_story_checks": combined}
    config = build_configuration(values)
    expected = {NEW} if combined else OLD
    ids = configured_location_ids(config)
    assert ids & (OLD | {NEW}) == expected
    result = preview(values, {})
    assert {r["id"] for r in result["checks"]} & (OLD | {NEW}) == expected
    multi = setup_multiworld(GammaWorld, options=values, seed=1729)
    assert {r.address for r in multi.get_locations()} & (OLD | {NEW}) == expected
    context = connected_context(multi.worlds[1].fill_slot_data())
    assert context.session.allowed_locations & (OLD | {NEW}) == expected
    distribute_items_restrictive(multi)
    assert multi.can_beat_game()


def test_free_stalker_story_path_needs_rostok_but_not_dead_city_in_solver():
    multi = setup_multiworld(GammaWorld, options=presets()["living_legend"])
    state = CollectionState(multi)
    for item in multi.itempool + [r.item for r in multi.get_filled_locations()]:
        if item.name != "Zone Key: Dead City":
            state.collect(item, True)
    state.sweep_for_advancements()
    assert not state.can_reach_region("l09_deadcity", 1)
    assert multi.get_location(ROWS[NEW]["name"], 1).can_reach(state)
    assert multi.get_location(ROWS[28052621]["name"], 1).can_reach(state)
    bare = CollectionState(multi)
    assert not multi.get_location(ROWS[NEW]["name"], 1).can_reach(bare)
    assert "l05_bar" in regional_requirement(ROWS[NEW], multi.worlds[1].configuration).all_regions


def test_each_living_legend_route_drops_only_the_inherited_alternate_city_requirement():
    fresh = build_configuration(presets()["living_legend"])
    legacy = build_configuration(fresh.to_values() | {"combined_story_checks": 0})
    for row in ROWS.values():
        if row.get("combined_logic"):
            old = regional_requirement(row, legacy)
            new = regional_requirement(row, fresh)
            assert set(new.all_regions) == set(old.all_regions) - {"l09_deadcity"}
            assert not old.accessible(lambda region: region != "l09_deadcity")
            assert new.accessible(lambda region: region != "l09_deadcity")
    stats = {r["key"]: r["count"] for r in metadata()["checks"]}
    assert stats["checks_story_milestones"] == 20


def test_legacy_missing_contract_preserves_old_default_digest_and_full_story_counts():
    values = defaults()
    # Freeze the published pre-combination defaults, independently of new contracts.
    values.update(
        discovery_exclusions=[],
        shared_faction_goodwill=1,
        stat_level_rewards=9,
        quest_type_exclusions=[],
        mutant_discovery_count=0,
        weapon_check_condition=101,
        armour_check_condition=101,
        kill_grind_profile=4,
        side_task_grind_profile=4,
    )
    for key in (
        "quest_type_roster",
        "shop_contract_revision",
        "psi_helmet_revision",
        "combined_skill_rewards",
    ):
        if key in values:
            values[key] = 0
    if "skill_reward_levels" in values:
        values["skill_reward_levels"] = 1
    values.pop("combined_story_checks")
    old = build_configuration(values)
    assert old.digest == "e32e7a2619788a512cf42a81add57681c0a9c40788add63ef45a29099ed2c8f6"
    assert "option|combined_story_checks|" not in encode_configuration("a" * 64, old)
    full = presets()["full_story"]
    fresh_ids = configured_location_ids(build_configuration(full))
    assert fresh_ids & (OLD | {NEW}) == {NEW}
    assert (
        len(configured_location_ids(build_configuration(full | {"combined_story_checks": 0})))
        == len(fresh_ids) + 1
    )
