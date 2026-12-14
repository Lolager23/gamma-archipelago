"""Cross-language badge parity against the canonical check manifest and pool budget."""

import json
import subprocess
from collections import Counter
from itertools import product
from pathlib import Path

from gamma_archipelago.configuration import CHECK_OPTIONS, GEAR_OPTIONS, REWARD_OPTIONS, defaults
from gamma_archipelago.presets import presets
from gamma_archipelago.reward_quantities import useful_count
from gamma_archipelago.web_planner import metadata, preview

ROOT = Path(__file__).resolve().parents[2]


def audit_cases():
    named = presets()
    full = named["full_story"] | {"zone_unlock_travel": 0}
    cases = [(f"preset:{name}", values) for name, values in named.items()]
    for key in CHECK_OPTIONS:
        if key == "checks_shops":
            continue  # Retired from fresh generation and absent from the form.
        cases.append((f"check-only:{key}", defaults() | dict.fromkeys(CHECK_OPTIONS, 0) | {key: 1}))
        changes = {key: 0}
        if key == "checks_maps":
            changes["rewards_zone_keys"] = 0
        if key == "checks_settlements":
            changes["rewards_progression_stashes"] = 0
        cases.append((f"check-off:{key}", full | changes))
    for key in REWARD_OPTIONS:
        cases.append((f"reward-only:{key}", defaults() | {key: 1}))
        changes = {key: 0}
        if key == "rewards_starting_gear_unlocks":
            changes |= dict.fromkeys(GEAR_OPTIONS, 0) | {"equipment_class_progression": 0}
        cases.append((f"reward-off:{key}", full | changes))
    cases.extend(mode_cases(full))
    baseline = preview(full, {})["pool_budget"]
    useful = useful_count(Counter(baseline["guaranteed_useful"]))
    extra = baseline["eligible_checks"] - baseline["required_copies"] - useful + 5
    cases.append(("artefact-overflow-five", full | {"medical_packages": 4 + extra}))
    cases.append(
        (
            "artefact-overflow-capped",
            full | {"medical_packages": 4 + extra, "artefact_extra_ceiling": 42},
        )
    )
    return cases


def mode_cases(full):
    cases = []
    for content, first, second, third in product(range(2), repeat=4):
        cases.append(
            (
                f"story:{content}:{first}{second}{third}",
                full
                | {
                    "content_progression": content,
                    "checks_story_milestones": first,
                    "checks_mortal_sin": second,
                    "checks_operation_afterglow": third,
                },
            )
        )
    for key, values in {
        "combined_story_checks": [0, 1],
        "optional_check_policy": [0, 1, 2],
        "reward_quantities": [0, 1],
        "varied_filler": [0, 1],
        "shared_faction_goodwill": [0, 1, 2],
        "extra_faction_goodwill": [0, 7],
        "combined_skill_rewards": [0, 1],
        "stat_level_rewards": [0, 7],
        "skill_reward_levels": [1, 30],
        "carry_capacity_rewards": [0, 12],
        "carry_capacity_kg": [1, 100],
        "progressive_tool_receipts": [0, 1],
        "tool_use_permissions": [0, 1],
        "equipment_class_progression": [0, 1],
        "starting_location": [0, 1, 2, 3],
        "permission_supplies": [0, 1],
        "medical_packages": [0, 12],
        "maintenance_packages": [0, 12],
        "ammunition_packages": [0, 12],
        "expedition_packages": [0, 12],
        "basic_loot_stashes": [0, 12],
        "field_loot_stashes": [0, 12],
        "advanced_loot_stashes": [0, 12],
        "artefact_rewards": [0, 12],
    }.items():
        cases.extend((f"{key}:{value}", full | {key: value}) for value in values)
    for group in ("mutant", "faction", "artefact"):
        for mode, count in product(range(2), (0, 1, 3)):
            cases.append(
                (
                    f"discovery:{group}:{mode}:{count}",
                    full
                    | {
                        f"{group}_discovery_mode": mode,
                        f"{group}_discovery_count": count,
                    },
                )
            )
    for key in ("kill_milestones", "side_task_milestones"):
        for values in ([1], [1, 31, 10000], list(range(1, 21))):
            profile = (
                "kill_grind_profile" if key == "kill_milestones" else "side_task_grind_profile"
            )
            cases.append((f"{key}:{len(values)}", full | {key: values, profile: 0}))
    for key, maximum in (
        ("initial_firearm_class", 4),
        ("initial_outfit_class", 5),
        ("initial_helmet_class", 4),
        ("initial_backpack_class", 5),
    ):
        cases.extend((f"{key}:{value}", full | {key: value}) for value in (0, maximum))
    cases.append(
        (
            "all-quest-types-excluded",
            full
            | {
                "quest_type_exclusions": [row["key"] for row in metadata()["quest_types"]],
            },
        )
    )
    cases.append(
        (
            "discovery-exclusions",
            full
            | {
                "discovery_exclusions": ["mutant:dog", "faction:bandit", "artefact:af_medusa"],
            },
        )
    )
    cases.append(
        (
            "filler-tails",
            full | {"mutant_discovery_mode": 1, "mutant_filler_tail": 3, "artefact_filler_tail": 5},
        )
    )
    return cases


