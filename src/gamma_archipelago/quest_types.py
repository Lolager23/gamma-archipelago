"""Finite side-task exclusions; published IDs and older seed manifests stay intact."""

import json
from importlib.resources import files

_data = json.loads(files("gamma_archipelago").joinpath("catalog.json").read_text("utf-8"))
QUEST_TYPES = {
    row["key"]: row
    for row in _data["locations"]
    if row["category"] == "checks_quest_types" and not row.get("retired")
}


def normalize_quest_exclusions(value: object) -> tuple[str, ...]:
    if not isinstance(value, (list, set, frozenset)) or len(value) > len(QUEST_TYPES):
        raise ValueError("Quest exclusions must be a bounded list of supported quest types")
    if any(type(key) is not str or key not in QUEST_TYPES for key in value):
        raise ValueError("Unknown quest type exclusion")
    if len(value) != len(set(value)):
        raise ValueError("Quest exclusions must not repeat a type")
    return tuple(sorted(value))
