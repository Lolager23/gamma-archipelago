from unittest.mock import Mock

import pytest
from NetUtils import Hint, HintStatus, NetworkItem, NetworkSlot, decode, encode
from test_client import connected_context, run_async

from gamma_archipelago.catalog import GAME
from gamma_archipelago.protocol import ProtocolError


@run_async
async def test_foreign_self_awards_are_room_news_and_not_local_receipts():
    context = connected_context()
    context.slot_info[2] = NetworkSlot("Dave", "Terraria", 1)
    context.player_names[2] = "Dave"
    context.item_names.update_game("Terraria", {"Sword": 28051001})
    packet = {"type": "ItemSend", "receiving": 2, "item": NetworkItem(28051001, 28052003, 2)}
    context.on_package("PrintJSON", packet)
    assert not context.room.messages  # Source metadata has not arrived.
    context.location_names.update_game("Terraria", {"Slime King": 28052003})
    context.on_package("DataPackage", {})
    assert context.room.messages[0].text == 'Dave gave "Sword" to Dave by completing "Slime King".'
    context.on_package("PrintJSON", packet)
    assert len(context.room.messages) == 1
    assert not context.session.item_ids and not context.session.notices


@run_async
async def test_foreign_cross_player_and_gamma_unlock_labels_use_correct_games():
    context = connected_context()
    context.slot_info[2] = NetworkSlot("Dave", GAME, 1)
    context.slot_info[3] = NetworkSlot("Mini", GAME, 1)
    context.player_names.update({2: "Dave", 3: "Mini"})
    context.on_package(
        "PrintJSON",
        {
            "type": "ItemSend",
            "receiving": 3,
            "item": NetworkItem(28051102, 28052003, 2),
        },
    )
    assert "Dave" in context.room.messages[0].text and "Mini" in context.room.messages[0].text
    assert context.room.messages[0].text.endswith("by entering Rostok.")


@run_async
async def test_room_feed_does_not_duplicate_own_transfers_and_handles_chat_replies():
    context = connected_context()
    for finder, receiver in ((1, 1), (2, 1), (1, 2)):
        context.on_package(
            "PrintJSON",
            {
                "type": "ItemSend",
                "receiving": receiver,
                "item": NetworkItem(28051001, 28052003, finder),
            },
        )
    assert not context.room.messages
    for packet in ({}, {"type": "Unknown", "data": []}, {"type": "Chat", "data": "bad"}):
        context.on_package("PrintJSON", packet)
    context.on_package("Print", {"text": 12})
    context.on_package("Print", {"text": "Hint points: 4"})
    context.rawjsontotextparser = lambda data: data[0]["text"]
    context.on_package("PrintJSON", {"type": "Chat", "data": [{"text": "Dave: Hello"}]})
    assert [message.text for message in context.room.messages] == ["Hint points: 4", "Dave: Hello"]
    for _ in range(70):
        context.room.append(" ")
        context.room.append("message")
    assert len(context.room.messages) == 64
    context.bridge.write_room_feed = Mock()
    await context.poll_game_once()
    assert context.bridge.write_room_feed.call_args.args[2] == context.room.epoch


@run_async
async def test_unknown_recipient_and_unknown_item_wait_for_metadata():
    context = connected_context()
    packet = {"type": "ItemSend", "receiving": 3, "item": NetworkItem(99, 28052003, 2)}
    context.on_package("PrintJSON", packet)
    context.slot_info[3] = NetworkSlot("Mini", GAME, 1)
    context.on_package("DataPackage", {})
    assert not context.room.messages
    context.slot_info[2] = NetworkSlot("Dave", GAME, 1)
    context.item_names.update_game(GAME, {"Future reward": 99})
    context.on_package("DataPackage", {})
    assert len(context.room.messages) == 1


@run_async
async def test_optional_news_failure_does_not_block_checks_and_logs_once(caplog):
    context = connected_context()
    context.bridge.write_room_feed = Mock(side_effect=OSError("Room news unavailable"))
    context.bridge.read_game = Mock(return_value=None)
    await context.poll_game_once()
    await context.poll_game_once()
    assert context.bridge.read_game.call_count == 2
    assert caplog.text.count("Room news unavailable") == 1
    context.bridge.write_room_feed = Mock()
    await context.poll_game_once()
    assert context.room.last_error is None


@run_async
async def test_complete_known_hints_survive_chat_overflow_and_use_plain_text():
    context = connected_context()
    context.slot_info.update({1: NetworkSlot("Owen", GAME, 1), 2: NetworkSlot("Mini", GAME, 1)})
    context.player_names.update({1: "Owen", 2: "Mini"})
    context.item_names.update_game(GAME, {"Progressive Tools": 28051001})
    context.location_names.update_game(GAME, {f"Check {i}": 9000 + i for i in range(100)})
    values = [Hint(1, 2, 9000 + i, 28051001, i % 2 == 0) for i in range(100)]
    # Exercise the real JSON wire shape (Hint is decoded as a dict).
    context.stored_data["_read_hints_0_1"] = decode(encode(values))
    context.stored_data["_read_hints_0_2"] = [Hint(2, 2, 1, 2, False)]
    context.bridge.write_known_hints = Mock()
    for i in range(100):
        context.room.append(f"Chat {i}")
    await context.poll_game_once()
    messages = context.bridge.write_known_hints.call_args.args[-1]
    assert len(messages) == 100 and len(context.room.messages) == 64
    assert "Check 1" in messages[0].text and "(found)" in messages[-1].text
    assert all("35m" not in m.text and "\x1b" not in m.text for m in messages)
    assert "Mini" in messages[0].text and "Owen" in messages[0].text
    context.on_package("PrintJSON", values[1].as_network_message())
    assert "35m" not in context.room.messages[-1].text
    context.stored_data["_read_hints_0_1"] = []
    await context.poll_game_once()
    assert context.bridge.write_known_hints.call_args.args[-1] == ()
    context.stored_data["_read_hints_0_1"] = [values[0]]
    await context.poll_game_once()
    assert len(context.bridge.write_known_hints.call_args.args[-1]) == 1
    assert not context.session.item_ids and not context.session.checked_locations


@pytest.mark.parametrize("value", [None, [None], [{}], [0] * 4097])
@run_async
async def test_malformed_known_hint_collections_are_refused(value):
    context = connected_context()
    context.stored_data["_read_hints_0_1"] = value
    with pytest.raises(ProtocolError, match="Invalid known hint"):
        context.room.publish_hints(context)


@pytest.mark.parametrize(
    "changes",
    [
        {"item": True},
        {"location": 0},
        {"found": 1},
        {"entrance": None},
        {"entrance": "x" * 2049},
        {"item_flags": None},
        {"status": []},
        {"status": 999},
    ],
)
@run_async
async def test_malformed_known_hint_fields_are_refused(changes):
    context = connected_context()
    hint = Hint(1, 2, 3, 4, False, status=HintStatus.HINT_PRIORITY)._replace(**changes)
    context.stored_data["_read_hints_0_1"] = [hint]
    with pytest.raises(ProtocolError, match="fields"):
        context.room.publish_hints(context)