def expected_checks(result):
    counts = Counter(row.get("display_category", row["category"]) for row in result["checks"])
    options = result["configuration"]
    if options["content_progression"] == 0 and options["checks_story_milestones"]:
        # The old combined switch includes all native story-chain locations.
        for key in ("checks_story_milestones", "checks_mortal_sin", "checks_operation_afterglow"):
            counts.pop(key, None)
        counts["checks_story_milestones"] = sum(
            row["category"] == "checks_story_milestones" for row in result["checks"]
        )
    return counts


def badge_results(data, cases):
    module = (ROOT / "web/generator/form_state.js").as_uri()
    program = (
        'import {readFileSync} from "node:fs";'
        f"import {{categoryBadge}} from {json.dumps(module)};"
        'const {metadata,cases}=JSON.parse(readFileSync(0,"utf8"));'
        "const definitions=[...metadata.checks,...metadata.rewards];"
        "const rows=cases.map(({result})=>Object.fromEntries(definitions.map(definition=>"
        "[definition.key,categoryBadge(definition,metadata,result.configuration,result)])));"
        "process.stdout.write(JSON.stringify(rows));"
    )
    completed = subprocess.run(
        ["node", "--input-type=module", "-e", program],
        input=json.dumps({"metadata": data, "cases": cases}),
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
        timeout=30,
    )
    return json.loads(completed.stdout)


def compact_preview(name, values):
    try:
        result = preview(values, {}, allow_invalid_budget=True)
    except ValueError as error:
        raise AssertionError(f"Invalid audit case {name}: {error}") from error
    return {
        "name": name,
        "result": {
            **result,
            "logic_context": {},
            "checks": [
                {key: row[key] for key in ("id", "name", "category", "display_category")}
                for row in result["checks"]
            ],
            "rewards": [
                {key: row[key] for key in ("name", "category") if key in row}
                for row in result["rewards"]
            ],
        },
    }


def test_every_check_and_reward_badge_matches_the_configured_manifest_and_reserved_pool():
    data = metadata()
    cases = [compact_preview(name, values) for name, values in audit_cases()]
    actual = badge_results(data, cases)
    enabled_seen, disabled_seen = set(), set()
    for case, badges in zip(cases, actual, strict=True):
        name, result = case["name"], case["result"]
        check_counts = expected_checks(result)
        plan = result["pool_budget"]
        reserved = Counter(plan["required_progression"]) + Counter(plan["guaranteed_useful"])
        categories = {row["name"]: row.get("category") for row in result["rewards"]}
        reward_counts = Counter()
        for item, copies in reserved.items():
            reward_counts[categories[item]] += copies
        assert sum(check_counts.values()) == result["network_checks"], name
        for definition in data["checks"] + data["rewards"]:
            key = definition["key"]
            (enabled_seen if result["configuration"][key] else disabled_seen).add(key)
            counts = check_counts if key.startswith("checks_") else reward_counts
            assert badges[key]["count"] == counts[key], (name, key, badges[key], counts[key])
            if result["configuration"][key]:
                unit = "check" if counts[key] == 1 else "checks"
                assert badges[key]["unit"] == (unit if key.startswith("checks_") else "reserved")
            else:
                assert badges[key]["value"] == "Off", (name, key)
        assert (
            sum(badges[row["key"]]["count"] for row in data["checks"]) == result["network_checks"]
        ), name
        # Basic Toolkits are always-on base supplies, outside toggleable cards.
        assert sum(badges[row["key"]]["count"] for row in data["rewards"]) + reward_counts[
            None
        ] == sum(reserved.values()), name
    keys = {row["key"] for row in data["checks"] + data["rewards"]}
    assert enabled_seen == keys and disabled_seen == keys
