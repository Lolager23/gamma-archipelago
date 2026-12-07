"""Catalogue-backed web planning and validated single-slot YAML documents."""

import json
import re
from collections import Counter
from collections.abc import Mapping
from importlib.resources import files
from typing import Any, cast

from .catalog import GAME
from .configuration import (
    CHECK_OPTIONS,
    GEAR_OPTIONS,
    GOALS,
    GRIND_PROFILES,
    QUANTITY_OPTIONS,
    REWARD_OPTIONS,
    build_generation_configuration,
)
from .content_progression import configured_item_ids
from .discovery import SOURCES, configured_location_ids
from .expansion_settings import EXPANSION_LIMITS
from .filler_rewards import candidates as filler_candidates
from .generator_help import descriptions
from .opening import opening_permissions
from .pool_budget import PoolCapacityError, budget_pool
from .presets import presets
from .quest_types import QUEST_TYPES
from .reward_quantities import DEFAULT_COUNTS
from .reward_quantities import GROUPS as REWARD_GROUPS
from .settings_ui import advanced_options
from .settlement_access import NEUTRALITY_ITEMS
from .starting import STARTS
from .web_check_logic import explain_checks
from .web_discoveries import discovery_metadata
from .web_estimates import ASSUMPTIONS, estimate_playtime

LABELS = {
    "rewards_artefacts": "Artefacts (60 supported non-quest types)",
    "rewards_drug_making_tools": "Drug-making kit use permission and free kit",
    "rewards_gunsmithing_tools": "Gunsmithing tools use permission and free kit",
    "checks_emissions": "Experience an emission",
    "checks_psi_storms": "Experience a Psi Storm",
    "checks_mortal_sin": "Mortal Sin story checks",
    "checks_operation_afterglow": "Operation Afterglow story checks",
    "rewards_artefact_melter": "Artefact Melter",
    "rewards_convenience": "Carry capacity increases",
    "rewards_supply_medical": "Medical supplies",
    "rewards_supply_maintenance": "Maintenance supplies",
    "rewards_supply_ammunition": "Ammunition",
    "rewards_supply_expedition": "Expedition supplies",
    "rewards_workshop_access": "Workshop action permissions",
    "rewards_recipe_access": "Recipe group permissions",
    "rewards_progressive_tools": "Progressive workshop tools",
    "checks_shops": "First ordinary trader purchases",
    "checks_shop_purchases": "Buy Archipelago shop contracts (100,000 RU total)",
    "checks_faction_standing": "Faction goodwill milestones",
    "checks_maps": "Map arrivals",
    "checks_settlements": "Major settlements",
    "checks_mutant_first_kills": "First mutant kills",
    "checks_faction_first_kills": "First faction kills",
    "checks_artefacts": "Artefact collection",
    "checks_quest_types": "Quest types",
    "checks_gear_upgrades": "Gear upgrades",
    "checks_armour_tiers": "Armour weight tiers",
    "checks_weapon_tiers": "Weapon classes",
    "checks_knife_tiers": "Knife tiers",
    "checks_detector_tiers": "Artefact detector tiers",
    "checks_nvg_tiers": "Night vision generations",
    "checks_kill_milestones": "Kill totals",
    "checks_side_task_milestones": "Side-task totals",
    "checks_story_milestones": "Living Legend story checks",
    "checks_rank_milestones": "Stalker rank",
    "rewards_loot_stashes": "Loot stashes",
    "rewards_progression_stashes": "Psi helmet (uncalibrated)",
    "rewards_quest_keys": "Quest progression keys",
    "rewards_faction_reputation": "Faction goodwill",
    "rewards_stat_levels": "Character skill levels",
    "rewards_zone_keys": "Zone access keys",
    "rewards_starting_gear_unlocks": "Equipment permissions",
}
GOAL_LABELS = (
    "Three-region tour",
    "Calibrated psi protection",
    "Disable Brain Scorcher",
    "Meet Strelok",
    "Finish Living Legend",
    "Visit all five X-Labs",
    "Talk to Sidorovich (quick pilot)",
    "Finish Mortal Sin",
    "Finish all three story chains (Operation Afterglow finale)",
)


def catalogue() -> dict[str, Any]:
    return cast(
        dict[str, Any],
        json.loads(files("gamma_archipelago").joinpath("catalog.json").read_text("utf-8")),
    )


