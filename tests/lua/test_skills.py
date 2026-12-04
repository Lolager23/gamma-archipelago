import pytest

from gamma_archipelago.notifications import Notice, decode_acknowledgements, encode_notices
from gamma_archipelago.protocol import encode_incoming

from .test_game_adapter import enter_world, saved_state
from .test_loadout import KEY
from .test_stashes import poll, progress, stash_game


def skill_game(lua, item=28051401, **options):
    game, engine = stash_game(
        lua,
        items=(item,),
        rewards_stat_levels=1,
        **{"skill_reward_levels": 3, "combined_skill_rewards": int(item == 28051405), **options},
    )
    lua.execute("""
        engine.recalculations=0
        haru_skills={skills_levels={}, skills_stats={}, skills_increments={}}
        for _,skill in ipairs({'strength','endurance','survival','scavenging'}) do
            haru_skills.skills_levels[skill]={current_level=0,max_level=15,
                base_requirement=750,requirement=750,experience=20}
            haru_skills.skills_stats[skill]={effect=1,functor='native'}
            haru_skills.skills_increments[skill]={effect=0.1}
            haru_skills['update_'..skill]=function()
                if engine.fail_recalculate then error('effect failed') end
                engine.recalculations=engine.recalculations+1
            end
        end
    """)
    return game, engine


@pytest.mark.parametrize("item", range(28051401, 28051405))
def test_skill_reward_updates_native_levels_stats_and_requirements_without_double_grants(lua, item):
    game, engine = skill_game(lua, item)
    engine.fail_recalculate = True
    poll(game, engine)
    skill = lua.globals().gamma_ap_catalog.skill_rewards[item]
    api = lua.globals().haru_skills
    assert api.skills_levels[skill].current_level == 3
    assert api.skills_levels[skill].prev_requirement == 2812.5
    assert api.skills_levels[skill].requirement == 4125
    assert api.skills_levels[skill].experience == 2812.5
    assert api.skills_stats[skill].effect == pytest.approx(1.3)
    game.load_state(saved_state(lua, game))
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert api.skills_levels[skill].current_level == 3
    assert api.skills_stats[skill].effect == pytest.approx(1.3)


@pytest.mark.parametrize(
    "field,value",
    [
        ("max_level", 16),
        ("current_level", -1),
        ("current_level", 0.5),
        ("current_level", 16),
        ("base_requirement", 0),
        ("experience", float("nan")),
    ],
)
def test_incompatible_skill_schema_refuses_receipt(lua, field, value):
    game, engine = skill_game(lua)
    lua.globals().haru_skills.skills_levels.strength[field] = value
    poll(game, engine)
    assert progress(lua, game).received_count == 0


def test_missing_skill_api_and_stat_increment_fail_before_level_mutation(lua):
    game, engine = skill_game(lua)
    api = lua.globals().haru_skills
    lua.globals().haru_skills = None
    poll(game, engine)
    lua.globals().haru_skills = api
    api.update_strength = None
    poll(game, engine)
    api.update_strength = lua.eval("function() end")
    api.skills_increments.strength.effect = None
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    assert api.skills_levels.strength.current_level == 0


def test_skill_cap_is_successful_without_adding_another_level(lua):
    game, engine = skill_game(lua)
    lua.globals().haru_skills.skills_levels.strength.current_level = 15
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 15
    state = lua.globals().gamma_ap_state.new_state()
    assert lua.globals().gamma_ap_skills.receive(state, 28051401)[0] is False


@pytest.mark.parametrize("item", range(28051401, 28051404))
@pytest.mark.parametrize("natural_level", [3, 4])
def test_recalculation_retry_preserves_xp_and_levels_earned_since_first_attempt(
    lua, item, natural_level
):
    game, engine = skill_game(lua, item)
    engine.fail_recalculate = True
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    skill = lua.globals().gamma_ap_catalog.skill_rewards[item]
    api = lua.globals().haru_skills
    levels, stats = api.skills_levels[skill], api.skills_stats[skill]
    levels.experience = 3600
    if natural_level == 4:
        levels.current_level = 4
        levels.prev_requirement, levels.requirement = 4125, 5625
        levels.experience, stats.effect = 4200, 1.4
    expected_levels, expected_stats = dict(levels.items()), dict(stats.items())
    game.load_state(saved_state(lua, game))
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert dict(levels.items()) == expected_levels
    assert dict(stats.items()) == expected_stats
    assert engine.recalculations == 1


@pytest.mark.parametrize("value", [None, float("nan"), 16])
def test_saved_skill_plan_does_not_bypass_native_schema_validation_on_retry(lua, value):
    game, engine = skill_game(lua)
    engine.fail_recalculate = True
    poll(game, engine)
    lua.globals().haru_skills.skills_levels.strength.current_level = value
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    assert "schema is incompatible" in list(engine.logs.values())[-1]


