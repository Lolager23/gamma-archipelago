"""Native quest boundaries reproduce cached locked targets without game assets."""

from pathlib import Path
from xml.etree import ElementTree

import pytest

from .test_game_adapter import load_game, saved_state, set_incoming
from .test_tracker import state_for

JOB = "simulation_task_52"
MAPS = ["k01_darkscape", "k02_trucks_cemetery", "y04_pole", "zaton", "jupiter", "pripyat"]
ROOT = Path(__file__).parents[2]


def native(lua, **options):
    lua.execute("""
        signal_engine={vars={},flags={},notices={},grants=0,original=0,choice=1,
            alive=true,talking=true,receiver=true,giver=7,native_eligible=true,
            where='l01_escape',cached='k01_darkscape',frame=10,precache=0,present=true,paused=false}
        local e=signal_engine
        db={actor={alive=function() return e.alive end,
            is_talking=function() return e.talking end,
            object=function() return e.receiver and {} or nil end}}
        level={name=function() return e.where end,present=function() return e.present end}
        device=function() return {frame=e.frame,precache_frame=e.precache,
            is_paused=function() return e.paused end} end
        gamma_ap_readiness.reset(); gamma_ap_readiness.dismissed(); e.frame=e.frame+1
        load_var=function(actor,id)
            if e.fail_read then error('read unavailable') end
            return e.vars[id]
        end
        save_var=function(actor,id,value)
            if e.fail_save=='before' then error('write unavailable') end
            e.vars[id]=value
            if e.fail_save=='after' then error('write uncertain') end
        end
        has_alife_info=function(flag) return e.flags[flag]==true end
        blacklist_helper={ShouldBlacklistNorth=function() return e.blacklist_north end,
            GetNorthernMaps=function() return {zaton=true,jupiter=true,pripyat=true} end,
            GetSouthernMaps=function()
                return {k01_darkscape=true,k02_trucks_cemetery=true,y04_pole=true}
            end}
        e.parameters='simulation_task_52:detector_radio:broken_pda:k01_darkscape:k02_trucks_cemetery:y04_pole:zaton:jupiter:pripyat'
        e.manager={task_info={}}
        task_manager={task_ini={r_string_ex=function(self,id,key)
            if e.fail_ini then error('ini unavailable') end
            if id~='simulation_task_52' and id~='story_fate' then return nil end
            if key=='status_functor' then return 'fate_task' end
            if key=='on_job_descr' then
                local body=e.parameters:gsub('simulation_task_52',id)
                return e.bad_parameters or '%=on_init_fate_task('..body..')%'
            end
        end},get_task_manager=function() return e.manager end,
            CRandomTask={give_task=function(self,id,giver)
                e.grants=e.grants+1
                self.task_info[id]={t={},stage=0,status='normal',storyline=id=='story_fate',task_giver_id=giver}
                return 'native-grant'
            end}}
        xr_conditions={has_completed_task_prerequisites=function() return e.native_eligible end}
        xr_effects={on_init_fate_task=function(actor,npc,p)
            e.original=e.original+1
            e.vars[p[1]]={map=e.cached or p[4]}
            return 'native-init'
        end}
        ini_sys={section_exist=function(self,section) return section~=e.missing_section end}
        local npc={id=function() return e.giver end,
            character_name=function() return 'Quest giver' end}
        mob_trade={GetTalkingNpc=function() return not e.no_npc and npc or nil end}
        character_community=function() return 'stalker' end
        item_radio={get_random_freq=function() return 117.4 end}
        math.random=function(maximum) assert(maximum>0); return e.choice end
        signal_notice=function(message,where,quiet)
            e.notices[#e.notices+1]={message=message,where=where,quiet=quiet}
        end
    """)
    state = state_for(lua, **{"rewards_zone_keys": 1, "quest_zone_logic": 1, **options})
    lua.globals().signal_state = state
    module = lua.globals().gamma_ap_lost_signal
    assert module.install(
        lua.eval("function() return signal_state end"), lua.globals().signal_notice
    )
    return module, state, lua.globals().signal_engine


