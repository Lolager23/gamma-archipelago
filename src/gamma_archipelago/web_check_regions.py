"""Shared travel gates and reliable discovery opportunities for the check explorer."""

from typing import Any

from .activity_requirements import regional_requirement
from .configuration import SeedConfiguration
from .content_progression import psi_reward
from .discovery import GROUPS
from .starting import starting_level
from .web_check_access import clause, equipment, permission
from .web_check_practical import practical
from .web_discoveries import discovery_metadata


def context(c: SeedConfiguration, data: dict[str, Any]) -> dict[str, Any]:
    names = {row["id"]: row["name"] for row in data["levels"]}
    keys = {
        row["level"]: row["name"]
        for row in data["items"]
        if row.get("category") == "rewards_zone_keys"
    }
    regions = {}
    for identity, name in names.items():
        entries = []
        if "rewards_zone_keys" in c.rewards and identity not in {"l01_escape", starting_level(c)}:
            entries.append(clause(f"Requires {keys[identity]}.", (keys[identity],)))
        if identity in {"l10_radar", "l10u_bunker", "l08u_brainlab"}:
            text = "Calibrated Psi Protection (local calibration event)."
            if "rewards_progression_stashes" not in c.rewards:
                text += (
                    " Alternatively AP accepts reachable Yantar when the psi reward is disabled."
                )
            entries.append(clause(text, ("Calibrated Psi Protection",), ("l08_yantar",)))
        if c.option("quest_zone_logic") and identity in data["quest_zone_gates"]["northern_levels"]:
            shutdowns = tuple(data["quest_zone_gates"]["shutdown_events"])
            entries.append(
                clause("Native story gates: " + " AND ".join(shutdowns) + ".", shutdowns)
            )
        adjacent = sorted(
            {
                end
                for a, b in data["connections"]
                for start, end in ((a, b), (b, a))
                if start == identity
            }
        )
        regions[identity] = dict(name=name, requirements=entries, adjacent=adjacent)
    display = {row["token"]: row["name"] for row in discovery_metadata(data)}
    sources = {}
    for group, category in GROUPS.items():
        sources[group] = [
            dict(name=display[f"{group}:{row['key']}"], regions=row["logic"]["any_regions"])
            for row in data["locations"]
            if row["category"] == category
            and "quota_group" not in row
            and row["logic"]["reliable"]
            and f"{group}:{row['key']}" not in c.discovery_exclusions
        ]
    return dict(regions=regions, sources=sources, events=events(c, data))


def events(c: SeedConfiguration, data: dict[str, Any]) -> dict[str, Any]:
    psi = []
    if "rewards_progression_stashes" in c.rewards:
        name = psi_reward(c)["name"]
        psi.append(
            clause(
                f"Receive {name}, then claim its psi-device stash in Cordon.",
                (name,),
                ("l01_escape",),
            )
        )
    if "rewards_progression_stashes" not in c.rewards or c.option("psi_helmet_revision"):
        psi.append(
            clause("Obtain/calibrate the device with Sakharov in Yantar.", regions=("l08_yantar",))
        )
        if "rewards_progression_stashes" in c.rewards:
            psi.extend(permission(c, "pda"))
    shutdown = [clause("Reach Lab X19.", regions=("l10u_bunker",))]
    if c.option("quest_zone_logic") or c.option("regional_progression"):
        identity = data["quest_zone_gates"]["event_checks"]["Shut Down Brain Scorcher"]
        row = dict(
            next(row for row in data["locations"] if row["id"] == identity), level="l10u_bunker"
        )
        shutdown = equipment(c, row) + practical(c, row, data) + regional(c, row, data)
    shutdown.append(
        clause(
            "Calibrated Psi Protection, then disable the Brain Scorcher in Lab X19.",
            ("Calibrated Psi Protection",),
        )
    )
    machine = [
        clause(
            "Disable the Miracle Machine in Lab X16 (Yantar). Complete its native switch sequence.",
            regions=("l08u_brainlab",),
        ),
        *permission(c, "pda"),
    ]
    return {
        "Calibrated Psi Protection": psi,
        "Brain Scorcher Disabled": shutdown,
        "Miracle Machine Disabled": machine,
    }


def regional(
    c: SeedConfiguration, row: dict[str, Any], data: dict[str, Any]
) -> list[dict[str, Any]]:
    rule = regional_requirement(row, c)
    result = []
    if row["level"] != "Menu":
        result.append(clause("Reach the check's region.", regions=(row["level"],)))
    if rule.all_regions:
        result.append(clause("Reach ALL of these regions.", regions=rule.all_regions))
    if row.get("quota_group"):
        result.append(
            clause(
                f"Reach source regions supporting {rule.minimum} distinct "
                f"{row['quota_group']} types "
                "from the reliable, non-excluded roster below. Repeats do not increase diversity.",
                regions=tuple(sorted({region for source in rule.sources for region in source})),
            )
        )
        if rule.mutant_start:
            caps = data["mutant_diversity"]
            start = caps["starting_region_overrides"].get(
                rule.mutant_start, caps["starting_region_slots"]
            )
            result.append(
                clause(
                    f"Diversity budget: {start} types in the starting region, "
                    f"+{caps['additional_region_slots']} per additional reachable source region. "
                    "Each distinct type must match a supported region; "
                    "rare spawns do not add capacity."
                )
            )
    elif rule.sources:
        result.append(clause("Reach ANY ONE of these source regions.", regions=rule.sources[0]))
    return result
