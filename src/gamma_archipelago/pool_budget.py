"""Budget required permissions before useful rewards or filler, including starting items."""

import json
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass
from importlib.resources import files

from .activity_requirements import unreliable_check_ids
from .catalog import MAX_ITEMS
from .configuration import SeedConfiguration
from .content_progression import configured_item_ids, required_copy
from .content_progression import protected as content_protected
from .discovery import configured_location_ids, protected_tail_ids
from .goodwill import shared, shared_name
from .opening import opening_checks, opening_permissions
from .playability import fragile_ids
from .playability import protected as practical_protected
from .reward_quantities import carry_reward_name, requested, useful_count
from .settlement_access import protected_settlements, required_reputation
from .starting import starting_level

_catalog = json.loads(files("gamma_archipelago").joinpath("catalog.json").read_text("utf-8"))
_items = {row["name"]: row for row in _catalog["items"]}
CARRY = "Carry Capacity +5 kg"


class PoolCapacityError(ValueError):
    """A calculable budget that cannot be filled without violating check safety."""

    def __init__(self, message: str, budget: "PoolBudget") -> None:
        super().__init__(message)
        self.budget = budget


@dataclass(frozen=True)
class PoolBudget:
    required: tuple[str, ...]
    convenience: tuple[str, ...]
    filler_slots: int
    network_checks: int
    eligible_checks: int
    starting: tuple[tuple[str, int], ...]
    from_pool: tuple[tuple[str, int], ...]

    def report(self) -> dict[str, object]:
        return {
            "required_progression": dict(Counter(self.required)),
            "required_copies": len(self.required),
            "remaining_progression_copies": len(self.required)
            - sum(count for name, count in self.from_pool if name in self.required),
            "guaranteed_useful": dict(Counter(self.convenience)),
            "filler_slots": self.filler_slots,
            "network_checks": self.network_checks,
            "eligible_checks": self.eligible_checks,
            "starting_items": dict(self.starting),
            "starting_from_pool": dict(self.from_pool),
            "filler_only_checks": self.network_checks - self.eligible_checks,
            "useful_requested": useful_count(
                Counter(self.required + self.convenience) - Counter(dict(self.from_pool))
            ),
            "useful_shortfall": max(
                0,
                useful_count(
                    Counter(self.required + self.convenience) - Counter(dict(self.from_pool))
                )
                - self.eligible_checks,
            ),
            "total_shortfall": max(0, -self.filler_slots),
        }


def _counts(values: Mapping[str, int], enabled: frozenset[int]) -> Counter[str]:
    result: Counter[str] = Counter()
    for name, count in values.items():
        if name not in _items or _items[name]["id"] not in enabled:
            raise ValueError("Starting items must belong to the enabled reward manifest")
        if type(count) is not int or not 0 <= count <= MAX_ITEMS:
            raise ValueError("Starting item counts must be bounded nonnegative integers")
        if count:
            result[name] = count
    return result


def required_counts(
    configuration: SeedConfiguration, check_ids: frozenset[int], gifts: Mapping[str, int]
) -> Counter[str]:
    enabled = configured_item_ids(configuration)
    required: Counter[str] = Counter()
    for name, row in _items.items():
        if row["id"] in enabled and row["classification"] == "progression":
            if row.get("category") == "rewards_zone_keys" and row.get("level") == starting_level(
                configuration
            ):
                continue  # The chosen starting zone is always accessible.
            required[name] = max(0, required_copy(configuration, row) - gifts.get(name, 0))
    if shared(configuration):
        name = shared_name(configuration)
        required[name] = max(0, 12 - gifts.get(name, 0))
    for name, count in required_reputation(configuration, check_ids).items():
        required[name] = max(required[name], max(0, count - gifts.get(name, 0)))
    if shared(configuration):
        return required
    if (
        configuration.option("playability_logic")
        and "rewards_faction_reputation" in configuration.rewards
        and configuration.checks & {"checks_rank_milestones", "checks_faction_standing"}
    ):
        required["Faction Goodwill: stalker"] = max(
            0, 12 - gifts.get("Faction Goodwill: stalker", 0)
        )
    elif (
        configuration.option("playability_logic")
        and "rewards_faction_reputation" in configuration.rewards
        and configuration.checks & {"checks_armour_tiers", "checks_weapon_tiers"}
    ):
        required["Faction Goodwill: stalker"] = max(
            0, 8 - gifts.get("Faction Goodwill: stalker", 0)
        )
    return required


