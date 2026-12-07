# Verification record

## 4 December 2026 — separate playtime calculator page

The calculator's assumption sliders, goal/full-check estimates, sessions, breakdown
and methodology moved from the seed workbench to `/playtime`. All sidebar links
point there; legacy `/#playtime` bookmarks redirect without overwriting the draft.
The workbench retains its compact headline time/session summary and a calculator
link. The underlying estimation model, AP rules and saved-session contracts are
unchanged.

Affected verification against `origin/codex/check-logic-explorer` **passed**:
lint, format, strict typing, catalogue build, **106 Python regressions** and
**47 Node tests**. The changed HTTP module reached **100% line and branch coverage**.
Tests cover route/assets, standalone-page navigation, full-precision seed and
option preservation, assumption persistence, default browser timer invocation,
debouncing, out-of-order responses/errors, failed storage and capacity diagnostics.

Browser acceptance **passed** for the legacy bookmark redirect, retained Living
Legend draft, standalone layout, live session-length recalculation, round-trip
workbench summaries and restoration of the original assumption. Browser testing
caught and corrected an illegal native timer receiver before publication; its
reproducing regression is included. No native game acceptance was required or run.

No game launch, deployment, active AP server/session change, save mutation,
developer-panel change or protected normal-game write occurred. Only the private
local planner was refreshed. Exact-head Windows/Linux CI is recorded on the PR.

## 4 December 2026 — check logic explorer (stacked on discovery settings)

The check explorer now explains equipment and additional receipt requirements,
regional source/diversity limits, story/calibration/travel dependencies, goodwill
assumptions, native completion and reward-placement restrictions. It preserves
the raw catalogue `logic` field and adds read-only explanation data. No generation
rule, published ID, configuration digest or game script changed.

Affected verification against `origin/codex/generator-discovery-settings` **passed**:
lint, format, strict typing, catalogue build, **106 Python regressions** and
**42 Node tests**. Changed Python modules independently reached at least
**98.72% line / 97.50% branch coverage**; six of the seven reached 100% of both.
The real local HTTP handler checks the additive preview contract. Actual APWorld
tests compare every enabled check/reward pair's static policy in four representative
configurations and exercise the Class D tool and two-northern-region exoskeleton
access predicates. These are source/runtime regressions, not engine acceptance.

Browser inspection **passed** for saved-draft navigation, Class D explanations,
local story-event guides, generic mutant diversity, filler filtering, map key and
shutdown summaries, disclosure layout and absence of captured browser errors.
The browser draft is preserved. Native source inspection corrected completion
wording: firearm tools are planning-only, whereas some late-gear routes remain
native observation gates; the exoskeleton observation explicitly bypasses its AP
route assumptions. See [the explorer guide](generator/check-logic-explorer.md).

Native gameplay acceptance and full release sweeps are **not run**. No game launch,
deployment, active-session/server switch, save mutation, developer-panel change or
protected normal-game write occurred. The local planner alone was refreshed.
Exact-head Windows/Linux CI results are recorded on the PR.

## Known hints in tracker chat - 29 November 2026

The chat view now keeps the complete server-known hint list separate from its
bounded recent-room history. Show my hints reads the current slot's upstream
hint datastore with Get; it does not buy a hint or broadcast its contents.
Found entries remain visible, unresolved entries sort first, and plain-text
rendering prevents ANSI colour fragments in the PDA. The optional known-hints
snapshot is session/configuration bound and bounded separately; old room-feed
limits and check/receipt/save formats remain unchanged.

Focused Python/client assertions passed 39 tests. Added regressions cover
100 known hints despite room overflow, found records, empty lists, malformed
fields, wrong-session native data and atomic snapshot writing. The actual AP
server boundary exercises an unresolved hint and its subsequent found state,
checking that a refresh leaves hint points, checks and received history unchanged.
Affected verification, per-module coverage and current-head Windows/Linux CI
are recorded on the PR. Lua branch coverage is not measured. Full release
verification and native engine acceptance are not run.

Source-only increment: no installed-file update, game launch, session switch,
developer-panel change or normal-game write. Existing Owen/Mini progress stays
intact. Upgrade the companion and add-on together for the new presentation file.

## Retired mutant defaults - 29 November 2026

Exclude Borya, Bibliotekar and Rat in new APWorld, preset and generator defaults.
Use the existing per-seed exclusions contract, preserving canonical IDs and
legacy/explicit-empty configuration meaning. New all-types quotas select 22;
old configurations still select 25. Native adapters already reject excluded
observations and preserve older canonical observations under their saved config.

Focused discovery/APWorld/preset regressions passed 31 tests. Tests cover named
and generic selection, preview parity, over-ceiling rejection, independent preset
defaults and unchanged missing/empty legacy configuration identity. Affected
verification and exact-head Windows/Linux evidence are recorded on the PR.
Native acceptance and full release verification are not run. No installation,
save, developer-panel or protected normal-game file is changed by this PR.

## Call North calibrated-device logic - 29 November 2026

Require calibrated psi protection for Call North and Breakthrough in the AP
placement graph and the generated native tracker projection. Preserve normal
Sakharov acquisition when AP progression stash rewards are disabled, including
story-enabled pilot configurations without regional/quest-zone logic.

Focused regional-story assertions passed 26 tests. New regressions supply all
other items and Yantar access while withholding the helmet reward, then verify
that both checks reject access and self-placement until the Cordon claim event
becomes possible. Two filled Living Legend seeds remain beatable and their helmet
placements are reachable without that same reward. Native tests exercise blocked,
available and already-completed PDA rows. The actual task observer is unchanged.
Affected verification and exact-head Windows/Linux evidence are recorded on the
PR; Lua branch coverage is not measured. Native acceptance and full release
verification are not run. Current Owen/Mini placements/progress and all installed
files, including the private developer panel and normal game, are unchanged.

## 4 December 2026 — category-owned expandable configuration

Check and reward cards now share an accessible toggle/count/arrow header. Enabling
a category opens its configuration below; disabling closes it. The arrow changes
only presentation, and manual collapse survives edits and preview refreshes.
Controls with one category owner are mounted once inside that card. Shared
settings retain their own section, and global reward-pool settings are separately
labelled. Initial equipment tiers live in Equipment permissions, kill/task
thresholds under their checks, and zone-unlock travel under Zone access keys.
Mutant/faction/artefact exclusion pickers each preserve the other groups.
Persistent inputs move through a hidden staging container during preset rebuilds
so their one listener and draft survive without duplicate DOM controls. AP rules,
configuration defaults, serialized options, IDs and save contracts are unchanged.

Affected verification against `origin/codex/generator-reward-totals` passed 63
Python web/planner tests and 33 Node regressions. The changed web-server module
reached 100% line and branch coverage. Native browser acceptance passed arrows by
mouse and Enter, collapse retention, enable/disable, independent exclusions,
starting-tier placement, repeated preset selection and functioning relocated
threshold/travel controls. DOM checks found one kill input, one travel toggle,
four initial-tier controls and three discovery pickers after preset rebuilds.
Final layout was inspected and no browser console errors appeared. Original
configuration values were restored. Windows/Linux current-head CI is recorded on
the PR. In-game acceptance and live AP traffic: **not run** for this UI increment.
No deployment, game launch, developer-panel, active-session or normal-game write.

## 4 December 2026 — reward copy totals versus eligible types

The old headline counted distinct item types, so package-quantity edits correctly
left it unchanged while the reward budget changed. It now shows **Guaranteed
reward copies**: required progression plus reserved extra/convenience copies from
the resolved Python budget. Eligible type count and spare slots have separate
labels underneath. Total network reward slots still equal checks. Pending or
invalid previews clear the counters instead of retaining obsolete figures.
No pool rules, defaults, option schema, IDs or game state changed.

The new regression fails against the parent renderer (10 types where the new
contract expects 9 reserved copies) and passes with the change. Affected
verification against `origin/codex/generator-explorer-pages` passed 63 Python
web/planner tests and 29 Node regressions. No Python/Lua runtime module changed.
Browser acceptance passed: medical packages 4 to 6 changes the headline 132 to
134 and spare slots 89 to 87, while types remain 176. Disabling medical supplies
shows 128 reserved copies, 169 types and 93 spare slots. Original draft values
were restored. Final layout is readable and no browser console errors appeared.
Windows/Linux current-head CI is recorded on the PR. Native acceptance and real
AP traffic: **not run** for this presentation increment. No deployment, game
launch, developer-panel, active-session or protected-game change occurred.

## 4 December 2026 — separate check and reward explorer pages

The generator no longer embeds a catalogue. `/checks` and `/rewards` are separate
read-only pages with sidebar navigation, search, category labels and region/cost
or reward classification. Per-tab browser session storage retains the generator
draft during navigation, including hidden values, exclusions, assumptions,
player name and the full unsigned 64-bit seed string. Explorers recalculate their
lists through the existing Python preview boundary, without cached results or
any live AP connection. Direct links without a draft explicitly use Standard.
Malformed or unavailable storage reports a warning; closing a tab is not a durable
settings backup. AP configuration, generation and save contracts are unchanged.

Affected verification against `origin/codex/generator-category-controls` passed
63 Python web/planner tests and 28 Node regressions. The changed web-server module
retains 100% line and branch coverage. Browser acceptance passed separate routes,
searches, no embedded generator catalogue, disabled-category projection and a
round trip preserving an edited quantity, player name and maximum seed value.
No browser console errors were observed. Windows/Linux current-head CI is recorded
on the PR. GAMMA acceptance and live AP traffic: **not run** for this UI increment.
No game deployment, session switch, developer-panel or protected-game change.

## 4 December 2026 — conditional generator configuration

Category toggles/counts remain available while their dependent configuration is
hidden when disabled. Re-enabling restores draft quantities and excluded discovery
types. Shared controls stay visible for their other enabled consumers; exact
counts hide in weighted mode without hiding levels per skill reward. No AP rule,
option default, published ID, save schema or active-session state changed.

Affected verification against `origin/codex/beard-shop-stack` passed 63 Python
web/planner regressions and 24 Node regressions. The changed web-server module
reached 100% line and branch coverage. Browser acceptance passed for collapsing
reward cards, restoring entered values, hiding discovery/milestone fields, shared
control dependencies, switching presets and weighted-mode skill controls. No
browser console errors were observed. Windows/Linux current-head CI is recorded
on the PR. GAMMA/native acceptance and real AP server traffic: **not run**, since
this increment changes the planner presentation and its static asset registration.
The developer panel, installed games and current session were untouched.

## 27 November 2026 — suppress message replay on region changes

Room cursors and first-entry/chat counters previously lived only in Lua locals.
Reconstructing those modules could replay cached room history and submit another
world-entry announcement. The three new regressions fail against the previous
modules: historical room replay, delayed loading news and older-save notice replay.

The game now persists session/configuration-bound presentation cursors and derives
its run token from the native log start marker. Existing notice acknowledgements
also suppress already-announced transfers after an older save is loaded. New news
remains behind the existing readiness gate. A first-upgrade cursor baselines the
unknown historical room buffer; subsequent arrivals remain pending.

Affected `tools/verify.py --base origin/main` passed static checks, deterministic
packaging/archive loading and **1,437 regressions**. The four changed Lua modules
reached **100% executable-line coverage**; Lua branch coverage is not measured.
Additional cache-write-failure recovery assertions passed in a focused follow-up;
that single-test run is not a replacement for the component coverage gates.
Regressions also cover module reconstruction, process restart, delayed loading,
pending/acknowledged chat, companion epoch changes, malformed/foreign/oversized
caches, cache I/O failures, forbidden roots and counter exhaustion. No owned
Python runtime code changed. Windows/Linux current-head CI is tracked on the PR.

The native log header was inspected read-only; engine exports/initialization were
checked against the documented reference. Native GAMMA acceptance and real AP
server traffic are **not run** for this increment. It changes no item/location ID,
configuration digest, save schema or receipt/check protocol. UI display/submission
and cache writes are not an atomic transaction; crash-proof exactly-once messages
are not claimed. Missing/invalid native log metadata fails the communication
channel closed with a diagnostic, independently of item/check synchronization.

No game launch, deployment, server restart, active-session mutation, developer-panel
change or normal-game write was performed. Native acceptance remains Owen's:
quiet travel, one delayed new event after loading, no historical replay after
save reload, and one entry announcement after a real engine restart.

## 27 November 2026 — Class D Expert Tools placement assumption

`Use Firearm Repair Class: D` now declares Expert Tools in the authoritative
catalogue's existing readiness field. AP access rules and the generated Lua PDA
projection require tool tier three when regional progression and tool rewards
are enabled. A–C placement and disabled/legacy settings retain tool-free access.
The equipment observer explicitly marks observed equipment when calling the
shared readiness helper; modeled tools never prevent a qualifying real firearm
use check. Existing condition, class-permission and independent late-gear rules
are unchanged. Completed checks remain monotonic.

The new AP regression reproduced the old behavior (1 failed, 2 passed before the
catalogue change). New cases exercise all four tool tiers, A–C access, disabled
settings, rejecting a tool reward behind its own requirement, native early Class D
credit with no tools, the condition boundary and completed PDA status afterward.
Affected `tools/verify.py --base origin/main` passed lint, format, typing, Node
checks, deterministic build, **2,480 regressions** and **19 real AP server tests**
using a separate runtime. Both changed executable Lua modules reached **100%
executable-line coverage**; Lua branch coverage is not measured. Generated tables
are verified for catalogue parity. No owned Python runtime module changed.

Existing item/location IDs, schemas and configuration keys are unchanged. Future
generation uses the new placement assumption; existing archives keep their
original placements. No deployment, game launch, active session mutation,
developer-panel alteration or normal-game write was performed. Native acceptance
and full release sweeps are **not run**. Current-head Windows/Linux CI is tracked
separately on this PR. This increment is independent of the hostile-entry PR.

## 23 November 2026 — varied non-progression supply rewards

Fresh `varied_filler` generation replaces alternating Bandage/Medkit spare slots
with weighted enabled supplies/stashes after required and requested copies are
reserved. Seventeen new IDs 28051920–28051936 reuse native single-supply delivery
plans. Source configuration confirms each supplied section exists in the pinned
base. The native manifest rejects the new IDs when their category or mode is off.
Original configurable ammo packages retain calibre selection; named ammo drops
deliver their advertised section regardless of that separate setting.

The optional protected-opening health reservation recognizes the new medkits
and the original Medical Supply Package, while preserving common locality and
location rules. Legacy mode retains its original Medkit/Bandage selection.

Focused Python/native/real AP tests cover randomized deterministic-seed selection,
disabled categories, filler-only classifications, unchanged progression minima
and guaranteed package counts, legacy manifest/digest/wire behaviour, delivery
and save/load. Affected verification and current-head CI results are retained
with the PR when available. Native acceptance is **not run**, reserved for Owen.
This increment stacks on the two-faction Cordon correction. No live deployment,
session reset, developer-panel change or normal-game write is included. Existing
IDs/settings digests/save formats remain valid; fresh new-item seeds require a
coordinated bundle update.

## 23 November 2026 — two dependable Cordon faction opportunities

The catalogue no longer counts Cordon's Military checkpoint as a dependable
opening source. The named Military check uses the inspected Agroprom army spawn
source, so generic quotas project two types in Cordon: Free Stalkers and Bandits.
AP rules and the PDA derive this from the same catalogue; actual bonus kills
still record normally. Other sources and configured exclusions remain effective.

