"""Standalone packaging keeps owned imports private and the catalogue intact."""

import ast
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import build_apworld
from build_apworld import NAMESPACE, archive_payload, shared_sources


def test_only_declared_owned_modules_enter_the_archive(tmp_path, monkeypatch):
    core = tmp_path / "src/gamma_archipelago"
    world = tmp_path / "apworld/gamma"
    core.mkdir(parents=True)
    world.mkdir(parents=True)
    (world / "world.py").write_text("from gamma_archipelago.first import value\n")
    (core / "first.py").write_text("from .second import value\nfrom typing import Any\n")
    (core / "second.py").write_text("from .first import value\n")
    (core / "unused.py").write_text("raise RuntimeError('not part of the world')\n")
    monkeypatch.setattr(build_apworld, "SHARED_MODULES", ("__init__", "first", "second"))
    assert set(shared_sources(tmp_path)) == {
        "gamma/_shared/__init__.py",
        "gamma/_shared/catalog.json",
        "gamma/_shared/first.py",
        "gamma/_shared/second.py",
    }


def test_explicit_manifest_covers_the_worlds_complete_owned_import_closure():
    root = Path(__file__).resolve().parents[2]
    core = root / "src/gamma_archipelago"
    declared = set(build_apworld.SHARED_MODULES)
    assert len(declared) == len(build_apworld.SHARED_MODULES)
    for path in [
        *(root / "apworld/gamma").glob("*.py"),
        *(core / f"{name}.py" for name in declared),
    ]:
        for node in ast.walk(ast.parse(path.read_text("utf-8"))):
            if not isinstance(node, ast.ImportFrom):
                continue
            module = node.module or ""
            if node.level == 0 and module.startswith("gamma_archipelago."):
                assert module.split(".")[1] in declared, (path, module)
            if node.level == 1 and path.parent == core:
                required = [module.split(".")[0]] if module else [n.name for n in node.names]
                assert set(required) <= declared, (path, required)
    assert "__init__" in declared and "catalog" in declared


def test_built_code_rewrites_owned_imports_and_resource_package_without_global_aliases():
    original = b"""from gamma_archipelago.catalog import GAME
from .rules import apply
from importlib.resources import files
from gamma_archipelago.configuration import (
    build_configuration,
)
catalogue = files("gamma_archipelago").joinpath("catalog.json")
other = files("other_package")
def untouched():
    return {"gamma_archipelago": "data", "world": "GAMMA"}
"""
    payload = archive_payload("gamma/world.py", original).decode()
    compile(payload, "built-world.py", "exec")
    tree = ast.parse(payload)
    imports = [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
    assert NAMESPACE + ".catalog" in imports
    assert NAMESPACE + ".configuration" in imports
    assert "rules" in imports and "importlib.resources" in imports
    assert 'files("worlds.gamma._shared")' in payload
    assert 'files("other_package")' in payload
    assert '{"gamma_archipelago": "data", "world": "GAMMA"}' in payload
    assert payload.encode() == original.replace(
        b"from gamma_archipelago.", b"from worlds.gamma._shared."
    ).replace(b'files("gamma_archipelago")', b'files("worlds.gamma._shared")')
    assert "sys.modules" not in payload and "sys.path" not in payload
    assert archive_payload("gamma/catalog.json", b'{"keep": true}\n') == b'{"keep": true}\n'


def test_namespace_edits_preserve_unicode_columns_comments_and_line_endings():
    original = """# Attribution and explanation stay intact.
from gamma_archipelago.catalog import (
    GAME,  # published name
)
label = "☢"; data = files("gamma_archipelago").joinpath("catalog.json")
text = f"{label}:{data['key']}"  # formatting must not depend on ast.unparse
""".replace("\n", "\r\n").encode("utf-8")
    expected = original.replace(
        b"from gamma_archipelago.catalog", b"from worlds.gamma._shared.catalog"
    ).replace(b'files("gamma_archipelago")', b'files("worlds.gamma._shared")')
    built = archive_payload("gamma/world.py", original)
    assert built == expected
    compile(built, "built-world.py", "exec")


def test_only_built_manifest_contains_container_fields():
    source = b'{"game":"S.T.A.L.K.E.R. GAMMA","world_version":"1.0.0"}'
    manifest = json.loads(archive_payload("gamma/archipelago.json", source))
    assert manifest == {**json.loads(source), "version": 7, "compatible_version": 7}