def parameters(lua, id_=JOB):
    return lua.globals().gamma_ap_lost_signal_targets.parameters(id_)


def initialize(lua, id_=JOB):
    return lua.globals().xr_effects.on_init_fate_task(None, None, parameters(lua, id_))


def unlock(lua, state, where):
    state.unlocks[lua.globals().gamma_ap_catalog.zone_keys[where]] = True


def existing(lua, engine, *, stage=1):
    engine.vars[JOB] = lua.table(
        map="k01_darkscape",
        freq=117.4,
        item_1_sec="detector_radio",
        item_2_sec="broken_pda",
        task_giver_comm="stalker",
        task_giver_name="Original giver",
    )
    engine.manager.task_info[JOB] = lua.table(
        t=lua.table(),
        stage=stage,
        status="normal",
        storyline=False,
        task_giver_id=7,
        inited_time="original-instance-time",
    )
    return engine.vars[JOB], engine.manager.task_info[JOB]


def test_native_cache_reproduces_locked_map_even_with_filtered_input_then_ap_bypasses_it(lua):
    _, state, engine = native(lua)
    state.configuration.options.rewards_zone_keys = 0
    p = lua.table_from([JOB, "detector_radio", "broken_pda", "y04_pole"])
    assert lua.globals().xr_effects.on_init_fate_task(None, None, p) == "native-init"
    assert engine.vars[JOB].map == "k01_darkscape"
    state.configuration.options.rewards_zone_keys = 1
    unlock(lua, state, "y04_pole")
    assert initialize(lua) is True
    assert engine.vars[JOB].map == "y04_pole" and engine.original == 1
    assert engine.vars[JOB].freq == 117.4


@pytest.mark.parametrize("where", MAPS)
@pytest.mark.parametrize("id_", [JOB, "story_fate"])
def test_new_fate_jobs_use_only_the_unlocked_native_roster_and_honor_quest_gates(lua, where, id_):
    _, state, engine = native(lua)
    for destination in lua.globals().gamma_ap_catalog.zone_keys:
        unlock(lua, state, destination)
    engine.parameters = f"{JOB}:detector_radio:broken_pda:{where}"
    if where in {"zaton", "jupiter", "pripyat"}:
        assert initialize(lua, id_) is False
        assert not list(engine.vars)
        for flag in lua.globals().gamma_ap_catalog.quest_zone_gates.shutdown_events.values():
            engine.flags[flag] = True
    assert initialize(lua, id_) is True
    assert engine.vars[id_].map == where
    assert engine.notices[len(engine.notices)].where == where
    assert engine.original == 0


def test_native_blacklists_still_apply_and_input_is_never_modified(lua):
    _, state, engine = native(lua, quest_zone_logic=0)
    unlock(lua, state, "y04_pole")
    unlock(lua, state, "zaton")
    p = parameters(lua)
    original = list(p.values())
    engine.blacklist_north = True
    assert initialize(lua) is True and engine.vars[JOB].map == "y04_pole"
    assert list(p.values()) == original
    engine.blacklist_north = False
    engine.where = "zaton"
    engine.vars[JOB] = None
    for destination in lua.globals().gamma_ap_catalog.zone_keys:
        unlock(lua, state, destination)
    engine.parameters = JOB + ":detector_radio:broken_pda:zaton"
    assert initialize(lua) is True and engine.vars[JOB].map == "zaton"


def test_no_open_destinations_hide_offer_and_refuse_stale_acceptance_without_creating_task(lua):
    _, _, engine = native(lua)
    assert (
        lua.globals().xr_conditions.has_completed_task_prerequisites(
            None, None, lua.table_from([JOB])
        )
        is False
    )
    assert initialize(lua) is False
    assert engine.notices[len(engine.notices)].quiet is False
    assert not list(engine.vars)
    assert lua.globals().task_manager.CRandomTask.give_task(engine.manager, JOB, 7) is False
    assert engine.grants == 0 and not list(engine.manager.task_info)
    assert engine.notices[len(engine.notices)].message == "gamma_ap_lost_signal_no_targets"