def protected_checks(
    configuration: SeedConfiguration, check_ids: frozenset[int], excluded: frozenset[int]
) -> frozenset[int]:
    if configuration.option("optional_check_policy") == 0:
        excluded = excluded | (fragile_ids(configuration) & check_ids)
    excluded = (
        excluded
        | protected_tail_ids(configuration, check_ids)
        | (unreliable_check_ids(configuration) & check_ids)
        | (protected_settlements(configuration) & check_ids)
        | (practical_protected(configuration) & check_ids)
        | (content_protected(configuration) & check_ids)
    )
    return excluded


def budget_pool(
    configuration: SeedConfiguration,
    check_ids: frozenset[int],
    excluded: frozenset[int] = frozenset(),
    starting: Mapping[str, int] | None = None,
    from_pool: Mapping[str, int] | None = None,
) -> PoolBudget:
    if (
        not check_ids
        or not check_ids <= configured_location_ids(configuration)
        or not excluded <= check_ids
    ):
        raise ValueError("Pool checks must be a nonempty subset of this seed's enabled manifest")
    enabled = configured_item_ids(configuration)
    collected = _counts(starting or {}, enabled)
    depleted = _counts(from_pool or {}, enabled)
    if any(count > collected[name] for name, count in depleted.items()):
        raise ValueError("Starting-from-pool items must already be precollected by Archipelago")
    if len(check_ids) + collected.total() > MAX_ITEMS:
        raise ValueError("Generated and starting item history exceeds the supported receipt limit")
    gifts = collected - depleted
    required = required_counts(configuration, check_ids, gifts)
    excluded = protected_checks(configuration, check_ids, excluded)
    slots, eligible = len(check_ids), len(check_ids - excluded)
    remaining_required = sum(max(0, count - depleted[name]) for name, count in required.items())
    if required.total() > slots or remaining_required > eligible:
        raise ValueError(
            "The selected check pool cannot hold required progression rewards in reliable checks"
        )
    convenience = 0
    carry = carry_reward_name(configuration)
    if "rewards_convenience" in configuration.rewards and not configuration.option(
        "reward_quantities"
    ):
        convenience = min(
            max(0, configuration.option("carry_capacity_rewards") - gifts[carry]),
            slots - required.total(),
            eligible - remaining_required + depleted[carry],
        )
        if (
            convenience == 0
            and configuration.option("carry_capacity_rewards")
            and not collected[carry]
        ):
            raise ValueError("Convenience rewards need a reliable check after required progression")
    extras = requested(configuration) - (gifts - required_counts(configuration, check_ids, {}))
    guaranteed = required + Counter({carry: convenience}) + extras
    if any(count > guaranteed[name] for name, count in depleted.items()):
        raise ValueError("Starting-from-pool requests must fit guaranteed permission/carry copies")
    extra_slots = extras.total()
    total_useful = useful_count(required + extras + Counter({carry: convenience}) - depleted)
    budget = PoolBudget(
        tuple(required.elements()),
        (carry,) * convenience + tuple(extras.elements()),
        slots - required.total() - convenience - extra_slots,
        slots,
        eligible,
        tuple(sorted(collected.items())),
        tuple(sorted(depleted.items())),
    )
    if required.total() + convenience + extra_slots > slots or total_useful > eligible:
        excess = max(total_useful - eligible, -budget.filler_slots)
        noun = "copy" if excess == 1 else "copies"
        raise PoolCapacityError(
            f"Guaranteed rewards need {slots - budget.filler_slots} of {slots} slots. "
            f"Progression/useful rewards need {total_useful} reliable checks; "
            f"only {eligible} are available "
            f"({slots - eligible} of {slots} checks accept filler only). "
            f"Remove at least {excess} guaranteed {noun} "
            "or enable more reliable checks.",
            budget,
        )
    zone_remaining = any(
        row.get("category") == "rewards_zone_keys" and required[name] > depleted[name]
        for name, row in _items.items()
    )
    critical = opening_permissions(configuration, collected)
    if len(critical) > len(
        opening_checks(check_ids, excluded, zone_remaining, starting_level(configuration))
    ):
        raise ValueError(
            "Protected opening needs more reliable Cordon checks: enable settlements, "
            "relax locked starting gear, or select the legacy/challenge opening"
        )
    return budget
