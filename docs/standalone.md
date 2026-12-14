# Standalone seeds

Standalone generation runs the usual Archipelago generator for one GAMMA player.
It exports the final placements, starting items and resolved configuration as
`gamedata/configs/gamma_ap_standalone.txt` inside a separate MO2 archive.
The standard server archive remains in the generator's private job directory.
Only distribute the standalone archive to the player. Its contents reveal all
placements to anyone who reads it.

The version 1 format uses ASCII with LF endings. A SHA-256 header covers the
remaining bytes including the final newline. The body contains a player and
seed fingerprint, ordered starting items, a sorted list of check and reward IDs,
then the existing configuration format with a zero session placeholder.
The body hash identifies the playthrough and detects accidental corruption.
It does not authenticate files from third parties. Addressless goal events
stay local. Item links and multiple slots require normal Archipelago mode.

## Playing and resuming

Enable the GAMMA Archipelago game mod and exactly one matching standalone
seed add-on together in MO2. Start a new character. Keep both mods enabled for
that save. No companion, server, Python or network connection is needed during
play. Each newly observed check queues its assigned local reward. Deliveries
use the same game adapter as multiplayer and retry failed grants in order.

The game save stores checks, receipt order, delivery progress, hints and the
seed fingerprint. Restoring an older save also restores its earlier progress.
Keep backups. There is no independent server history to recover a lost save.
A mismatched seed or play mode suspends AP processing. Exit without saving and
restore the correct mod selection. Avoid switching seeds while GAMMA is running.

The PDA can reveal one unchecked reward per name search for free and keeps a
list of known hints. Scouting follows the seed settings. Room chat and AP
commands require a server. For multiplayer disable the seed add-on, start
your normal server and companion and use the corresponding multiplayer save.
