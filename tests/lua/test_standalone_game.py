import hashlib
from io import BytesIO
from zipfile import ZipFile

import pytest

from gamma_archipelago.configuration import build_configuration
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets
from gamma_archipelago.web_standalone import SEED_FILE, standalone_archive

from .test_game_adapter import enter_world, saved_state
from .test_loadout import configured_game
from .test_shop_purchases import OFFER, buy, setup_trader
from .test_stashes import poll, progress

PATH = "D:/AnomalyAP/appdata/configs\\gamma_ap_standalone.txt"
CORDON, GARBAGE = 28052001, 28052002
MEDKIT, BANDAGE = 28051002, 28051003


def seed(config, name="solo", starting=()):
    rows = [(id, MEDKIT if id == CORDON else BANDAGE, 1) for id in configured_location_ids(config)]
    with ZipFile(
        BytesIO(standalone_archive(name, "Owen", config, rows, list(starting)))
    ) as archive:
        return archive.read(SEED_FILE).decode()


def signed(body):
    return f"sha256|{hashlib.sha256(body.encode()).hexdigest()}\n{body}"


def start(lua, *, starting=(), **options):
    game, engine, config = configured_game(lua, **options)
    engine.files[PATH] = seed(config, starting=starting)
    lua.execute(
        "engine.news={};"
        " db.actor.give_game_news=function(_,_,text) table.insert(engine.news,text) end"
    )
    game.on_game_start()
    return game, engine, config


@pytest.mark.parametrize("preset", list(presets()))
def test_seed_parser_matches_python_for_every_preset(lua, preset):
    config = build_configuration(presets()[preset])
    parsed = lua.globals().gamma_ap_standalone.parse(seed(config))
    assert not isinstance(parsed, tuple), parsed
    assert set(parsed.rewards.keys()) == configured_location_ids(config)
    assert parsed.config.digest == config.digest


def test_checksum_padding_and_corrupt_or_unrecognised_records(lua):
    parse = lua.globals().gamma_ap_standalone.parse
    for length in (0, 55, 56, 63, 64, 65, 1000):
        body = "x" * length
        assert (
            lua.globals().gamma_ap_seed_hash.sha256(body)
            == hashlib.sha256(body.encode()).hexdigest()
        )
    original = seed(build_configuration(presets()["pilot"]))
    body = original.split("\n", 1)[1]
    check = body.splitlines(keepends=True)[1]
    for bad in (
        None,
        "x" * 262145,
        original[:-1],
        signed(body.replace("solo|1", "solo|3")),
        signed(body.replace(check, "")),
        signed(body.replace(check, check * 2)),
        signed(body.replace(check, "check|01|1\n")),
        signed(body.replace(check, check + "start|28051003\n")),
        signed(body.replace("session|0", "session|1")),
        signed(body.replace(check, "start|28051002\n" * 4001)),
    ):
        assert parse(bad)[0] is None


def test_order_retries_and_rollback_are_local_even_with_stale_network_files(lua):
    game, engine, _ = start(lua, starting=[MEDKIT])
    before = dict(engine.files)
    engine.level = "l02_garbage"
    engine.fail_reward = True
    poll(game, engine)
    assert progress(lua, game).received_count == 0
    engine.fail_reward = False
    poll(game, engine)
    assert progress(lua, game).received_count == 1
    assert len(engine.news) == 0
    enter_world(engine)
    poll(game, engine)
    assert "Starting reward" in engine.news[1]
    older = saved_state(lua, game)
    engine.level = "l01_escape"
    poll(game, engine)
    poll(game, engine)
    state = progress(lua, game)
    assert list(state.standalone.order.values()) == [GARBAGE, CORDON]
    assert list(state.applied_items.values()) == [MEDKIT, BANDAGE, MEDKIT]
    assert len(engine.news) == 3
    game.load_state(saved_state(lua, game))
    enter_world(engine)
    poll(game, engine)
    assert len(engine.news) == len(engine.created) == 3
    game.load_state(older)
    enter_world(engine)
    poll(game, engine)
    assert progress(lua, game).received_count == 3
    assert len(engine.created) == 4
    assert dict(engine.files) == before


def test_local_hints_and_scouting_do_not_use_a_companion(lua):
    game, engine, _ = start(lua, scouting_mode=1, reward_previews=1)
    assert not game.request_hint("Bandage")[0]
    enter_world(engine)
    poll(game, engine)
    assert game.tracker_view().standalone
    assert game.request_scout(GARBAGE)[0]
    assert game.tracker_view().scouted[GARBAGE].item == "Bandage"
    assert not game.request_hint("not an item")[0]
    assert not game.request_hint("x" * 129)[0]
    assert game.request_hint("  BANDA ")[0]
    game.load_state(saved_state(lua, game))
    assert game.request_hint("")[0]
    assert "Bandage" in game.tracker_view().hints.lines[1]
    assert not game.send_ap_message("!hint")[0]
    assert game.flush_ap_messages()
    assert game.print_connection_status()[0]


