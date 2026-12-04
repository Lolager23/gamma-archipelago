"""Planning-only combat, story and goodwill clauses for the local check explorer."""

from typing import Any

from .catalog import POST_RED_FOREST_REGIONS
from .configuration import SeedConfiguration
from .goodwill import pool_name
from .playability import (
    FRIENDLY_GOODWILL,
    GOODWILL,
    NORTH,
    firearm_required,
    goodwill_required,
    late_equipment,
)
from .progression_readiness import exoskeleton
from .settlement_access import requirement
from .web_check_access import clause, permission


def practical(
    c: SeedConfiguration, row: dict[str, Any], data: dict[str, Any]
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    if "rewards_quest_keys" in c.rewards:
        gates = {data["quest_gates"][task] for task in row.get("tasks", ())}
        permissions = {key for gate in gates for key in data["quest_key_requirements"][gate]}
        result.extend(
            clause(f"Requires {item['name']}.", (item["name"],))
            for item in data["items"]
            if item.get("permission") in permissions
        )
    if row.get("requires_calibrated_psi"):
        result.append(
            clause(
                "Requires Calibrated Psi Protection (local calibration event).",
                ("Calibrated Psi Protection",),
            )
        )
    settlement = requirement(c, row["id"])
    if settlement:
        name = pool_name(c, settlement.name)
        display = settlement.label if name == settlement.name else name.split(": ", 1)[1]
        result.append(
            clause(
                f"Neutral access to {settlement.label}: {settlement.copies} × "
                f"Faction Goodwill: {display} "
                f"(+250 each; at least {settlement.minimum:,} earned goodwill). "
                "AP placement only: physically entering still completes the check while hostile.",
                (name,),
            )
        )
    return result + combat(c, row) + northern(c, row) + economy(c, row, data)


def combat(c: SeedConfiguration, row: dict[str, Any]) -> list[dict[str, Any]]:
    category = row["category"]
    fighting = category in {
        "checks_mutant_first_kills",
        "checks_faction_first_kills",
        "checks_kill_milestones",
    }
    fighting |= category == "checks_quest_types" and row["key"] in {
        "hunting",
        "bounty",
        "rescue",
        "defence",
        "assault",
        "territory",
        "vehicle",
    }
    fighting |= row.get("logic", {}).get("combat", False)
    result = []
    if fighting:
        weapons = permission(c, "firearms"), permission(c, "melee")
        if all(weapons):
            result.append(
                clause(
                    "Combat needs EITHER firearm permission OR melee permission.",
                    tuple(item for group in weapons for part in group for item in part["items"]),
                )
            )
        mode = c.option("combat_logic")
        groups = ("firearms",) if mode == 1 else ("firearms", "outfit", "helmet")
        if mode:
            result.extend(entry for group in groups for entry in permission(c, group))
    if c.option("playability_logic") and firearm_required(row):
        result.extend(permission(c, "firearms"))
    return result


def northern(c: SeedConfiguration, row: dict[str, Any]) -> list[dict[str, Any]]:
    result = []
    regional, practical_on = c.option("regional_progression"), c.option("playability_logic")
    if exoskeleton(row) and (regional or practical_on):
        result.append(
            clause(
                "Brain Scorcher Disabled AND at least TWO distinct northern regions"
                " beyond Red Forest/Radar.",
                ("Brain Scorcher Disabled",),
                POST_RED_FOREST_REGIONS,
            )
        )
        if practical_on:
            result.append(
                clause("Requires Calibrated Psi Protection.", ("Calibrated Psi Protection",))
            )
        return result
    if regional and row.get("northern_readiness"):
        result.append(
            clause(
                "Brain Scorcher Disabled AND Red Forest AND at least ONE region beyond it.",
                ("Brain Scorcher Disabled",),
                ("l10_red_forest", *POST_RED_FOREST_REGIONS),
            )
        )
    if practical_on and late_equipment(row):
        names = tuple(sorted({pool_name(c, name) for name in FRIENDLY_GOODWILL}))
        reputation = "rewards_faction_reputation" in c.rewards
        result.append(
            clause(
                "EITHER calibrated psi protection + Red Forest + one northern region"
                + (
                    " OR at least 2,000 AP-earned goodwill with one friendly faction (8 × +250)."
                    if reputation
                    else "."
                ),
                ("Calibrated Psi Protection", *(names if reputation else ())),
                ("l10_red_forest", *NORTH),
            )
        )
    return result


def economy(
    c: SeedConfiguration, row: dict[str, Any], data: dict[str, Any]
) -> list[dict[str, Any]]:
    category = row["category"]
    result = []
    earning = (
        category in {"checks_rank_milestones", "checks_faction_standing"}
        and row.get("minimum", 1) > 0
    )
    reputation = "rewards_faction_reputation" in c.rewards
    practical_on = c.option("playability_logic")
    if category == "checks_faction_standing" and practical_on and reputation:
        earning = False
    if practical_on and category == "checks_shop_purchases":
        baseline = data["opening_economy"]
        cash = baseline["starting_money_rubles"] * dict(c.quantities)["starting_money"] // 100
        earning = not (row["key"] == baseline["contract_key"] and cash >= row["price"])
    if earning and permission(c, "pda") and permission(c, "firearms") and permission(c, "melee"):
        result.append(
            clause(
                "Income route: EITHER PDA, firearm OR melee permission.",
                ("Equipment Unlock: PDA", "Equipment Unlock: Firearms", "Equipment Unlock: Melee"),
            )
        )
    # Practical rank/shop earning is stricter than the general melee-capable route.
    if (
        practical_on
        and (
            (category == "checks_rank_milestones" and goodwill_required(row))
            or (category == "checks_shop_purchases" and earning)
        )
        and permission(c, "pda")
        and permission(c, "firearms")
    ):
        names = tuple(
            item
            for group in ("pda", "firearms")
            for part in permission(c, group)
            for item in part["items"]
        )
        result.append(clause("Reliable income route: EITHER PDA OR firearm permission.", names))
    needed = goodwill_required(row)
    if practical_on and needed and reputation:
        names = FRIENDLY_GOODWILL if category == "checks_faction_standing" else GOODWILL
        rewards = tuple(sorted({pool_name(c, name) for name in names}))
        result.append(
            clause(
                f"At least {needed:,} AP-earned goodwill with ONE eligible faction "
                f"({(needed + 249) // 250} × +250). Native rank is still required in-game; "
                "goodwill is only its AP logic proxy."
                if category == "checks_rank_milestones"
                else f"At least {needed:,} AP-earned goodwill with ONE friendly faction "
                f"({(needed + 249) // 250} × +250).",
                rewards,
            )
        )
    return result
