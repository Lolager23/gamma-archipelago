"""Configurable carry copies/effects retain the original reward identity and wire defaults."""

from collections import Counter

import pytest

from gamma_archipelago.configuration import (
    ConfigurationError,
    build_configuration,
    defaults,
    encode_configuration,
)
from gamma_archipelago.content_progression import archived_item_ids, configured_item_ids
from gamma_archipelago.discovery import configured_location_ids
from gamma_archipelago.pool_budget import PoolCapacityError, budget_pool
from gamma_archipelago.presets import presets
from gamma_archipelago.reward_quantities import carry_reward_name, requested, useful_count
from gamma_archipelago.settings_ui import advanced_options
from gamma_archipelago.web_planner import metadata, player_document, preview


def config(**values):
    return build_configuration(defaults() | {"rewards_convenience": 1} | values)


@pytest.mark.parametrize(
    "key,values",
    [
        ("carry_capacity_rewards", [-1, 4001, True, None, 1.5, "3"]),
        ("carry_capacity_kg", [0, -1, 101, True, None, 1.5, "5"]),
    ],
)
def test_carry_limits_reject_invalid_configuration(key, values):
    for value in values:
        with pytest.raises(ConfigurationError, match=key):
            config(**{key: value})


def test_default_digest_wire_and_reward_identity_preserve_old_carry_contract():
    full = config()
    legacy = full.to_values()
    legacy.pop("carry_capacity_rewards")
    legacy.pop("carry_capacity_kg")
    assert build_configuration(legacy).digest == full.digest
    assert "option|carry_capacity_" not in encode_configuration("a" * 64, full)
    assert carry_reward_name(full) == "Carry Capacity +5 kg"
    assert 28051911 in configured_item_ids(full)
    assert 28051912 not in configured_item_ids(full)
    assert 28051912 not in archived_item_ids(full)
    for key, value in (("carry_capacity_rewards", 0), ("carry_capacity_kg", 7)):
        changed = config(**{key: value})
        assert changed.digest != full.digest
        assert f"option|{key}|{value}" in encode_configuration("a" * 64, changed)


@pytest.mark.parametrize("count,amount", [(0, 1), (1, 5), (7, 2), (12, 100)])
def test_exact_copy_budget_and_export_use_configured_amount(count, amount):
    configuration = config(carry_capacity_rewards=count, carry_capacity_kg=amount)
    name = carry_reward_name(configuration)
    assert requested(configuration)[name] == count
    assert (
        28051912 in configured_item_ids(configuration)
        if amount != 5
        else 28051911 in configured_item_ids(configuration)
    )
    plan = budget_pool(configuration, configured_location_ids(configuration))
    assert Counter(plan.convenience)[name] == count
    assert name in plan.report()["guaranteed_useful"] or count == 0
    result = preview(configuration.to_values(), {})
    assert result["pool_budget"]["guaranteed_useful"].get(name, 0) == count
    document = player_document("CarryTest", configuration.to_values())["S.T.A.L.K.E.R. GAMMA"]
    assert document["carry_capacity_rewards"] == count and document["carry_capacity_kg"] == amount


def test_carry_count_accounts_for_gifts_depletion_disabled_and_reliable_capacity():
    configuration = config(carry_capacity_rewards=7, carry_capacity_kg=2)
    name = carry_reward_name(configuration)
    ids = configured_location_ids(configuration)
    plan = budget_pool(configuration, ids, starting={name: 2})
    assert Counter(plan.convenience)[name] == 5
    depleted = budget_pool(configuration, ids, starting={name: 2}, from_pool={name: 2})
    assert Counter(depleted.convenience)[name] == 7
    assert not requested(config(rewards_convenience=0))
    crowded = config(carry_capacity_rewards=34)
    with pytest.raises(PoolCapacityError, match="Remove at least"):
        budget_pool(crowded, configured_location_ids(crowded))
    weighted = config(reward_quantities=0, carry_capacity_rewards=7, carry_capacity_kg=2)
    assert Counter(budget_pool(weighted, ids).convenience)[name] == 7
    assert not budget_pool(config(reward_quantities=0, carry_capacity_rewards=0), ids).convenience


def test_carry_controls_are_owned_by_the_reward_card_with_independent_amount():
    controls = {row["key"]: row for row in metadata()["reward_quantities"]}
    count, amount = controls["carry_capacity_rewards"], controls["carry_capacity_kg"]
    assert count["category"] == amount["category"] == "rewards_convenience"
    assert count["default"] == 3 and count["maximum"] == 4000
    assert count["requires_quantities"] is False
    assert amount["default"] == 5 and amount["minimum"] == 1
    assert amount["requires_quantities"] is False and amount["maximum"] == 100
    assert not {"carry_capacity_rewards", "carry_capacity_kg"} & {
        row["key"] for row in advanced_options()
    }


def test_requested_carry_copies_drive_conditional_artefact_capacity():
    values = presets()["full_story"] | {"carry_capacity_kg": 2}
    baseline = preview(values, {})["pool_budget"]
    spare = (
        baseline["eligible_checks"]
        - baseline["required_copies"]
        - useful_count(Counter(baseline["guaranteed_useful"]))
    )
    count = 3 + spare + 5
    result = preview(values | {"carry_capacity_rewards": count}, {})
    assert result["configuration"]["artefact_overflow_count"] == 5
    assert result["pool_budget"]["guaranteed_useful"]["Carry Capacity Increase"] == count