def test_wrong_mode_or_seed_suspends_progress_and_preserves_save(lua):
    game, engine, config = start(lua)
    enter_world(engine)
    poll(game, engine)
    saved = saved_state(lua, game)
    old = saved.gamma_archipelago_v1
    assert old.received_count == 1
    for other in (None, seed(config, "other"), "truncated"):
        engine.files[PATH] = other
        game.on_game_start()
        game.load_state(saved)
        poll(game, engine)
        assert not game.tracker_view().bound
        assert progress(lua, game).session_key == old.session_key
        assert len(engine.created) == 1
        assert not game.buy_shop_check(OFFER, old.session_key, 1)[0]
    engine.files[PATH] = seed(config)
    game.on_game_start()
    old.standalone = None
    game.load_state(saved)
    assert not game.tracker_view().bound


def test_local_shop_purchase_survives_save_before_poll(lua):
    game, engine, _ = start(lua, checks_shop_purchases=1, scouting_mode=1)
    setup_trader(lua)
    enter_world(engine)
    poll(game, engine)
    assert game.shop_view().rows[1].reward.item == "Bandage"
    key = progress(lua, game).session_key
    assert buy(game, key=key)[0]
    game.load_state(saved_state(lua, game))
    poll(game, engine)
    assert not buy(game, key=key)[0]
    assert engine.debits == 1
    assert progress(lua, game).applied_items[2] == BANDAGE


def test_seed_read_errors_never_fall_through_to_multiplayer(lua):
    game, engine, _ = start(lua)
    read = lua.globals().gamma_ap_standalone.read
    fs = lua.globals().getFS()
    assert read(fs, lua.eval("function() return nil,'denied',13 end"))[0] is None
    assert read(fs, lua.eval("function() return nil,'absent',2 end")) is None
    engine.fail_close = True
    game.on_game_start()
    poll(game, engine)
    assert not game.tracker_view().bound
    engine.fail_close = False
    content = engine.files[PATH]
    engine.root = "D:/Anomaly/appdata/"
    engine.files[PATH.replace("AnomalyAP", "Anomaly")] = content
    game.on_game_start()
    poll(game, engine)
    assert not game.tracker_view().bound
    assert len(engine.created) == 0


def test_invalid_or_conflicting_saved_order_is_refused(lua):
    game, engine, _ = start(lua)
    game.load_state(lua.table())
    game.load_state(saved_state(lua, game))
    enter_world(engine)
    poll(game, engine)
    clean = progress(lua, game)
    assert clean.received_count == 1
    for kind in ("duplicate", "hole", "receipt", "missing", "unknown", "hint", "notice"):
        copy = lua.globals().gamma_ap_state.copy_state(clean)
        if kind == "duplicate":
            copy.standalone.order[2] = CORDON
        elif kind == "hole":
            copy.standalone.order[0] = GARBAGE
        elif kind == "receipt":
            copy.applied_items[1] = BANDAGE
        elif kind == "missing":
            copy.standalone.order[1] = None
        elif kind == "unknown":
            copy.checks[OFFER] = True
        elif kind == "hint":
            copy.standalone.hints[999] = True
        else:
            copy.standalone.announced = 2
        game.load_state(lua.table(gamma_archipelago_v1=copy))
        poll(game, engine)
        assert not game.tracker_view().bound, kind
        assert len(engine.created) == 1


def test_seed_roster_and_backlog_are_correct_before_the_first_poll_and_after_rollback(lua):
    game, engine, config = start(lua, starting=[BANDAGE], checks_shop_purchases=1)
    expected = configured_location_ids(config)
    for first in (True, False):
        if not first:
            game.load_state(lua.table())
        view = game.tracker_view()
        assert {row.id for row in view.rows.values()} == expected
        assert view.pending == 1
        assert not engine.created[1]
    older = saved_state(lua, game)
    enter_world(engine)
    poll(game, engine)
    poll(game, engine)
    assert game.tracker_view().applied == 2
    game.load_state(older)
    assert game.tracker_view().pending == 1
    assert game.tracker_view().applied == 0


def test_standalone_blocks_protected_game_data_even_with_a_separate_appdata(lua):
    game, engine, _ = start(lua)
    lua.execute("""
        getFS=function() return {update_path=function(_,alias)
            if alias=="$game_data$" then return "D:/Anomaly/bin/../gamedata/" end
            return engine.root
        end} end
    """)
    engine.files["D:/Anomaly/bin/../gamedata/configs\\gamma_ap_standalone.txt"] = engine.files[PATH]
    game.on_game_start()
    poll(game, engine)
    assert not game.tracker_view().bound
    assert len(engine.created) == 0


def test_no_trailing_slash_on_game_data_does_not_select_the_companion(lua):
    game, engine, _ = start(lua)
    lua.execute("""
        getFS=function() return {update_path=function(_,alias)
            if alias=="$game_data$" then return "D:/AnomalyAP/gamedata" end
            return engine.root
        end} end
    """)
    engine.files[r"D:/AnomalyAP/gamedata\configs\gamma_ap_standalone.txt"] = engine.files[PATH]
    game.on_game_start()
    assert game.tracker_view().standalone
