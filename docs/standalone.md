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
