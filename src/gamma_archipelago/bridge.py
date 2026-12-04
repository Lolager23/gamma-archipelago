"""One file writer per direction; incomplete game snapshots are never interpreted as commands."""

import os
from pathlib import Path

from .catalog import LOCATION_IDS, MAX_SNAPSHOT_BYTES
from .configuration import SeedConfiguration, encode_configuration
from .game_commands import (
    MAX_COMMAND_BYTES,
    GameRequest,
    RequestIdentityMismatch,
    encode_status,
)
from .game_commands import (
    decode_requests as decode_game_requests,
)
from .notifications import (
    MAX_ACK_BYTES,
    Notice,
    NoticeSessionMismatch,
    decode_acknowledgements,
    encode_notices,
    pending_batch,
)
from .paths import require_isolated_root, require_safe_child
from .presence import encode_presence
from .protocol import (
    GameSnapshot,
    ProtocolError,
    decode_outgoing,
    encode_confirmed,
    encode_incoming,
)
from .room_feed import RoomMessage, encode_feed, encode_known_hints
from .scouting import MAX_SCOUT_BYTES, ScoutedReward, decode_requests, encode_scouted


class FileBridge:
    def __init__(
        self, game_root: Path, *, allowed_root: Path, appdata_root: Path | None = None
    ) -> None:
        self.game_root = require_isolated_root(game_root, allowed_root)
        self.appdata_root = (
            require_isolated_root(appdata_root, appdata_root)
            if appdata_root is not None
            else require_safe_child(self.game_root, "appdata")
        )
        self.directory = require_safe_child(self.appdata_root, "archipelago")
        self.directory.mkdir(parents=True, exist_ok=True)
        self.allowed_locations = LOCATION_IDS
        self.pilot_goal = True
        self.configuration_key: str | None = None

    def _file(self, name: str) -> Path:
        root = require_isolated_root(self.appdata_root, self.appdata_root)
        return require_safe_child(root, "archipelago/" + name)

    def write_history(
        self, session_key: str, item_ids: tuple[int, ...], configuration_key: str | None = None
    ) -> None:
        content = encode_incoming(session_key, item_ids, configuration_key)
        self._write_atomic("incoming", content)

    def read_scout_requests(
        self, key: str, configuration: str, allowed: frozenset[int]
    ) -> frozenset[int]:
        source = self._file("scout_requests.txt")
        try:
            with source.open("r", encoding="ascii") as stream:
                content = stream.read(MAX_SCOUT_BYTES + 1)
        except FileNotFoundError:
            return frozenset()
        except UnicodeDecodeError as error:
            raise ProtocolError("Scouting requests must be ASCII data") from error
        return decode_requests(content, key, configuration, allowed)

    def write_scouted(
        self,
        key: str,
        configuration: str,
        epoch: str,
        sequence: int,
        rewards: tuple[ScoutedReward, ...],
    ) -> None:
        self._write_atomic(
            "scouted_items", encode_scouted(key, configuration, epoch, sequence, rewards)
        )

    def write_presence(
        self, key: str, configuration: str | None, epoch: str, sequence: int, player: str
    ) -> None:
        self._write_atomic("presence", encode_presence(key, configuration, epoch, sequence, player))

    def read_commands(self, key: str, target: str) -> tuple[str, tuple[GameRequest, ...]] | None:
        source = self._file("game_requests.txt")
        try:
            with source.open("r", encoding="ascii") as stream:
                content = stream.read(MAX_COMMAND_BYTES + 1)
        except FileNotFoundError:
            return None
        except UnicodeDecodeError as error:
            raise ProtocolError("Game requests must be ASCII data") from error
        try:
            return decode_game_requests(content, key, self.configuration_key, target)
        except RequestIdentityMismatch:
            return None  # A stopped/previous companion's challenge cannot send chat.

    def write_connection_status(
        self,
        key: str,
        epoch: str,
        heartbeat: int,
        *,
        connected: bool,
        address: str,
        game_epoch: str | None,
        acknowledged: int,
        confirmed: int,
        hint_points: int,
        hint_cost: int,
        total: int,
    ) -> None:
        self._write_atomic(
            "connection_status",
            encode_status(
                key,
                self.configuration_key,
                epoch,
                heartbeat,
                connected=connected,
                address=address,
                game_epoch=game_epoch,
                acknowledged=acknowledged,
                confirmed=confirmed,
                hint_points=hint_points,
                hint_cost=hint_cost,
                total=total,
            ),
        )

    def write_room_feed(
        self,
        key: str,
        configuration: str | None,
        epoch: str,
        heartbeat: int,
        messages: tuple[RoomMessage, ...],
    ) -> None:
        self._write_atomic("room_feed", encode_feed(key, configuration, epoch, heartbeat, messages))

    def _write_atomic(self, name: str, content: str) -> None:
        destination = self._file(f"{name}.txt")
        temporary = self._file(f"{name}.tmp")
        with temporary.open("w", encoding="ascii", newline="\n") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, destination)

    def write_known_hints(
        self,
        key: str,
        configuration: str | None,
        epoch: str,
        heartbeat: int,
        messages: tuple[RoomMessage, ...],
    ) -> None:
        self._write_atomic(
            "known_hints", encode_known_hints(key, configuration, epoch, heartbeat, messages)
        )

    def reset_notices(self, session_key: str) -> None:
        """Remove stale client notices before publishing a connected seed's data."""
        self._write_atomic("notices", encode_notices(session_key, ()))

    def write_notices(self, session_key: str, notices: tuple[Notice, ...]) -> None:
        source = self._file("notices_ack.txt")
        try:
            with source.open("r", encoding="ascii") as stream:
                seen = decode_acknowledgements(stream.read(MAX_ACK_BYTES + 1), session_key)
        except (FileNotFoundError, NoticeSessionMismatch):
            seen = frozenset()
        except UnicodeDecodeError as exc:
            raise ProtocolError("Notice acknowledgements must be ASCII data") from exc
        self._write_atomic("notices", encode_notices(session_key, pending_batch(notices, seen)))

    def write_confirmed(self, session_key: str, location_ids: frozenset[int]) -> None:
        self._write_atomic("confirmed_checks", encode_confirmed(session_key, location_ids))

    def write_configuration(
        self, session_key: str, configuration: SeedConfiguration, expanded: bool = False
    ) -> None:
        self._write_atomic(
            "configuration", encode_configuration(session_key, configuration, expanded)
        )

    def read_game(self, session_key: str) -> GameSnapshot | None:
        source = self._file("outgoing.txt")
        try:
            with source.open("r", encoding="ascii") as stream:
                content = stream.read(MAX_SNAPSHOT_BYTES + 1)
        except FileNotFoundError:
            return None
        except UnicodeDecodeError as exc:
            raise ProtocolError("Game snapshot must be ASCII data") from exc
        return decode_outgoing(
            content,
            session_key,
            self.allowed_locations,
            pilot_goal=self.pilot_goal,
            configuration_key=self.configuration_key,
        )