def test_remote_key_without_an_open_approach_does_not_enable_a_job(lua):
    _, state, _ = native(lua)
    unlock(lua, state, "k02_trucks_cemetery")
    assert initialize(lua) is False
    unlock(lua, state, "l02_garbage")
    unlock(lua, state, "l04_darkvalley")
    assert initialize(lua) is True


@pytest.mark.parametrize("phase", ["not_dismissed", "same_frame", "precache", "no_level"])
def test_loading_screen_never_permits_quest_mutation(lua, phase):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    existing(lua, engine)
    if phase == "not_dismissed":
        lua.globals().gamma_ap_readiness.reset()
    elif phase == "same_frame":
        engine.frame -= 1
    elif phase == "precache":
        engine.precache = 1
    else:
        engine.present = False
    assert module.reroll(state) == (False, "gamma_ap_lost_signal_not_ready", None)
    assert engine.vars[JOB].map == "k01_darkscape"
    assert initialize(lua) is False
    assert engine.notices[len(engine.notices)].quiet is True
    assert lua.globals().task_manager.CRandomTask.give_task(engine.manager, JOB, 7) is False
    assert engine.notices[len(engine.notices)].quiet is True


def test_explicit_reroll_works_in_paused_options_without_enabling_automatic_popups(lua):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    existing(lua, engine)
    engine.paused = True
    assert lua.globals().gamma_ap_readiness.ready() is False
    assert module.reroll(state)[0] is True
    assert lua.globals().gamma_ap_readiness.ready() is False


@pytest.mark.parametrize("parameters_", [None, False, "not parameters", []])
def test_invalid_effect_arguments_are_declined(lua, parameters_):
    _, _, _ = native(lua)
    p = lua.table_from(parameters_) if isinstance(parameters_, list) else parameters_
    assert lua.globals().xr_effects.on_init_fate_task(None, None, p) is False


def test_corrupt_saved_job_variables_are_not_changed(lua):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    existing(lua, engine)
    engine.vars[JOB].item_2_sec = "another_quest_item"
    assert module.reroll(state) == (False, "gamma_ap_lost_signal_unsupported", None)
    assert engine.vars[JOB].map == "k01_darkscape"


def test_native_prerequisites_and_other_task_families_are_preserved(lua):
    _, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    engine.native_eligible = False
    check = lua.globals().xr_conditions.has_completed_task_prerequisites
    assert check(None, None, lua.table_from([JOB])) is False
    engine.native_eligible = True
    assert check(None, None, lua.table_from([JOB])) is True
    assert check(None, None, lua.table_from(["ordinary_fetch"])) is True
    assert check(None, None, None) is True
    assert (
        lua.globals().task_manager.CRandomTask.give_task(engine.manager, "ordinary_fetch", 7)
        == "native-grant"
    )


def test_preview_is_stable_and_grant_rechecks_target_and_giver(lua):
    _, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    assert initialize(lua) is True
    first = dict(engine.vars[JOB].items())
    assert initialize(lua) is True and dict(engine.vars[JOB].items()) == first
    give = lua.globals().task_manager.CRandomTask.give_task
    assert give(engine.manager, JOB, 8) is False and engine.grants == 0
    engine.vars[JOB].map = "k01_darkscape"
    assert give(engine.manager, JOB, 7) is False and engine.grants == 0
    assert initialize(lua) is True
    assert give(engine.manager, JOB, 7) == "native-grant"
    assert initialize(lua) is False
    assert engine.notices[len(engine.notices)].message == "gamma_ap_lost_signal_active"


