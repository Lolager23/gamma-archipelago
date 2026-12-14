"""Test the distributed archive through upstream's actual APWorld loader."""

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

ROOT = Path(__file__).resolve().parents[2]
pytestmark = pytest.mark.integration


def test_packages_are_reproducible_and_load_from_apworld(tmp_path):
    subprocess.run([sys.executable, "tools/build.py"], cwd=ROOT, check=True)
    outputs = [
        ROOT / "dist" / name
        for name in (
            "gamma.apworld",
            "gamma-archipelago-mo2.zip",
            "gamma-archipelago-probes.zip",
            "gamma-archipelago-client.zip",
        )
    ]
    first = [hashlib.sha256(path.read_bytes()).digest() for path in outputs]
    subprocess.run([sys.executable, "tools/build.py"], cwd=ROOT, check=True)
    assert [hashlib.sha256(path.read_bytes()).digest() for path in outputs] == first
    with ZipFile(outputs[1]) as archive:
        assert set(archive.namelist()) == {
            f"gamedata/scripts/gamma_ap_{name}.script"
            for name in (
                "catalog",
                "paths",
                "protocol",
                "state",
                "seed_hash",
                "standalone",
                "solo_tracker",
                "game",
                "actions",
                "mcm",
                "notice_text",
                "readiness",
                "tracker",
                "pda",
                "scout_protocol",
                "scouting",
                "services",
                "discovery",
                "activity",
                "mutant_diversity",
                "progression_readiness",
                "quest_routes",
                "playability",
                "weather",
                "stamina",
                "workshop",
                "upgrade_tools",
                "tool_permissions",
                "tool_use",
                "deliveries",
                "ammunition",
                "convenience",
                "notifications",
                "communication",
                "goodwill_migration",
                "goodwill_scope",
                "goodwill_repair",
                "game_run",
                "hints",
                "room",
                "configuration",
                "equipment",
                "equipment_classes",
                "starting_supplies",
                "loadout_menu",
                "loadout",
                "settlements",
                "settlement_access",
                "combat",
                "collection",
                "tasks",
                "lost_signal",
                "lost_signal_targets",
                "equipment_checks",
                "rank",
                "reputation",
                "skills",
                "quest_keys",
                "gear_locks",
                "equipment_use",
                "purchase_guard",
                "start",
                "start_menu",
                "transition_geometry",
                "zone_keys",
                "zone_recovery",
                "travel",
                "goals",
                "save_validation",
                "stashes",
                "stash_rewards",
                "stash_loot",
                "shop",
                "shop_ui",
            )
        } | {
            "gamedata/configs/text/eng/st_gamma_archipelago.xml",
            "gamedata/configs/text/eng/st_gamma_ap_notices.xml",
            "gamedata/configs/text/eng/st_gamma_ap_pda.xml",
            "gamedata/configs/ui/gamma_ap_pda.xml",
            "gamedata/scripts/modxml_gamma_ap_pda.script",
            "gamedata/scripts/modxml_gamma_ap_stashes.script",
            "gamedata/configs/ui/textures_descr/ui_gamma_ap_stash.xml",
            "gamedata/textures/ui/gamma_ap_stash.dds",
            "ARCHIPELAGO-ICON-LICENSE.txt",
            "LICENSE.txt",
            "NOTICE.md",
            "gamedata/configs/text/eng/st_gamma_ap_shop.xml",
            "gamedata/configs/text/eng/st_gamma_ap_guards.xml",
            "gamedata/configs/text/eng/st_gamma_ap_stashes.xml",
            "gamedata/configs/text/eng/st_gamma_ap_goodwill.xml",
            "gamedata/configs/ui/gamma_ap_shop.xml",
            "gamedata/configs/ui/textures_descr/ui_gamma_ap_shop.xml",
            "gamedata/textures/ui/gamma_ap_shop.dds",
        }
    with ZipFile(outputs[3]) as archive:
        guide = (ROOT / "docs/portable-client.md").read_text(encoding="utf-8")
        assert archive.read("GAMMA-README.md").decode("utf-8") == guide
    with ZipFile(outputs[2]) as archive:
        assert set(archive.namelist()) == {
            f"gamedata/scripts/gamma_ap_probe_{name}.script" for name in ("capture", "game")
        } | {"gamedata/scripts/gamma_ap_paths.script", "LICENSE.txt", "NOTICE.md"}
    for output in outputs:
        prefix = "gamma/" if output.suffix == ".apworld" else ""
        with ZipFile(output) as archive:
            assert archive.read(prefix + "LICENSE.txt") == (ROOT / "LICENSE.txt").read_bytes()
            assert archive.read(prefix + "NOTICE.md") == (ROOT / "NOTICE.md").read_bytes()
    with ZipFile(outputs[1]) as archive:
        assert (
            archive.read("ARCHIPELAGO-ICON-LICENSE.txt")
            == (ROOT / "mod/ARCHIPELAGO-ICON-LICENSE.txt").read_bytes()
        )
    runtime = Path(os.environ.get("AP_RUNTIME_ROOT", "D:/GAMMAAPTools/ap-runtime"))
    isolated = tmp_path / "runtime"
    shutil.copytree(
        runtime,
        isolated,
        ignore=shutil.ignore_patterns("gamma", "gamma_archipelago", "user", "cache", "__pycache__"),
    )
    shutil.copy2(outputs[0], isolated / "worlds/gamma.apworld")
    code = """
import sys
sys.path.insert(0, sys.argv[1])
import Utils
Utils.user_path.cached_path = sys.argv[1] + '/user'
Utils.cache_path.cached_path = sys.argv[1] + '/cache'
import worlds
from worlds.gamma import GammaWorld
from worlds.Files import APWorldContainer
assert not worlds.failed_world_loads, worlds.failed_world_loads
assert str(GammaWorld.zip_path).endswith('gamma.apworld'), GammaWorld.zip_path
container = APWorldContainer(str(GammaWorld.zip_path))
container.read()
assert container.world_version == Utils.Version(1, 0, 0)
assert len(GammaWorld.location_name_to_id) == 20386
import worlds.gamma.client
assert 'gamma_archipelago' not in sys.modules, 'Archive must not depend on the companion install'
from worlds.gamma._shared.configuration import build_configuration, defaults
assert build_configuration(defaults()).goal == 'pilot_tour'
"""
    subprocess.run(
        [sys.executable, "-c", code, str(isolated)],
        check=True,
        env={
            **os.environ,
            "SKIP_REQUIREMENTS_UPDATE": "1",
            "PYTHONPATH": "",
        },
        timeout=30,
    )
    # The standalone world must load before the separately distributed companion.
    with ZipFile(outputs[3]) as archive:
        archive.extractall(isolated)
    help_result = subprocess.run(
        [sys.executable, str(isolated / "GammaArchipelagoClient.py"), "--help"],
        cwd=isolated,
        env={**os.environ, "PYTHONPATH": ""},
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert help_result.returncode == 0, help_result.stderr
    assert "--name" in help_result.stdout
    portable_help = subprocess.run(
        [sys.executable, str(isolated / "GammaArchipelagoConnect.py"), "--help"],
        cwd=isolated,
        env={**os.environ, "PYTHONPATH": ""},
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert portable_help.returncode == 0, portable_help.stderr
    assert "--settings" in portable_help.stdout and "--configure" in portable_help.stdout


@pytest.mark.parametrize("selection_exit", [0, 1])
def test_passwordless_example_stops_on_cancel_even_with_cached_paths(tmp_path, selection_exit):
    shell = shutil.which("pwsh") or shutil.which("powershell")
    if not shell:
        pytest.skip("The documented Windows setup example requires PowerShell")
    guide = (ROOT / "docs/portable-client.md").read_text(encoding="utf-8")
    section = guide.split("## Connect to a room without a password", 1)[1]
    example = section.split("```powershell", 1)[1].split("```", 1)[0]
    (tmp_path / "installation.json").write_text(
        '{"game_root":"C:/Selected Game","appdata_root":"C:/Selected Game/appdata"}'
    )
    (tmp_path / "connection.json").write_text(
        '{"slot":"Test Player","server":"127.0.0.1","port":38281}'
    )
    # Intercept both commands. Never launch a companion or enroll an installation.
    stub = """
    function python {
        if ($args[0] -eq 'GammaArchipelagoConnect.py') {
            $global:LASTEXITCODE = [int]$env:SELECTION_EXIT
            return
        }
        if ($args[0] -eq 'GammaArchipelagoClient.py') { Write-Output 'CLIENT_STARTED' }
    }
    """
    result = subprocess.run(
        [shell, "-NoProfile", "-NonInteractive", "-Command", stub + example],
        cwd=tmp_path,
        env={**os.environ, "SELECTION_EXIT": str(selection_exit)},
        capture_output=True,
        timeout=15,
    )
    assert (b"CLIENT_STARTED" in result.stdout) == (selection_exit == 0)
    assert (result.returncode == 0) == (selection_exit == 0)
