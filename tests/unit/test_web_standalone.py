import hashlib
from io import BytesIO
from zipfile import ZipFile

import pytest

from gamma_archipelago import web_standalone as solo
from gamma_archipelago.configuration import build_configuration
from gamma_archipelago.content_progression import configured_item_ids
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.presets import presets


def example():
    config = build_configuration(presets()["living_legend"])
    item = min(configured_item_ids(config))
    return config, [(loc, item, 1) for loc in configured_location_ids(config)], item


def test_seed_is_data_only_stable_and_bound_to_actual_settings_and_placements():
    config, checks, item = example()

    def export(rows=checks, gifts=None, player="Solo"):
        return solo.standalone_archive("7", player, config, rows, gifts or [])

    data = export()
    assert data == export(reversed(checks))
    assert data != export(player="Another") != export(gifts=[item])
    assert data != export([(checks[0][0], max(configured_item_ids(config)), 1), *checks[1:]])
    with ZipFile(BytesIO(data)) as archive:
        assert archive.namelist() == [solo.SEED_FILE]
        header, body = archive.read(solo.SEED_FILE).split(b"\n", 1)
    assert header == b"sha256|" + hashlib.sha256(body).hexdigest().encode()
    assert body.count(b"check|") == len(checks)
    assert config.digest.encode() in body


def test_refuse_foreign_duplicate_missing_unknown_and_unbounded_rewards(monkeypatch):
    config, rows, item = example()
    loc = rows[0][0]
    for replacement in ([(loc, item, 2)], [rows[0]] * 2, [], [(loc, -1, 1)]):
        with pytest.raises(ValueError):
            solo.standalone_archive("7", "Solo", config, replacement + rows[1:], [])
    for gifts in ([-1], [item] * 4001):
        with pytest.raises(ValueError):
            solo.standalone_archive("7", "Solo", config, rows, gifts)
    monkeypatch.setattr(solo, "encode_configuration", lambda *a, **kw: "x" * 262144)
    with pytest.raises(ValueError, match="file limit"):
        solo.standalone_archive("7", "Solo", config, rows, [])
