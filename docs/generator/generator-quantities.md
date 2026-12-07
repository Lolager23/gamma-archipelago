# Reward quantities and paced seed analysis

Fresh seeds use explicit reward quantities. The legacy weighted pool remains an
option and old snapshots omit all new zero-valued fields. Mandatory permissions,
neutrality and rank proxy rewards are calculated first. Enabled repeatable groups
then contribute exact requested copies; ordinary Medkits/Bandages fill spare slots.
Medical, maintenance, ammunition and expedition packages default to four each;
Basic, Field and Advanced loot stashes default to four each; combined skill rewards
default to four and extra faction goodwill to zero. Disabled categories contribute none.
Physical Basic Toolkit copies have a separate count, defaulting to zero.
The optional artefact reward category supplies physical non-quest artefacts;
explicit quantity mode defaults to four when enabled. The Full Story preset
enables it. See [regional story balance](../progression/regional-story-balance.md) for container
selection, delivery limits and native acceptance still required.

New presets omit the retired ordinary trader-purchase checks and random starting
unlock. This does not remove AP shop contracts or alter an existing session's
published checks/items. See [generator feature audit](generator-feature-audit.md).
Each combined skill reward grants three levels in every supported skill by default.
The skill card exposes independent reward-count and levels-per-reward controls;
`stat_level_rewards` accepts 0–4000 copies, subject to finite check capacity, and
`skill_reward_levels` accepts 1–30 levels. Native 15/30-level caps still apply.
When the configured rewards grant more than 25 levels to a skill, the generator
shows an advisory warning that GAMMA skills cap at level 30 and an overflowing
reward grants only the remaining levels. Combined rewards use count × levels per
skill; named rewards use their round-robin distribution across the four skills.
The warning updates with the controls and does not block generation. Disabled,
invalid or weighted-mode counts do not produce a misleading exact-total warning.
Disable `combined_skill_rewards` for the older named-skill pool; older saved seed
configurations retain their original names, counts and one-level grant.
Other counts rotate deterministically across that category's published reward IDs.
Existing native reputation, skill, carry and finite stash/container caps remain;
additional receipts do not invent extra levels or new native containers.

The local generator supplies a suggested 0–50 slider and a numeric entry without
that suggested upper bound. A finite seed still has finite checks and a 4000
receipt/history bound. Generation rejects impossible requests instead of silently
trimming useful rewards or permissions. Counts are not literally unbounded.

## Conditional artefacts

With the new content contract, generic artefact checks use a base of at most 40.
Numbers 1–20 use detector and regional source access. Numbers 21–40 also require
melter/tool use, plus artefact recipe access in fresh regional contracts. A
configurable extra ceiling defaults to 60. Only a 40-type base
with melter enabled can add 41–60, and only enough checks to fit non-filler demand.
The resolver runs before region creation, accounting for exclusions, gifts and
start-inventory-from-pool. The resolved count enters slot data, configuration digest
and the native manifest. User-supplied derived counts are recomputed at generation.
Filler pressure alone never adds checks. Reducing the base quota below 40 disables
extra allocation; quantities that still do not fit produce a clear error.
Settings previews estimate this allocation before seeded starting gifts and common
AP options; actual generated reports are authoritative.

## Step calculator

Every optional actual-seed preview includes ordinary AP logical spheres and paced
steps. Paced steps complete all newly reachable checks, but take at most one tier
per knife, armour, repair-grade, rank, firearm-upgrade, armour-upgrade and tool-claim
chain (or fresh tool-use capability). Fresh equipment-class and generic-tool
receipts also advance at most one tier per chain per step; deferred copies are
listed in spoiler reports. Enemy-kill totals form a numeric chain per GAMMA slot:
if 10 enemies is completed in step one, 25 is considered from step two, then 50
from step three and 100 from step four, subject to their existing access rules.
Custom totals use the same ascending order and other players have independent
chains. This models one milestone per step, not a fixed number of kills per step.
Side-task totals use their own numeric chain, also completing at most one
configured milestone per step. Quest-type checks remain independent activities.
Generic distinct-artefact checks advance in batches 1–5, 6–10, and so on. A batch
must finish before the next begins; existing detector, regional, melter and recipe
requirements still apply. Named artefact checks keep their independent access
rules rather than introducing an arbitrary order of rare types.
Rewards arrive at the end of the step. Ordinary local goal events settle
between steps. These activity limits do not alter access rules, fill or actual game callbacks.
It models a slower playthrough, not measured minutes or a guarantee of difficulty.

With regional progression and playability logic enabled, newly generated worlds
reserve every enabled recipe permission within the first three paced steps. This
guarantee uses actual placements and the same activity limits as the report.
Starting recipes count as already received. See
[generation pacing](../progression/generation-pacing.md#recipe-opening) for common-option conflicts
and the unchanged behaviour of existing archives.

Generate with a preview enabled and extract its _gamma_preview.json from the ZIP.
The local page's actual-seed calculator opens it without changing any session.
A summary shows counts; placement-spoiler mode also shows check/reward/recipient
lists at each step. All report strings are rendered as text, never HTML.
Ten filled seeds are regression-tested for completion, complete check coverage
and the one-tier limit. Native playtime and gameplay acceptance remain not run.
