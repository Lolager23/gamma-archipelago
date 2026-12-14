"""Run upstream generation or hosting with private tooling state."""

import argparse
import asyncio
import os
import sys
from pathlib import Path

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("action", choices=("generate", "standalone", "host"))
parser.add_argument("--ap-root", type=Path, default=Path("D:/GAMMAAPTools/ap-runtime"))
arguments, upstream_arguments = parser.parse_known_args()
runtime = arguments.ap_root.resolve()
os.environ["SKIP_REQUIREMENTS_UPDATE"] = "1"
sys.path.insert(0, str(runtime))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import Utils  # noqa: E402

Utils.user_path.cached_path = str(runtime / "user")
Utils.cache_path.cached_path = str(runtime / "cache")
Path(Utils.user_path()).mkdir(parents=True, exist_ok=True)
if arguments.action in {"generate", "standalone"}:
    import Generate
    import Main

    generation, seed = Generate.main(Generate.mystery_argparse(upstream_arguments))
    filled = Main.main(generation, seed)
    if arguments.action == "standalone":
        from gamma_archipelago.catalog import GAME
        from gamma_archipelago.web_standalone import standalone_archive

        if filled.players != 1 or filled.groups or filled.worlds[1].game != GAME:
            raise ValueError("Standalone requires exactly one GAMMA player and no item links")
        payload = standalone_archive(
            filled.seed_name,
            filled.player_name[1],
            filled.worlds[1].configuration,
            (
                (row.address, row.item.code, row.item.player)
                for row in filled.get_filled_locations(1)
                if row.address is not None
            ),
            [item.code for item in filled.precollected_items[1]],
        )
        (Path(generation.outputpath) / "standalone.zip").write_bytes(payload)
else:
    import MultiServer

    sys.argv = [sys.argv[0], *upstream_arguments]
    asyncio.run(MultiServer.main(MultiServer.parse_args()))