def metadata() -> dict[str, object]:
    data = catalogue()
    help_text = descriptions()
    check_counts = Counter(
        row["category"]
        for row in data["locations"]
        if "quota_group" not in row and not row.get("retired")
    )
    legacy_story_ids = {
        identity for group in data["story_check_groups"] for identity in group["legacy_ids"]
    }
    for arc in ("living_legend", "mortal_sin", "operation_afterglow"):
        key = "checks_story_milestones" if arc == "living_legend" else "checks_" + arc
        check_counts[key] = sum(
            row.get("story_arc") == arc and row["id"] not in legacy_story_ids
            for row in data["locations"]
        )
    check_counts.update({"checks_kill_milestones": 4, "checks_side_task_milestones": 4})
    reward_counts = Counter(row.get("category") for row in data["items"])
    reward_counts["rewards_progression_stashes"] = 1  # One selected psi-device contract.
    reward_counts["rewards_stat_levels"] = 1  # Fresh seeds use one combined reward type.
    return {
        "game": GAME,
        "help": help_text,
        "advanced": advanced_options(),
        "discovery_types": discovery_metadata(data),
        "presets": presets(),
        "checks": [
            dict(key=key, label=LABELS[key], count=check_counts[key], description=help_text[key])
            for key in CHECK_OPTIONS
            if key != "checks_shops"
        ],
        "rewards": [
            dict(key=key, label=LABELS[key], count=reward_counts[key], description=help_text[key])
            for key in REWARD_OPTIONS
        ],
        "gear": list(GEAR_OPTIONS),
        "quantities": list(QUANTITY_OPTIONS),
        "reward_quantities": [
            dict(
                key=key,
                description=help_text[key],
                label={
                    "stat_level_rewards": "Skill reward count",
                    "carry_capacity_rewards": "Carry capacity reward count",
                }.get(key, key.replace("_", " ").capitalize()),
                suggested_max=30 if key == "stat_level_rewards" else 50,
                maximum=EXPANSION_LIMITS[key],
                default=count,
                requires_quantities=key != "carry_capacity_rewards",
                category=None if REWARD_GROUPS[key][0] == "base" else REWARD_GROUPS[key][0],
            )
            for key, count in DEFAULT_COUNTS.items()
        ]
        + [
            dict(
                key="skill_reward_levels",
                description=help_text["skill_reward_levels"],
                label="Levels per skill reward",
                minimum=1,
                suggested_max=10,
                maximum=30,
                default=3,
                category="rewards_stat_levels",
                requires_quantities=False,
            ),
            dict(
                key="carry_capacity_kg",
                description=help_text["carry_capacity_kg"],
                label="Kilograms per carry reward",
                minimum=1,
                suggested_max=20,
                maximum=100,
                default=5,
                category="rewards_convenience",
                requires_quantities=False,
            ),
        ],
        "goals": [dict(value=i, key=key, label=GOAL_LABELS[i]) for i, key in enumerate(GOALS)],
        "assumptions": {
            key: dict(default=default, minimum=minimum, maximum=maximum, description=help_text[key])
            for key, (default, minimum, maximum) in ASSUMPTIONS.items()
        },
        "levels": {row["id"]: row["name"] for row in data["levels"]},
        "quest_types": [
            dict(key=key, label=row["name"].split(": ", 1)[1]) for key, row in QUEST_TYPES.items()
        ],
        "grind_profiles": [dict(value=0, label="Custom", kills=[], tasks=[])]
        + [
            dict(value=i + 1, label=label, kills=list(values[0]), tasks=list(values[1]))
            for i, (label, values) in enumerate(
                zip(("Short", "Standard", "Extended"), GRIND_PROFILES, strict=True)
            )
        ],
    }


def player_document(name: object, values: Mapping[str, object]) -> dict[str, object]:
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_ -]{1,16}", name):
        raise ValueError("Player name: use 1–16 letters, numbers, spaces, underscores or hyphens")
    name = name.strip()
    if not name:
        raise ValueError("Player name cannot be blank")
    if name.casefold() == "archipelago":
        raise ValueError("Player name Archipelago is reserved for the server")
    configuration = build_generation_configuration({**values, "ap_start": 1})
    return {
        "name": name,
        "game": GAME,
        "requires": {"version": "0.6.8"},
        GAME: {
            key: value
            for key, value in configuration.to_values().items()
            if key
            not in {
                "checks_shops",
                "random_starting_unlock",
                "supply_ammo_calibre",
                "artefact_overflow_count",
                "starting_faction",
            }
        },
    }


