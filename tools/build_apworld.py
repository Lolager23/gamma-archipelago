"""Bundle the world's owned dependencies under its private APWorld namespace."""

import ast
import json
from pathlib import Path

NAMESPACE = "worlds.gamma._shared"
# Explicit dependency manifest: additions require review and a closure-parity test.
SHARED_MODULES = (
    "__init__",
    "activity_requirements",
    "artefact_capacity",
    "bridge",
    "catalog",
    "configuration",
    "content_progression",
    "discovery",
    "equipment_classes",
    "expansion_settings",
    "filler_rewards",
    "game_commands",
    "goodwill",
    "installation",
    "mutant_diversity",
    "notice_causes",
    "notice_text",
    "notifications",
    "opening",
    "paths",
    "playability",
    "pool_budget",
    "presence",
    "progression_readiness",
    "protocol",
    "quest_routes",
    "quest_types",
    "reward_quantities",
    "room_feed",
    "scouting",
    "session",
    "settlement_access",
    "starting",
    "tool_permissions",
)


def shared_sources(root: Path) -> dict[str, Path]:
    """Copy only the declared owned modules and their catalogue."""
    core = root / "src/gamma_archipelago"
    return {
        "gamma/_shared/" + name: core / name
        for name in ["catalog.json", *(f"{name}.py" for name in SHARED_MODULES)]
    }


def _resource_argument(node: ast.AST) -> ast.Constant | None:
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "files"
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == "gamma_archipelago"
    ):
        return node.args[0]
    return None


def _python_payload(payload: bytes) -> bytes:
    # AST columns are UTF-8 byte offsets, not Unicode character offsets.
    offsets = [0]
    for line in payload.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))

    def span(node: ast.ImportFrom | ast.Constant) -> tuple[int, int]:
        assert node.end_lineno is not None and node.end_col_offset is not None
        return offsets[node.lineno - 1] + node.col_offset, offsets[
            node.end_lineno - 1
        ] + node.end_col_offset

    edits = []
    for node in ast.walk(ast.parse(payload)):
        if (
            isinstance(node, ast.ImportFrom)
            and node.level == 0
            and node.module
            and node.module.startswith("gamma_archipelago.")
        ):
            start, end = span(node)
            old = node.module.encode("utf-8")
            position = payload.index(old, start, end)
            new = NAMESPACE + node.module.removeprefix("gamma_archipelago")
            edits.append((position, position + len(old), new.encode("utf-8")))
        resource = _resource_argument(node)
        if resource is not None:
            start, end = span(resource)
            edits.append((start, end, json.dumps(NAMESPACE).encode("utf-8")))
    # Edit right-to-left so earlier spans never shift. Preserve comments, attribution
    # and formatting instead of depending on ast.unparse's patch-version choices.
    for start, end, replacement in sorted(edits, reverse=True):
        payload = payload[:start] + replacement + payload[end:]
    return payload


def archive_payload(name: str, payload: bytes) -> bytes:
    """Adapt imports/resources in built Python only; leave source and data intact.

    No sys.path/sys.modules aliases or installed companion package are required.
    Ordinary source runtimes continue to use the authoritative shared package.
    """
    if name == "gamma/archipelago.json":
        # Source manifests omit container format fields; distributed archives need them.
        manifest = json.loads(payload)
        manifest.update(version=7, compatible_version=7)
        return (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    if not name.endswith(".py"):
        return payload
    return _python_payload(payload)