The corrected opening also exposed a slow two-slot Brain Scorcher pacing repair.
Equal collision totals could hide a useful move of the earliest clash to a later
sphere. Repair now compares collision count, then the ordered collision waves,
allowing that strictly improving intermediate move. Access, recipe deadlines and
final sphere constraints remain unchanged. A deterministic 200-trace regression
reproduces the previous plateau and guards the corrected real generator/server case.

Regressions reproduce the old three-type assumption in Python and Lua, exercise
real AP reachability before/after the Great Swamps key, and confirm an actual
mocked Cordon Military kill still credits its generic discovery. Affected
verification and current-head CI evidence are retained with the PR when available.
Native acceptance is **not run**, reserved for Owen. This increment stacks on
varied stashes; no IDs/settings/save formats change. Existing seed placements,
the running session, developer panel and normal installation are unchanged.

## 23 November 2026 — varied white stash contents

Versioned catalogue profiles now vary supply/ammunition mixes and quantities for
all 27 white stash types while retaining the named tier/calibre. New generations
default `randomized_stash_loot` on; omitted legacy fields remain zero without a
digest/wire change. Orange progression supplies and existing fixed stash plans
remain unchanged. Plans use local deterministic randomness and save their complete
action order, version and existing creation markers before acknowledgement.

Tests cover tier/calibre bounds and quality guarantees across all white types,
repeatability, full session identity, no global RNG use, missing sections,
save/load/retry/reopen, invalid edited plans and legacy assignments. The bounded
plan format and downgrade requirement are documented in the reward-variety plan.
Affected verification and current-head CI evidence are retained with the PR when
available. Native acceptance is **not run**, reserved for
Owen. No deployment, current-session change, developer-panel modification or
normal-game write is included; IDs and the top-level save schema are unchanged.

## 23 November 2026 — GAMMA skill cap blocked reward announcements

Read-only live bridge/log and saved-data inspection confirmed receipt 21 (Survival)
failed with "The installed skill schema is incompatible". The save had applied 20
receipts, while the server had delivered 30. Later faction, task, kill and artefact
checks still reached the server, including the sixth distinct artefact (Bandage),
but their rewards and announcements waited behind the failed skill receipt.

The enabled GAMMA Skill System Balance configuration and saved Survival data use
`max_level = 30`; the AP adapter previously accepted only original Haruka's 15.
The adapter now supports these two inspected caps and retains rejection of unknown
schemas. Native formulas, ordered receipt targets and cap behaviour are unchanged.
Regressions cover all four skills at 0/15/29/30, recalculation failure/retry,
save/load, actual GAMMA Survival stat fields, and later delivery/notification
acknowledgement without replay. The original adapter failed all 17 initial
30-level/queue reproductions before correction.

Affected verification **passed** 1,117 regressions. The changed skill adapter
measured 100% executable-line coverage and all Lua line gates passed; Lua branch
coverage is not measured. Current-head Windows/Linux evidence is retained with
the PR when available. Native acceptance is **not run**, reserved for
Owen. This increment stacks on the weapon-condition fix. No live deployment,
save edit, receipt skip, session reset, developer-panel change or normal-game
write is included. No IDs, settings digests or save formats change; the existing
pending receipt can retry after deployment without a new seed.

## 23 November 2026 — GAMMA weapon condition and novice armour audit

The active "Guns Have No Condition" script sets firearm condition to 83% on
pickup/ruck movement and firing. This made damaged-part SMGs satisfy the AP
equipment threshold. Class-based sessions now use the agreed average of native
required weapon-part conditions. Read-only native part access excludes the saved
weapon-body condition, supports parent sections and fails closed on unavailable
or invalid data. Legacy condition handling and earned checks remain unchanged.

The active "Outfits Balances" configuration gives all 11 novice/trenchcoat
sections the recognized `outfit_novice` type. No armour mapping correction was
needed. Regressions cover zero/Novice starting permissions and actual mocked
inventory Equip/slot enforcement alongside the mask fix. Weapon regressions
reproduce the premature SMG/repair-grade award, exercise averages at the configured
boundaries, missing parts/data/API failures, and preserve checks after deterioration.

An initially fresh game-only verification run exposed a missing test dependency:
the native PDA parity tests import the real APWorld. A scope-planner regression
now requires runtime bootstrap whenever those tests are selected; it does not
select unrelated integration cases or release seed sweeps.

Affected verification **passed** 1,220 regressions, with 100% line and branch
coverage for the changed Python scope planner and 100% executable-line coverage
for the changed Lua equipment-class module. All native adapter line gates passed;
Lua branch coverage is not measured. Windows/Linux CI evidence is retained with
the PR when available. Native acceptance is **not run**, reserved for
Owen. This increment stacks on the novice-headgear fix. No deployment, live
session/configuration change, developer-panel modification or normal-game write
is included. No IDs, protocol, save format or seed regeneration changes are needed.

## 23 November 2026 — novice headgear classification

The enabled GAMMA helmet repair-kit override gives four novice mask sections
the `outfit_novice` repair type. That type was missing from the helmet catalogue,
so the conservative unknown-type fallback incorrectly required Exoskeleton
permission. The authoritative catalogue now maps this type to Light helmets.
Generated world and Lua catalogues use the same mapping. IDs, configuration
digests, receipt history and save formats are unchanged; existing class-based
sessions retain their starting permissions and progress without regeneration.

Regressions reproduce the original failure and cover all four native sections,
zero/Light starting permissions, unchanged higher/unknown helmet requirements,
and the mocked inventory Equip and equipped-slot enforcement paths. The documented
affected verifier **passed** 2,028 covered regressions, 19 untraced AP generator/server
cases and nine Node tests. Lua executable-line gates passed; Lua branch coverage
is not measured. Current-head Windows/Linux CI evidence is retained with the PR
when available. Native acceptance is **not run**, reserved for Owen. No deployment, game launch, live
session reset, developer-panel change or normal-game write is included.

## 22 November 2026 — early workshop permissions

Workshop Repair, Crafting and Upgrades share the early equipment placement rules
and reachable-opening allocator. Fresh local activity pools put all twelve gear
and workshop permissions within three tested capability waves without collecting
zone keys. Expensive shop contracts and late-rank checks reject workshops too.
Explicit non-local requests, disabled/legacy settings, gifts and plando retain
their existing contracts. Tool tiers and recipe-group permissions are unchanged.

The complete verifier passed 1,720 covered regressions, 83 untraced generator/server
cases and nine Node tests (1,812 total), including all 9,000 preset seeds. Every
owned Python runtime module measured 100% line and branch coverage; all Lua
executable-line gates passed, without a Lua branch-coverage claim. Frozen-source
parity and source self-review passed. Exact-head Windows/Linux package evidence
is recorded on this increment's PR. Native acceptance is **not run**, reserved for Owen;
waves are not calibrated hours. This branch stacks on tool-use PR #74. No IDs,
options, protocol or save formats changed. No deployment, game launch, current
session reset, developer-panel change or normal-game write is included.

## 22 November 2026 — tool-use permissions and Class C prerequisite

Fresh tool contracts now use six catalogue permissions with one free physical
kit each. Basic/Advanced/Expert retain progressive use; Drug-making, Gunsmithing
and Artefact Melter permissions are independent. Ordinary looting, carrying,
buying and crafting remain available. Actual recipe input kits determine use
requirements, never the crafted output. Class C's solver/PDA/native check
prerequisite is Advanced capability; A/B use Basic and D uses Expert.
The [contract and inspected native sources](rewards/tool-use-permissions.md) document
new IDs, compatibility mode, delivery failure boundaries and native acceptance.

The complete documented verifier passed against the pinned AP 0.6.8 source and
the separate tool-use runtime: 1,716 covered regressions, 83 untraced
generator/server cases and nine Node tests (1,808 total), including all 9,000
preset seeds. Every owned Python runtime module measured 100% line and branch
coverage. All Lua executable-line gates passed, with 100% in both new modules;
Lua branch coverage is not measured. All 111 private developer-panel tests passed
in a scratch harness against candidate and installed code; original payload
hashes are unchanged. Source self-review and frozen-source parity passed.
Exact-head Windows/Linux CI and package hashes are retained with the PR evidence.

Native acceptance is **not run**, reserved for Owen: all six native shortcuts,
inventory use, actual crafting/repair routes, Class C credit and save/load.
No game launch, deployment, session reset or developer-panel change is included.
Normal multiplayer installations and the current development session are untouched.

## 22 November 2026 — practical combat and early permissions

The first [playability expansion](progression/playability-expansion.md) increment adds the
fresh default `playability_logic`, with omitted legacy fields retaining zero.
Knife-only assumptions stop at five generic mutant types or 25 total kills;
named mutants outside five weak species and faction kills require firearms.
Rank checks use the agreed single-faction AP-goodwill proxy; twelve Free Stalker
goodwill rewards are guaranteed when needed. Heavy/exoskeleton checks need a
calibrated psi route through Red Forest and beyond, or AP-earned trader goodwill.
Equipment permissions use nearby low-grind checks rather than deep artefacts,
rank, upgrades or story walls. Sparse maps-only custom worlds keep route safety.
Paid shops automatically scout rewards without creating public hints, remain
enabled under fragile-check filtering and can hold progression. The 15,000-RU
contracts reject equipment permissions. Clock-based opening calibration is not
claimed; source and native population assumptions remain separate.

Complete verifier passed 1,574 covered regressions, 74 untraced generation/server
cases and seven Node tests (1,655 total), including the unchanged 9,000-seed preset
matrix. Aggregate measured Python coverage is 99.94%; every owned module's line
and branch gate passed, including the critical 100% gates. All Lua executable-line
gates passed; Lua branch coverage is not claimed. All 111 private panel tests
passed with unchanged panel payload/source and version-correct defaults only in
the scratch installed-core QA fixture. Source self-review is complete; exact-head
Windows/Linux CI and package parity are retained with the PR evidence.

Stacks on #69. No deployment, game launch, merge or session reset occurred.
Installed mod, panel, session configuration and archive hashes are unchanged.
Native acceptance is **not run**, reserved for Owen. The remaining content and
generator increments are tracked separately; existing archives are never refilled.

## 21 November 2026 — hostile settlement reputation

Reviewed all 18 settlement checks against effective GAMMA relations, initial
squads and profile overrides. Four hostile checks now require supported neutral
standing: Southern Checkpoint and Agroprom Research Institute share Military's
five rewards; Bandit Base and Mercenary Base each require five of their own.
Sin Mine Barracks and Monolith Cultural Center are filler-only because there is
no supported goodwill reward route. Disabling faction rewards protects all six.
The other twelve settlements remain ungated; Ecologist guards and neutral trader
profiles are distinguished from misleading military/mercenary names. See the
[review, thresholds and primary sources](progression/settlement-reputation.md).

Owen selected a permanent AP-earned personal goodwill floor. It derives from
validated applied receipts, restores later losses offline and before entry, and
preserves higher natural standing. It changes neither faction alliances nor NPC
grudges. Mandatory quotas are budgeted before optional rewards; sparse pools use
a bounded upstream early request. Repeated regional lookups are cached only for
one evaluation. Legacy omitted settings retain value zero and their old digest;
new generations default on and require a coordinated bundle upgrade.

Complete verifier passed 1,542 covered regressions, 73 untraced generation/server
cases and seven Node tests (1,622 total), including the 9,000-seed preset matrix
and 30 Full Story plus 30 settlement-only neutrality fills. Owned Python measured
line/branch coverage is 100%. Every Lua executable-line gate passed; Lua branch
coverage is not claimed.
All 111 private developer-panel checks passed with unchanged panel code/payload.
Only the scratch QA fixture selects legacy defaults for installed-core cases;
source-core cases retain new defaults. Original panel files were not edited.
Exact-head Windows/Linux CI and package parity belong to the PR evidence.

This source increment stacks on PR #68. Native acceptance is **not run**, reserved
for Owen, including four/five rewards, combat loss, save/reload and forced-hostile
NPC exceptions. No game launch, deployment or session reset occurred. The installed
mod, private panel, session pointers/configuration and seed archive hashes remain
unchanged; the current session and normal game are untouched.

## 21 November 2026 — generic discovery defaults

New APWorld YAML defaults, fresh planner presets and all nine checked-in preset
files use generic distinct mutant/faction kills and artefacts. Named per-type
checks remain explicit options; count ceilings and repeated-type handling are
unchanged. Legacy omitted fields, digests and schema-1 client compatibility keep
their old interpretation. Historical ten-seed report reproduction now explicitly
selects per-type mode. This source increment stacks on regional logic PR #67.

Complete verifier passed 1,486 covered regressions, 72 untraced generation/server
cases and seven Node tests (1,565 total). Owned Python measured line/branch
coverage is 100%; every Lua executable-line gate passed, with no branch claim.
All 111 unchanged private developer-panel tests passed. Initial Windows CI passed;
Linux passed covered tests then reached the 15-minute cap during generation.
The CI time allowance is now 25 minutes; all seed counts and coverage gates are
unchanged. Exact-head Windows/Linux CI belongs to the PR evidence.
Native acceptance is **not run**, reserved for Owen.
No IDs or save/wire schemas changed. No deployment, session reset or game launch
occurred; installed mod, panel, session configuration and archives remain unchanged.

## 21 November 2026 — regional activity access and generation analysis

Replaced the all-zones activity gate with catalogue-backed source regions,
capability permissions and cumulative story routes. AP and PDA requirements match;
distinct quotas count supported reachable types after exclusions. Unsupported
sources and excess quotas are filler-only before pool budgeting. Novice rank is
an unconditional baseline check; later rank needs an earning route. The locked
opening requests one earned upstream early permission when necessary, without
fixing a location or granting a starting item. Sparse story/map openings retain
an anti-cycle fallback. Living Legend uses its chain route instead of every map.
Later story checks and local victory events retain mandatory earlier combat
requirements, preventing weapon permissions behind battles that need them.

Complete verifier passed 1,476 covered regressions, 72 untraced generator/server
cases and seven Node tests (1,555 total). Owned Python line/branch coverage is
100%; all per-module Lua executable-line gates passed, with no Lua branch claim.
All 111 unchanged private developer-panel checks passed against the new source.
The full preset matrix and targeted failures were rerun after corrections.
Ten unchanged random seed numbers generated actual Full Story archives and
passed logical beatability/reachability analysis; see [the detailed report](progression/regional-seed-analysis.md).
Samples retain 273 checks, with 235 progression-eligible, and 55 progression
rewards including 32 zone keys. No seed rerolls or game progress were used.

Current-head Windows/Linux CI belongs to the PR evidence. Native acceptance is
**not run**, reserved for Owen. Existing source IDs, save/configuration formats,
installed mod/private panel, current Full Story session and normal game remain
unchanged. This is an unmerged source PR; no deployment or game launch occurred.
New placement logic requires new generation and a coordinated bundle upgrade.

## 21 November 2026 — carry locked equipment; unlock equip/use

Starting equipment locks now permit acquisition, ordinary trade and storage while
guarding equip/use. Native slot callbacks plus a 13-slot reconciliation move locked
equipment into the rucksack without deleting/dropping it. Native UI, weapon input,
PDA entry, custom tool/device actions and device events use the same saved
permission. Battery charging and stored gun/armour upgrades remain available.
AP rules and the tracker drop the superseded equipment-ownership upgrade guards;
worn/active tier checks still require permission. The passive calibrated psi
device keeps its separate orange-stash safeguard.

