"""Either native story branch is one fresh check and satisfies both legacy IDs."""

import pytest

from gamma_archipelago.configuration import build_configuration, defaults, encode_configuration

from .test_game_adapter import saved_state
from .test_tasks import emit, entry, progress, task_game
from .test_tracker import state_for, view

OLD = {28052603, 28052604}
NEW = 28052680


@pytest.mark.parametrize("combined", [0, 1])
@pytest.mark.parametrize("native", ["lttz_ll_visit_barkeep", "lttz_ll_visit_blackjack"])
def test_each_branch_awards_exactly_the_configured_checks_and_deduplicates_reload(
    lua, combined, native
):
    game, engine, _ = task_game(lua, checks_story_milestones=1, combined_story_checks=combined)
    assert not list(progress(lua, game).checks)
    expected = {NEW} if combined else OLD
    emit(lua, game, entry(lua, storyline=True), native)
    emit(lua, game, entry(lua, storyline=True), native)
    state = progress(lua, game)
    assert set(state.checks) == expected
    assert set(state.tasks.stories) == expected and state.tasks.count == 0
    assert (set(state.enabled_checks) & (OLD | {NEW})) == expected
    game.load_state(saved_state(lua, game))
    engine.now += 1000
    game.actor_on_update()
    assert set(progress(lua, game).checks) == expected
    assert progress(lua, game).received_count == state.received_count


@pytest.mark.parametrize("combined", [0, 1])
def test_failed_cancelled_or_inactive_story_dialogue_never_supplies_branch_checks(lua, combined):
    game, _, _ = task_game(lua, checks_story_milestones=1, combined_story_checks=combined)
    row = entry(lua, storyline=True)
    emit(lua, game, row, "lttz_ll_visit_blackjack", status=2)
    row.cancelled_by_actor = True
    emit(lua, game, row, "lttz_ll_visit_blackjack")
    assert not list(progress(lua, game).checks)
    assert not list(progress(lua, game).tasks.stories)


@pytest.mark.parametrize("historical", [28052603, 28052604])
def test_old_observed_branch_fills_missing_legacy_partner_on_validated_poll(lua, historical):
    game, engine, _ = task_game(lua, checks_story_milestones=1, combined_story_checks=0)
    data = saved_state(lua, game)
    data.gamma_archipelago_v1.tasks.stories[historical] = True
    data.gamma_archipelago_v1.checks[historical] = True
    game.load_state(data)
    engine.now += 1000
    game.actor_on_update()
    assert set(progress(lua, game).checks) == OLD
    assert progress(lua, game).received_count == data.gamma_archipelago_v1.received_count


def test_disabled_story_checks_keep_observations_and_refused_or_unbound_saves_do_not_reconcile(lua):
    state = state_for(lua, checks_story_milestones=0, combined_story_checks=1)
    state.tasks.stories[28052603] = True
    state.refused_save = True
    module = lua.globals().gamma_ap_tasks
    module.reconcile(state)
    assert not state.tasks.stories[NEW]
    state.refused_save = False
    state.session_key = None
    module.reconcile(state)
    assert not state.tasks.stories[NEW]
    state.session_key = "a" * 64
    module.reconcile(state)
    assert state.tasks.stories[NEW] and not state.checks[NEW]


def test_old_wire_omits_contract_and_new_lua_defaults_it_to_legacy(lua):
    values = defaults()
    values.pop("combined_story_checks")
    config = build_configuration(values)
    assert config.option("combined_story_checks") == 0
    wire = encode_configuration("a" * 64, config, expanded=True)
    assert "option|combined_story_checks|" not in wire
    parsed = lua.globals().gamma_ap_configuration.parse(wire, "a" * 64, config.digest)
    assert parsed.options.combined_story_checks == 0


@pytest.mark.parametrize("combined", [0, 1])
def test_tracker_uses_the_same_route_and_manifest_as_generation(lua, combined):
    state = state_for(
        lua, checks_story_milestones=1, combined_story_checks=combined, rewards_zone_keys=1
    )
    for where, permission in lua.globals().gamma_ap_catalog.zone_keys.items():
        if where != "l09_deadcity":
            state.unlocks[permission] = True
    rows = {r.id: r for r in view(lua, state).rows.values()}
    expected = {NEW} if combined else OLD
    assert set(rows) & (OLD | {NEW}) == expected
    if combined:
        assert rows[NEW].status == "available"
        assert rows[28052605].status == "available"
    else:
        assert rows[28052603].status == "available"
        assert rows[28052604].status == "blocked"
        assert rows[28052605].status == "blocked"