@pytest.mark.parametrize(
    "receiver,where,stage",
    [(False, "l01_escape", 0), (True, "l01_escape", 1), (True, "y04_pole", 2)],
)
def test_existing_locked_job_rerolls_in_place_and_keeps_ap_and_quest_progress(
    lua, receiver, where, stage
):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    old, entry = existing(lua, engine)
    state.checks[28052002] = True
    state.received_count = 1
    state.applied_items[1] = 28051002
    engine.receiver, engine.where = receiver, where
    assert module.reroll(state) == (True, "gamma_ap_lost_signal_rerolled", "y04_pole")
    new = engine.vars[JOB]
    assert new.map == "y04_pole" and old.map == "k01_darkscape" and new.smart_name is None
    for key in ["freq", "task_giver_comm", "task_giver_name", "item_1_sec", "item_2_sec"]:
        assert new[key] == old[key]
    assert entry.stage == stage and entry.inited_time == "original-instance-time"
    assert entry.task_giver_id == 7 and engine.grants == 0
    assert dict(state.checks.items()) == {28052002: True}
    assert state.received_count == 1 and list(state.applied_items.values()) == [28051002]
    reason = "gamma_ap_lost_signal_spawned" if stage == 2 else "gamma_ap_lost_signal_already_open"
    assert module.reroll(state) == (False, reason, None)


@pytest.mark.parametrize(
    "field",
    [
        "_dead_spawned",
        "_item_spawned",
        "_target_found",
        "smart_name",
        "target_id",
        "item_2_id",
        "dead_npcs",
        "stage",
    ],
)
def test_spawned_or_recovered_jobs_are_never_moved_or_cleaned_up(lua, field):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    var, entry = existing(lua, engine)
    if field.startswith("_"):
        engine.flags[JOB + field] = True
    elif field == "dead_npcs":
        var.dead_npcs = lua.table_from([123])
    elif field == "stage":
        entry.stage = 4
    elif field == "smart_name":
        var.smart_name = "scheduled_native_smart"
    else:
        var[field] = 123
    assert module.reroll(state)[:2] == (False, "gamma_ap_lost_signal_spawned")
    assert engine.vars[JOB].map == "k01_darkscape"
    assert initialize(lua) is False  # Active jobs are not silently overwritten.


@pytest.mark.parametrize(
    "field,value",
    [
        ("storyline", True),
        ("cancelled_by_actor", True),
        ("forced_status", "fail"),
        ("last_check_task", "complete"),
        ("status", "completed"),
        ("t", None),
    ],
)
def test_only_active_ordinary_jobs_can_be_rerolled(lua, field, value):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    _, entry = existing(lua, engine)
    entry[field] = value
    assert module.reroll(state)[:2] == (False, "gamma_ap_lost_signal_no_job")
    assert engine.vars[JOB].map == "k01_darkscape"


@pytest.mark.parametrize(
    "condition", ["unbound", "refused", "dead", "legacy", "disabled", "no_targets", "no_job"]
)
def test_invalid_context_never_retargets_or_awards_checks(lua, condition):
    module, state, engine = native(lua)
    existing(lua, engine)
    unlock(lua, state, "y04_pole")
    if condition == "unbound":
        state.session_key = None
    elif condition == "refused":
        state.refused_save = True
    elif condition == "dead":
        engine.alive = False
    elif condition == "legacy":
        state.configuration.expanded = False
    elif condition == "disabled":
        state.configuration.options.rewards_zone_keys = 0
    elif condition == "no_targets":
        state.unlocks = lua.table()
    else:
        engine.manager.task_info[JOB] = None
    assert module.reroll(state)[0] is False
    assert engine.vars[JOB].map == "k01_darkscape" and not list(state.checks)


@pytest.mark.parametrize(
    "condition",
    [
        "no_dialogue",
        "no_npc",
        "missing_section",
        "corrupt_params",
        "short_params",
        "bad_ini",
        "read_error",
        "write_before",
        "write_after",
    ],
)
def test_initialization_failure_is_bounded_and_cannot_create_a_task(lua, condition):
    _, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    if condition == "no_dialogue":
        engine.talking = False
    elif condition == "no_npc":
        engine.no_npc = True
    elif condition == "missing_section":
        engine.missing_section = "detector_radio"
    elif condition == "corrupt_params":
        engine.bad_parameters = "not a supported effect"
    elif condition == "short_params":
        engine.parameters = JOB + ":detector_radio:broken_pda"
    elif condition == "bad_ini":
        engine.fail_ini = True
    elif condition == "read_error":
        engine.fail_read = True
    else:
        engine.fail_save = "before" if condition == "write_before" else "after"
    p = lua.table_from([JOB, "detector_radio", "broken_pda", "y04_pole"])
    assert lua.globals().xr_effects.on_init_fate_task(None, None, p) is False
    assert engine.grants == 0 and not list(engine.manager.task_info)