Primary source inspection covered Anomaly 1.5.3's `_g.SCANNED_SLOTS`,
`bind_stalker_ext.actor_item_to_slot`, `level_input.on_before_key_press/hold`,
`item_device` PDA/power/NV paths and the active GAMMA UI's condition/action/drag
routes. Its own callbacks already use `move_to_ruck`; no base scripts or engine
files are patched. UI wrappers preserve delegates/returns and rebind to the
current coordinator; warning resources use the existing loading-readiness gate.

The full verifier passed 1,442 covered regressions, 71 untraced real
generation/server cases and seven Node tests (1,520 total), with all
per-module coverage gates. All 111 unchanged private-panel tests passed.
Exact-head Windows/Linux CI results belong to the PR evidence.
Native acceptance is **not run** for Owen. This source-only increment changes no
IDs, save/configuration formats, active archive/session or installed game/private
panel. Existing saves retain permissions; new placement logic requires generation.

## 21 November 2026 — natural AP zone-key placement

Read-only seed inspection confirmed all 32 keys on map arrivals under the old
unconditional pre-fill route. Expanded regional pools, including multiworlds, now
retain keys in upstream general fill; common locality, priorities and exclusions
apply. Hubs-first is one upstream early-item request. Sparse map exploration
retains its anti-cycle exception, now respecting item rules and leaving placements
unlocked. AP's standard fill failed sparse regression seeds without that exception.

Focused regression checks passed, including mixed-game/locality/map-exclusion
cases. A 1,000-seed Full Story generator matrix passed after removing the forced
route. The complete verifier passed 1,400 covered regressions, 71 untraced
generation/server cases and seven Node tests (1,478 total). Per-module
Python line/branch and Lua executable-line coverage gates passed. Exact-head
Windows/Linux CI is required before merge; results belong to the PR evidence. Native acceptance is **not run**.
No game, installed bundle, active session, saved progress or private panel changed.
The conservative all-zones global-activity rule remains; its evidence-backed
replacement is recorded as planned, not implemented.

## 21 November 2026 — upgrade equipment ownership logic

The equipment observation adapter only counts installed changes on owned firearm,
outfit or helmet objects. Closed the remaining solver/tracker ownership gap:
AP-locked firearm upgrades require Firearms; armour upgrades require either an
available outfit or helmet. Existing tools/workshop gates are preserved. Exact-head
local/CI evidence is retained with the follow-up PR; native acceptance is **not run**.

## 21 November 2026 — physical stash access without a PDA

A read-only inspection confirmed a pending unopened chimney-stash package with
no objects recorded as created. The stash-use adapter had a silent physical-PDA
prerequisite. Removed that artificial gate and its corresponding local AP psi-claim
requirement. Existing plans/receipts and created identities are preserved; no save
editing or reset is needed. Exact-head automated evidence belongs to the separate
fix PR; native reopening/loot UI acceptance is **not run**, reserved for Owen.


## 21 November 2026 — generic discovery tails and seeded starting permission

Added configurable filler-only final mutant/artefact quota checks, pre-fill budget
and placement guards, an optional seeded starting PDA/Firearms/Detector permission,
and matching PDA requirements for quest/task/story checks in AP logic and the PDA.
Existing generic checks remain first-N distinct types; published IDs and zero-default
wire/digest identities are unchanged. New seed options need fresh generation.
Exact-head local/Windows/Linux verification and package evidence are retained with
the implementation PR. Native acceptance is **not run**, reserved for Owen; the
normal game and active playtest are excluded from source verification.


## AP playthrough guards: 21 November 2026

New APWorld starts are restricted to Free Stalkers and the three native presets,
with seed-fixed Random selection and matching world/key routing. Native purchase
validation now precedes transfers/debits. Accepted silent transition denials prefer
inverse-route arrivals and reject full ALife/extra transition bounds, including
unregistered/overlapping triggers. See [implementation and acceptance](progression/ap-playthrough-guards.md).
Regression/generation/server/current-head CI evidence is on the PR. Native
acceptance is **not run**, reserved for Owen. Existing saves/seed bindings are retained.

## Quick Sidorovich pilot: 20 November 2026

The named pilot preset selects the additive `talk_sidorovich` goal (6). Closing
Sidorovich's native dialogue in Cordon completes the goal while other map checks
remain available. Existing goal IDs, legacy defaults and current seeds are
unchanged. See [quick pilot](history/pilot-sidorovich.md) for trigger/release policy and
acceptance. Automated evidence is recorded on the PR; native acceptance is
**not run** and reserved for Owen. The current Brain Scorcher session is preserved.

## Buyable AP shop contracts: 20 November 2026

Branch `codex/shop-purchases` adds the default-off `checks_shop_purchases` option
and nine new IDs, retaining the older ordinary-purchase checks unchanged. The
docked native trader page uses descriptive contracts, exact prices, the credited
official icon and scouted reward/recipient data only when enabled and known.
The catalogue remains authoritative; the web workbench exposes the toggle,
selected prices and currency budget. Existing default configuration identities
remain unchanged. New checks require a new seed and matching fresh Dev character.

A backward-compatibility regression also reproduces the previous add-on refusing
an unknown new option even when zero. The encoder now omits only that disabled
wire record; enabled shops still advertise it and require the matching add-on.

Regressions cover payment once, affordability, wrong trader/session/configuration,
receipt-history conflicts, confirmed-check recovery, offline writes, uncertain
payment persistence, save migration/refusal, hidden scouting, native delegation,
bounded refresh, live cash changes and clipped long-text scrolling. The full
verifier and current-head Windows/Linux evidence are recorded on the PR. An
independent Windows image decoder reproduced all 4,096 generated icon pixels.

Native acceptance is **not run**, reserved for Owen. No game launch or current
Brain Scorcher reset is part of this increment. See the [acceptance checklist](rewards/shop-purchases.md).

## Empty stash interaction and rainbow markers: 20 November 2026

Owen reported empty AP stashes. The old adapter marks the box opened but waits
for its 500 ms poll to create contents; the active GAMMA inventory refreshes its
loot contents on the next UI frame. Two retained regressions fail against that
implementation: opening without an actor update, and reopening a legacy saved
pending plan. The correction fills during use, keeps the existing action identities
and bounded retry path, and counts actual claims instead of opens in the tracker.
Failed protected-helmet creation also restores its prior permission, and refused
saves cannot create loot through the interaction path.

Both AP stash kinds now reference an original rainbow backpack DDS through an
additive texture descriptor. The descriptor loader and resource lookup were
checked against pinned Monolith `7289a03` (`MainMenu.cpp` and `UITextureMaster.cpp`).
The generated texture was inspected at full size and downsampled to 12px; that
preview is artwork evidence, not an in-game capture. Packaging permits only the
exact regenerated binary icon and still rejects foreign assets and links.

The complete verifier, coverage and current-head Windows/Linux results are
recorded on the PR. Native stash opening, rainbow rendering and current-save
recovery remain **not run**, for Owen. No new seed or character is required;
already-recorded created objects are never inferred missing and replaced.

## Tracker clarity and reverse navigation: 20 November 2026

Branch `codex/tracker-redesign` replaces the dense mixed checklist/progression
columns with separate Checks/Progression pages and a shared goal/count header.
Checks are directly selectable native list rows with contextual requirements,
scouting and reward recipients. Region/status filters support backward right-click
navigation through the engine's actual `OnMouse` extension; ordinary button events
alone do not deliver right-click. Default available checks, explicit empty states,
disabled page-edge actions and named highest rank reduce ambiguous controls.

Regressions cover reverse/wrapping navigation, mouse delegation/hit boundaries,
hidden/disabled controls, direct selection and its location ID across live updates,
cleared stale feedback, empty/unbound views, long text, independent viewports,
refresh caching, scroll preservation and garbage collection before native-model
updates. Layout contracts account for mutually exclusive page bodies and retain
the original native-tab clearance and userdata-lifetime regressions. The full
verifier and exact-head Windows/Linux results are recorded on the PR.

Native acceptance is **not run**, reserved for Owen. No game launch, seed reset,
progression/receipt mutation, APWorld/client change or save-format migration is
part of the redesign. Any diagram/preview is synthetic layout evidence only.

## Locked-zone loading loop: 20 November 2026

Owen's attempted locked-Agroprom trip **failed** in GAMMA Dev. The retained private
log shows repeated transition inspection failures followed by denied packets,
same-zone autosaves and reloads. The class helper was incorrectly named
`IsLevelChanger`; the extracted baseline exports `isLc` and native class IDs.
The late void packet hook reused the actor's position inside the trigger. Pinned
Monolith `alife_update_manager.cpp`, `level_changer.cpp` and `UIGameSP.cpp` confirm
that the hook cannot cancel loading, and silent changers bypass the enabled flag.

Branch `codex/fix-locked-zone-loop` uses class IDs, guards native spawn/scripted
entry points, and redirects an already accepted denied packet to a graph point
outside transition volumes in the source map. No cached pre-save position or
save-format change is needed. Tests model the silent-trigger reload cycle,
an existing trigger-position save, normal disables/unlock ownership, extra-mod
side effects, delayed calls, unknown targets and delegate composition. The
no-recovery-point case reports that an earlier save is required, rather than
repeating an unsafe packet. Full verifier and current-head Windows/Linux CI
results belong on the PR; focused runs do not meet the complete coverage gate.

The stuck development process was closed with Owen's permission. Before changes
to installed files, 1,442 private backup files were copied and SHA-256 verified;
the current server recorded eight checks and eight rewards. Do not reset the
session or replace its saves. Native verification of the fix is **not run**,
reserved for Owen; no automatic game launch is permitted. See
[zone access keys](rewards/zone-access-keys.md) for the remaining recovery limitations.

## Source-check causes in PDA announcements: 19 November 2026

Branch `codex/pda-check-announcements` adds the earning check to the end of sent
and received notices. It uses the authenticated source slot's game/location,
catalogue-backed action wording for GAMMA and data-package labels for other
games. Starting/server items retain an honest source label. It distinguishes
hostile totals, first kills and distinct-type quotas.

Regressions exercise every published GAMMA check, all cause templates/directions,
foreign ID collisions, metadata arriving after receipts, self-award deduplication,
malformed sidecars, translation fallback/value labels, literal placeholders,
version-1/2 compatibility and version-3 mixed batches. A save/load case preserves
seen identities, waits for loading dismissal and applies only the new receipt.
Complete verifier/current-head CI results and package hashes are recorded on the
PR; focused subsets do not satisfy the complete coverage gate by themselves.

Native verification is **not run**, reserved for Owen. This is presentation-only:
no published ID, generation rule, seed/configuration identity or save/receipt
schema changes. Matching companion and game files are required for version 3.
Keep the current AP server/seed and saved progress when upgrading the companion;
do not replay old notices to add their newly available cause.

## Tracker opening crash / native row lifetime: 19 November 2026

Owen reported a native crash on opening the AP tab after the layout deployment.
The private DEV log reaches the base native `Update` call in `gamma_ap_pda`.
Source inspection found Lua-created checklist rows passed to a non-adopting
scroll binding; native auto-deletion does not transfer their Lua ownership.
Use the native XML static factory for row containers instead.

Two new regressions **failed** before the correction, after actual Lua collection
and modeled native child traversal. Both pass after it, along with the existing
16 tracker UI/layout cases. The fixture models distinct Lua handles and native
pointers rather than treating native parentage as a strong Lua reference.
Complete verifier/current-head CI results and package checksums belong to the PR
evidence; a focused subset alone does not satisfy the project coverage gate.

Native re-verification is **not run**, reserved for Owen. The change is limited to
UI row construction and leaves the current seed, checks, reward history, receipt
order, saved fields and developer panel unchanged. Crash logs, save names and
runtime inventories remain outside Git.

## PDA tracker formatting and tab clearance: 19 November 2026

Branch `codex/pda-tracker-layout` fixes the reported concatenated checklist and
progression entries and summary overlap with the native tabs. Four regressions
reproduced ordinary LF characters reaching the native text parser and the
summary intersecting the tab band at the modeled 4:3, 16:9 and 21:9 scales.

The page now uses explicit Status/Region/Check cells, measured reason/reward
lines, and independent scroll viewports for summary, checks and progression.
It converts line breaks to the native marker and starts below the background-
relative navigation band. Additional XML-driven boundary tests cover long labels,
CR/LF conversion, increasing row heights, non-overlapping viewports/buttons,
scroll retention, unchanged-refresh caching, multiline cache boundaries and
clearing stale views. The model uses fixed glyph widths; it does not measure the
native renderer, fonts or live aspect-ratio transformations.

The complete local verifier **passed**: 1,048 covered Python/Lua tests, 57
untraced generator/server tests and seven Node tests (**1,112 total**), including
the 9,000-preset seed matrix and actual APWorld loading. Owned Python modules
measured 100% lines/branches, and all measured Lua executable lines reached 100%.
Lua branch coverage is not measured. Current-head Windows/Linux results and
retained package hashes belong to this PR's evidence.

Native layout/scroll/font acceptance is **not run**, reserved for Owen. No game
was launched, installed files deployed, private developer panel changed or
running AP session restarted. No gameplay rules, IDs or save/bridge schemas
changed. This section records the isolated fix before integration with PRs #51
and #52; combined-head evidence is recorded in the PR.

## Stash marker crash correction: 19 November 2026

Branch `codex/fix-stash-marker-crash` isolates the reported `gamma_ap_loot`
missing-node assertion from the separate notice-timing work. Two new regressions
**failed** against main: querying the DXML document root skipped insertion, and
a registered-but-unready hook still allowed a native marker call. The corrected
patch verifies all four definitions and gates both new receipts and saved plans.

The complete verifier **passed** 1,051 covered Python/Lua tests, 57 untraced
generator/server tests and seven Node tests (1,115 total). This includes 568 Lua
tests, 100% measured Python lines/branches and 100% owned Lua executable lines.
Lua branch coverage is not measured. A separate standalone LuaJIT probe using
the inspected installed DXML and SLAXML parsers also **passed** root selection,
all four definitions, idempotence and native-node preservation; engine globals
were stubbed and no game was launched. Current-head Windows/Linux CI results are
recorded in the PR; native kill/reward/marker acceptance remains **not run**. This source-only
increment does not deploy, launch the game or alter the current AP session,
saves, local developer panel or normal installation.

## Defer AP popups until the world is visible: 19 November 2026

Branch `codex/defer-notices-until-world-ready` fixes the reported received/sent
reward and join popups appearing during loading. Two reproducing regressions
failed on `6b73c5a`: a living actor with precaching active, and a living actor at
the entry prompt even with zero precache frames. Both displayed all three kinds
of message before screen dismissal.

One transient presentation gate now waits for native dismissal, a later device
frame, zero precache frames, an unpaused device and a living actor in a present
level. Loading state and notice acknowledgements remain separate from receipt
application. Mocked-engine regressions cover both loading stages, same-frame
dismissal, failed/missing native APIs, pause/actor/level/precache conditions,
new-game/load/prompt/destroy resets, deferred display, saved identities and no
repeated rewards. The all-Lua pass completed **572 tests**, with 100% measured
executable lines; Lua branch coverage is not measured.

