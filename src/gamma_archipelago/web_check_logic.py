"""Compose settings-only explanations from the world's shared rule inputs."""

from typing import Any

from .configuration import SeedConfiguration
from .progression_readiness import exoskeleton
from .web_check_access import equipment
from .web_check_placement import policies
from .web_check_practical import practical
from .web_check_regions import context, regional


def explain_checks(
    c: SeedConfiguration, rows: list[dict[str, Any]], data: dict[str, Any]
) -> dict[str, Any]:
    placement = policies(c, rows, data)
    for row in rows:
        entries = equipment(c, row) + practical(c, row, data) + regional(c, row, data)
        # One clause can arise from both the category and combat assumptions.
        unique = {entry["text"]: entry for entry in entries}
        row["logic_details"] = dict(
            requirements=list(unique.values()),
            placement=placement[row["id"]],
            detection=detection(c, row),
            source_group=row.get("quota_group", ""),
        )
    return context(c, data)


def condition_threshold(c: SeedConfiguration, field: str) -> int:
    """Match native usable_condition, including archived shared-threshold settings."""
    if not c.option("equipment_class_progression"):
        return 0
    threshold = c.option(field)
    return c.option("equipment_check_condition") if threshold == 101 else threshold


def weapon_detection(c: SeedConfiguration, row: dict[str, Any]) -> str:
    native_route = bool(
        (c.option("playability_logic") and row.get("weapon_grade") == "D")
        or (c.option("regional_progression") and row.get("northern_readiness"))
    )
    measurement = (
        "average part condition (native condition for weapons without parts)"
        if c.option("equipment_class_progression")
        else "native weapon condition"
    )
    result = (
        f"Hold a permitted qualifying weapon as the active item, with {measurement} "
        f"at least {condition_threshold(c, 'weapon_check_condition')}%. "
        "Engine gun condition is not the part average. Repair tools are AP placement-only: "
        "a qualifying owned firearm can count without repairing it."
    )
    if native_route:
        result += (
            " The current adapter also enforces this check's late-gear/northern route "
            "requirements shown under AP access."
        )
    return result


def armour_detection(c: SeedConfiguration, row: dict[str, Any]) -> str:
    result = (
        "Wear a permitted qualifying outfit OR helmet at least "
        f"{condition_threshold(c, 'armour_check_condition')}% condition. "
    )
    if exoskeleton(row):
        return (
            result
            + "Observed exoskeleton wear counts without the AP psi/northern-route assumptions."
        )
    if int(row["key"]) >= 3 and c.option("playability_logic"):
        return result + (
            "The current adapter also enforces the heavy-tier north/goodwill route "
            "when playability logic is enabled."
        )
    return result + "Wear a qualifying item in the outfit or helmet slot."


def detection(c: SeedConfiguration, row: dict[str, Any]) -> str:
    category = row["category"]
    if category == "checks_weapon_tiers":
        return weapon_detection(c, row)
    if category == "checks_armour_tiers":
        return armour_detection(c, row)
    if category == "checks_knife_tiers":
        return (
            "Hold a qualifying knife as the active item, with condition at least "
            f"{condition_threshold(c, 'weapon_check_condition')}%. Broken gear never counts. "
            "Higher knife tiers also satisfy skipped lower tiers."
        )
    if row.get("quota_group"):
        return (
            f"Record {row['minimum']} distinct, non-excluded {row['quota_group']} types. "
            "Repeated types do not advance this check; actual rare observations can "
            "count earlier than AP assumes."
        )
    if category == "checks_gear_upgrades":
        return (
            f"Install {row['threshold']} qualifying {row['key']} upgrades. "
            "The first scan establishes an item's baseline; only newly observed installations "
            "advance the counter. The item must meet its configured condition threshold. "
            "Native action requirements depend on chevrons: "
            "one = Basic, two = Advanced, three = Expert Tools. The aggregate "
            "AP check only assumes Basic Tools, since multiple one-chevron "
            "upgrades suffice."
        )
    if category == "checks_shop_purchases":
        return (
            f"Buy this AP contract at its trader for {row['price']:,} RU. "
            "This is a paid AP check, not an ordinary item purchase."
        )
    if category == "checks_settlements":
        return (
            "Enter the settlement's configured detection area. Hostility and "
            "AP-earned goodwill do not block actual entry detection."
        )
    if category == "checks_maps":
        return (
            "Finish entering the map with a live character. A loading screen "
            "alone does not complete an arrival."
        )
    if category in {"checks_story_milestones", "checks_mortal_sin", "checks_operation_afterglow"}:
        return (
            "Complete the associated native story task/milestone. Keys grant "
            "permission to progress, not automatic story completion."
        )
    if category == "checks_quest_types":
        return (
            "Successfully complete a recognized task of this type. Accepting, "
            "abandoning or failing it does not count."
        )
    if category in {"checks_mutant_first_kills", "checks_faction_first_kills"}:
        return (
            "The player gets credit for killing the named type. A story NPC can"
            " count as an observed faction kill, but story-only encounters do "
            "not justify AP placement."
        )
    if category == "checks_artefacts":
        return "Acquire the named artefact type through the inventory observation callback."
    if category == "checks_kill_milestones":
        return f"Reach {row['minimum']} credited enemy kills in this save."
    if category == "checks_side_task_milestones":
        return f"Successfully complete {row['minimum']} side tasks in this save."
    if category == "checks_rank_milestones":
        return (
            "Reach the native Stalker rank threshold. AP goodwill is a planning"
            " proxy and does not directly award native rank. Rank checks can "
            "never hold progression or useful rewards."
        )
    if category == "checks_faction_standing":
        return f"Observe at least {row['minimum']:,} qualifying native faction goodwill."
    if category == "checks_emissions":
        return "Experience an emission through the supported native weather-event callback."
    if category == "checks_psi_storms":
        return "Experience a Psi Storm through the supported native weather-event callback."
    return (
        "Equip/use the qualifying device or knife tier. Higher tiers also "
        "satisfy skipped lower tiers."
    )
