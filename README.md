# GAMMA Archipelago

A randomiser for **S.T.A.L.K.E.R. Anomaly with G.A.M.M.A.** Explore the Zone,
complete tasks and collect artefacts to earn shuffled rewards. A first visit to
a settlement might unlock your next region or send a friend a supply package.

**Standalone is available on `main`.** The published
[v0.2.0-beta.1 prerelease](https://github.com/Lolager23/gamma-archipelago/releases/tag/v0.2.0-beta.1)
predates standalone support. For solo play, [build from source](#build-and-open-the-generator)
or use a matching game mod and seed from someone who has done so. For an existing
server campaign, keep its matching versions and follow the [upgrade guide](docs/releases/v0.2.0-beta.1.md).

## Choose how to play

Both modes use Archipelago's placement rules. In a multiworld, everyone plays
their own game and can find rewards for other players, including players in
other supported games. Each GAMMA player has their own character and world.

| | [Standalone · Solo](#standalone) | [Archipelago · Server](#archipelago) |
|---|---|---|
| During play | GAMMA alone | GAMMA, a companion per GAMMA player and one shared AP server |
| Enable in Mod Organizer 2 (MO2) | Game mod and exactly one standalone seed mod | Game mod only, with every standalone seed disabled |
| Generator output | Seed mod ZIP | Server ZIP for one player or player YAML for a multiworld |
| Progress | Stored in your game save | Server tracks checks and rewards. Your save tracks deliveries and inventory. |
| PDA | Free local item hints | Room chat, commands and hints at the server's cost |

**Before either mode**, close the game and back up the full Anomaly `appdata`
folder and MO2 profiles and settings. Use a separate installation with its own
appdata. A new MO2 profile alone may share saves. Install
`gamma-archipelago-mo2.zip` as a mod in that profile and enable it.
Always launch GAMMA through that MO2 instance. Start a fresh character for a new seed.

## Standalone

1. In the [seed workbench](#build-and-open-the-generator), choose a preset and
   click **Apply selected preset**. Set your player name, seed number and options.
   Under **Your expedition**, select **Standalone · Solo** and click
   **Generate standalone mod ZIP**. If you already have the ZIP, skip to step 2.
2. Install `GAMMA-Standalone-<seed>.zip` in MO2 as a **second mod** alongside
   the game mod. Give it a distinctive name and disable any other seed mods.
3. Launch through MO2. In the Archipelago Mod Configuration Menu (MCM), choose
   **Show Archipelago connection status** and look for **Standalone**.
   You can close the generator. No Python, companion, server or internet
   connection is needed while playing.

Keep that exact seed ZIP with your saves. Loading an older save also rolls
back checks, rewards and hints. If you see a seed mismatch, exit without
saving and restore the matching seed mod. [Standalone setup and recovery](docs/standalone.md)

## Archipelago

**Archipelago · Server** is the generator default. Disable every standalone
seed mod before starting a server game, even when playing alone.

### Generate and host

- **One player** — Choose **Generate seed ZIP**. Give the ZIP to the AP server.
  Keep the spoiler file private if you want to discover the placements yourself.
- **Two or more players** — Each GAMMA player chooses a unique slot name and
  clicks **Download player YAML**. The host generates **one multiworld** from
  everyone's YAML files using a runtime with the matching `gamma.apworld`
  and all other participating games installed. Generating separate ZIPs
  produces independent games.

The host starts the generated archive once and shares the server address,
port, exact slot names and any room password privately. A player joining an
existing room can skip generation and hosting.

For a one-player server on your own PC, run this from the source checkout
after [setting up the generator](#build-and-open-the-generator). Replace the
example path with the downloaded server ZIP. This binds to your PC only.

```powershell
.\.venv\Scripts\python.exe tools/run_ap.py host --ap-root D:/GAMMAAPTools/generator-runtime --host 127.0.0.1 --port 38281 "C:\Seeds\AP_example.zip"
```

### Connect each GAMMA player

1. Install the matching [packaged companion and APWorld](docs/portable-client.md)
   in a separate Archipelago runtime. Keep the server ZIP and player YAML out of MO2.
2. With GAMMA closed, follow the steps for a room
   [with a password](docs/portable-client.md#connect-to-a-room-with-a-password)
   or [without a password](docs/portable-client.md#connect-to-a-room-without-a-password).
   Confirm the game and appdata paths and use the exact slot name from generation.
   Use `127.0.0.1` only for a server on your own PC.
3. Keep the companion open and launch through MO2. **Show Archipelago connection
   status** in MCM reports connectivity and checks waiting for confirmation.
   Use the PDA's **Chat & hints** page for messages or commands such as `!hint`.

Resume with the same server archive, server save, slot, companion files and
GAMMA save. After a disconnect, reconnect to the same room to sync outstanding
checks and rewards. Loading an older game save can replay consumables the server
already sent. [How synchronisation and recovery work](docs/interfaces/session-recovery.md)

## Plan a run

The workbench has ten presets, 22 check categories and 19 reward categories.
Use the check explorer to inspect access requirements, the reward explorer
to see what each item does, and the playtime calculator to estimate a run.

| Preset | Goal | Default checks |
|---|---|---:|
| Pilot | Talk to Sidorovich for a quick setup test | 33 |
| Living Legend | Finish Living Legend without the two later quest chains | 218 |
| Full Story | Finish Living Legend, Mortal Sin and Operation Afterglow | 250 |

Counts change with your settings. A **check** is a milestone with a reward.
Local story events can affect progression without adding reward slots.
The [PDA tracker](docs/interfaces/pda-tracker.md) shows completed, available
and blocked checks. Optional [AP shop contracts](docs/rewards/shop-purchases.md)
add twelve checks at Sidorovich, Barman, Sakharov and Beard. Buy the named
contract to earn its check. Ordinary purchases do not count.

## Build and open the generator

To build the current version on Windows, install Git and Python 3.12.
[Download the main branch](https://github.com/Lolager23/gamma-archipelago/archive/refs/heads/main.zip)
and extract it, or use a Git checkout. Run both PowerShell blocks in the same
window from the folder containing `pyproject.toml`. The workbench currently uses
`D:\GAMMAAPTools` for its private runtime and generated sessions. These are
tooling paths, separate from the game installation.

```powershell
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -e ".[dev]" -r requirements-ap.txt
& $python tools/build.py
```

The game mod is `dist/gamma-archipelago-mo2.zip`. For server play, the same
build produces `dist/gamma.apworld` and `dist/gamma-archipelago-client.zip`.
Leave the optional probes disabled for ordinary play.

For first-time generator setup, clone the pinned Archipelago 0.6.8 source.
Skip the clone if that exact checkout is already there. The bootstrap step installs a loose
GAMMA world in the generator runtime, so keep the packaged APWorld out of it.

```powershell
git clone --depth 1 --branch 0.6.8 https://github.com/ArchipelagoMW/Archipelago.git D:/GAMMAAPTools/Archipelago
& $python tools/bootstrap_ap.py --destination D:/GAMMAAPTools/generator-runtime
& $python tools/run_generator_web.py
```

Open [the local workbench](http://127.0.0.1:38290). To reopen it later, run
`.\.venv\Scripts\python.exe tools/run_generator_web.py` from this checkout.
Generation never starts a game, hosts a server or switches your active save.
See the [workbench guide](docs/generator/generator-web-app.md) for settings,
previews and output locations.

## Development and verification

The developer installation uses `D:/AnomalyAP` and `D:/GAMMAAP` with the
**Archipelago DEV** profile. Keep the normal `D:/Anomaly` and `D:/GAMMA`
installations untouched. The [development guide](docs/development-guide.md)
covers backup, deployment and launch.

The mod is experimental. Automated verification covers generation, AP server
traffic and simulated game callbacks. [Native GAMMA acceptance](docs/verification/multiworld-acceptance.md)
remains a separate manual step.

- [Backup and restore](docs/development-environment.md), [workspace layout](docs/workspace-layout.md) and [primary resources](docs/resources.md)
- [Architecture](docs/architecture.md), [coding standard](docs/coding-standard.md) and [Git workflow](docs/git-workflow.md)
- [Testing policy](docs/testing-policy.md), [release preparation](docs/verification/version-one-release.md) and [change log](CHANGELOG.md)
- [Documentation index](docs/README.md), [implementation status](docs/implementation-status.md) and [project instructions](AGENTS.md)

Use `python tools/verify.py --base origin/main` for affected changes with the
[development runtime](docs/development-guide.md#local-tooling). Reserve
`python tools/verify.py --full` for releases. `python tools/prepare_release.py`
builds an unpublished candidate from a clean committed checkout.

## Licence

Project code and documentation are [MIT licensed](LICENSE.txt). The Archipelago
icon has separate CC BY-NC 4.0 terms in [NOTICE.md](NOTICE.md). Install Anomaly
and GAMMA separately. Game assets, personal seeds, credentials and saves are
excluded. This is an independent community project.