@pytest.mark.parametrize("item", range(28051401, 28051405))
@pytest.mark.parametrize(
    "cap,current",
    [
        (15, 12),
        (15, 13),
        (15, 14),
        (15, 15),
        (30, 0),
        (30, 15),
        (30, 27),
        (30, 28),
        (30, 29),
        (30, 30),
    ],
)
def test_skill_rewards_respect_native_caps_and_survive_recalculation_retry(lua, item, cap, current):
    game, engine = skill_game(lua, item)
    skill = lua.globals().gamma_ap_catalog.skill_rewards[item]
    api = lua.globals().haru_skills
    levels = api.skills_levels[skill]
    levels.max_level, levels.current_level = cap, current
    engine.fail_recalculate = skill != "scavenging"
    poll(game, engine)
    target = min(cap, current + 3)
    assert levels.current_level == target
    assert api.skills_stats[skill].effect == pytest.approx(1 + 0.1 * (target - current))
    game.load_state(saved_state(lua, game))
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert levels.current_level == target
    assert api.skills_stats[skill].effect == pytest.approx(1 + 0.1 * (target - current))
    poll(game, engine)
    assert progress(lua, game).received_count == 1


def test_gamma_skill_reward_unblocks_later_delivery_and_pda_notices_without_replaying(lua):
    game, engine = skill_game(lua, 28051403)
    lua.execute("""
        haru_skills.skills_levels.survival.max_level=30
        engine.news={}
        db.actor.give_game_news=function(self,title,text)
            engine.news[#engine.news+1]=text
        end
    """)
    engine.files["D:/AnomalyAP/appdata/archipelago\\incoming.txt"] = encode_incoming(
        KEY, (28051403, 28051003), engine.configuration_key
    )
    engine.files["D:/AnomalyAP/appdata/archipelago\\notices.txt"] = encode_notices(
        KEY, (Notice("r:0", 1, "Survival unlocked"), Notice("r:1", 2, "Bandage delivered"))
    )
    engine.fail_recalculate = True
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    assert not list(engine.news.values())
    assert not list(engine.spawns)
    game.load_state(saved_state(lua, game))
    enter_world(engine)
    engine.fail_recalculate = False
    for _ in range(3):
        poll(game, engine)
    assert progress(lua, game).received_count == 2
    assert lua.globals().haru_skills.skills_levels.survival.current_level == 3
    assert len(list(engine.spawns)) == 1
    assert list(engine.news.values()) == ["Survival unlocked", "Bandage delivered"]
    ack = engine.files["D:/AnomalyAP/appdata/archipelago\\notices_ack.txt"]
    assert decode_acknowledgements(ack, KEY) == {"r:0", "r:1"}
    game.load_state(saved_state(lua, game))
    enter_world(engine)
    poll(game, engine)
    assert len(list(engine.spawns)) == 1 and len(list(engine.news)) == 2


def test_gamma_survival_balance_accepts_negative_base_stats_and_saved_level_schema(lua):
    game, engine = skill_game(lua, 28051403)
    lua.execute("""
        haru_skills.skills_levels.survival={current_level=0,max_level=30,
            base_requirement=750,requirement=750,experience=209.3,prev_requirement=0}
        haru_skills.skills_stats.survival={resistance=1,bleed_restore=0,hunting_skill=-4,
            functor='haru_skills.update_survival'}
        haru_skills.skills_increments.survival={resistance=0,bleed_restore=.00005,hunting_skill=.25}
    """)
    poll(game, engine)
    api = lua.globals().haru_skills
    assert progress(lua, game).received_count == 1
    assert api.skills_levels.survival.current_level == 3
    assert api.skills_levels.survival.experience == 2812.5
    assert api.skills_levels.survival.requirement == 4125
    assert api.skills_stats.survival.hunting_skill == -3.25
    assert api.skills_stats.survival.bleed_restore == pytest.approx(0.00015)
    assert api.skills_stats.survival.resistance == 1


@pytest.mark.parametrize("item", range(28051401, 28051405))
def test_each_distinct_skill_receipt_grants_three_levels_and_preserves_high_xp(lua, item):
    game, engine = skill_game(lua, item)
    skill = lua.globals().gamma_ap_catalog.skill_rewards[item]
    api = lua.globals().haru_skills
    levels = api.skills_levels[skill]
    levels.experience = 10000
    poll(game, engine)
    assert levels.current_level == 3
    engine.files["D:/AnomalyAP/appdata/archipelago\\incoming.txt"] = encode_incoming(
        KEY, (item, item), engine.configuration_key
    )
    poll(game, engine)
    assert progress(lua, game).received_count == 2
    assert levels.current_level == 6
    assert levels.prev_requirement == 7312.5
    assert levels.requirement == 9187.5
    assert levels.experience == 10000
    assert api.skills_stats[skill].effect == pytest.approx(1.6)
    game.load_state(saved_state(lua, game))
    poll(game, engine)
    assert levels.current_level == 6


