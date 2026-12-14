# Discovery and milestone settings

Fresh presets request 18 distinct mutant discoveries. The qualifying roster still
excludes retired types; a lower quota does not remove creatures from GAMMA.
Quest types have their own exclusion list. Investigation is excluded by default;
clearing that selection includes it again. Archived configurations missing the
list retain all their original quest checks.

Discovery pickers display faction names such as Duty, Freedom, Mercenaries and
Clear Sky while retaining stable tokens internally. Artefacts use English
inventory names and tier prefixes. Default sorting groups tiers; alternatives
sort alphabetically, by recipe ancestry, or by dynamic-spawn table frequency.
Exclusions remain selected when sorting changes.

## Artefact metadata provenance

`catalog.json.discovery_display` is presentation metadata, separate from published
AP names/IDs and placement rules. No game assets are redistributed. Names were
checked against Anomaly English `inv_name` resources and active GAMMA English
overrides. Tiers and recipe ancestry were checked against GAMMA Artefacts
Reinvention on 4 December 2026:

| Source within that mod's gamedata | SHA-256 |
| --- | --- |
| `configs/items/settings/craft.ltx` | `d83bcba4f4817d2c75784fbe520a4c294f80ffd83d97cb50aa9e4e95c176ba33` |
| `configs/items/settings/artefacts.ltx` | `2113459491473b08b1df95a636de4f725bb20142240f57a0acba0c331dfbf4dc` |
| `scripts/drx_da_main_artefacts.script` | `d03f05ffd8065ee029829104b18df9e8e9d8844d621bc248b31a482e4b1547ca` |

Tier zero covers junk/weak artefacts, recipes supply numbered tiers, and unknown
or special entries remain unclassified. The rarity proxy counts entries in
`artefacts_map_tiers`, including repeated entries as relative weights. It is not
an encounter probability: map selection, other anomaly tables, quests, crafting
and overrides also matter. Zero weight does not mean unobtainable.

## Independent controls

Weapon checks use their own 0–100% repaired-condition threshold (average weapon
part condition for firearms, native item condition for knives). Worn outfit or
helmet checks use a separate threshold. Both default to 65%. Archived seeds that
lack the independent fields inherit their original shared threshold; zero is an
explicit threshold, not a missing value.

Kill totals and side-task totals each have a Custom/Short/Standard/Extended
profile inside their category card. Choosing a profile replaces only that list.
Each row can be edited or removed; Add another check appends a higher total.
Lists sort numerically and equal totals merge. Bounds remain 1–20 unique checks,
each between 1 and 10,000. Editing switches that category to Custom. Independent
profiles resolve identically in the browser, configuration, APWorld and game.

Preset/profile replacements offer Undo. It restores the complete configuration
from before that action, including subsequent edits; its tooltip explains this
scope. History is local to the open page and bounded to twenty replacements.
Old browser drafts inherit shared settings while keeping custom values. Old
seeds retain their original digest and wire data.

## Reward capacity and switches

Required progression is reserved before requested extra rewards. Some unreliable
or protected checks only accept filler, so spare slots do not necessarily have
room for another useful reward. An over-capacity preview retains current totals
and states the reliable-check limit and minimum reduction. YAML export and
generation remain disabled until corrected. See the
[preview response contract](generator-preview-contract.md).

- **Guarantee the quantities I choose:** on reserves configured extra copies;
  off uses weighted optional rewards and disables exact quantities.
- **Fill spare slots with a mix of enabled rewards:** on permits enabled filler
  supply/stash variants. With guaranteed quantities on, off fills spare slots
  with alternating bandages and medkits. With quantities off, weighted optional
  rewards still apply; this switch controls filler variants, not the useful
  optional pool. Upstream replacement filler falls back to Bandage when off.
- **Randomise loot inside stash rewards:** changes contents/amounts within stash
  tiers and calibres, not reward counts. Assigned contents survive reloads.

Progression/access rewards precede supplies. Story categories appear together in
native order: Living Legend, Mortal Sin, Operation Afterglow. These changes do
not switch a running server, deploy a mod or change a save.