The complete local verifier **passed**: 1,055 covered Python/Lua tests, 57
untraced generator/server tests and seven Node tests (**1,119 total**), including
the 9,000-preset seed matrix. Every owned Python module measured 100% lines and
branches; all measured Lua executable lines reached 100%. Current-head
Windows/Linux checks and retained package evidence are recorded with the PR.
In-game acceptance is **not run**: Owen still needs to hold
the entry screen open while rewards arrive, dismiss it and check one-time popup
delivery, then repeat after reload/transition and with keypress loading disabled.
No game was launched, installed code deployed, session restarted or private
developer panel changed for this source fix. No IDs, bridge or save schemas
changed; already-displayed history remains intact.

## Startup join notices: 19 November 2026

Branch `codex/startup-notifications` adds an optional authenticated-player
startup/reconnect PDA message, based on reviewed main `2efe9ce`. The complete
`tools/verify.py` run with a separate pinned AP 0.6.8 tooling runtime **passed**:
1,036 covered Python/Lua tests, 57 untraced generation/server tests and seven
Node tests. Python line/branch coverage is 100%; the new Lua presence module has
100% executable-line coverage. Lua branch coverage is not measured.

Actual solo and mixed-game AP connections publish the correct slot name and a
new epoch on reconnect. Mocked-engine tests cover live-heartbeat requirements,
stale/duplicate/outdated snapshots, wrong session/configuration, localization
fallback, literal placeholders in names, save/load, clock rollback and failed
display/file operations without blocking item/check handling. The follow-up
removes PDA ownership gates from both join and transfer broadcasts; regression
tests reproduce the original suppression with omitted and AP-locked PDAs, then
check broadcast delivery, save/load deduplication and no replay on PDA acquisition.
The optional sidecar adds no save-schema or item/check protocol changes.

Native PDA startup/reconnect rendering is **not run**, and this branch is **not
deployed**. Hosted checks must be evaluated for its current PR head separately.
The source work uses an isolated worktree and verification runtime; it does not
alter either game installation, the existing local developer panel or local
third-party compatibility overrides.

## Second expansion source stack: 19 November 2026

Steps 31–40 implement the requested tracker, regional/progression displays,
scouting/shared hints, finite shop/goodwill checks, distinct discovery quotas,
tool/workshop/known-recipe permissions, resumable permission supplies, four supply
package categories, capped carry capacity, progression budgets, opening protection
and independent pacing settings. See the [stack and native matrix](expansion-two-acceptance.md)
and [plan](expansion-two-plan.md). The initial implementation was an **unmerged
draft stack** on PDA localization #38, with compatibility investigation #39
independent. The subsequent [user-authorized merge review](expansion-two-merge-review.md)
records source validation, fixes and canonical PR outcomes separately.

The original implementation verifier **passed** in its separate tooling runtime: **980
covered Python/Lua, 54 untraced generator/server and seven Node tests, 1,041 total**.
Owned Python runtime modules reached 100% measured lines/branches and Lua reached
100% measured executable lines. Lua branch and numeric JavaScript coverage are
not measured. The suite retains 9,000 preset seeds, category/goal/pacing matrices,
168 additional combined seeds, actual APWorld archive loading, reproducible
packaging and real server sessions. Each PR's final-head Windows/Linux evidence
and downloaded CI package checksums are retained separately under
`D:/GAMMAAPTools/diagnostics/expansion-two`.

New actual-generation regressions verify gifts and starting-from-pool depletion,
schema-4 identity, report packaging and explicit placement spoilers. Combined
two-GAMMA/APQuest traffic exercises initial items, every check/reward, server
save/restart and older synthetic acknowledgement replay. A combined LuaJIT test
resumes a partial package, preserves normal reload effects and rolls back
permissions/carry. These use synthetic game snapshots or mocked native APIs.
Browser checks exercised the new local controls, exclusions, invalid-configuration
refusal and recovery. No native game acceptance is inferred from those results.

Native verification, playtime calibration and release acceptance are **not run**,
reserved for Owen. No game was launched or loaded; no installation, profile,
save, deployed companion/APWorld, running user AP session or local-only developer
panel was changed. Protected normal game roots were untouched. The original
checkout and existing user work were preserved; implementation lives in isolated
source worktrees and the stacked branches. That initial implementation task did
not merge PRs or publish a release; the later authorized merge pass is separate.

## PDA grammar and translation resources: 19 November 2026

Implemented English grammar and translation-ready whole-sentence game resources;
see [PDA notices](interfaces/pda-reward-messages.md). A baseline reproducer confirmed the old
`a 100 Rupees` and forced player-possessive templates. Regressions now cover plural,
currency, acronym and arbitrary-name labels, game-selected translations, fallback,
resource parity, opaque placeholders, foreign item-ID collisions and legacy/v2
sidecars. Saved notice identities, receipt/check IDs and save schemas are unchanged.
Upgrade companion and add-on together for version 2 semantic presentation.

Full local verification **passed** using a separate tooling runtime: 772 covered
Python/Lua tests, 32 untraced generator/server tests and five Node tests, **809
total**, including the 6,000-preset seed matrix and actual AP server sessions.
Every owned Python runtime module measured 100% line and branch coverage; Lua
executable-line gates passed. Lua branch coverage is not measured. Reports and
package checksums remain outside source control and in CI artifacts.

The source branch builds on a separate test-fixture correction for Windows early
HTTP rejection races. Current-head Windows/Linux CI is a separate delivery gate.
Native PDA rendering, selected-language/font behavior and the in-game acceptance
list are **not run**, reserved for Owen. No game launch, deployment, installed
panel change or protected multiplayer write occurred.

## Sequential merge review: 19 November 2026

At Owen's explicit instruction, PRs #2–#35 were reviewed, fixed where required,
verified and merged individually in dependency order. PR #36 reconciles the
checklist and this audit. The [merge record](history/merge-review-record.md) lists each
reviewed head, merge commit, local counts and substantive fixes. Windows and
Ubuntu CI passed before each merge; an additional REST audit confirmed successful
check runs on all 34 recorded review heads. The final checklist uses the same gates.

The complete current verifier passes **719 covered Python/Lua + 32 untraced
generator/server + five Node tests: 756 total**. Every owned Python runtime module
measures 100% lines/branches; measured Lua executable lines pass their gates.
Lua branch and numeric JavaScript coverage are not measured. The seed matrix
retains 6,000 preset seeds, 231 category singles/pairs and 60 full-option goal
seeds. Real AP server/restart and web generation use actual upstream traffic and
seed archives, with synthetic game snapshots and mocked native APIs.

Review regressions cover exact signed-53-bit foreign notice IDs, skill retry
progress, story-key prerequisites, formerly failing zone fills, reused native
pickup flags, invalid travel vertices, settings-bound outgoing snapshots,
confirmed starting-money reductions and clearing stale client-owned notices.
Existing earlier regressions remain in the suite. The complete local logs,
review notes and exact-head audit are under `D:/GAMMAAPTools/merge-review`.

The actual private candidate at PR #34 review head `ec1f47e` rebuilt identically
twice; all 60 payload hashes/sizes and its exact source revision were verified.
Its manifest keeps engine acceptance not run and publication unapproved. This
is packaging evidence, not acceptance of a finished game.

No game was launched or loaded, no add-on was deployed, and no normal/development
game root, MO2 profile or save was changed during this merge pass. Existing
worktrees and the running local app were preserved; they do not automatically
update to merged main. Expanded engine acceptance and independent human release
review remain not run. The earlier pilot acceptance below remains valid on its
original evidence basis. Earlier sections retain their dated counts/observations;
they are superseded by this entry for current source and merge status.

## Generator extended QA and fixes: 19 November 2026

The full verifier passed **653 covered + 32 untraced Python/Lua tests**, plus
**five Node frontend regressions**: 690 tests total. All owned Python runtime
modules reached 100% measured lines and branches, and existing Lua executable-line
gates passed. Lua branch and numeric JavaScript coverage are not measured.

Browser testing reproduced No Starting Weapons permanently overwriting normal
firearms/melee choices. The fix preserves draft state separately from normalized
previews. On/off controls and a downloaded YAML now restore the original modes.
Pending/invalid edits clear old totals. Reserved player names now block downloads,
and exported names match upstream trimming. Incomplete JSON bodies are refused;
timeouts and nesting limits return bounded errors. Brackets/escapes in strings
remain valid. A backend-stop test also found a stale connected banner, now fixed;
restart plus another edit recovered the existing draft and generation controls.

All six presets passed browser count checks. Six presets times two boundary
seeds generated exact preview IDs, reward IDs and settings. Three repeated-seed
cases reproduced placements/settings. Two actual concurrent HTTP requests
produced one seed and one busy refusal; a later request succeeded. The complete
suite also retains 6,000 preset seeds, category/goal matrices, ten real-server
cases, packaged-client/APWorld loading and reproducible-package checks.

A browser download using the maximum 64-bit seed succeeded. Search/no-match,
custom/duplicate milestones, invalid seed/name controls, lock restoration and
server recovery were exercised. Private logs are under `D:/GAMMAAPTools` as
`web-qa-reproductions.log`, `web-qa-real-generation.log` and
`web-qa-full-verification.log`; the browser image is
`diagnostics/generator-qa.jpg`. No game launch, save change, mod deployment,
merge or public/hosted publication occurred. The app remains local-only.

## Generator web app: 19 November 2026

The complete verifier passed with 645 covered tests and 17 untraced
generation/server tests: **662 passed**. All owned Python runtime modules,
including the four web modules, reached 100% measured line and branch coverage.
Existing Lua executable-line gates still passed; Lua branch coverage is not
measured. JavaScript module syntax checks now run in the verifier as well.

The additional integration case generated and inspected a real downloadable AP
seed ZIP. In browser checks, the full preset displayed 257 checks / 87 eligible
reward types; invalid zone settings and duplicate milestone thresholds blocked
generation. Starting-lock controls, reward search, calculator keyboard input,
actual seed ZIP download and actual YAML download were exercised. No browser
console errors/warnings were observed. The narrow layout had no page overflow;
the roster table retains its own horizontal scroll. This is manual browser
evidence, not numeric JavaScript coverage or GAMMA engine acceptance.

The web generation runtime and session storage use separate tooling directories.
The local verifier log is `D:/GAMMAAPTools/web-generator-verification.log`.
No game launch, save changes, deployment, server start or merge occurred.
See the [workbench guide](generator/generator-web-app.md) for setup and estimate limits.

## Expanded candidate automation: 19 November 2026

Step 30's complete local verifier passed on Windows with Python 3.12.3 and the
pinned Archipelago 0.6.8 runtime. It ran 592 covered tests and 16 untraced
generation/server tests: 608 passed. Every owned Python runtime module reached
100% line and branch coverage; every measured non-generated Lua module reached
100% executable-line coverage. Lua branch coverage is not measured.

The generation matrix ran 1,000 seeds for each of six presets, alongside category
and goal combinations. Ten actual loopback-server cases exercised the companion
and expanded mixed-game/recovery paths with synthetic game snapshots. Lint,
formatting, typing, catalogue parity, reproducible packages, portable companion
loading and upstream APWorld archive loading also passed.