def test_pending_legacy_one_level_plan_keeps_its_target_after_update(lua):
    game, engine = skill_game(lua)
    engine.fail_recalculate = True
    poll(game, engine)
    snapshot = saved_state(lua, game)
    lua.globals().legacy_snapshot = snapshot
    lua.execute("""
        local plan=legacy_snapshot.gamma_archipelago_v1.skill_plans[1]
        plan.levels={current_level=1,prev_requirement=750,requirement=1687.5,experience=750}
        plan.stats={effect=1.1}
        haru_skills.skills_levels.strength.current_level=1
        haru_skills.skills_levels.strength.prev_requirement=750
        haru_skills.skills_levels.strength.requirement=1687.5
        haru_skills.skills_levels.strength.experience=750
        haru_skills.skills_stats.strength.effect=1.1
    """)
    game.load_state(snapshot)
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 1
    assert lua.globals().haru_skills.skills_stats.strength.effect == pytest.approx(1.1)


@pytest.mark.parametrize("count", [1, 2, 3, 7, 30])
@pytest.mark.parametrize("cap", [15, 30])
def test_combined_receipt_grants_configured_levels_in_every_skill_once(lua, count, cap):
    game, engine = skill_game(lua, 28051405, skill_reward_levels=count)
    for name in ("strength", "endurance", "survival", "scavenging"):
        lua.globals().haru_skills.skills_levels[name].max_level = cap
    engine.fail_recalculate = True
    poll(game, engine)
    api = lua.globals().haru_skills
    for name in ("strength", "endurance", "survival", "scavenging"):
        assert api.skills_levels[name].current_level == min(cap, count)
        assert api.skills_stats[name].effect == pytest.approx(1 + min(cap, count) * 0.1)
    assert progress(lua, game).received_count == 0
    snapshot = saved_state(lua, game)
    game.load_state(snapshot)
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    for name in ("strength", "endurance", "survival", "scavenging"):
        assert api.skills_levels[name].current_level == min(cap, count)
    assert engine.recalculations == 3
    poll(game, engine)
    assert engine.recalculations == 3


def test_combined_plan_validates_all_skills_before_mutation_and_clamps_independently(lua):
    game, engine = skill_game(lua, 28051405)
    api = lua.globals().haru_skills
    api.skills_increments.scavenging.effect = None
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    assert api.skills_levels.strength.current_level == 0
    api.skills_increments.scavenging.effect = 0.1
    api.skills_levels.strength.current_level = 14
    api.skills_levels.endurance.current_level = 15
    api.skills_levels.survival.current_level = 13
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    for name, current in (("strength", 14), ("endurance", 15), ("survival", 13), ("scavenging", 0)):
        assert api.skills_levels[name].current_level == min(15, current + 3)
        assert api.skills_stats[name].effect == pytest.approx(1 + min(15 - current, 3) * 0.1)


def test_combined_retry_preserves_natural_progress_in_individual_skills(lua):
    game, engine = skill_game(lua, 28051405)
    engine.fail_recalculate = True
    poll(game, engine)
    levels = lua.globals().haru_skills.skills_levels.strength
    levels.current_level, levels.experience = 4, 5000
    stats = lua.globals().haru_skills.skills_stats.strength
    stats.effect = 1.4
    game.load_state(saved_state(lua, game))
    engine.fail_recalculate = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert levels.current_level == 4 and levels.experience == 5000
    assert stats.effect == 1.4


@pytest.mark.parametrize("value", [0, 31, 1.5])
def test_invalid_skill_level_count_is_refused_without_native_mutation(lua, value):
    game, engine = skill_game(lua)
    state = lua.globals().gamma_ap_state.new_state()
    state.session_key, state.expanded = KEY, True
    state.allowed_items[28051401] = True
    state.configuration = lua.table(options=lua.table(skill_reward_levels=value))
    assert lua.globals().gamma_ap_skills.receive(state, 28051401)[0] is False
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 0


def test_legacy_named_reward_keeps_one_level_when_new_settings_are_absent(lua):
    game, engine = skill_game(lua, skill_reward_levels=1)
    assert (
        "option|skill_reward_levels|"
        not in engine.files["D:/AnomalyAP/appdata/archipelago\\configuration.txt"]
    )
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert lua.globals().haru_skills.skills_levels.strength.current_level == 1
