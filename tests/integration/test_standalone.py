"""Compare the seed mod with real AP server data without hosting either seed."""

import os
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import pytest
from MultiServer import Context

from gamma_archipelago.presets import presets
from gamma_archipelago.web_generation import SeedGenerator
from gamma_archipelago.web_planner import player_document
from gamma_archipelago.web_standalone import SEED_FILE

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("preset", ["living_legend", "pilot"])
def test_actual_placements_match_the_same_multiplayer_seed(tmp_path, preset):
    generator = SeedGenerator(ROOT, Path(os.environ["AP_RUNTIME_ROOT"]), tmp_path)
    player = player_document("Explorer", presets()[preset])
    _, network = generator.generate(player, "753")
    _, standalone = generator.generate(player, "753", standalone=True)
    with ZipFile(BytesIO(network)) as archive:
        name = next(path for path in archive.namelist() if path.endswith(".archipelago"))
        data = Context.decompress(archive.read(name))
    with ZipFile(BytesIO(standalone)) as archive:
        assert archive.namelist() == [SEED_FILE]
        lines = archive.read(SEED_FILE).decode().splitlines()
    rewards = {
        int(loc): int(item)
        for _, loc, item in (line.split("|") for line in lines if line.startswith("check|"))
    }
    assert rewards == {loc: row[0] for loc, row in data["locations"][1].items()}
    assert [int(line.split("|")[1]) for line in lines if line.startswith("start|")] == (
        data["precollected_items"][1]
    )
    assert "digest|" + data["slot_data"][1]["configuration_key"] in lines
