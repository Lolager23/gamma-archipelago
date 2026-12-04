"""Read-only explanations of AP equipment requirements, not a reachability solver."""

from typing import Any

from .configuration import SeedConfiguration
from .content_progression import TOOL_STASHES, melter_check
from .equipment_classes import GROUPS, LEGACY, check_classes, contract, enabled, level
from .progression_readiness import requirements
from .tool_permissions import TOOL_TIERS, melter_item
from .tool_permissions import enabled as tool_permissions_enabled
from .tool_permissions import generic as generic_tools


def clause(text: str, items: tuple[str, ...] = (), regions: tuple[str, ...] = ()) -> dict[str, Any]:
    return dict(text=text, items=list(items), regions=list(regions))


def class_clause(c: SeedConfiguration, group: str, tier: int) -> dict[str, Any]:
    row = GROUPS[group]
    label = row["labels"][tier - 1]
    if enabled(c):
        additional = max(0, tier - c.option(row["option"]))
        detail = f"{additional} additional {row['item_name']} receipt(s) from configured start"
        return clause(f"{row['name']}: {label} or better — {detail}.", (row["item_name"],))
    available = level(c, group, lambda _: 0) >= tier
    return clause(
        f"{row['name']}: {label} or better — "
        + ("permission available from start." if available else f"requires {row['legacy']}."),
        () if available else (row["legacy"],),
    )


def permission(c: SeedConfiguration, group: str) -> list[dict[str, Any]]:
    if dict(c.gear)["starting_" + group] != 2:
        return []
    name = "Equipment Unlock: " + ("PDA" if group == "pda" else group.title())
    if contract(c) and group in {"melee", "tools"}:
        return []
    if enabled(c) and name in LEGACY:
        if level(c, LEGACY[name], lambda _: 0) >= 1:
            return []
        return [class_clause(c, LEGACY[name], 1)]
    return [clause(f"Requires {name}.", (name,))]


def equipment(c: SeedConfiguration, row: dict[str, Any]) -> list[dict[str, Any]]:
    category = row["category"]
    groups = {
        "checks_artefacts": ["detector"],
        "checks_quest_types": ["pda"],
        "checks_side_task_milestones": ["pda"],
        "checks_story_milestones": ["pda"],
        "checks_detector_tiers": ["detector"],
        "checks_nvg_tiers": ["utilities"],
        "checks_weapon_tiers": ["firearms"],
        "checks_knife_tiers": ["melee"],
        "checks_gear_upgrades": ["tools"],
    }.get(category, [])
    if category == "checks_quest_types" and row["key"] == "investigation":
        groups = [*groups, "utilities"]
    if row.get("device_craft_tier"):
        groups = [*groups, "tools"]
    if melter_check(c, row) and not tool_permissions_enabled(c):
        groups = [*groups, "tools"]
    tiers = check_classes(c, row) | {
        group: tier for group, tier in requirements(c, row).items() if group != "tools"
    }
    result = [entry for group in groups if group not in tiers for entry in permission(c, group)]
    result.extend(class_clause(c, group, tier) for group, tier in tiers.items())
    if category == "checks_armour_tiers":
        tier = int(row["key"])
        outfit, helmet = class_clause(c, "outfit", tier + 1), class_clause(c, "helmet", tier)
        result.append(
            clause(
                "Either outfit OR helmet permission suffices: "
                + outfit["text"]
                + " OR "
                + helmet["text"],
                tuple(outfit["items"] + helmet["items"]),
            )
        )
    return result + workshop(c, row)


def workshop(c: SeedConfiguration, row: dict[str, Any]) -> list[dict[str, Any]]:
    category = row["category"]
    tier = 0
    if "rewards_progressive_tools" in c.rewards:
        tier = max(requirements(c, row).get("tools", 0), row.get("device_craft_tier", 0))
        if category == "checks_gear_upgrades":
            tier = 1
    result = []
    if tier:
        if generic_tools(c):
            tool_names = ("Progressive Tools",)
            explanation = f"Requires {tier} Progressive Tools receipts from no tools."
        elif tool_permissions_enabled(c):
            tool_names = TOOL_TIERS[:tier]
            explanation = "Requires cumulative tool-use permissions: " + ", ".join(tool_names) + "."
        else:
            tool_names = ("Progressive Tools", *TOOL_STASHES[:tier])
            explanation = "Legacy path: Progressive Tools receipts or claimed named tool stashes."
        result.append(
            clause(
                f"{('Basic', 'Advanced', 'Expert')[tier - 1]} Tools (tier {tier}). " + explanation,
                tool_names,
            )
        )
    names = []
    if category == "checks_gear_upgrades" and "rewards_workshop_access" in c.rewards:
        names.append("Workshop Access: Upgrades")
    if row.get("device_craft_tier"):
        if "rewards_workshop_access" in c.rewards:
            names.append("Workshop Access: Crafting")
        if "rewards_recipe_access" in c.rewards:
            names.append("Recipe Access: General")
    if melter_check(c, row) and "rewards_artefact_melter" in c.rewards:
        names.append(melter_item(c))
    if (
        c.option("regional_progression")
        and row.get("quota_group") == "artefact"
        and row["minimum"] > 20
        and "rewards_recipe_access" in c.rewards
    ):
        names.append("Recipe Access: Artefacts")
    return result + [clause(f"Requires {name}.", (name,)) for name in names]
