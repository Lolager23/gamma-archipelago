"""Presentation names and factual artefact sorting metadata; no placement rules."""

from typing import Any

from .discovery import GROUPS


def discovery_metadata(catalogue: dict[str, Any]) -> list[dict[str, Any]]:
    categories = {category: group for group, category in GROUPS.items()}
    result = []
    for row in catalogue["locations"]:
        if row["category"] not in categories or "quota_group" in row:
            continue
        group = categories[row["category"]]
        token = f"{group}:{row['key']}"
        name = row["name"].split(": ", 1)[1]
        display = catalogue["discovery_display"].get(token, {"name": name})
        result.append({"token": token, "group": group, **display})
    return result