def preview(
    values: Mapping[str, object],
    assumptions: Mapping[str, object],
    *,
    allow_invalid_budget: bool = False,
) -> dict[str, object]:
    from .artefact_capacity import resolve_capacity

    configuration = resolve_capacity(build_generation_configuration({**values, "ap_start": 1}))
    data = catalogue()
    ids = configured_location_ids(configuration)
    checks = [dict(row) for row in data["locations"] if row["id"] in ids]
    for category, thresholds in (
        ("checks_kill_milestones", configuration.kill_milestones),
        ("checks_side_task_milestones", configuration.side_task_milestones),
    ):
        if category in configuration.checks:
            definition = data["milestones"][category]
            checks.extend(
                dict(
                    id=definition["base_id"] + count,
                    name=definition["name"].format(count=count),
                    category=category,
                    level="Menu",
                    minimum=count,
                )
                for count in thresholds
            )
    item_ids = configured_item_ids(configuration)
    rewards = [dict(row) for row in data["items"] if row["id"] in item_ids]
    validation_error = ""
    try:
        budget = budget_pool(configuration, ids)
    except PoolCapacityError as error:
        if not allow_invalid_budget:
            raise
        budget, validation_error = error.budget, str(error)
    budget_report = budget.report()
    for reward in rewards:
        if (
            reward["name"] in NEUTRALITY_ITEMS
            and configuration.option("settlement_reputation_logic")
            and "checks_settlements" in configuration.checks
        ) or (
            reward.get("effect") == "reputation"
            and configuration.option("playability_logic")
            and bool(
                configuration.checks
                & {
                    "checks_rank_milestones",
                    "checks_faction_standing",
                    "checks_armour_tiers",
                    "checks_weapon_tiers",
                }
            )
        ):
            reward["classification"] = "progression"
    required = len(budget.required)
    counts = Counter(row["category"] for row in checks)
    shop_cost = sum(row.get("price", 0) for row in checks)
    for check in checks:
        arc = check.get("story_arc")
        check["display_category"] = (
            "checks_" + arc if arc in {"mortal_sin", "operation_afterglow"} else check["category"]
        )
    display_counts = Counter(check["display_category"] for check in checks)
    logic_context = explain_checks(configuration, checks, data)
    return {
        "configuration": configuration.to_values(),
        "preview_kind": "settings_only",
        "validation_error": validation_error,
        "pool_budget": budget_report,
        "filler_choices": [
            dict(name=name, weight=weight) for name, weight in filler_candidates(configuration)
        ],
        "opening_permissions": list(opening_permissions(configuration, dict(budget.starting))),
        "resolved_thresholds": {
            "kills": list(configuration.kill_milestones),
            "side_tasks": list(configuration.side_task_milestones),
        },
        "discovery_rosters": {
            group: {
                "qualifying": len(set(roster) - set(configuration.discovery_exclusions)),
                "excluded": sorted(set(roster) & set(configuration.discovery_exclusions)),
            }
            for group, roster in SOURCES.items()
        },
        "digest": configuration.digest,
        "checks": checks,
        "logic_context": logic_context,
        "rewards": rewards,
        "check_counts": dict(counts),
        "check_display_counts": {key: display_counts[key] for key in CHECK_OPTIONS},
        "reward_counts": dict(Counter(row.get("category", "base_supplies") for row in rewards)),
        "network_checks": len(checks),
        "reward_types": len(rewards),
        "required_rewards": required,
        "shop_cost_ru": shop_cost,
        "reward_slots": len(checks),
        "estimates": estimate_playtime(configuration, counts, assumptions),
        "notes": [
            "AP start: Free Stalkers / "
            + (
                STARTS[configuration.option("starting_location")]["name"]
                if configuration.option("starting_location") < len(STARTS)
                else "Random native preset (seed-fixed; preview budgets use Cordon)"
            ),
            "Each check holds one item. Explicit quantity mode guarantees "
            "the requested repeatable copies.",
            "Extra artefacts 41–60 appear only for non-filler capacity, up to the chosen ceiling.",
            "Required progression is budgeted first; fresh tool permissions include a free kit "
            "and keep ordinary looting/crafting available.",
            "Missable exclusions accept filler only. Convenience has a capped useful allocation.",
            "Protected opening reserves reliable Cordon checks for a fresh Loner/Cordon start.",
            "Settings preview only. Actual-seed JSON is optional; placement mode reveals spoilers.",
            "Zone keys use Archipelago fill and can cross players; local/non-local settings apply.",
            "Local goal events do not consume network checks or reward slots.",
            "Generic discovery tails accept filler only; repeated types do not advance checks.",
            "All Stalker Rank checks accept filler only, including Novice; "
            "progression never depends on earning native rank.",
            "Fresh Loner/Cordon saves are the baseline. Expanded engine testing is pending.",
            *(
                [
                    f"Selected AP contracts cost {shop_cost:,} RU total; "
                    "income-grind time is uncalibrated."
                ]
                if shop_cost
                else []
            ),
        ],
    }
