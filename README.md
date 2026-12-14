# GAMMA Archipelago

Experimental **0.2.0b1 prerelease** for S.T.A.L.K.E.R. Anomaly with G.A.M.M.A.
The GitHub release tag is `v0.2.0-beta.1`; see the
[release and upgrade guide](docs/releases/v0.2.0-beta.1.md).
The thirty core increments and local generator have been individually reviewed
and merged. The [merge audit](docs/history/merge-review-record.md) records fixes and checks.
Engine acceptance
belongs to Owen after each merge; this is not an accepted or publicly released v1.

| Feature | Implemented scope |
|---|---|
| Checks | 22 selectable categories, including maps, settlements, distinct discoveries, equipment, story, weather and buyable AP contracts; ordinary trader-purchase checks are retired |
| Rewards | 19 categories, including supplies, stashes, permissions, keys, goodwill and configurable combined skill rewards |
| Starts | Normal, absent or AP-locked gear; supply percentages and No Starting Weapons |
| Goals | Calibrated psi protection, Brain Scorcher, Meet Strelok, Living Legend, all five labs, and the development three-region tour |
| PDA/MCM | Named transfers, no-PDA queues, toolkit test and optional previewed unlock travel |
| Recovery | Seed/slot binding, ordered receipts, durable checks, notice recovery and malformed-save refusal |

See the [implementation/PR index](docs/implementation-status.md),
[presets](docs/progression/configuration-and-balance.md), and
[remaining engine acceptance](docs/verification/multiworld-acceptance.md).
The current Full Story preset has 255 network checks. Local progression events are separate.

## Seed workbench

Choose **Archipelago** for server play or **[Standalone](docs/standalone.md)**
to play solo with a local save. Both use the same placement logic. For solo
play install the generated seed ZIP as a separate MO2 mod alongside the matching
GAMMA Archipelago game mod. Disable the seed mod before returning to multiplayer.

The [local generator web app](docs/generator/generator-web-app.md) provides preset/category
controls, exact check and reward catalogues, adjustable playtime estimates, player
YAML downloads and real seed ZIP generation. Run `python tools/run_generator_web.py`
after preparing its separate runtime as documented, then open
`http://127.0.0.1:38290`. It does not launch the game or deploy the mod.
The [generator feature audit](docs/generator/generator-feature-audit.md) traces every setting
to its consumer and distinguishes active, conditional, fixed and retired controls.

## Development and acceptance

The normal multiplayer installations `D:/Anomaly` and `D:/GAMMA` are protected.
The isolated pair is `D:/AnomalyAP` and `D:/GAMMAAP`; the desktop **GAMMA AP DEV**
shortcut opens that folder. **Launch through its Mod Organizer**, so enabled mods
load. Verification tools never launch the game.

After merging a step, close the game, follow the full appdata/profile backup
procedure, and deploy copies from that exact source revision:

```text
python tools/deploy_mod.py --component pilot
```

Follow the [development guide](docs/development-guide.md) and
[environment/restore policy](docs/development-environment.md). Keep world, client
and add-on revisions together. The [portable companion guide](docs/portable-client.md)
covers packaged installation. Source bootstrap creates a loose development world;
do not install a second archived copy into that same runtime.

## Verification and candidate packaging

Python 3.12 and Archipelago 0.6.8 are the tested tooling baseline:

```text
python tools/verify.py --ap-source <pinned-upstream-checkout> --ap-root <separate-runtime>
```

Normal verification runs affected component regressions and coverage gates, with
lint, formatting and applicable typing/package checks. Use `tools/verify.py --full`
for GitHub releases and exhaustive seed sweeps. Server game snapshots are
synthetic; these tests do not replace a GAMMA playthrough.

From a clean committed checkout:

```text
python tools/prepare_release.py
```

This creates a local candidate, source/file manifest and checksums. It never
merges, tags or publishes. See [v1 preparation](docs/verification/version-one-release.md) for
remaining acceptance, review and owner licence decisions.

## Documents

Use the [documentation index](docs/README.md) to browse checks, rewards,
progression, generator controls, interfaces and verification. Earlier pilot and
merge records are grouped under [history](docs/README.md#historical-investigations-and-merge-records).

- [Agent instructions](AGENTS.md), [architecture](docs/architecture.md), [coding standard](docs/coding-standard.md) and [Git workflow](docs/git-workflow.md).
- [Workspace layout](docs/workspace-layout.md), [testing policy](docs/testing-policy.md) and [primary resources](docs/resources.md).
- [Change log](CHANGELOG.md), [licence review](docs/licence-review.md) and [notice](NOTICE.md).

Anomaly/GAMMA game files, assets, credentials and personal saves are not distributed. Install
Anomaly/GAMMA through official instructions. No affiliation with their owners or
Archipelago is implied. In-world multiplayer and exploratory stretch goals remain
separate future work.

[Optional AP shop contracts](docs/rewards/shop-purchases.md) add twelve named checks bought
with game money at Sidorovich, Barman, Sakharov and Beard. Enable `checks_shop_purchases` for a new seed.
The official Archipelago icon carries its separate CC BY-NC 4.0 attribution in
the mod package. Owned code and documentation are [MIT licensed](LICENSE.txt);
the icon retains its own noncommercial terms described in [NOTICE.md](NOTICE.md).