def test_old_spawned_variables_cannot_be_reused_for_another_offer(lua):
    _, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    engine.vars[JOB] = lua.table(dead_npcs=lua.table_from([12]))
    assert initialize(lua) is False
    assert engine.vars[JOB].dead_npcs[1] == 12


def test_reload_uses_native_saved_target_and_newly_unlocked_maps_are_seen_without_reconnect(lua):
    module, state, engine = native(lua)
    existing(lua, engine)
    assert module.reroll(state)[1] == "gamma_ap_lost_signal_no_targets"
    unlock(lua, state, "y04_pole")
    assert module.reroll(state)[0] is True
    fresh = lua.globals().load_ap_module(
        str(ROOT / "mod/gamedata/scripts/gamma_ap_lost_signal.script")
    )
    assert fresh.reroll(state) == (False, "gamma_ap_lost_signal_already_open", None)


def test_refused_save_without_configuration_never_falls_back_to_native_job_creation(lua):
    _, state, engine = native(lua)
    state.configuration = None
    state.session_key = None
    state.refused_save = True
    p = lua.table_from([JOB, "detector_radio", "broken_pda", "y04_pole"])
    assert lua.globals().xr_effects.on_init_fate_task(None, None, p) is False
    assert lua.globals().task_manager.CRandomTask.give_task(engine.manager, JOB, 7) is False
    assert engine.original == 0 and engine.grants == 0 and not list(engine.vars)


@pytest.mark.parametrize("failure", ["before", "after"])
def test_reroll_write_failure_preserves_progress_and_never_automatically_retries(lua, failure):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    _, entry = existing(lua, engine)
    engine.fail_save = failure
    assert module.reroll(state) == (False, "gamma_ap_lost_signal_uncertain")
    assert entry.inited_time == "original-instance-time" and engine.grants == 0
    engine.fail_save = None
    if failure == "before":
        assert engine.vars[JOB].map == "k01_darkscape"
        assert module.reroll(state)[0] is True
    else:
        assert engine.vars[JOB].map == "y04_pole"
        assert module.reroll(state)[1] == "gamma_ap_lost_signal_already_open"
    assert not list(state.checks) and state.received_count == 0


def test_an_active_job_and_cached_spawn_data_cannot_be_overwritten_by_acceptance(lua):
    _, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    assert initialize(lua) is True
    give = lua.globals().task_manager.CRandomTask.give_task
    assert give(engine.manager, JOB, 7) == "native-grant"
    assert give(engine.manager, JOB, 7) is False and engine.grants == 1
    engine.manager.task_info[JOB] = None
    engine.vars[JOB].smart_name = "scheduled_native_smart"
    assert give(engine.manager, JOB, 7) is False and engine.grants == 1


def test_candidate_api_failure_is_an_actionable_refusal(lua):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    existing(lua, engine)
    lua.globals().blacklist_helper = None
    assert module.reroll(state)[1] == "gamma_ap_lost_signal_unsupported"
    assert engine.vars[JOB].map == "k01_darkscape"


@pytest.mark.parametrize("stage", [2, 3, -1, 0.5, float("nan"), None])
def test_search_started_or_invalid_stage_cannot_be_moved_before_flags_appear(lua, stage):
    module, state, engine = native(lua)
    unlock(lua, state, "y04_pole")
    _, entry = existing(lua, engine)
    entry.stage = stage
    assert module.reroll(state)[1] == "gamma_ap_lost_signal_spawned"
    assert engine.vars[JOB].map == "k01_darkscape"


