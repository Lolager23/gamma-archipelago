import hashlib
import importlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
release = importlib.import_module("prepare_release")


def candidate_source(tmp_path, monkeypatch):
    monkeypatch.setattr(release, "ROOT", tmp_path)
    (tmp_path / "dist").mkdir()
    (tmp_path / "docs").mkdir()
    (tmp_path / "presets").mkdir()
    (tmp_path / "pyproject.toml").write_text('[project]\nversion="1.0.0rc1"\n')
    for name in (
        "README.md",
        "NOTICE.md",
        "LICENSE.txt",
        "CHANGELOG.md",
        "docs/acceptance.md",
        "presets/mvp.yaml",
    ):
        (tmp_path / name).write_text("candidate\n")

    def build(*args, **kwargs):
        for name in release.PACKAGES:
            (tmp_path / "dist" / name).write_bytes(b"owned candidate payload")

    def git(arguments, **kwargs):
        return "" if arguments[1] == "status" else "a" * 40 + "\n"

    monkeypatch.setattr(release.subprocess, "run", build)
    monkeypatch.setattr(release.subprocess, "check_output", git)


def test_candidate_is_reproducible_traceable_and_explicitly_unaccepted(tmp_path, monkeypatch):
    candidate_source(tmp_path, monkeypatch)
    first = release.prepare()
    original = first.read_bytes()
    assert release.prepare().read_bytes() == original
    with ZipFile(first) as archive:
        manifest = json.loads(archive.read("release-manifest.json"))
        assert manifest["source_commit"] == "a" * 40
        assert manifest["publication_approved"] is False
        assert manifest["engine_acceptance"] == "not_run"
        assert manifest["owned_code_licence"] == "MIT"
        assert archive.read("LICENSE.txt") == b"candidate\n"
        for name, record in manifest["files"].items():
            data = archive.read(name)
            assert record == {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
    checksum = first.with_suffix(".zip.sha256").read_text()
    assert checksum.startswith(hashlib.sha256(original).hexdigest())


def test_dirty_source_is_refused_before_build_or_packaging(tmp_path, monkeypatch):
    candidate_source(tmp_path, monkeypatch)
    monkeypatch.setattr(
        release.subprocess, "check_output", lambda *args, **kwargs: " M source.py\n"
    )
    with pytest.raises(SystemExit, match="source changes"):
        release.prepare()
    assert not list((tmp_path / "dist").glob("*.zip"))


def test_nested_guides_and_presets_are_included_with_original_paths(tmp_path, monkeypatch):
    candidate_source(tmp_path, monkeypatch)
    payloads = {
        "docs/rewards/supply-packages.md": "# Supply packages\n",
        "docs/generator/generator-web-app.md": "# Local generator\n",
        "presets/review/living-legend.yaml": "name: Review\n",
    }
    for name, content in payloads.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    with ZipFile(release.prepare()) as archive:
        manifest = json.loads(archive.read("release-manifest.json"))
        for name, content in payloads.items():
            assert archive.read(name) == content.encode("utf-8")
            assert name in manifest["files"]


@pytest.mark.parametrize("version", ['"../unsafe"', "123"])
def test_invalid_candidate_version_cannot_escape_output_directory(tmp_path, monkeypatch, version):
    candidate_source(tmp_path, monkeypatch)
    (tmp_path / "pyproject.toml").write_text(f"[project]\nversion={version}\n")
    with pytest.raises(SystemExit, match="filename-safe"):
        release.prepare()


def test_direct_apworld_asset_waits_for_both_full_release_verification_jobs():
    workflow = yaml.safe_load((ROOT / ".github/workflows/verify.yml").read_text("utf-8"))
    publish = workflow["jobs"]["publish-apworld"]
    assert publish["if"] == "github.event_name == 'release'"
    assert publish["needs"] == "verify" and "always()" not in publish["if"]
    assert publish["permissions"] == {"contents": "write"}
    download, checksum, upload = publish["steps"]
    assert download["with"]["name"] == "foundation-ubuntu-latest"
    assert "sha256(archive.read_bytes())" in checksum["run"]
    assert 'gh release upload "$RELEASE_TAG"' in upload["run"]
    assert "--clobber" not in upload["run"]
