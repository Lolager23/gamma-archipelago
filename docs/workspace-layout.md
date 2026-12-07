# Source and local workspace layout

Keep source, installable packages, live state and historical evidence distinct.
This layout applies Archipelago's separate world/client responsibilities and
GAMMA's per-add-on `gamedata` layout to this project. It does not adopt another
mod's code or change our pinned dependencies.

## Repository

| Folder | Contents |
|---|---|
| `apworld/gamma/` | AP world, client adapter and AP-hosted game/setup documentation |
| `src/gamma_archipelago/` | Shared Python logic and authoritative `catalog.json` |
| `mod/gamedata/` | Installable GAMMA add-on; native script/XML/texture paths stay stable |
| `probes/gamedata/` | Separately packaged, opt-in diagnostics |
| `web/generator/` | Local web app pages, scripts and styles |
| `tests/` | Python, Lua and browser regressions grouped by their owning component |
| `tools/` | Supported build, verification, bootstrap, deployment and launch commands |
| `docs/` | Contributor policy, player setup and the [documentation index](README.md) |
| `docs/checks/`, `docs/rewards/` | Native check triggers and reward contracts |
| `docs/progression/`, `docs/generator/`, `docs/interfaces/` | Access logic, generator behaviour and presentation/bridge contracts |
| `docs/verification/`, `docs/history/` | Dated acceptance evidence and historical investigations |
| `assets/`, `examples/`, `presets/` | Owned source assets and public example configuration |
| `dist/`, `artifacts/` | Ignored build products and local verification output |

Keep contributor entry points and the packaged `docs/portable-client.md` stable.
Rebase relative links when moving a document. Keep APWorld-hosted documentation
inside `apworld/gamma/docs/`; external project documents do not replace those
package requirements. Generate catalogue copies through `tools/build.py`.
The release preparer collects guides and presets recursively, preserving their
repository-relative paths so the documentation index remains usable in a bundle.

## Local tooling workspace

The tooling root on Owen's machine is `D:/GAMMAAPTools`. Local paths and evidence
remain outside source control; do not reorganise live state as part of source
maintenance.

| Folder | Purpose and retention |
|---|---|
| `Archipelago/` | Pinned upstream reference; never modify for cleanup |
| `python-env/` | Shared development interpreter and pinned dependencies |
| `worktrees/` | Git-managed checkouts; preserve dirty, unmerged or referenced worktrees |
| `local-sessions/` | Session seed archives, server saves, connection settings and runtime; preserve as a unit |
| `deployed/` | Versioned copied source, packages and runtimes for deployment/rollback |
| `deployment/` | Active deployment pointer and supported local launchers |
| `local-addons/` | Private developer panel and its tests; never package into the public mod |
| `housekeeping/<date>/` | Private inventory, movement manifests and cleanup verification |
| `archive/loose-files/<date>/` | Completed loose logs and PR drafts, preserved with original paths and SHA-256 |
| Existing `*-evidence`, `*-runtime` and audit directories | Historical evidence; retain paths until dependencies are reviewed |

Put new task-specific scripts, logs and reports together under a named task
directory. Keep long-lived commands in repository `tools/`; keep credentials,
personal save names and operator-specific scripts private. Do not create new
loose logs or PR drafts at the tooling root.

The separate `D:/GAMMA-AP-Backups` tree retains verified save/profile/configuration
backups. Installed add-ons live in isolated `D:/GAMMAAP/mods`, and the active bridge
remains `D:/AnomalyAP/appdata/archipelago`. These are not cleanup candidates.
`D:/Anomaly` and `D:/GAMMA` remain protected normal-game installations.

## Cleanup procedure

1. Inventory paths, sizes, links, Git changes and running launchers before acting.
2. Preserve sessions, backups, deployment pointers, developer-panel files and any
   path referenced by an active process or supported launcher.
3. For completed loose outputs, record original/destination paths and SHA-256;
   verify an independent archive copy before moving the original. Preserve the
   manifest privately so the old path can be restored.
4. Never remove a worktree just because its branch was merged. Check ignored
   evidence, current Codex work, launchers and external absolute references first.
   Use Git's worktree commands for any separately reviewed retirement.
5. Verify moved contents and unchanged protected paths afterward. Run affected
   source checks and inspect package contents if a packaged path changes.

Archiving improves navigation; it does not necessarily reclaim disk space.
Report measured reclaimed space separately. Removing redundant runtimes or
backups requires a retention decision and review of their consumers.

## References

- [Archipelago 0.6.8 world/client boundaries](https://github.com/ArchipelagoMW/Archipelago/blob/0.6.8/docs/adding%20games.md).
- [APQuest component folders](https://github.com/ArchipelagoMW/Archipelago/tree/0.6.8/worlds/apquest) and [its explicit learning scope](https://github.com/ArchipelagoMW/Archipelago/blob/0.6.8/worlds/apquest/!READ_FIRST!.txt).
- [Stardew Valley's domain folders](https://github.com/ArchipelagoMW/Archipelago/tree/0.6.8/worlds/stardew_valley) and [Factorio's world/data/docs layout](https://github.com/ArchipelagoMW/Archipelago/tree/0.6.8/worlds/factorio).
- [GAMMA's modular add-ons](https://github.com/Grokitach/Stalker_GAMMA/tree/main/G.A.M.M.A/modpack_addons), including [Artefacts Reinvention's native config layout](https://github.com/Grokitach/Stalker_GAMMA/tree/main/G.A.M.M.A/modpack_addons/G.A.M.M.A.%20Artefacts%20Reinvention/gamedata/configs).
- [GAMMA's installation instructions](https://github.com/Grokitach/Stalker_GAMMA/wiki/Installing-GAMMA): its downloads support repair/reinstallation and must not be treated as disposable caches.
