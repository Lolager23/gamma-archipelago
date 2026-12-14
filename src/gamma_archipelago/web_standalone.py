"""Export only the finalized single-player placement table as a data-only MO2 mod."""

import hashlib
from collections.abc import Iterable
from io import BytesIO
from zipfile import ZipFile, ZipInfo

from .catalog import MAX_ITEMS
from .configuration import SeedConfiguration, encode_configuration
from .content_progression import configured_item_ids
from .discovery import configured_location_ids

SEED_FILE = "gamedata/configs/gamma_ap_standalone.txt"


def standalone_archive(
    seed: str,
    player: str,
    config: SeedConfiguration,
    placements: Iterable[tuple[int, int, int]],
    starting: list[int],
) -> bytes:
    """Use AP's final location and item IDs, omitting addressless native events."""
    allowed = configured_item_ids(config)
    rewards: dict[int, int] = {}
    for location, item, owner in placements:
        if owner != 1 or location in rewards or item not in allowed:
            raise ValueError("Invalid standalone placement or foreign recipient")
        rewards[location] = item
    if rewards.keys() != configured_location_ids(config):
        raise ValueError("Standalone checks do not match the resolved configuration")
    if len(starting) + len(rewards) > MAX_ITEMS or not set(starting) <= allowed:
        raise ValueError("Invalid standalone starting items or too many rewards")

    # Bind the save to every placement, setting and start item. The embedded config
    # uses a fixed placeholder to avoid including the hash in its own input.
    identity = hashlib.sha256(f"{seed}\0{player}".encode()).hexdigest()
    lines = [f"solo|1|{identity}"]
    lines.extend(f"start|{item}" for item in starting)
    lines.extend(f"check|{location}|{item}" for location, item in sorted(rewards.items()))
    lines.append(encode_configuration("0" * 64, config, expanded=True))
    body = "\n".join(lines).encode("ascii")
    payload = b"sha256|" + hashlib.sha256(body).hexdigest().encode() + b"\n" + body
    if len(payload) > 262144:
        raise ValueError("Standalone seed exceeds the game file limit")
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        entry = ZipInfo(SEED_FILE)
        entry.create_system = 3
        archive.writestr(entry, payload)
    return buffer.getvalue()
