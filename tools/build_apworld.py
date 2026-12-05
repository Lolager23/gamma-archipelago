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


class _PrivateImports(ast.NodeTransformer):
    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.ImportFrom:
        if node.level == 0 and node.module and node.module.startswith("gamma_archipelago."):
            node.module = NAMESPACE + node.module.removeprefix("gamma_archipelago")
        return node

    def visit_Call(self, node: ast.Call) -> ast.Call:
        self.generic_visit(node)
        if (
            isinstance(node.func, ast.Name)
            and node.func.id == "files"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and node.args[0].value == "gamma_archipelago"
        ):
            node.args[0] = ast.Constant(NAMESPACE)
        return node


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
    tree = _PrivateImports().visit(ast.parse(payload.decode("utf-8")))
    return (ast.unparse(tree) + "\n").encode("utf-8")
