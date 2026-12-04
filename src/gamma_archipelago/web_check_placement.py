"""Static reward policy projection; AP fill still enforces dependency reachability."""

from typing import Any

from .activity_requirements import unreliable_check_ids
from .configuration import SeedConfiguration
from .content_progression import configured_item_ids
from .content_progression import protected as content_protected
from .discovery import protected_tail_ids
from .playability import EARLY_REWARD_CATEGORIES, NORTH, early_check, fragile_ids, late_equipment
from .playability import protected as practical_protected
from .pool_budget import protected_checks
from .settlement_access import protected_settlements
from .starting import starting_level


def policies(
    c: SeedConfiguration, rows: list[dict[str, Any]], data: dict[str, Any]
) -> dict[int, dict[str, Any]]:
    ids = frozenset(row["id"] for row in rows)
    protected = protected_checks(c, ids, frozenset())
    reasons = (
        (
            practical_protected(c),
            "Stalker rank is always filler-only; without goodwill rewards, "
            "goodwill-dependent checks are also protected.",
        ),
        (
            unreliable_check_ids(c),
            "The source/route is not verified reliable enough for required progression.",
        ),
        (protected_tail_ids(c, ids), "This is in the configured generic-discovery filler tail."),
        (
            protected_settlements(c),
            "No supported AP goodwill route guarantees neutral access to this hostile settlement.",
        ),
        (content_protected(c), "The required artefact melter reward is disabled."),
        (
            fragile_ids(c) if c.option("optional_check_policy") == 0 else frozenset(),
            "Optional/missable-check policy reserves this check for filler.",
        ),
    )
    early_regions = {starting_level(c)}
    for _ in range(2):
        early_regions |= {
            end
            for a, b in data["connections"]
            for start, end in ((a, b), (b, a))
            if start in early_regions
        }
    early_regions -= {"l10_radar", "l10u_bunker", "l08u_brainlab", "l10_red_forest"}
    opening = bool(
        c.option("playability_logic")
        and not c.checks - {"checks_rank_milestones"} <= {"checks_maps"}
    )
    enabled = configured_item_ids(c)
    policy_data = dict(data, items=[item for item in data["items"] if item["id"] in enabled])
    return {
        row["id"]: dict(
            filler_only=row["id"] in protected,
            reasons=[text for selected, text in reasons if row["id"] in selected],
            **item_policy(c, row, policy_data, opening, frozenset(early_regions)),
        )
        for row in rows
    }


def item_policy(
    c: SeedConfiguration,
    row: dict[str, Any],
    data: dict[str, Any],
    opening: bool,
    early_regions: frozenset[str],
) -> dict[str, Any]:
    early, expensive = early_check(row, early_regions), row.get("price", 0) >= 15000
    routes = set(row.get("logic", {}).get("all_regions", ())) | {row["level"]}
    rank = row.get("minimum", 0) if row["category"] == "checks_rank_milestones" else 0
    medium = (
        bool(routes & {"l03_agroprom", "l05_bar", "l06_rostok", "l08_yantar", "l07_military"})
        or rank >= 5999
    )
    expert = bool(routes & set(NORTH)) or late_equipment(row) or rank >= 34999
    named_tools = bool(
        c.option("content_progression")
        and row["id"] in {entry["id"] for entry in data["locations"]}
        and any("kit_tier" in item or "tool_level" in item for item in data["items"])
    )
    blocked = set()
    for item in data["items"]:
        if opening and (
            (
                not early
                and item.get("category") in EARLY_REWARD_CATEGORIES
                and "class_group" not in item
            )
            or (expensive and "class_group" in item)
        ):
            blocked.add(item["name"])
        if named_tools:
            tier = item.get("kit_tier", item.get("tool_level"))
            if tier is not None and not (tier == 1 or tier == 2 and medium or tier == 3 and expert):
                blocked.add(item["name"])
    restrictions = []
    if opening and not early:
        restrictions.append(
            "Early equipment permissions and workshop access are reserved for "
            "opening checks, not this check. Progressive gear-class rewards are"
            " a separate policy."
        )
    if opening and expensive:
        restrictions.append(
            "Contracts costing 15,000 RU or more cannot contain progressive gear-class rewards."
        )
    if named_tools:
        restrictions.append(
            "Named Advanced tool kits need a mid-region route; named Expert "
            "kits need a northern/late-gear route. Generic Progressive Tools "
            "has no named-tier placement restriction."
        )
    return dict(blocked_items=sorted(blocked), restrictions=restrictions)
