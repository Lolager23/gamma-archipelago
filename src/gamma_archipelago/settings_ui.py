"""Explicit labels for bounded APWorld settings in the local workbench."""

from .expansion_settings import EXPANSION_LIMITS
from .generator_help import descriptions
from .reward_quantities import DEFAULT_COUNTS

CHOICES = {
    "kill_grind_profile": ["Custom", "Short", "Standard", "Extended"],
    "side_task_grind_profile": ["Custom", "Short", "Standard", "Extended"],
    "combined_skill_rewards": ["One named skill per reward", "All four skills per reward"],
    "combined_story_checks": ["Two Barkeep/Aslan story checks", "One Barkeep-or-Aslan story check"],
    "shared_faction_goodwill": [
        "Separate goodwill rewards for each faction",
        "Twelve allied-faction goodwill rewards",
    ],
    "varied_filler": ["Bandage and medkit filler", "Varied enabled supplies and stashes"],
    "randomized_stash_loot": ["Fixed stash contents", "Varied tier/calibre stash contents"],
    "progressive_sphere_pacing": [
        "Unrestricted progressive placement",
        "One tier per raw AP sphere",
    ],
    "regional_progression": [
        "All-zone activity requirements",
        "Regional diversity and story readiness",
    ],
    "equipment_class_progression": [
        "Whole-category equipment permissions",
        "Progressive equipment classes",
    ],
    "progressive_tool_receipts": ["Named tool-tier rewards", "Generic Basic-to-Expert receipts"],
    "initial_firearm_class": ["None", "Class A", "Class B", "Class C", "Class D"],
    "initial_outfit_class": [
        "None",
        "Novice",
        "Light",
        "Medium / Scientific",
        "Heavy",
        "Exoskeleton",
    ],
    "initial_helmet_class": ["None", "Novice / Light", "Medium", "Heavy", "Exoskeleton"],
    "initial_backpack_class": ["None", "Basic", "Small", "Small Military", "Military", "Tourist"],
    "quest_zone_logic": [
        "Zone keys without native quest gates",
        "Native quest and northern psi restrictions",
    ],
    "tool_use_permissions": [
        "Physical tool rewards without AP use locks",
        "Tool-use permissions and free kits",
    ],
    "reward_quantities": ["Weighted optional reward pool", "Explicit repeatable reward quantities"],
    "content_progression": [
        "Combined story and untiered artefact checks",
        "Tiered artefacts, tools and split story arcs",
    ],
    "infinite_stamina": ["Normal stamina", "Infinite stamina"],
    "playability_logic": [
        "No practical equipment or early-delivery protection",
        "Practical progression and early equipment",
    ],
    "settlement_reputation_logic": [
        "No AP reputation requirement for settlements",
        "Neutrality for AP placement only",
    ],
    "starting_location": [
        "Rookie Village",
        "Clear Sky Base",
        "Rostok lodging house",
        "Random location",
    ],
    "scouting_mode": ["Disabled", "Local rewards", "Shared AP location hints"],
    "reward_previews": ["Hidden", "Show next milestone reward"],
    "mutant_discovery_mode": ["Per type", "First N distinct types"],
    "faction_discovery_mode": ["Per faction", "First N distinct factions"],
    "artefact_discovery_mode": ["Per type", "First N distinct types"],
    "optional_check_policy": [
        "Exclude progression/useful rewards",
        "Omit fragile checks",
        "Allow progression",
    ],
    "permission_supplies": ["Permissions only", "Permission plus supplies"],
    "opening_policy": ["No additional opening reservations", "Protect local Cordon opening"],
    "access_pacing": ["Archipelago randomized access", "Prefer an early hub key"],
    "combat_logic": [
        "Any weapon permission",
        "Firearm permission",
        "Firearm, outfit and helmet permissions",
    ],
    "grind_profile": ["Custom thresholds", "Short", "Standard", "Extended"],
    "generation_preview": ["No seed report", "Seed summary", "Seed report with placement spoilers"],
    "pda_tracker": ["Disabled", "PDA tracker enabled"],
}


LABELS = {
    "stash_cash_rubles": "Cash per AP stash (RU)",
    "weapon_check_condition": "Weapon condition (%)",
    "armour_check_condition": "Armour / helmet condition (%)",
    "pda_tracker": "PDA tracker",
    "equipment_check_condition": "Equipment check condition (%)",
    "equipment_class_progression": "Equipment permission system",
    "content_progression": "Story and artefact progression rules",
    "shared_faction_goodwill": "Goodwill reward recipients",
    "combined_skill_rewards": "Skill reward recipients",
    "regional_progression": "Regional activity requirements",
    "playability_logic": "Practical progression requirements",
}


def advanced_options() -> list[dict[str, object]]:
    help_text = descriptions()
    return [
        {
            "key": key,
            "description": help_text[key],
            "label": LABELS.get(key, key.replace("_", " ").capitalize()),
            "maximum": 100
            if key in {"weapon_check_condition", "armour_check_condition"}
            else 3
            if key in {"kill_grind_profile", "side_task_grind_profile"}
            else maximum,
            "choices": CHOICES.get(key),
            "choice_values": [0, 2] if key == "shared_faction_goodwill" else None,
        }
        for key, maximum in {"pda_tracker": 1, **EXPANSION_LIMITS}.items()
        if key
        not in {
            "ap_start",
            "grind_profile",
            "equipment_check_condition",
            "shop_contract_revision",
            "psi_helmet_revision",
            "quest_type_roster",
            "artefact_overflow_count",
            "supply_ammo_calibre",
            "skill_reward_levels",
            "carry_capacity_kg",
            "random_starting_unlock",
            "starting_faction",
            *DEFAULT_COUNTS,
        }
    ]
