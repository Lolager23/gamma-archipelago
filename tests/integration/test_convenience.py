import pytest
from Fill import distribute_items_restrictive
from Options import OptionError
from test.general import setup_multiworld
from test_generation_matrix import assert_seed
from worlds.gamma import GammaWorld

from gamma_archipelago.configuration import build_configuration, defaults


def test_convenience_has_at_most_three_useful_copies_and_fits_one_reliable_check():
    for count in (1, 2, 3, 5):
        world = setup_multiworld(
            GammaWorld,
            options=dict(
                rewards_convenience=1,
                reward_quantities=0,
                checks_maps=0,
                checks_kill_milestones=1,
                kill_milestones=list(range(1, count + 1)),
            ),
        )
        assert sum(item.name == "Carry Capacity +5 kg" for item in world.itempool) == min(3, count)
        distribute_items_restrictive(world)
        assert world.can_beat_game()
    with pytest.raises(OptionError, match="Enable at least one check"):
        setup_multiworld(
            GammaWorld, options=dict(rewards_convenience=1, checks_maps=0, checks_shops=1)
        )
    legacy = defaults()
    legacy.pop("rewards_convenience")
    assert build_configuration(legacy).digest == build_configuration(defaults()).digest


@pytest.mark.parametrize("count,amount", [(0, 1), (1, 5), (7, 2), (12, 100)])
def test_configured_carry_rewards_generate_exact_copies_with_matching_identity(count, amount):
    world = setup_multiworld(
        GammaWorld,
        options=dict(
            rewards_convenience=1,
            carry_capacity_rewards=count,
            carry_capacity_kg=amount,
        ),
    )
    name = "Carry Capacity +5 kg" if amount == 5 else "Carry Capacity Increase"
    assert sum(item.name == name for item in world.itempool) == count
    assert len(world.itempool) == len([row for row in world.get_locations() if row.address])
    distribute_items_restrictive(world)
    assert world.can_beat_game()


def test_maps_only_cannot_silently_drop_two_guaranteed_carry_rewards():
    options = dict(rewards_convenience=1, rewards_zone_keys=1)
    with pytest.raises(OptionError, match="Guaranteed rewards need 35 of 33 slots"):
        setup_multiworld(GammaWorld, options=options)


@pytest.mark.generation
@pytest.mark.parametrize(
    "settings,expected",
    [
        (dict(reward_quantities=0), 1),
        (dict(carry_capacity_rewards=1), 1),
        (dict(checks_settlements=1), 3),
    ],
)
def test_convenience_and_progression_share_a_bounded_pool(settings, expected):
    # 32 keys leave one map slot. Extra checks allow all three guaranteed copies.
    options = dict(rewards_convenience=1, rewards_zone_keys=1, **settings)
    world = setup_multiworld(GammaWorld, options=options)
    assert sum(item.name == "Carry Capacity +5 kg" for item in world.itempool) == expected
    for seed in range(50):
        assert_seed(options, seed)
