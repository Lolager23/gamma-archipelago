"""Transient, bounded AP room news. This cache never owns checks or receipts."""

import logging
import secrets
from collections import deque
from copy import deepcopy
from typing import TYPE_CHECKING, Any

from NetUtils import Hint, HintStatus, NetworkItem

from gamma_archipelago.notice_causes import CAUSE_TEMPLATES
from gamma_archipelago.notice_text import clean_label
from gamma_archipelago.notifications import is_unlock
from gamma_archipelago.protocol import ProtocolError
from gamma_archipelago.room_feed import MAX_KNOWN_HINTS, MAX_MESSAGES, RoomMessage, safe_text

from .notices import source_cause

if TYPE_CHECKING:
    from .client import GammaContext


class RoomFeed:
    def __init__(self) -> None:
        self.epoch = secrets.token_hex(8)
        self.heartbeat = 0
        self.sequence = 0
        self.messages: deque[RoomMessage] = deque(maxlen=MAX_MESSAGES)
        self.transfers: dict[tuple[int, int, int, int], tuple[NetworkItem, int]] = {}
        self.seen: deque[tuple[int, int, int, int]] = deque(maxlen=4000)
        self.last_error: str | None = None

    def append(self, text: str) -> None:
        text = safe_text(text)
        if text:
            self.sequence += 1
            self.messages.append(RoomMessage(self.sequence, text))

    def receive(self, context: "GammaContext", command: str, arguments: dict[str, Any]) -> None:
        if command == "Print":
            text = arguments.get("text")
            if type(text) is str:
                self.append(text)
        elif command == "PrintJSON":
            kind = arguments.get("type")
            if kind == "ItemSend":
                item, recipient = arguments.get("item"), arguments.get("receiving")
                if (
                    isinstance(item, NetworkItem)
                    and type(recipient) is int
                    and item.player != context.slot
                    and recipient != context.slot
                ):
                    identity = (item.player, item.location, recipient, item.item)
                    if identity not in self.seen and len(self.transfers) < 4000:
                        self.transfers[identity] = (item, recipient)
            elif kind in {"Chat", "ServerChat", "CommandResult", "Hint", "Join", "Part", "Goal"}:
                data = arguments.get("data")
                if isinstance(data, list):
                    self.append(context.rawjsontotextparser(deepcopy(data)))
        self.resolve(context)

    def resolve(self, context: "GammaContext") -> None:
        for identity, (item, recipient) in tuple(self.transfers.items()):
            if recipient not in context.slot_info:
                continue
            name = context.item_names.lookup_in_slot(item.item, recipient)
            cause = source_cause(context, item.location, item.player)
            if name.startswith("Unknown item") or cause is None:
                continue
            finder = clean_label(context.player_names.get(item.player, f"Player {item.player}"))
            receiver = clean_label(context.player_names.get(recipient, f"Player {recipient}"))
            unlock = is_unlock(item.item, context.slot_info[recipient].game)
            action = (
                f'unlocked "{clean_label(name)}" for'
                if unlock
                else f'gave "{clean_label(name)}" to'
            )
            reason = CAUSE_TEMPLATES[cause.kind].format(value=cause.value)
            self.append(f"{finder} {action} {receiver} {reason}.")
            self.seen.append(identity)
            del self.transfers[identity]

    def publish(self, context: "GammaContext") -> None:
        self.heartbeat += 1
        try:
            context.bridge.write_room_feed(
                context.session.session_key,
                context.bridge.configuration_key,
                self.epoch,
                self.heartbeat,
                tuple(self.messages),
            )
            self.publish_hints(context)
        except (OSError, ProtocolError) as error:
            message = str(error)
            if message != self.last_error:
                logging.getLogger("Client").warning("GAMMA room news: %s", message)
            self.last_error = message
        else:
            self.last_error = None

    def publish_hints(self, context: "GammaContext") -> None:
        key = f"_read_hints_{context.team}_{context.slot}"
        if key not in context.stored_data:
            return
        values = context.stored_data[key]
        if not isinstance(values, list) or len(values) > MAX_KNOWN_HINTS:
            raise ProtocolError("Invalid known hint list")
        hints = []
        for value in values:
            if isinstance(value, Hint):
                hint = value
            elif isinstance(value, dict) and all(field in value for field in Hint._fields):
                hint = Hint(*(value[field] for field in Hint._fields))
            else:
                raise ProtocolError("Invalid known hint record")
            if (
                any(
                    type(n) is not int or n <= 0
                    for n in (hint.receiving_player, hint.finding_player, hint.location, hint.item)
                )
                or type(hint.found) is not bool
                or type(hint.entrance) is not str
                or len(hint.entrance) > 2048
                or type(hint.item_flags) is not int
                or type(hint.status) not in (int, HintStatus)
                or hint.status not in HintStatus
            ):
                raise ProtocolError("Invalid known hint fields")
            hints.append(hint._replace(status=HintStatus.HINT_FOUND) if hint.found else hint)
        messages = tuple(
            RoomMessage(
                index, safe_text(context.rawjsontotextparser(hint.as_network_message()["data"]))
            )
            for index, hint in enumerate(
                sorted(
                    hints,
                    key=lambda h: (
                        h.found,
                        h.finding_player,
                        h.location,
                        h.receiving_player,
                        h.item,
                    ),
                ),
                1,
            )
        )
        context.bridge.write_known_hints(
            context.session.session_key,
            context.bridge.configuration_key,
            self.epoch,
            self.heartbeat,
            messages,
        )