def test_hooks_delegate_when_ap_is_disabled_and_compose_with_other_wrappers(lua):
    module, state, engine = native(lua)
    lua.execute("""
        local init=xr_effects.on_init_fate_task
        xr_effects.on_init_fate_task=function(...) return init(...) end
        local check=xr_conditions.has_completed_task_prerequisites
        xr_conditions.has_completed_task_prerequisites=function(...) return check(...) end
        local give=task_manager.CRandomTask.give_task
        task_manager.CRandomTask.give_task=function(...) return give(...) end
    """)
    assert module.install(
        lua.eval("function() return signal_state end"), lua.globals().signal_notice
    )
    state.configuration.options.rewards_zone_keys = 0
    assert initialize(lua) == "native-init"
    assert lua.globals().xr_conditions.has_completed_task_prerequisites(
        None, None, lua.table_from([JOB])
    )
    assert (
        lua.globals().task_manager.CRandomTask.give_task(engine.manager, JOB, 7) == "native-grant"
    )
    assert engine.original == 1 and engine.grants == 1


def test_missing_provider_and_native_api_exceptions_are_reported_without_partial_hooks(lua):
    module, state, engine = native(lua)
    original = lua.globals().xr_effects.on_init_fate_task
    lua.globals().xr_conditions = None
    assert module.install(
        lua.eval("function() return signal_state end"), lua.globals().signal_notice
    ) == (False, "gamma_ap_lost_signal_unsupported")
    assert lua.eval("function(a,b) return a==b end")(
        original, lua.globals().xr_effects.on_init_fate_task
    )
    engine.fail_ini = True
    assert lua.globals().task_manager.CRandomTask.give_task(engine.manager, JOB, 7) is False
    assert engine.grants == 0
    assert module.reroll(state)[1] == "gamma_ap_lost_signal_uncertain"


def test_mcm_owner_checks_isolation_and_reports_action_without_modifying_ap_progress(lua):
    game, engine = load_game(lua)
    game.load_state(
        lua.table(
            gamma_archipelago_v1=lua.table(
                session_key="a" * 64,
                received_count=0,
                checks=lua.table_from({28052001: True}),
                applied_items=lua.table(),
            )
        )
    )
    texts = {
        e.attrib["id"]: e.findtext("text")
        for e in ElementTree.parse(
            ROOT / "mod/gamedata/configs/text/eng/st_gamma_archipelago.xml"
        ).getroot()
    }
    lua.globals().signal_texts = lua.table_from(texts | {"y04_pole": "Meadow"})
    lua.execute("""
        game={translate_string=function(id) return signal_texts[id] or id end}
        engine.roll_calls=0
        gamma_ap_lost_signal.reroll=function(state)
            assert(state.session_key==string.rep('a',64))
            engine.roll_calls=engine.roll_calls+1
            return true,'gamma_ap_lost_signal_rerolled','y04_pole'
        end
        db.actor.give_game_news=function(self,title,text)
            engine.notice=text
            if engine.fail_notice then error('display failed') end
        end
    """)
    assert game.reroll_lost_signal() == (
        True,
        "Lost Signal moved to Meadow. Your quest giver and radio frequency are unchanged.",
    )
    engine.fail_notice = True
    assert game.reroll_lost_signal()[0] is True
    assert "notification unavailable" in list(engine.logs.values())[-1]
    engine.root = "D:/Anomaly/appdata/"
    assert game.reroll_lost_signal()[0] is False and engine.roll_calls == 2
    saved = saved_state(lua, game).gamma_archipelago_v1
    assert saved.received_count == 0 and dict(saved.checks.items()) == {28052001: True}


def test_native_job_reporter_keeps_non_dialogue_loading_errors_out_of_the_pda(lua):
    owner, engine = load_game(lua)
    set_incoming(engine, items=())
    lua.execute("""
        gamma_ap_lost_signal.install=function(get_state,report)
            signal_report=report; return true
        end
        db.actor.give_game_news=function() engine.signal_news=(engine.signal_news or 0)+1 end
        game={translate_string=function(id) return id end}
    """)
    owner.actor_on_update()
    before = len(engine.logs)
    report = lua.globals().signal_report
    report("gamma_ap_lost_signal_not_ready", None, True)
    report("gamma_ap_lost_signal_not_ready", None, True)
    assert len(engine.logs) == before + 1 and engine.signal_news is None
    report("gamma_ap_lost_signal_assigned", "y04_pole", False)
    assert engine.signal_news == 1
