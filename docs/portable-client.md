# GAMMA Archipelago companion

Use this companion for **Archipelago · Server**. For **Standalone · Solo**,
skip the companion entirely. Enable the matching game mod and exactly one
`GAMMA-Standalone-<seed>.zip` in Mod Organizer 2 (MO2), then start a fresh
character. Disable the seed mod before returning to a server campaign.

## Prepare a server player

1. Close GAMMA. Back up your full Anomaly appdata folder and MO2 profiles
   and settings. Use a separate installation with its own appdata.
2. Enable `gamma-archipelago-mo2.zip` in the intended MO2 profile. Leave
   standalone seed mods and diagnostic probes disabled.
3. Use a private Archipelago 0.6.8 **source runtime** with Python 3.12.
   Extract `gamma-archipelago-client.zip` beside `CommonClient.py` and put
   the matching `gamma.apworld` in `worlds`. If the runtime already has a
   loose `worlds/gamma` from the project bootstrap, use that matching world
   instead of installing a second copy.
4. Run the commands below from the runtime folder in its Python environment.
   The package includes the pinned dependency list. Install it once.

```powershell
python -m pip install -r GAMMA-requirements-ap.txt
```

Create a local file named `connection.json` beside `GammaArchipelagoConnect.py`.
Replace the example slot with your exact Archipelago player name. Use the host's
address and port. `127.0.0.1` reaches a server on your own PC only.

```json
{
  "slot": "GammaPlayer",
  "server": "127.0.0.1",
  "port": 38281
}
```

## Connect to a room with a password

```powershell
python GammaArchipelagoConnect.py --settings connection.json
```

On first use, enter the Anomaly folder containing `fsgame.ltx` or the portable
MO2 folder containing `ModOrganizer.ini`. Verify both paths shown, then type
`ENABLE`. The launcher saves your choice in `installation.json`. Enter the room
password when prompted. Keep the window open while playing.

Use the same command to reconnect. Use `--configure` to change the selected
installation without connecting. The `--slot` and `--server` options override
the corresponding connection settings for one launch.

## Connect to a room without a password

The interactive launcher requires a password to connect. For a passwordless
room, use it to select the installation, then connect with the direct client.
Run the whole block below. The first time, confirm the two paths and type
`ENABLE`. Cancelling setup stops the block before it can reuse an older selection.

```powershell
& {
    $ErrorActionPreference = "Stop"
    $selectGame = $true
    if ($selectGame) {
        python GammaArchipelagoConnect.py --settings connection.json --configure
        if ($LASTEXITCODE -ne 0) { throw "Game selection failed or was cancelled." }
    }
    $game = Get-Content -Raw .\installation.json | ConvertFrom-Json
    $room = Get-Content -Raw .\connection.json | ConvertFrom-Json
    if (-not $game.game_root -or -not $game.appdata_root) {
        throw "Missing game paths. Select the installation again."
    }
    $address = "$($room.server):$($room.port)"
    python GammaArchipelagoClient.py --nogui --name $room.slot --connect $address --game-root $game.game_root --appdata-root $game.appdata_root
}
```

To reconnect to the same installation, set `$selectGame = $false` in the block.
Keep the companion open while playing.

## Play and resume

Launch through the selected MO2 instance. In the Archipelago Mod Configuration
Menu, select **Show Archipelago connection status**. Use a new character for
a new seed. To resume, keep the same server archive, server save, slot,
bridge files and character save. If you see a mismatch, exit without saving
and check the installation, slot and seed before trying again.

Keep the APWorld, companion and game mod at matching revisions. Back up the
entire session before upgrading. Do not remove the mod from an active campaign
to bypass locks. Restore a pre-mod backup or use a clean non-AP save.

The companion keeps its own `user` and `cache` folders. The bridge is the
`archipelago` subfolder of the selected appdata. The original development
default is `D:/AnomalyAP/appdata/archipelago`. Other players can select their
own installation. Keep the developer's protected `D:/Anomaly` and `D:/GAMMA`
installations separate. The package excludes Python, Archipelago, Anomaly,
GAMMA, personal saves and credentials.