The verifier used `D:/GAMMAAPTools/stack-verification-runtime`; the private local
log is `D:/GAMMAAPTools/release-step-verification.log`. Current-head Windows/Linux
CI is linked from [PR #34](https://github.com/Lolager23/gamma-archipelago/pull/34/checks).
Check that head's results separately from this local evidence.

All thirty increments now have implementation PRs in the
[index](implementation-status.md). No expanded engine acceptance was run: Owen
explicitly reserved that work for after each merge and requested no further
automated game launches. Older observations below remain dated pilot evidence.
The [v1 checklist](verification/version-one-release.md) records the remaining acceptance gates.

## Acceptance update: 19 November 2026

The user confirmed game reloading and third-map validation. On follow-up, the
user explicitly accepted the third-map trigger on the basis that it shares the
working trigger code and instructed that it be marked complete. Ordinary game
save/reload and third-map acceptance are therefore closed by user confirmation.

This is an acceptance decision, not a new captured Cordon server event. The
available server log still records Garbage/Rostok and two awards; the latest
game snapshot reports two applied items. No Cordon/Medkit or pilot-goal packet
was independently captured in this update. Preserve that distinction when
reporting observed results. Older-save rollback, client/server restart, network
recovery and wrong-session tests remain separate acceptance cases.

## Live pilot observation: 18 November 2026, 23:34 UTC

The user reported that the triggers and rewards work. Independently inspected
the current local server log, its persisted `.apsave`, the game log and both
bridge snapshots. The deployed source is `a7995ef` on the MCM branch; these
observations do not imply that this documentation branch implements that PR.

| Check | Server confirmation | Game application evidence |
|---|---|---|
| Rostok: First Arrival, ID 28052003 | One recorded Bandage award; present in persisted server checks | Game log records `Received bandage`; acknowledged receipt history includes item 28051003 |
| Garbage: First Arrival, ID 28052002 | One recorded Basic Toolkit award; present in persisted server checks | Game log records `Received itm_basickit`; acknowledged receipt history includes item 28051001 |
| Cordon: First Arrival, ID 28052001 | Not present in the inspected server check set | Third-map acceptance closed by the user on 19 November based on shared trigger code; no independent Cordon capture |

The persisted AP server history contains two items. The outgoing game snapshot
reports two applied receipts, Garbage/Rostok checks and `goal|0`. Incoming history
contains Bandage followed by Basic Toolkit. This proves two actual game-to-server
checks and two acknowledged server-to-game applications. It does not establish
the third check/reward, overall goal, another player's delivery or controlled
game save/reload recovery. The server save is beside the generated seed archive.

Private evidence was copied outside Git under `D:/GAMMAAPTools/diagnostics`.
The local session setup had backed up and SHA-256 verified 737 development
appdata/profile/overwrite/configuration files before launch. No personal saves,
runtime inventories or session archives are committed.

The user also confirmed the MCM toolkit button works. That manual action is
independent of AP receipt state and is not counted as a received AP reward.

## Current environment and compatibility

**19 November source follow-up:** see the
[compatibility investigation](verification/gamma-compatibility-investigation.md). The newer
00:35 UTC log contains none of the four historical signatures. Read-only source
inspection still finds three enabled consumers without enabled loose providers,
two providers installed in disabled optional mods, and a reproducible LuaJIT syntax
failure in the zoom script. No third-party repair or new native verification was
performed. The differing PDA bindings remain configuration dependent.

The official GAMMA installation completed successfully, as confirmed by the user.
The isolated GAMMA 0.9.5 menu was observed. The engine identifies as Modded Exes
MT-TEST2026.05.15, core 9959; Anomaly baseline is 1.5.3. Launch through
`D:/GAMMAAP/ModOrganizer.exe` with `Archipelago DEV` selected so the virtual mod
files are applied. The desktop AP DEV shortcut now opens that folder.

Game/appdata isolation is provided by `D:/AnomalyAP`, separate from the original
multiplayer installation. MO2's game plugin reports that profile-local saves are
unsupported; do not rely on that checkbox for isolation. The custom DX11 dev
entry uses `user_ap_dev.ltx`; ordinary dev entries use `user.ltx`. Their PDA key
bindings currently differ. No settings or saves are shared with the original.

An earlier inspected game log contained four distinct third-party script failures
(the 19 November follow-up above supersedes its claim to be the latest log):

| Script | Observed reason | Owning active component |
|---|---|---|
| `a_faction_prices` | Missing `faction_stocks` | GAMMA UI |
| `mags_patches` | Missing `magazine_binder` | UDP-9 compatibility script |
| `zz_ui_inventory_better_stats_bars` | Missing `better_stats_bars_mcm` | GAMMA Keybinds fixes |
| `zzz_mspizza_godis_zoomcalc` | Invalid Lua `/*` comment syntax near line 113 | 3DSS for GAMMA |

These four also appear in the pre-session log. They have not been repaired by
this planning increment. Extra Level Transitions is enabled and its scripts have
load entries without an associated failure; that alone does not prove every
transition/marker works. Investigate relevant baseline compatibility before
shipping expanded reputation, equipment or other dependent adapters.

## Documentation branch verification

The documentation-only expansion branch was also checked with the full verifier,
using a separate `D:/GAMMAAPTools/plan-verification-runtime` so the running pilot's
runtime was not rewritten. Its unchanged foundation code passed 91 covered tests
and two real-server tests, with 100% owned Python line/branch coverage and 100%
executable-line coverage for its three non-generated Lua modules. These are the
foundation branch's counts; they do not replace the MCM branch's separate results
or verify planned expansion features.

## Earlier foundation evidence

### Baselines

The initial foundation record on 18 November 2026 observed the Anomaly 1.5.3
vanilla menu and GAMMA launcher v8.6 from the isolated directories. Installation
was still downloading at that point; the current environment above supersedes
that pending status.

After foundation development, the protected installation's 163,937-file baseline
has zero added, missing or size/timestamp-changed files and zero filesystem links.
All 859 backed-up appdata/profile files still match their original SHA-256, and
the backup copies also match. Detailed private inventories remain outside Git.

Archipelago reference: tag 0.6.8, commit
`54803be064fc7e80c4628777ed0b46a9390f255f`. Local Python: 3.12.3 on Windows.

The initial published documentation bootstrap `e467777` inherited the machine's
work author/committer email despite the local personal user setting. Local
`author` and `committer` overrides now explicitly use the requested personal
address, with commit/push checks. Global work settings and published history are
preserved. The private remote belongs to personal account `Lolager23`.

### Automated evidence

`tools/verify.py` passes locally with 91 regression/integration tests under coverage
and two additional real-server tests. The world generation regression checks
1,000 seeds. Every owned Python runtime module currently has 100% line and branch
coverage. The three non-generated Lua modules reach 100% executable-line coverage;
Lua branch coverage is not measured. These numbers describe this finite pilot,
not the finished randomiser's correctness or game compatibility.

The real server tests generate an actual seed, host upstream MultiServer on a
loopback websocket, authenticate the real CommonClient, send all checks, receive
items, report the goal and reconnect. Both solo and mixed APQuest sessions pass.
Game snapshots in these tests are synthetic; the Anomaly engine is not running.

Packages are rebuilt twice and compared byte-for-byte. The `.apworld` is loaded
in a separate process through upstream's archive loader, without a loose copy
of the GAMMA world. Generated catalogues and MO2 package contents are checked.

Regressions cover canonical protocol parsing, malformed/partial data, unknown IDs,
duplicate and conflicting histories, wrong seed, old-save rollback, failed item
creation, bounded polling, save/load callbacks, path escapes, hardlinks, symlinks
and junctions. Real-server testing found and fixed use of the optional seed filter
instead of `server_seed_name`. A separate reconnect regression prevents empty
connection state from truncating the previously accepted item history.

Upstream warns that its optional `_speedups` extension is absent; the supported
pure Python fallback is used. Real-server tests run without coverage tracing due
to the local Python/C-backed YAML interaction described in the development guide.

## Earlier foundation acceptance backlog (historical)

The callback-probe increment has its own [source findings and evidence matrix](callback-probes.md).
Its local verifier passes 140 covered tests plus two real-server tests, with 100%
Python line/branch coverage and 100% executable-line coverage for the five owned
Lua modules. This remains automated evidence; no callback-probe in-game acceptance
has been marked passed.

- The Windows/Linux workflow is active at `.github/workflows/verify.yml` after
  the user authorised the required GitHub `workflow` scope. Hosted run evidence
  is linked from [PR #1](https://github.com/Lolager23/gamma-archipelago/pull/1/checks);
  inspect the current head's results separately from the local results above.
- Ordinary game save/reload and third-map acceptance are complete by user
  confirmation; see the acceptance update above for the evidence basis.
- Independently capture the remaining Medkit delivery and pilot completion.
- Older-save rollback, client/server restart, disconnect and wrong-session checks
  from the development guide, using disposable development saves.
- Verify transfer and player attribution in a live mixed-game multiworld.
- Measured crash/rollback recovery policy before MVP.
- Every expanded category, PDA message and alternate goal remains planned until
  implemented and accepted through the [expanded checklist](expansion-plan.md).

At that foundation observation, PR #1 was merged by the user's instruction while
callback-probe PR #2 and MCM PR #3 were drafts. Later validation must identify its
actual source commit. No normal multiplayer saves are used, and no claim of
in-world multiplayer compatibility is made.

### Practical progression CI allowance

The first PR #70 head completed local verification, but all four Windows/Linux
push/PR jobs hit the inherited 25-minute execution limit. GitHub annotations
confirmed timeout cancellation rather than an assertion failure. The allowance
is now 40 minutes; seed counts, tests and coverage gates are unchanged. Exact-head
CI results are recorded separately after the rerun. No game deployment occurred.

### Expanded content progression — 22 November 2026

Complete verifier passed with the separate pinned AP runtime: 1,614 covered
regressions, 82 untraced generator/server cases and seven Node tests (1,703 total).
The unchanged nine-preset matrix contains 1,000 filled seeds per preset. Python
aggregate measured coverage was 99.94%; all owned per-module line/branch gates
and critical 100% gates passed. Lua executable-line gates passed; branch coverage
is not measured. The private developer panel's 111 compatibility tests also passed
against source and the installed core using a scratch legacy configuration fixture.

Seed 260 reproduced a constrained Expert Tools fill failure. The upstream fill
hook now orders only this player's constrained tiers before flexible progression;
late-tier access restrictions remain. Both Full Story and Full Labs regression
cases and the complete matrix passed. Disabled additions retain legacy wire
records, and independent story arcs enable story mode before character creation.

Functional source fingerprints matched after verification. Source review covered
state ownership, named tool-cache contents, psi separation, optional effect guards,
manifest parity, completion callbacks and old configuration identities. The World
framework coordinator retains some methods over the size guide; content policy
and engine effects live in separate cohesive helpers. Windows/Linux exact-head CI
and retained artifact parity are pending publication. Native acceptance is not run
and belongs to Owen. No installed game, current session or private panel changed.

### Reward quantities and paced reports — 22 November 2026

The complete verifier passed 1,635 covered regressions, 82 untraced generation/server
cases and nine Node tests (1,726 total), including the unchanged 9,000-seed preset
matrix. Aggregate Python coverage was 99.94%; every owned per-module line/branch
and critical 100% gate passed. Lua executable-line gates passed; branch coverage
is not measured. All 290 frozen functional, test and generation-input fingerprints
matched after the run. The private panel's 111 compatibility tests passed against
source and the installed core using a scratch fixture; original panel files were
unchanged.

Source review covered mandatory-before-optional pool budgeting, exact counts,
conditional non-filler artefact allocation, common AP options, legacy identities,
manifest parity, data-only preview rendering and one-tier analysis chains. Browser
QA on an isolated loopback preview exercised a count above the suggested slider
range, capacity refusal and recovery. The transport example now explicitly requests
the Basic Toolkit that its real-server tests exercise; both solo and mixed-server
regressions pass under fresh quantity mode. Native playtime calibration is not run.

This stacks on #71. Exact-head Windows/Linux CI and retained package parity are
pending publication. No merge, deployment, session reset or game launch occurred;
installed Dev, private panel, current session and protected normal game are untouched.

### Reachable opening equipment — 22 November 2026

The complete verifier passed 1,670 covered regressions, 82 untraced generation/server
cases and nine Node tests (1,761 total), including all 9,000 preset seeds. Every
owned Python module measured 100% line and branch coverage. Lua executable-line
gates passed; Lua branch coverage is not measured. All 292 frozen functional,
test and input fingerprints matched. This generation-only increment produces a
byte-identical native MO2 package to the predecessor whose 111 private-panel
compatibility tests passed; the private panel itself remains unchanged.

The planner regression exercises thirty seed/start combinations across Cordon,
Clear Sky and Rostok. All nine local permissions arrive within three capability
waves without any zone-key receipts. Ten actual Cordon archives place PDA,
firearms and detector permissions in wave one and all nine permissions by wave
two. Extracted archive placements and configuration identities match their reports.
The separate paced analysis takes 13–21 waves to clear 253 checks, with the Living
Legend goal at waves 5–11. Waves are not measured hours or proof of native balance.

Review covered planning before mutation, local/non-local constraints, plando/gifts,
exclusions, small custom pools, already-unlocked nearby routes, sparse exploration
fallback and actionable refusal without partial placement. A custom two-armour-lock
pool with zone keys off exposed the need to consider already reachable nearby maps;
its regression now passes while starting-region placement remains preferred.

Stacks on #72. Exact-head Windows/Linux CI and retained package parity are attached
to the PR when complete. Native acceptance remains not run for Owen. No deployment,
merge, game launch or session reset occurred; existing Dev progress and normal game
remain untouched. The opening target of one to two hours still needs timed playtests.

### Filler-only Stalker Rank checks — 22 November 2026

All eight ranks, including Novice, are excluded from progression and useful-item
placement for new generations, independently of goodwill, legacy playability and
optional-check policies. Full Story retains 253 checks with 220 reliable placement
slots. Native rank detection, its goodwill access proxy and existing archives
are unchanged. Starting-map arrival is available to the activity-pool equipment
planner so Clear Sky and Rostok keep early gear access without relying on Novice.
Sparse exploration detection ignores filler-only rank checks in both allocation
and item rules; maps plus ranks with a locked PDA retain their route fallback.

The complete verifier passed 1,742 covered regressions, 83 untraced generation/server
cases and nine Node tests (1,834 total), including all 9,000 preset seeds. Every
owned Python module measured 100% line and branch coverage. Lua executable-line
gates passed; Lua branch coverage is not measured. Frozen functional/test/input
hashes matched. The MO2 and probe packages are byte-identical to the parent.
Regressions cover all rank-placement policy combinations, disabling the category,
solo/mixed fills, capacity, sparse maps/ranks/PDA fill and thirty early-equipment
seed/start combinations.

Stacks on #75. Exact-head Windows/Linux CI and retained package parity are attached
to the PR when complete. Native acceptance remains not run for Owen. No deployment,
merge, game launch or session reset occurred; installed Dev files, the private
developer panel, existing progress and protected normal installations are untouched.

### Quest-restricted northern travel — 22 November 2026

The active Free Stalker northern psi field requires both X16 Miracle Machine
and X19 Brain Scorcher shutdowns. Fresh AP worlds and PDA routes now model both
through local events; the Scorcher event inherits Living Legend's cumulative
Agroprom/underground route and quest permissions. Sparse key planning queries the
same CollectionState graph. New 04's archived Agroprom key at Generators reproduces
the missing native gate; the regression rejects that route while Agroprom is absent.
Old omitted-field seeds retain their identities and declared legacy rules.

The complete verifier passed 1,765 covered tests, 83 untraced generation/server
cases and nine Node tests (1,857 total), including the unchanged 9,000-seed matrix.
All owned Python runtime modules measured 100% lines and branches; Lua executable-
line gates passed. Lua branch coverage is not measured. Frozen source hashes matched.
Sparse maps-only/PDA-locked configurations without an adjacent opening key are
refused with an actionable error, since no extra check can break the quest/key cycle.

Stacks on #76. Current-head Windows/Linux CI and retained package hashes are linked
from the PR when complete. Native acceptance is not run and belongs to Owen. No
merge, deployment, game launch, current-session change or private-panel edit occurred.
Protected normal installations remain untouched.


### Cumulative equipment classes and generic tool receipts — 22 November 2026

Fresh equipment permissions progress through firearm, outfit, helmet and backpack
classes. All default to level one and may start at zero. Backpacks include free
physical copies; knives are always usable and supplied when absent. Native
creation offers are filtered before construction. Knife, armour and firearm-grade
checks backfill eligible lower tiers. Equipment condition defaults to 65% with a
0–100 setting and an exact-threshold float-rounding regression. Generic tools
unlock and supply Basic, Advanced and Expert in receipt order. Old omitted-field
contracts retain their binary permissions, named tool rewards and identities.

The complete verifier passed 1,819 covered tests, 83 untraced generation/server
cases and ten Node tests (1,912 total), including all 9,000 preset seeds. Every
owned Python runtime module measured 100% line and branch coverage. Lua executable-
line gates passed; Lua branch coverage is not measured. Frozen functional, test
and input hashes matched. Regressions cover zero/default class starts, cumulative
receipts, expensive-shop exclusions, creation filtering/restoration, free-supply
failure and uncertainty, save validation, skipped-tier credit, condition boundaries,
legacy manifests, actual server receipt ordering and paced one-tier steps.

Stacks on quest travel PR #77. Current-head Windows/Linux CI and retained package
hashes are linked from the PR when complete. Native acceptance remains not run for
Owen, including creation-menu integration, real section mappings, backpack delivery
and older-save reload. No merge, deployment, game launch, current-session change,
private-panel edit or write to the protected normal installations occurred.


### Regional story readiness and artefact rewards - 22 November 2026

Fresh generic mutant logic permits at most five distinct supported opening types
plus two per additional supported reachable region. Region/type matching prevents
double counting and does not reject actual early rare kills. Scorcher requires
Advanced tools, Medium outfit and Class C; Path Pripyat requires Expert, Heavy and
Class D. Machinegun and Exoskeleton checks require Scorcher, Red Forest and another
northern region. Later artefact quotas require recipes alongside their melter.
Optional physical artefact rewards reuse existing ordered delivery plans.

The complete verifier passed 1,856 covered tests, 83 untraced generation/server
cases and ten Node tests (1,949 total), including all 9,000 preset seeds. Every
owned Python runtime module measured 100% lines and branches. Lua executable-line
gates passed; Lua branch coverage is not measured. Frozen functional, test and
input hashes matched. Regressions cover each missing readiness item even with all
other keys and goodwill, terminal goal parity, recipe self-lock prevention,
monotonic regional quotas and AP/PDA parity, artefact manifests, malformed delivery
plans, failures/uncertain creation, repeated receipts, save/load and synchronous
pickup suppression. No detector or recipe permission is implied by an artefact.

A separate actual generation reused New 04's input seed. Its Agroprom key moved
from Generators First Arrival to Sidorovich's Cordon Expedition Contract. With all
other network rewards but no Agroprom key, both Scorcher and Generators remain
unreachable. The fresh archive is logically beatable with all checks reachable:
22 initial checks, 11 logical spheres, 12 paced steps and Living Legend at paced
step 8. Archive SHA-256: 68734093bec0803719c5a236378833fb3bb5ba654fde76f04ece8a6096a977d9.
The original archive, prior analysis and running session remain unchanged.

Stacks on equipment PR #78. Current-head Windows/Linux CI and retained package
hashes are linked from the PR when complete. Native acceptance remains not run for
Owen: practical mutant diversity, story/equipment tracker timing, real artefact
condition/container radiation and asynchronous pickup callbacks. This is source
and isolated-tooling work only: no merge, deployment, game launch, private-panel
edit, session change or protected normal-installation write occurred.


### Enemy-total pacing in step analysis - 22 November 2026

Paced analysis completes at most one configured enemy-total milestone per GAMMA
player per step, in numeric order. Custom totals and gaps use the same rule.
Ordinary Archipelago logical spheres, access rules, fill and native kill callbacks
are unchanged. Other games and independent GAMMA slots retain their own behaviour.

The complete verifier passed 1,862 covered tests, 83 untraced generation/server
cases and ten Node tests (1,955 total), including all 9,000 preset seeds. Every
owned Python runtime module measured 100% lines and branches. Lua executable-line
gates passed; Lua branch coverage is not measured. Frozen functional, test and
input hashes matched. Six new regression cases cover default/custom/boundary
totals, independent slots, matching foreign-game names/IDs and a blocked lower
milestone; ten existing seeded analysis cases also enforce one enemy total per step.

The ten previously generated Full Story worlds were reanalysed with exactly their
original placements. Original archive hashes and complete logical-sphere reports
were preserved. All remain beatable with every check reachable. Browser verification
passed 40 enemy-step assertions and ten completion views: the default 10/25/50/100
totals appear in steps 1/2/3/4. World four gains one step; the other nine totals
and goal steps stay the same. These steps are a pacing model, not measured time.

Current-head Windows/Linux CI and retained package hashes are linked from the PR
when complete. The game, companion and probe packages match deployed main; only
the APWorld calculator package changes. No deployment, game launch, session change
or private-panel edit occurred. Native acceptance is not run and remains with Owen.
Protected normal installations remain untouched.


### Early recipes and paced activity totals - 22 November 2026

Fresh regional worlds with playability logic reserve General, Medical, Ammunition
and Artefacts recipe permissions within the first three paced reward waves. The
planner samples throughout that window, respects starting gifts, pool depletion,
exclusions, locality, item rules and existing planned placements, and validates
its complete plan before committing reservations. The older all-zones contract
retains ordinary placement. Impossible opening capacity or a conflicting late
planned recipe produces an actionable error.

Cumulative side-task totals advance one configured milestone per paced step.
Generic distinct-artefact checks advance in batches 1-5, 6-10 and so on, finishing
one batch before the next. Detector, region, melter and recipe requirements remain
authoritative. Named artefacts retain independent access. Ordinary logical spheres
and native activity triggers are unchanged; only the recipe reservation changes
new-seed placement. Existing archives and sessions are not rewritten.

The complete verifier passed 1,920 covered cases, 83 untraced generation/server
cases and ten Node tests (2,013 total), including all 9,000 preset seeds. Owned
Python runtime modules measured 100% lines and branches. Lua executable-line gates
passed; Lua branch coverage is not measured. Frozen functional/test/input hashes
matched. Regressions cover numeric custom/boundary milestones, incomplete batches,
independent players, foreign games, partial-world plans, deferred progressive
receipts, the exact third-step boundary, gifts/depletion, plando conflicts and
failed plans without partial placements. The maximum-inventory test helper now
sweeps only local events so a deliberately withheld preplaced recipe stays absent.

Ten actual fresh Full Story archives are beatable with all 253 checks reachable.
Every enabled recipe arrives in steps 1-3. Browser verification passed 40 recipe
deadline assertions, 30 activity waves and ten complete-world views; unpaced
initial enemy totals remain simultaneous. Replaying the ten inputs with the final
legacy-compatibility correction reproduced every displayed placement, logical
sphere and paced step. Original reports and archives remain preserved.

Stacks on enemy pacing PR #80. Current-head Windows/Linux CI and retained package
hashes are linked from the PR when complete. The CI job budget is 60 minutes after
observed 40-minute Linux timeouts; test cases, coverage requirements and the full
seed matrix are unchanged. The game, companion and probe packages match deployed
main byte for byte; only the APWorld package changes. No deployment, game launch,
private-panel edit, session change or protected normal-installation write occurred.
Native acceptance is not run and remains with Owen.

## 22 November 2026 — affected development verification

Owen requested affected-area testing for normal PRs and the full suite only for
GitHub releases. Local affected verification passed 153 tests (11 exhaustive cases
deselected) in 25.59 seconds of test execution. The three verification tools each
reached 100% executable-line and branch coverage. The new 51 selection/routing
regressions cover component boundaries,
shared dependencies, all Git change states, missing mappings, release events,
changed-module coverage thresholds and separate untraced network tests. No tests
or seed counts were removed. The 1,000-pilot and category-pair sweeps are now marked
as exhaustive generation tests. Full-release verification of this policy change
is intentionally not run; see the PR for actual targeted and current-head CI
results. No deployment, session change or native game run is involved.

## 22 November 2026 — story preset tiers

Living Legend is a new expanded preset with Mortal Sin and Operation Afterglow
checks disabled and goal 4. Full Story now selects the existing goal 8, whose
local solver events chain Living Legend, Mortal Sin and Afterglow in order.
Existing exports/drafts/sessions keep their explicit goal values. No goal IDs,
save schema, native callbacks or installed game files change. Matching YAML and
planner metadata are included. Focused preset, tier-fill/goal and scope tests
passed 54 cases; the PR records the affected component and current-head CI results.
The full release suite and in-game acceptance are not run.

## 22 November 2026 — mutant readiness and early Class A checks

Generic mutant checks 11–15 require Advanced Tools/Medium/Class B, and 16–25
require Expert Tools/Heavy/Class C. Shared catalogue metadata feeds solver and PDA
readiness. Class A condition/use checks no longer require Basic Tools; actual kit
use permissions and the condition threshold remain in force. Focused Python/AP
checks passed 34 cases and the affected native adapter suite passed 1,037 mocked
Lua cases with its executable-line gates. Real game acceptance is not run.
The generator labels paced progression and raw unpaced spheres separately; actual
progressive-reward placement is the next stacked increment requested by Owen.
The PR records the final affected-verifier and current-head CI evidence.

## 22 November 2026 — actual progressive sphere placement

The optional actual-placement constraint separates each progressive gear/tool
recipient chain across both network spheres (local events settled) and upstream
spheres. Progression presets enable it; sparse legacy presets remain unrestricted.
Repair preserves counts, item rules, fixed placements, reachability and early
recipes; failure restores placements/locks. The finalisation hook runs after balancing and preserves every previously
reachable check; pre-output validates without moving items. Focused coverage/regressions passed 28 cases with
100% lines/branches for the placement module, including every default preset,
non-Cordon/zero-class starts, mixed-game fill, recipe gifts/deadlines, fixed
contradictions, rollback and bounded failure. One actual mixed-game server case
also passed. The PR records final affected-verifier/current-head CI evidence.
Full release sweeps and native GAMMA acceptance are not run. Review seeds use
Living Legend and remain separate from the active session.

The first real-server pass caught four seeds where later upstream balancing
collapsed the initial spacing. Moving enforcement to the documented finalisation
phase fixed all 15 expanded mixed-game/server cases. Every accepted repair must
preserve the original reachable set for every game, not just GAMMA goals. The
failed run is retained as pre-fix evidence; it is not a passing verification.

The final affected verifier passed 2,016 covered cases and 19 untraced real-server
cases. Changed owned Python modules reached 100% line and branch coverage; native
Lua executable-line gates and package/archive checks passed. Full release sweeps
and native GAMMA acceptance remain not run.

The merge review found that the shared-item owner lookup used a synthetic test's
`items` key instead of upstream Archipelago's `item_pool`. A real two-GAMMA-slot
item-link regression reproduced `KeyError: 'items'` during finalisation. The
lookup and synthetic fixture now match the pinned upstream structure. Two real
shared-pool cases (backpacks and tools), including upstream linking, fill and
balancing, passed after the correction. Current-head affected verification and
Windows/Linux CI are recorded in PR #85 before merge. No installed files or
active sessions are changed by this correction.


### Useful-reward final-sphere regression - 23 November 2026

The actual two-GAMMA/APQuest Full Story seed 20261302 (Great Swamps start)
reproduced a final-sphere Progressive Backpack collision. Later-only repair had
no destination. The repaired candidate search also considers earlier unlocked
non-progression checks and retains all reachability/recipe/placement checks.
The exact real-server reproducer passed after this correction. A focused
candidate regression covers final-sphere fallback. Final affected verification
and current-head Windows/Linux results are recorded in the stacked PR.
No installation, session, developer panel or save was changed; native acceptance
is not run.


## 23 November 2026 - generator reward controls

Grouped category cards expose synchronized slider/exact-count controls for eleven
repeatable quantities, computed progression minima and the authoritative pool
budget. Node regressions exercise range expansion, dragging, invalid drafts,
category disable/re-enable, stale budgets and future category rendering. HTTP
regressions preserve a 72-stash export, refuse over-capacity preview/YAML/generation
before subprocess execution, and recover after correcting the draft. Static checks,
affected-module coverage and a real private generation are recorded in the PR.
Earlier native browser review accepted 72 stashes beyond the suggested range;
final visual review remains incomplete after Computer Use was stopped. No game
was launched, installed files changed or active session replaced. Native acceptance
is not run. Full release sweeps are reserved for releases.

The generator increment's affected verifier passed 173 tests plus 13 Node tests.
Changed Python runtime and verifier modules reached 100% lines/branches. A separate
real HTTP generation at seed 2026112304 produced a valid 221-check Living Legend
archive with matching preview/configuration. Its requested 72 Basic stashes were
present, with three additional Basic stashes drawn in spare slots; no Bandage or
Medkit filler was placed. The archive and logs remain in private tooling evidence,
without changing the active game session. Final Windows/Linux checks are tracked
on the stacked PR.

## 25 November 2026 - equipment use checks without repair tools

Weapon-role, firearm repair-class, armour-tier and knife-tier checks no longer
require progressive repair tools in AP placement rules, PDA blocked reasons or
the native observer. Starting/bought/looted gear still needs its permitted class
and condition; existing late-equipment readiness, actual upgrade installations,
tool use and story/mutant-diversity requirements are retained.

Affected verification against `origin/main` passed 2,192 covered regressions and
19 untraced real AP server tests. The three changed Python runtime modules reached
100% line and branch coverage. Changed Lua executable-line coverage was 99.21%
for equipment checks, 97.92% for playability and 100% for tool permissions; Lua
branch coverage is not measured. Static checks, strict typing and deterministic
packages passed. Windows/Linux current-head CI is tracked on the PR.

Regressions cover the default starting pistol/SMG and purchased knives before any
tool reward, legacy/named/generic configurations, class C permission independent
of tools, inclusive condition boundaries, lower-tier credit and PDA availability.
Existing upgrade-gate and generation/deadlock regressions remain in the selected
scope. IDs, configuration digest fields, receipt ordering and save schema are
unchanged. No deployment, game launch, active session switch, save write or local
developer-panel change was performed. Native acceptance is not run, reserved for
Owen. Both normal game installation trees remain untouched by this source work.

## 25 November 2026 - inventory repair consumables

Native inventory repair items are exempt from Basic Tools/workshop permissions
and the legacy generic Tools use lock. Classification follows Anomaly's native
repair registry, including `repair_only` tables. Six AP toolkits remain excluded;
workshop/technician actions retain their permissions. Native delegates still own
repair effects, targets, supporting supplies and consumption.

Affected verification against the equipment-check PR parent passed 1,203 Lua
regressions, including 15 new inventory-repair cases. Static checks and deterministic
package building passed. Changed Lua executable-line coverage is 99.01% for gear
locks and 100% for both tool permissions and workshop guards; Lua branch coverage
is not measured. Current-head Windows/Linux evidence is tracked on the stacked PR.
The native engine was not run; acceptance remains Owen's.

No IDs, configuration fields, receipt history, save schema or seed placements
changed. This is source work only: no game deployment/launch, active-session reset,
save write, developer-panel alteration or normal-installation write was performed.

## 25 November 2026 - ordinary shop purchase callback

GAMMA custom-UI purchase checks were registered only against the engine trade
event. Inspection of the installed Monolith callback extension confirmed its
dedicated `actor_on_item_buy(item, price, trader)` event. The game now registers
that event, uses its explicit trader and accepts the whole-ruble part of valid
fractional prices. The engine trade callback remains a compatibility fallback;
both routes share the same monotonic saved check.

Affected verification against the inventory-repair PR parent passed 1,230 Lua
regressions, including 27 new purchase regressions. Static checks and deterministic
package building passed. Both changed Lua scripts reached 100% measured executable
lines; branch coverage is not measured. Current-head Windows/Linux evidence is
tracked on the stacked PR. Native acceptance is not run, reserved for Owen.

Separately, Owen explicitly requested completion of all three ordinary shop
locations for both active players. Native AP server per-location commands completed
exactly those three IDs for Owen and exactly those three for Mini, after verified
server-save backups. Server saves confirmed the changes; Owen's companion also
confirmed them. Paid AP contract check sets were unchanged for both players.
Private recovery reports/backups remain outside Git. The seed and previous checks
were retained. No mod deployment, game launch, developer-panel alteration or normal
installation write occurred. No IDs, configuration, protocol or save schema changed.

## 25 November 2026 - shop button above trader supply rank

The AP shop button previously shared y=80 with GAMMA's supply-rank text. Read-only
inspection of the active trader UI and `ui_haruka_trade_stats_16.xml` identified
the identity footer gap at y=60–80. The AP-owned button now starts at y=60 with
height 18, above the rank/money row and left of the native money column. Native
GAMMA XML, shop contracts and purchase behaviour are unchanged.

Affected verification against the ordinary-purchase callback PR parent passed
1,231 Lua regressions, including a geometry regression for the identity/rank/money
boundaries. Static checks, package building and existing Lua coverage gates passed.
Windows/Linux current-head CI is tracked on the stacked PR. Native visual
acceptance is not run, reserved for Owen. No deployment, game launch, session/save
change, developer-panel alteration or normal-installation write occurred.
## 23 November 2026 - three dependable Cordon mutant opportunities

The previous catalogue listed eleven Cordon species and the generic matcher
allowed five opening types. The reproducer observed capacity five before the
change and three afterward. Cordon now lists only boar, flesh and dog; a shared
catalogue override supplies three starting slots to Python and generated Lua.
Other starts retain five slots and additional supported regions retain two.
Exclusions reduce availability, matching remains monotonic, and an actual unusual
fourth kill still receives native callback credit.

Affected verification passed 2,178 regressions, 19 untraced real-server tests and
13 Node tests. The changed Python runtime module reached 100% lines and branches;
the Lua capacity module reached 100% executable lines. Lua branch coverage is not
measured. The actual filled Living Legend regression has only mutant discoveries
1-3 in both its initial logical sphere and first paced step; discoveries 4-5
require another supported region. The generated goal and every check are reachable.
Catalogue parity, archive loading and deterministic packaging passed. Current-head
Windows/Linux CI and package checksums are tracked on the PR.

No installation, active archive, current session, save or local developer panel
was changed. This is a future-generation change; existing placements are retained.
Native in-game acceptance is not run and remains Owen's responsibility. Full
release sweeps were not run under the affected-area testing policy.


## 25 November 2026 - upgrade tool permissions follow native difficulty

The workshop, APWorld, PDA and observer had required Expert for all upgrade
installations. The action adapter now reads the native selected upgrade `tier`
in both workshop batches and technician confirmations: Basic/Advanced/Expert
for difficulty 1/2/3. Batches ignore preinstalled upgrades and require the highest
new tier. GAMMA Upgrades Overhaul remaps tiers by repair type; its resolved tree
metadata remains authoritative. Unsupported selected metadata refuses before the
native mutation method runs. Native supplies and workshop permissions are retained.

Aggregate installation-count checks require Basic in solver/PDA/observer logic;
several difficulty-one installations across items can satisfy every count. The
configured item-condition requirement remains. Regression cases cover both entry
points, all three tiers with zero through three receipts, remapped tiers, mixed
batches, installed Expert baselines, malformed metadata, disabled settings,
save/load, observer credit and fresh generic/named solver access. The reproducer
failed 12 of its 24 tier/receipt combinations before correction.

Affected verification against `origin/main` passed 1,754 regressions. The changed
AP rules reached 100% line and branch coverage. Lua executable-line coverage was
100% for upgrade selection, workshop guards and the equipment observer, and
98.65% for the tracker. Lua branch coverage is not measured. Static checks,
reproducible packaging and actual APWorld archive loading passed. Package
validation explicitly includes the new helper. Current-head Windows/Linux
status and matching package checksums are tracked on the PR. Full release sweeps
and native in-game acceptance are not run; Owen owns engine verification.

No IDs, configuration fields/digest, receipt order, save schema or active seed
placements change. This source-only increment does not deploy, interrupt the
running host, alter Owen/Mini progress or the local developer panel, or write to
the normal installations. Native source hashes and raw evidence remain private.


## 26 November 2026 - stash direct-inventory PDA messages

Protected stash delivery, currently the calibrated psi helmet, now queues a
local PDA news entry explicitly naming the reward and its inventory destination.
The selected native item name, owned reward translation and catalogue name form
a bounded fallback chain. The complete sentence has an English resource and a
validated translation template. Display waits for the existing ready-world gate.

The central stash record gains optional boolean `inventory_notice_pending`, set
only on completion of a new protected claim and cleared after successful news
publication. Pending display survives save/load; reopening or loading a save made
after display does not repeat it. Old claimed records without the field never
replay historical deliveries. Display failure retries only presentation, does not
respawn loot and does not hold later receipts. Marker cleanup errors cannot hide
an already completed delivery. Ordinary box loot gets no direct-inventory notice.
Normal older-save rollback/crash boundaries retain the existing practical limits.

Affected verification against the upgrade-tier PR parent passed 1,319 regressions,
including 21 new notification cases and the actual archive/package loader. All
three changed Lua modules reached 100% executable-line coverage; Lua branch
coverage is not measured. Static checks, reproducible packages and the explicit
owned string-resource manifest passed. Current-head Windows/Linux status and
package parity are tracked on the stacked PR. Full release sweeps and native
engine acceptance are not run; Owen retains in-game verification.

No AP IDs, configuration digest fields, network notice identities/acknowledgements
or save schema version change. The new field is optional for old saves. This is
source work only: the running host, Owen/Mini progress, developer panel, installed
Dev files and normal installation trees are unchanged. Evidence stays private.


## Room communication and hints - 26 November 2026

Three source-only increments are stacked after the stash inventory notice work:
`codex/room-broadcasts`, `codex/game-connection-status`, and `codex/tracker-hints`.
The first adds unrelated/self-directed room transfers, the second corrects world
entry announcements and adds local diagnostics, and the third adds server hints
and hides disabled scouting. No deployment or active session change occurred.

- Room feed affected verifier: passed 2,420 covered tests and 19 untraced server
  tests. Final optional-error isolation: passed 19 focused tests, with 100% line
  and branch coverage in the two changed feed modules. Other changed Python
  runtime modules and the Lua feed met their gates (100% measured).
- Connection affected verifier: passed 2,442 covered tests and 19 untraced server
  tests. Every changed Python module measured 100% line/branch coverage; the Lua
  communication module measured 100% executable-line coverage. Queue bounds,
  missing/partial/wrong-session requests, reconnect, restart, stale status,
  exact confirmation differences and cross-session pending chat are covered.
- Tracker affected verifier: passed 1,340 covered regressions and two real
  generator/server tests. Hints, PDA UI, communication and room Lua modules
  measured 100% executable-line coverage. Real mixed-game traffic additionally
  verified a foreign self-award appears in the GAMMA room feed; real `!hint`
  replies and first-entry Say messages reach it through upstream networking.
- Lua branch coverage is not measured. Mocked native tests do not establish
  engine input, window ownership/rendering or native loading timing.
- Current-head Windows/Linux CI and package parity are recorded on the draft PRs;
  these local results are not a release validation or evidence for a later head.
- Native acceptance: not run, reserved for Owen. Verify first entry versus level
  switching, no loading-screen popups, status in paused MCM, hint edit-box focus,
  costs/replies and hidden scouting with the seed option off.
- Native `!` console shorthand is not implemented: the pinned engine does not
  expose arbitrary typed-console interception or dynamic Lua command registration.
  Standard AP and A Hat in Time command conventions were researched; alternatives
  were presented to Owen. No engine baseline was replaced.

The normal installation, private developer panel, active Owen/Mini seed, backend
processes and session progress remain outside these source-only increments.


## Tracker room chat - 26 November 2026

`codex/tracker-chat` builds on the tracker hints increment. The Chat & hints page
has a plain message composer with Send/Enter. Text is forwarded unchanged to AP
Say, so `!hint` is a server command and ordinary text is room chat. The existing
hint shortcuts remain. Manual submission and visible-page retries flush bounded
request snapshots without waiting for actor updates; they never enqueue automatic
world-entry announcements. Blank/hidden/disabled events cannot send, accepted
messages clear the field, and rejected submissions retain their draft.

Outbound validation now allows spacing and punctuation as hex-encoded data while
retaining the 512-byte and ASCII-control limits. Incoming PDA display sanitization
is unchanged. Matching companion and add-on packages are needed for the expanded
text contract; published IDs, wire versions, seed and saved progression are unchanged.

Affected verification against the actual parent passed: 2,470 covered regressions
and 19 untraced real AP server tests. The changed request codec measured 100% line
and branch coverage. Communication and PDA Lua modules measured 100% executable
lines; Lua branch coverage is not measured. Regressions cover unchanged commands,
plain chat, punctuation/spacing, queue rejection, Enter, tab/disabled controls,
paused actor updates, immediate-write retry, throttling and XML layout bounds.
The real mixed-game server test confirms ordinary chat reaches another player's
client and `!hint` returns a server reply. These are disposable local AP sessions.

Current-head Windows/Linux CI and reproducible package checks are attached to the
draft PR. Native acceptance is not run: edit-box focus, Enter/click behavior,
paused-PDA interaction and actual rendering remain Owen's checks. No GAMMA was
launched, deployed or modified; the developer panel, active Owen/Mini session,
backend processes and normal installation were left untouched.


### Hostile settlement entry counts independently of reputation - 27 November 2026

Physical entry now completes any enabled settlement check regardless of native
hostility, AP goodwill receipts or reputation API availability. Remove both the
entry neutrality guard and the pre-entry floor reconciliation that could return
early. Keep the existing live actor, map, smart identity, online status and finite
50-metre distance validation. The earned floor still runs on the independent
bounded update path. APWorld placement requirements, unsupported-base filler-only
policy, item/location IDs, configuration digests and save formats are unchanged.
The PDA derives its safe-placement explanation from AP receipts and explicitly
states that hostile physical entry still counts; generator wording agrees.

The initial reproducer failed 15 cases and passed 6 against the previous source.
The replacement entry tests cover all six hostile bases across negative, hostile,
neutral-boundary and friendly standing, repeat entry, save/load and unavailable
reputation operations. Existing placement regressions now assert zero through
four matching rewards remain out of logic and five permit the supported bases.
Obsolete tests of the removed native neutrality query are replaced by the entry
and AP-projection regressions; reward/floor identity and failure tests remain.

Affected verification (`tools/verify.py --base origin/main` with a separate AP
runtime) passed: lint, format, typing, deterministic build, **2,482 covered tests**,
**19 untraced real AP server tests**, and the independent coverage gates. Changed
Python modules `settings_ui` and `worlds.gamma.options` measured 100% line coverage
(no branches). Changed Lua measured 100% executable lines in `game`, `settlements`
and `settlement_access`, and 98.65% in `tracker`; Lua branch coverage is not
measured. Full release sweeps and native engine acceptance are **not run**.

This is source-only work on `codex/hostile-settlement-entry`. No deployment, game
launch, server restart, save/session switch, private developer-panel modification
or protected normal-game write was performed. Existing Mini check recovery is
separate operational work; this PR changes no active server progress. Current-head
Windows/Linux CI must be checked separately before treating the PR as validated.


### Donation completion detection - 27 November 2026

The native faction-change payment templates carry `storyline=true`; the generic
story exclusion previously discarded their successful completion before Donation
classification. Allow this one explicit normalized type while preserving known
story-ID precedence and keeping those payments outside side-task totals. No IDs,
configuration keys, save schemas, receipt history or AP placement rules change.

The regression failed eleven cases before the fix and passed all nineteen after
it. Affected verification against `origin/main` passed 1,529 native adapter tests,
static checks and deterministic packaging. `gamma_ap_tasks.script` measured 100%
executable-line coverage; Lua branch coverage is not measured. Cases include all
ten pinned payment templates, target fallback, duplicate completion and reload,
disabled checks, incomplete/failed/cancelled payments and main-story exclusion.
Native acceptance is **not run**, reserved for Owen. No game launch, deployment,
protected normal-game change or private developer-panel modification occurred.
The requested manual Donation releases were saved separately on the active server
with previous checks and ordered item history preserved; they are recovery work,
not engine verification of this patch.



### Retire Vehicle from new worlds - 27 November 2026

Current generation and generator previews omit Vehicle (28052513), leaving twelve
quest types. Preserve its catalogue ID/name, functors, server confirmations and
old save support. The hidden roster value defaults to one in APWorld/new presets;
old slot data defaults to zero and omits that value from its digest and wire.
Python selection and generated Lua apply the same retirement filter.

Regressions cover both exact client manifests, rejecting a mismatched roster,
legacy outbound completion, game save/load confirmations, native functor mapping,
category counts and independent task-category generation. A read-only check of
the actual active two-player seed confirms both old configuration digests and
both exact check manifests are preserved. Updated bundled presets use the current
roster. Affected verification and current-head Windows/Linux results are recorded
on the PR; full release sweeps and native acceptance are **not run**. No game
launch, deployment, session regeneration, developer-panel change or protected
normal-game write is part of this source change. Requested manual Vehicle
completions were saved separately with prior checks and item history preserved.

### GAMMA Recovery, Defence and Investigation corrections - 27 November 2026

This increment builds on the Donation detector. Native quest-stash recovery was
classified as Fetch or absent from the functor roster; New Tasks' Flea Market
`hold_the_ground` defence functors were absent. Add the explicit status/target
mappings and permit successful standalone storyline Recovery, without giving
known trilogy tasks another category or adding story jobs to side-task totals.
The reproducer failed seven cases before the fix and passed eleven guard cases.
Regressions retain duplicate, reload, disabled, cancelled and incomplete handling.

The installed Lost Signal task selects Darkscape, Truck Cemetery, Meadow, Zaton,
Jupiter or Jupiter Outskirts. The native Tasks QoL blacklist filters northern
destinations before both psi emitters are disabled. Replace the erroneous
Garbage-only source rule with those supported regions and require the RF
receiver's Utilities permission alongside PDA access. Preserve `reliable=false`:
an accessible candidate is not a guaranteed target for an accepted random task,
so it cannot hold progression or useful rewards. Focused regional/world
regressions passed seventeen cases; native tracker parity and the affected
component/coverage gates are recorded on the PR with current-head Windows/Linux
CI. Full release sweeps and native acceptance are **not run**.

No published IDs, save formats, receipt history or configuration identity change.
Existing seed placements are not recomputed. Manual Recovery releases for both
players and Defence for Owen were saved separately, preserving earlier checks
and ordered rewards. No game launch, deployment, developer-panel modification,
normal-game write or session reset occurred.

### Helmets as alternative armour-tier checks - 27 November 2026

Armour-tier observations now inspect outfit slot 7 and helmet slot 12. A known,
permitted helmet can satisfy Light/Medium/Heavy/Exoskeleton without the equivalent
outfit permission; the outfit route remains supported. Helmet tiers 1–4 align
with the four checks, while outfit tiers 2–5 account for the extra Novice class.
The APWorld uses an explicit outfit-or-helmet predicate and the PDA mirrors it,
including legacy binary permissions. Condition and regional requirements remain;
separate story and mutant outfit-readiness prerequisites are not broadened.

The active GAMMA helmet repair-kit override and pinned actor scripts confirm the
repair-type mapping and native helmet slot. The reproducer failed seven cases
before correction; seven rejection cases already passed. Focused Python/world
regressions passed 37 cases. Added tests cover each tier and its skipped lower
checks, the inclusive condition boundary, carried/broken/locked/unknown items,
legacy permission alternatives, copied save state, AP reachability and tracker
explanations. Affected verification and exact-head Windows/Linux evidence are
recorded on the PR. Lua branch coverage is not measured; native acceptance and
full release verification are **not run**.

No catalogue IDs, manifests, configuration digests, save schema or receipt
history change. The running session, installed mod, private developer panel and
normal game are not modified. Future generation uses the new placement rule;
existing archives are not regenerated or retroactively refilled.

### Remaining discovery page - 28 November 2026

Add a fourth internal PDA page with independently scrollable Artefact, Faction
and Mutant columns. Generate display labels from the authoritative catalogue and
derive remaining types from the existing canonical save ledger. Exclusions,
disabled categories and selected named checks retain their configured meaning.
Separate type counts from completed quota checks, including after quota saturation,
manual confirmations and older-save rollback. Generic confirmations never invent
type identities. Legacy named completions remain readable without a discovery set.

Focused projection/UI/layout assertions passed 26 cases. Regressions cover all
three groups, named/generic modes, exclusions, disabled and unbound views, quota
completion, detached copies/save-state copies, stable ordering, long text,
independent cached scroll positions, page visibility and native-row lifetime under
mocked garbage collection. Affected verification and exact-head Windows/Linux
results are recorded on the PR. Lua branch coverage is not measured. Native
rendering/input acceptance and full release verification are **not run**.

The native PDA entry module remains above the 250-line guideline to keep one
CUIScriptWnd's child ownership, callbacks and refresh cache together. Discovery
semantics stay in the small existing discovery module; the window adds no game
state or networking owner. No installed files, current session, private developer
panel, normal game, manifests, configuration digests or save schemas are changed.

## Tracker reverse-filter input compatibility: 29 November 2026

Owen reported that right-click did not reverse the region filter. The installed
Dev log identifies Modded Exes MT-TEST 2026.05.15. Source preceding that date lacks
the Lua `CUIScriptWnd.OnMouse` virtual/export assumed by the original tracker;
newer pinned-source exports did not prove support in that installed binary.
The former test called the Lua method directly and bypassed native dispatch.
See [PDA tracker](interfaces/pda-tracker.md) for the primary source references and limits.

The tracker now uses the existing actor right-mouse key-press callback, before
native UI routing, and only acts over a visible/enabled filter on the active,
visible/enabled PDA AP Checks page. Left-click handling remains native. No
release/hold registration or competing mouse override can cycle a second time.
The regression model has no Lua mouse export and invokes the registered key
callback; the original source fails that behavioral regression. Wrapping,
selection reset, other pages, hidden/disabled UI and outside clicks are covered.

Affected verification passed with `tools/verify.py --base origin/main --ap-root
D:/GAMMAAPTools/tracker-right-click-verification-runtime`: lint, format,
deterministic build and **1,519 Lua regressions**. Changed `gamma_ap_pda.script`
measured **100% executable-line coverage**; Lua branch coverage is not measured.
No Python runtime, APWorld/network or generation rules changed, so their unrelated
suites and the full release sweep were not selected. Current-head Windows/Linux
CI is checked separately on the PR. Native engine acceptance is **not run**,
reserved for Owen.

Source-only fix on `codex/tracker-right-click`; no installation, game launch,
seed/session switch, server mutation, receipt/check reset, developer-panel edit or
normal-game write. Current Owen/Mini progress is unchanged; no new seed or
migration is required. The other open tracker PRs are not prerequisites.

## Optional detector/NVG tiers and headlamp grant: 29 November 2026

`codex/device-tier-checks` adds independent APWorld/generator detector-tier and
NVG-tier check options. Four detector tiers cover Echo, Bear, Grizzly/Veles and
Svarog; NVGs have three generations. Equipped devices credit enabled lower tiers
and use the existing saved check set. Placement/PDA use the verified GAMMA craft
route (Basic/Advanced/Expert, General recipes, Crafting workshop and applicable
gear permissions); physical equip observations still count bought/looted devices
early. These checks do not use the firearm condition percentage. The Utilities
baseline changes from handheld flashlight to the player headlamp. See
[equipment classes](progression/equipment-classes.md) for exact triggers and compatibility.

Read-only effective-source inspection covered Wildkins DAO Svarog's devices,
Artefacts Reinvention's crafting/Grizzly definitions, native device slots and
supported section/effect mappings. Existing IDs and definitions are unchanged
apart from the requested Utilities baseline. Seven additive location IDs are
28052761-28052764 and 28052771-28052773. Zero-default options retain the exact
old default configuration digest and omit new wire records when disabled.
Completed gear receipts are not replayed; new check categories require a fresh
seed and matching bundle. No new save ledger or receipt/schema migration.

Affected verification used `tools/verify.py --base origin/main --ap-root
D:/GAMMAAPTools/device-tier-verification-runtime`. Lint, formatting, typing,
build/catalogue/package/archive regressions, Node checks and 2,674 tests passed;
one obsolete pool-size expectation needed the seven newly eligible locations.
After correcting that assertion, the settlement/device subset passed **16 tests**,
including the final craft-permission isolation and legacy binary-tools cases.
The original flashlight model reproduces the headlamp regression; the corrected
receipt/reload path passes without duplication. Additional direct regression
calls exercised the final tool/recipe/workshop decision cases before publication.
The separate untraced real AP server pass passed **19 tests**. Changed owned
Python modules measured **100% lines and branches** (modules with no branches
have no branch denominator). Equipment-check Lua measured **100% executable
lines**, tracker **98.74%**; Lua branch coverage is not measured. All selected
independent coverage gates passed. Full release generation sweeps and native
engine acceptance are **not run**. Current-head Windows/Linux evidence is checked
separately on the PR.

No deployment, game launch, active server/session/save change, private developer
panel edit or protected normal-game write. The Owen/Mini multiworld is retained.

### Combine alternative Living Legend branches - 29 November 2026

Fresh worlds use one Following the Trail (Barkeep or Aslan) location, 28052680.
Either completed native task qualifies. The combined Free Stalker route and
subsequent Living Legend checks no longer inherit the alternate branch's Dead
City requirement. All other regional, equipment and quest gates are retained.
Legacy configurations keep both published IDs, names, manifests, digests and
placements; either native task supplies both entries. Saved native observations
backfill their partner on a validated update, without granting native story flags
or interpreting server confirmations as story completion.

The native task reproducer failed on the previous adapter in both configuration
modes and passed on the replacement. New tests exercise both tasks/modes, failed
and cancelled tasks, deduplication, save/reload, disabled/refused states, exact
world/generator/client manifests and Python/Lua route agreement. Two filled AP
worlds are beatable; the combined route and Living Legend finish remain reachable
without the Dead City key. Actual archived two-player configurations retained
their exact digests and manifests under the updated decoder.

The normal affected verifier ran against `origin/main` using a separate AP
runtime: lint, formatting, typing, Node checks, catalogue generation, reproducible
packages and archive loading completed. Its covered pass ran 2,667 cases: 2,665
passed and two obsolete manifest assertions failed. Only those test expectations
were corrected; the complete affected world/preset files then passed 39 tests.
No runtime source changed after the covered pass. Follow-up static checks and
independent Python coverage gates passed: every changed runtime module measured
100% lines and branches. Changed Lua activity, game, state and task modules
measured 100% executable lines; Lua branch coverage is not measured. The separate
untraced real AP server boundary passed all 19 tests. The original verifier's
nonzero result is retained alongside these focused follow-up results, rather than
claiming that invocation passed. Current-head Windows/Linux CI is recorded on
the PR separately. Full release sweeps and native acceptance are not run.

No game launch, deployment, native save edit, private developer-panel change or
protected normal-game write was performed. Separately requested live check
releases use backed-up server recovery and do not form part of this source PR.

### Lost Signal AP destinations and existing-job recovery - 29 November 2026

`codex/lost-signal-zone-filter` builds on PR #115. Native fate-task offers use
only configured targets with an open AP approach, preserving native north/south
blacklists and real emitter shutdowns. The AP initialization path bypasses the
native private per-NPC cache; no vendor script or game asset is replaced. Offer
prerequisites and final acceptance both guard empty or stale selections. Existing
untouched ordinary Lost Signal jobs can be retargeted explicitly from MCM without
abandoning them, changing their frequency/giver/instance time, awarding checks or
replaying items. Search-stage jobs, selected spawn points, existing quest objects
and discovery flags are refused, including the scheduled-body creation window.

The affected verifier passed against `origin/codex/recovery-defence-detection`
with a separate AP runtime: lint, formatting, deterministic build/bootstrap and
**1,627 Lua regressions**. Changed native adapter, target selection, game owner,
MCM and readiness modules measured **100% executable-line coverage**. Lua branch
coverage is not measured; decision tests cover cached locked targets, every native
map, northern gates, disconnected keys, empty offers, final acceptance, refused
saves, pause/loading, native exceptions and uncertain writes. The native cache
control reproduces a locked destination even with filtered input; the AP path
selects the unlocked alternative. Recovery preserves previous AP checks and ordered
receipt progress. No Python runtime, protocol or APWorld rules changed in this
increment; unrelated server/generation suites and release sweeps were not run.

All four packages and SHA256SUMS reproduced byte-for-byte. The MO2 archive contains
the new owned modules and localized MCM resources. Current-head Windows/Linux CI
is checked and recorded separately on the PR. Native engine acceptance is **not
run**, reserved for Owen; see [Lost Signal acceptance](interfaces/lost-signal.md). No game
launch, deployment, native save edit, server restart, private developer-panel
modification or protected normal-game write occurred. The active session and
its current Darkscape job remain unchanged until a reviewed update and explicit
in-game recovery action. Published IDs, configuration digests and AP save schemas
are unchanged; native quest variables retain ownership of the target.

## 1 December 2026 - Beard AP shop contracts

Beard now has three catalogue-backed contracts in Zaton, using the inspected
native story ID `zat_a2_stalker_barmen`: Skadovsk Trade (2,500 RU), Zaton Supply
(7,500 RU) and Zaton Expedition (15,000 RU). New IDs 28052930-28052932 extend the
paid category to twelve contracts and 100,000 RU total. Every previously published
catalogue definition is unchanged. The ordinary purchase category remains three
traders. Existing purchase, payment-intent, save and regional-placement rules are
reused; generated world/Lua catalogues and offer/notice strings were rebuilt.

Affected verification (`tools/verify.py --base origin/main` with a separate AP
runtime) **passed**: lint, format, typing, thirteen Node tests, reproducible
packages and actual APWorld archive loading, **2,654 covered regressions** and
**19 untraced real AP server tests**. Changed Python modules `web_planner` and
`worlds.gamma.options` reached 100% line coverage; `web_planner` also reached
100% branch coverage and `options` has no branches. All seventy owned Lua modules
passed the executable-line gate (minimum 96.08%); Lua branch coverage is not
measured. Tests cover Beard's exact prices, trader isolation, save/load and
repeat-purchase refusal, Zaton key and northern shutdown requirements, placement
restrictions, preview totals and inclusion in real server check manifests.

This is the twelve-contract catalogue revision for fresh shop-enabled seeds.
The client rejects an older nine-contract manifest before bridge publication;
retain its matching earlier bundle to finish that seed. Shop-disabled legacy
configuration identity and manifests remain compatible. No save schema or
original contract ID changed. See [shop contracts](rewards/shop-purchases.md).

Native acceptance and full release sweeps are **not run**. No game launch,
deployment, active-session/server change or protected normal-game write was
performed. Current-head Windows/Linux CI is separate evidence on the draft PR.

## Story-identified faction discoveries (2 December 2026)

The faction observer previously returned before recording any NPC with a story
ID. Ten new regression cases reproduced the rejection for Ecologists, UNISG,
Loners and military/Sin community aliases in named and generic discovery modes.
Observed actor-attributed faction kills now reach the existing distinct-discovery
owner before the story-object exclusion for cumulative kill totals. Repeated
callbacks and save/load retain one discovery; attribution, category options and
seed exclusions remain enforced.

The APWorld and catalogue production sources are unchanged. Added unit tests
retain the documented regional opportunities and eleven reliable faction types.
Actual APWorld location tests verify that named Sin/UNISG checks and generic
faction milestones 12/13 remain excluded from progression placement. Observing a
scripted victim cannot enlarge the solver's reliable opportunity roster.

Affected verification against `origin/main` passed with a separate tooling runtime:
lint, formatting, typing, catalogue/package build and **1,541 tests**, with one
large generation test deselected by normal policy. The changed Lua combat module
measured **100% executable-line coverage**; Lua branch coverage is not measured.
The original-source reproducer failed all ten selected cases before the fix.
Full release verification, real AP websocket sessions and native game acceptance
are **not run** for this source-only increment. Current-head Windows/Linux CI is
recorded separately in the PR.

There are no ID, configuration digest, protocol, receipt-history or save-schema
changes. Previously skipped victims are not reconstructed; manually released
server checks remain complete. No game launch, deployment, server command,
session reset, developer-panel change or protected normal-game write was made
as part of this PR. Earlier requested manual faction-check recovery is separate.

## Exoskeleton observation and two northern regions (2 December 2026)

The native equipment observer previously rechecked AP placement/PDA assumptions
before recording a worn Exoskeleton/Nosorog. Three initialized-character
regressions reproduced the delayed check at the repaired-condition assertion
against the original production source, covering practical logic, regional logic
and both together. The observer now records the qualifying worn suit independently
of those forecasts. Tests cover inventory-only ownership, the 64.9%/65% boundary
and completed-check persistence after unequipping and save/load.

The solver and PDA instead require Scorcher shutdown and two distinct reachable
maps from the existing post-Red-Forest roster. Radar and Red Forest do not count;
Red Forest's own key is not mandatory. Practical logic retains calibrated psi
protection and cannot substitute goodwill for the two maps. Actual APWorld tests
withhold every northern key except Pripyat, reject the check, then collect CNPP
South's key and accept it while Red Forest remains locked. Custom practical-only
settings declare the required shutdown event. Machinegun, Heavy armour and normal
equipment-use permissions retain their existing rules.

The initial affected verifier passed **2,667 tests** and found one obsolete Lua
expectation that required delaying the exoskeleton check. After correcting that
test, the complete Lua area passed **1,515 tests** and **19 untraced real AP server
tests** passed. No production code changed after the covered affected run. The
three changed Python modules measured **100% line and branch coverage** and passed
their independent gates. Changed Lua measured 100% executable lines for equipment
checks and regional readiness, and at least 95% for practical readiness; Lua
branch coverage is not measured. Lint, formatting, typing and package generation
passed. Current-head Windows/Linux CI and package checksums are recorded in the
PR; full release sweeps and native game acceptance are **not run**.

No catalogue IDs, options, digests, protocol fields or save/receipt schemas change.
New placement assumptions apply to future generation; an existing archive is not
refilled. Already completed checks stay complete, and a qualifying suit still
worn at a future update can be observed normally. This source-only change makes
no deployment, game launch, live server command, save edit, session reset,
developer-panel modification or protected normal-installation write.

## 4 December 2026 - explicit uncalibrated psi reward

The generator/APWorld now label the single progression-stash category **Psi
helmet (uncalibrated)**. Fresh generation selects new item 28051205, delivering
`bad_psy_helmet` through the protected Cordon cache and its existing inventory
notice, bonus contents and cash contract. The AP graph separates claiming that
reward from Sakharov calibration, which requires Yantar and a PDA permission when
AP-locked. X16, Radar/X19 and the psi goal still need calibrated protection.
Call North and Breakthrough retain that prerequisite too, preventing the device
from being placed behind its own native upgrade-dependent story check; this
includes the prerequisite correction previously proposed in #120.

The published calibrated item 28051201 and its contents remain unchanged. Missing
or zero `psi_helmet_revision` preserves archived configuration digests, wire
representation and manifests. Fresh generation selects revision 1; Lua and the
companion select the same one-device manifest. Existing saves keep the historical
`calibrated_psi` permission flag without a schema migration. That permission is
separate from the actual calibrated device inspected by the native goal.
Read-only comparison of both current Owen/Mini slots passed for their original
configuration digests and item/check manifests; no active session file changed.

Read-only native source inspection confirmed the active Sakharov upgrade dialogue,
fee/task and calibrated pickup actions, and X16's lethal good-device requirement
before Miracle Machine shutdown. See [resources](resources.md) and
[psi reward contracts](rewards/progression-stash-rewards.md). Calibration and disabling
the Miracle Machine remain separate native tasks. Automated browser inspection
passed for the fresh category label, one-reward count, calibration help and the
new progression item in the reward explorer.

Affected verification against `origin/codex/generator-category-panels` **passed**:
lint, format, typing, 33 Node cases, reproducible packages and actual APWorld
archive loading, **2,809 covered regressions** and **19 untraced real AP server
tests**. Every changed measured Python module reached **100% line and branch
coverage**. All 72 owned Lua modules passed the executable-line gate (minimum
98%); changed `gear_locks`, `stashes`, `state` and `tracker` reached 99.04%, 100%,
100% and 98.67% respectively. Lua branch coverage is not measured. Regressions
cover legacy/fresh manifests, wrong-contract rejection, bounded revision input,
protected delivery failure/retry/save replay, pickup permissions, calibration
access and completed-check monotonicity. Focused actual filled seeds cannot
hide the selected psi reward behind its own calibration-dependent story check.

Native gameplay acceptance and full release sweeps are **not run**. No game
launch, deployment, server/session switch, save mutation, private developer-panel
change or protected normal-game write was performed. Exact-head Windows/Linux
CI evidence is recorded separately on the PR.
