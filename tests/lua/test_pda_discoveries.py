from gamma_archipelago.discovery import QUOTAS, SOURCES

from .test_pda_ui import load_ui, panel_text
from .test_tracker import state_for, view

GROUPS = ("artefact", "faction", "mutant")


def discovery_window(lua, **options):
    module = load_ui(lua)
    state = state_for(
        lua,
        **(
            {
                "checks_artefacts": 1,
                "checks_faction_first_kills": 1,
                "checks_mutant_first_kills": 1,
                "artefact_discovery_count": 2,
                "faction_discovery_count": 2,
                "mutant_discovery_count": 2,
            }
            | options
        ),
    )
    holder = {"view": view(lua, state)}
    lua.globals().gamma_ap_game = lua.table(tracker_view=lambda: holder["view"])
    return module.get_ui(), state, holder


def test_discoveries_tab_is_mutually_exclusive_and_keeps_named_remaining_lists(lua):
    window, state, holder = discovery_window(lua)
    for name in ("discoveries", "progression", "hints", "checks", "discoveries"):
        window.callbacks[name]()
        assert all(page.IsShown(page) == (key == name) for key, page in window.pages.items())
    first = min(SOURCES["faction"].values())
    label = lua.globals().gamma_ap_catalog.discovery_sources[first].name
    assert label in panel_text(window.discovery_faction)
    state.discoveries[first] = True
    holder["view"] = view(lua, state)
    window.refresh(window)
    assert label not in [row.text for row in window.discovery_faction["items"].values()]
    assert "Recorded types: 1 / 13" in panel_text(window.discovery_faction_summary)
    assert "AP checks: 0 / 2" in panel_text(window.discovery_faction_summary)
    assert "Checks left: 2" in panel_text(window.discovery_faction_summary)


def test_quota_completion_stays_separate_from_missing_names_and_empty_types_are_clear(lua):
    window, state, holder = discovery_window(lua)
    for identity in QUOTAS["faction"][:2]:
        state.checks[identity] = True
    for identity in SOURCES["mutant"].values():
        state.discoveries[identity] = True
    holder["view"] = view(lua, state)
    window.refresh(window)
    assert "Recorded types: 0 / 13" in panel_text(window.discovery_faction_summary)
    assert "AP checks: 2 / 2" in panel_text(window.discovery_faction_summary)
    assert "remaining types are optional" in panel_text(window.discovery_faction_summary)
    assert len(window.discovery_faction["items"]) == 13
    assert "All eligible types recorded" in panel_text(window.discovery_mutant)


def test_disabled_older_and_unbound_snapshots_do_not_leave_stale_type_lists(lua):
    window, state, holder = discovery_window(lua, checks_artefacts=0)
    assert "Disabled by this seed" in panel_text(window.discovery_artefact_summary)
    assert not len(window.discovery_artefact["items"])
    holder["view"].discoveries = None
    window.refresh(window)
    assert "Waiting for discovery details" in panel_text(window.discovery_faction_summary)
    assert not len(window.discovery_faction["items"])
    holder["view"] = view(lua, state)
    window.refresh(window)
    window.callbacks["discoveries"]()
    holder["view"].bound = False
    window.refresh(window)
    assert not window.discovery_page.IsShown(window.discovery_page)
    assert not window.buttons.discoveries.IsEnabled(window.buttons.discoveries)
    for group in GROUPS:
        for suffix in ("", "_summary"):
            name = "discovery_" + group + suffix
            assert not len(window[name]["items"]) and window.drawn[name] is None
    holder["view"].bound = True
    window.refresh(window)
    assert len(window.discovery_faction["items"]) == 13


def test_discovery_columns_wrap_cache_preserve_scroll_and_survive_native_collection(lua):
    window, _, holder = discovery_window(lua)
    window.callbacks["discoveries"]()
    panel = window.discovery_artefact
    clears = panel.cleared
    panel.position = 42
    window.refresh(window)
    assert panel.position == 42 and panel.cleared == clears
    holder["view"].discoveries.artefact.remaining[1].name = "A very long artefact name " * 20
    window.refresh(window)
    assert panel.position == 42 and panel.cleared == clears + 1
    first = panel["items"][1]
    assert first.complex and first.width <= panel.width and first.height > panel.height
    for group in GROUPS:
        summary = window["discovery_" + group + "_summary"]
        items = list(summary["items"].values())
        assert all(row.width <= summary.width for row in items)
        assert items[-1].y + items[-1].height <= summary.height
    lua.execute("collectgarbage('collect'); collectgarbage('collect')")
    window.Update(window)
