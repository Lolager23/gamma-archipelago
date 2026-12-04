import pytest

from gamma_archipelago.discovery import GROUPS, QUOTAS, SOURCES

from .test_tracker import state_for, view


def discovery_state(lua, group, **options):
    return state_for(
        lua,
        **(
            {
                GROUPS[group]: 1,
                group + "_discovery_mode": 1,
                group + "_discovery_count": 2,
                "discovery_exclusions": [],
            }
            | options
        ),
    )


@pytest.mark.parametrize("group", GROUPS)
def test_remaining_types_are_detached_sorted_and_continue_after_quota_completion(lua, group):
    state = discovery_state(lua, group)
    source_ids = sorted(SOURCES[group].values())
    state.discoveries[source_ids[0]] = True
    state.checks[QUOTAS[group][0]] = True
    module = lua.globals().gamma_ap_discovery
    data = module.remaining(state)[group]
    assert data.enabled and data.generic
    assert (data.recorded_types, data.total_types) == (1, len(source_ids))
    assert (data.completed_checks, data.total_checks) == (1, 2)
    assert source_ids[0] not in {row.id for row in data.remaining.values()}
    names = [row.name for row in data.remaining.values()]
    assert names == sorted(names) and all(":" not in name for name in names)
    data.remaining[1].name = "Changed view only"
    assert module.remaining(state)[group].remaining[1].name == names[0]
    for identity in source_ids[1:3]:
        state.discoveries[identity] = True
    state.checks[QUOTAS[group][1]] = True
    current = module.remaining(state)[group]
    assert current.recorded_types == 3 and current.completed_checks == current.total_checks == 2
    assert len(current.remaining) == len(source_ids) - 3
    saved = lua.globals().gamma_ap_state.copy_state(state)
    assert module.remaining(saved)[group].recorded_types == 3
    assert state.discoveries[source_ids[0]] and state.checks[QUOTAS[group][0]]


@pytest.mark.parametrize("group", GROUPS)
def test_excluded_types_never_appear_as_remaining_or_inflate_recorded_counts(lua, group):
    token, identity = next(iter(SOURCES[group].items()))
    state = discovery_state(lua, group, discovery_exclusions=[token])
    state.discoveries[identity] = True  # Even an inconsistent caller cannot count an excluded type.
    data = lua.globals().gamma_ap_discovery.remaining(state)[group]
    assert data.recorded_types == 0 and data.total_types == len(SOURCES[group]) - 1
    assert identity not in {row.id for row in data.remaining.values()}
    assert len(data.remaining) == data.total_types


@pytest.mark.parametrize("group", GROUPS)
def test_named_mode_respects_selected_checks_and_recovers_older_named_completions(lua, group):
    state = discovery_state(lua, group, **{group + "_discovery_mode": 0})
    omitted, completed = sorted(SOURCES[group].values())[:2]
    state.enabled_checks[omitted] = None
    state.checks[completed] = True
    state.discoveries = None
    data = lua.globals().gamma_ap_discovery.remaining(state)[group]
    assert not data.generic and data.recorded_types == data.completed_checks == 1
    assert data.total_types == data.total_checks == len(SOURCES[group]) - 1
    assert not {omitted, completed} & {row.id for row in data.remaining.values()}
    assert state.discoveries is None


def test_generic_server_confirmations_never_invent_discovered_faction_names(lua):
    state = discovery_state(lua, "faction")
    for identity in QUOTAS["faction"][:2]:
        state.checks[identity] = True
    data = lua.globals().gamma_ap_discovery.remaining(state).faction
    assert data.recorded_types == 0 and data.completed_checks == data.total_checks == 2
    assert len(data.remaining) == len(SOURCES["faction"])


def test_disabled_unconfigured_and_unbound_views_do_not_expose_stale_discoveries(lua):
    state = state_for(lua)
    for configuration in (state.configuration, None):
        state.configuration = configuration
        data = lua.globals().gamma_ap_discovery.remaining(state)
        for group in GROUPS:
            assert not data[group].enabled and not list(data[group].remaining.values())
            assert data[group].recorded_types == data[group].total_checks == 0
    state = discovery_state(lua, "faction")
    state.configuration.expanded = False
    assert not lua.globals().gamma_ap_discovery.remaining(state).faction.enabled
    state.session_key = None
    assert view(lua, state).discoveries is None
    assert view(lua, state_for(lua, pda_tracker=0)).discoveries is None


def test_duplicate_display_labels_have_stable_id_order_and_all_recorded_lists_are_empty(lua):
    state = discovery_state(lua, "faction")
    first, second = sorted(SOURCES["faction"].values())[:2]
    catalog = lua.globals().gamma_ap_catalog
    catalog.discovery_sources[first].name = catalog.discovery_sources[second].name = "Same name"
    data = lua.globals().gamma_ap_discovery.remaining(state).faction
    assert [row.id for row in data.remaining.values() if row.name == "Same name"] == [first, second]
    for identity in SOURCES["faction"].values():
        state.discoveries[identity] = True
    assert not len(lua.globals().gamma_ap_discovery.remaining(state).faction.remaining)


@pytest.mark.parametrize("mode", [0, 1])
def test_default_mutant_roster_omits_the_three_retired_types_in_the_tracker(lua, mode):
    state = state_for(lua, checks_mutant_first_kills=1, mutant_discovery_mode=mode)
    retired = {SOURCES["mutant"]["mutant:" + name] for name in ("borya", "bibliotekar", "rat")}
    for identity in retired:
        state.discoveries[identity] = True
    data = lua.globals().gamma_ap_discovery.remaining(state).mutant
    assert data.total_types == 22
    assert data.total_checks == (18 if mode else 22)
    assert data.recorded_types == 0
    assert not retired & {row.id for row in data.remaining.values()}
