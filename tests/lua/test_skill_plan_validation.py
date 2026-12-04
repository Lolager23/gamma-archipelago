import pytest

from .test_game_adapter import saved_state
from .test_skills import skill_game
from .test_stashes import poll, progress


@pytest.mark.parametrize("combined", [False, True])
@pytest.mark.parametrize(
    "damage", ["plans", "entry", "levels", "stats", "nested", "skill", "receipt", "history"]
)
def test_malformed_saved_skill_plans_are_refused_before_copy_or_native_mutation(
    lua, combined, damage
):
    game, engine = skill_game(lua, 28051405 if combined else 28051401)
    poll(game, engine)
    before = lua.globals().haru_skills.skills_levels.strength.current_level
    saved = saved_state(lua, game)
    state = saved.gamma_archipelago_v1
    plans = state.skill_plans
    if damage == "plans":
        state.skill_plans = "damaged"
    elif damage == "entry":
        plans[1] = "damaged"
    elif damage == "receipt":
        plans[0], plans[1] = plans[1], None
    elif damage == "history":
        state.applied_items[1] = 28051003
    else:
        plan = plans[1]
        target = plan.skills.strength if combined else plan
        if damage == "levels":
            target.levels = "damaged"
        elif damage == "stats":
            target.stats = "damaged"
        elif damage == "nested":
            target.skills = lua.table()
        elif damage == "skill":
            target.skill = "unrecognized"
    game.load_state(saved)
    assert progress(lua, game).refused_save
    assert lua.globals().haru_skills.skills_levels.strength.current_level == before


@pytest.mark.parametrize("combined", [False, True])
def test_valid_skill_plans_keep_their_targets_and_history_when_reloaded(lua, combined):
    game, engine = skill_game(lua, 28051405 if combined else 28051401)
    engine.fail_recalculate = True
    poll(game, engine)
    state = progress(lua, game)
    assert state.received_count == 0 and lua.globals().gamma_ap_skills.validate(state)
    game.load_state(saved_state(lua, game))
    assert not progress(lua, game).refused_save
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 3


@pytest.mark.parametrize(
    "damage",
    [
        "field",
        "negative",
        "fractional",
        "cap",
        "missing",
        "empty",
        "stat_key",
        "stat_value",
        "group",
    ],
)
def test_malformed_numeric_or_group_targets_are_refused_before_save_copy(lua, damage):
    game, engine = skill_game(lua, 28051405)
    poll(game, engine)
    saved = saved_state(lua, game)
    plan = saved.gamma_archipelago_v1.skill_plans[1]
    target = plan.skills.strength
    if damage == "field":
        target.levels.unexpected = 1
    elif damage == "negative":
        target.levels.experience = -1
    elif damage == "fractional":
        target.levels.current_level = 1.5
    elif damage == "cap":
        target.levels.current_level = 31
    elif damage == "missing":
        target.levels.experience = None
    elif damage == "empty":
        target.levels = lua.table()
    elif damage == "stat_key":
        target.stats[1] = 1
    elif damage == "stat_value":
        target.stats.effect = "invalid"
    elif damage == "group":
        plan.skills.scavenging = None
    game.load_state(saved)
    assert progress(lua, game).refused_save


def test_malformed_live_pending_plan_cannot_mutate_native_skills(lua):
    game, engine = skill_game(lua, 28051405)
    poll(game, engine)
    state = progress(lua, game)
    state.skill_plans[2] = lua.table(skill="all", skills=lua.table())
    result = lua.globals().gamma_ap_skills.receive(state, 28051405)
    assert result[0] is False
    assert "saved skill reward plan" in result[1]
    assert state.received_count == 1
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 3
