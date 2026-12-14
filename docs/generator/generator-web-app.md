# Local APWorld seed workbench

See [discovery and milestone settings](generator-discovery-settings.md) for named
artefact/faction pickers, independent durability thresholds, editable kill/task
lists, undo and reward-capacity diagnostics.
See [the check logic explorer](check-logic-explorer.md) for access requirements,
travel/story dependencies, native completion triggers and reward restrictions.

This web app configures one GAMMA player, displays its exact enabled network
checks and eligible reward types, exports a player YAML and generates a real seed
ZIP through the pinned Archipelago runtime. It does not start GAMMA, MultiServer
or the companion, change saves, or deploy anything into either game installation.

The requested scope is local-only. No hosted copy or external account is required.

## Choose a play mode

The **Play mode** selector under **Your expedition** defaults to Archipelago.
Use the server ZIP with a companion, or export player YAML for multiplayer.
Old drafts and requests without a mode retain this behaviour.

Choose **Standalone · Solo** to generate a single-player seed mod. The local
generator still needs the same Python and AP runtime. After generation,
install the downloaded ZIP alongside the matching GAMMA Archipelago mod in
MO2. The game needs neither Python nor a server. Start a fresh character and
keep the same seed enabled to resume that save. See [standalone setup and
recovery](../standalone.md) for mode switching, local hints and backups.

Changing play mode preserves gameplay settings and stays in this tab's draft.
The output choice is never added to a player's APWorld YAML. The standalone
download includes only the seed data. If generation previews are enabled, the
step calculator JSON is in the server ZIP in the local job's output folder.

## Start

From this branch's checkout, with the documented Python 3.12 environment:

```powershell
& 'D:/GAMMAAPTools/python-env/Scripts/python.exe' tools/bootstrap_ap.py --destination D:/GAMMAAPTools/generator-runtime
& 'D:/GAMMAAPTools/python-env/Scripts/python.exe' tools/run_generator_web.py
```

Open `http://127.0.0.1:38290`. The server binds to loopback only. Use `--port`
to select another local port. Stop with Ctrl+C. No frontend install or build is
required. Node 20 or later is used only for development syntax checks; Python
serves the app and executes generation. The runtime is deliberately separate
from live sessions and the verification runtime.

Choose one of ten presets, edit categories/loadout/goal, and review validation.
Selecting a preset now previews its goal, categories, access locks, task totals and
heuristic duration without changing the current draft. **Apply selected preset**
replaces the draft configuration; Undo restores the previous settings. The preset
comparison table is available before applying anything. Candidate estimates use
the existing preview calculation and the current playtime assumptions.
Living Legend disables the two later chains' checks and ends at Living Legend.
Full Story enables all three chains and ends at the Operation Afterglow finale.
Existing drafts and exports retain their selected goal until a preset is reapplied.

Hover a setting label, picker heading or section/table heading for an explanation
of its effect and activation conditions. Check badges count configured network
checks after exclusions, quotas and optional-check policy. Reward badges count
reserved copies (required progression plus guaranteed extras/convenience), rather
than distinct eligible item types. Hover a badge for its breakdown. Random or
weighted spare-slot selections are additional and are known only after generation.
Always-on base supplies, such as extra Basic Toolkits, are outside category badges.
Disabled categories show **Off**; pending or failed previews show **—** rather
than stale or static catalogue counts. In combined story mode, the first story
card explicitly includes and counts all three chains. Discovery
exclusions toggle with an ordinary click, including clearing the only selected
type by clicking it again. Native keyboard and Ctrl/Shift selection remain available.

Category-specific configuration lives in an expandable area directly below its
check/reward toggle. Enabling a category opens its area; the arrow immediately
after the count collapses or expands settings without disabling the category.
Collapse state survives other edits and preview refreshes. Re-enabling restores
retained values and opens the area again.

Disabled categories keep their toggle and Off badge. Their settings can be
expanded for read-only inspection, with an explicit button to enable the category.
Reward sliders, skill/goodwill settings, discovery modes/quotas, exclusions,
threshold fields and zone-unlock travel live within their category's settings.
Shared controls live in **Shared settings & pacing**, and reward-pool policies
have their own subsection. They remain visible while any of their consumers is
enabled. Each discovery category owns its own exclusion picker, retaining other
groups’ exclusions. Initial equipment tiers live in Starting loadout, linked from
the Equipment permissions reward card. Generic
discovery quotas/tails also hide in per-type mode; exact reward counts hide in
weighted mode, while skill levels per reward remain available. Hidden choices
are preserved and return when re-enabled, including excluded discovery types.
Independent goal, starting-location and quality-of-life settings remain visible.
This changes presentation only; configuration validation and AP rules are unchanged.

The badge regression audit compares all 22 check categories and 19 reward
categories against the canonical manifest and reserved pool in 197 configurations:
all presets, each category on/off, combined and split story switches, discovery
quotas/exclusions, custom milestones, starting tiers, goodwill/skill/tool modes,
package quantities, weighted rewards and artefact overflow. It verifies that check
badges sum to network checks and that reward badges plus base supplies reconcile
with reserved copies. This verifies planning counts, not generated random totals
or in-game compatibility.

Ordinary trader purchase checks and the random starting unlock have been retired
for new generation. AP shop contracts remain a separate supported category.
Legacy seed identities and published IDs remain readable. The Free Stalker
starting faction is a fixed restriction, not an editable picker. The first helmet
tier is labelled Novice / Light because novice facemasks share that native tier.
See the [complete generator feature audit](generator-feature-audit.md) for all
serialized settings, conditional consumers and engine acceptance limits.

The `Progressive sphere pacing` control separates progressive reward copies into
distinct actual AP spheres. Progression presets enable it; sparse presets keep
their unrestricted placement. Impossible depth or conflicting fixed placements
reject generation rather than exporting a broken seed. Review batches for Owen
use Living Legend unless another tier is explicitly requested.
Short, standard (initial selection) and extended presets add protected openings.
The tracker/discovery/pacing controls expose hints, next-reward previews, distinct
quotas, exclusions and independent access/combat/grind assumptions. See
[generation pacing](../progression/generation-pacing.md) for limits and the actual-seed report.
Milestones are individually editable rows, sorted by increasing total. Configuration
validation and catalogue projection call the same Python core as the APWorld;
the browser does not maintain a second generation model. Invalid or undersized
progression pools block exports/generation rather than silently changing options.

The form keeps your draft choices separate from the canonical preview. No Starting
Weapons removes starter firearms in class mode, preserving the knife and class
permissions; whole-category mode also removes starter melee items. Turning it off
restores the retained choices. New edits invalidate old totals and late responses cannot replace a newer
draft. If the backend stops, generation is disabled and the page reports it;
after restarting it, change a setting to retry without losing the draft.

The headline **Guaranteed reward copies** adds the required and reserved extra
copies from the resolved reward budget. Raising a package slider increases this
count and reduces spare slots. Separate text shows distinct eligible types and
spare slots; those types describe variety, not the number of copies. Total reward
slots always equal network checks. Pending or invalid previews clear these figures. Random supply types can repeat or be absent
from a particular seed. Local progression events are excluded from check counts.
The sidebar opens separate `/checks`, `/rewards` and `/playtime` pages. Check cards
explain access and reward restrictions; the reward explorer has its own searchable
table. The playtime page owns the assumption sliders and detailed estimates.
Return to the seed workbench
to edit settings; explorer pages never generate a seed or switch a session.

The browser keeps this tab’s draft in session storage when you navigate: categories,
hidden quantities, exclusions, loadout, goal, playtime assumptions, player name and
the full seed number are restored. Explorers recalculate their lists from that
draft through the same Python preview boundary; cached results are not reused.
Opening an explorer without a draft uses the explicitly labelled Standard preset.
Malformed drafts or unavailable storage display a warning. Drafts are local to
the browser tab and are not guaranteed to survive closing it; export YAML for a
lasting copy. Changes made in another tab are independent.

## Reward controls

The Rewards tab groups supplies, stashes/artefacts, access permissions and
faction/skill/carry rewards. Repeatable rewards have a slider plus an exact count
field. Suggested ranges are 0-50, or 0-30 for skill levels. Manual input may go
above that range, subject to the existing 4,000 count limit and available checks.
Turning a category off retains its draft quantity for later re-enabling.
**Cash per AP stash (RU)** lives in Reward pool settings and accepts 0–1,000,000
whole roubles (default 5,000). It applies to every claimed AP loot/progression
reward package and is separate from contents/value, copy counts and quantity
policy. Zero disables the cash bonus. Reward explorer details show the amount
and payment trigger. The amount exports with the seed; existing saved stash
plans retain their frozen payout. Custom amounts need the matching updated add-on.
Carry capacity has separate **Carry capacity reward count** (0–4,000, subject
to available checks) and **Kilograms per carry reward** (1–100 kg) controls.
The card shows reserved copies × kg and the maximum cumulative AP bonus,
including starting rewards. Both settings remain editable in weighted mode:
guaranteed quantities reserve the exact requested carry count, while weighted
mode fits up to that count into reliable slots. Carry rewards do not appear as
random spare-slot extras. Existing defaults remain three +5 kg rewards.
The amount changes the game-side effect as well as the preview/YAML; custom
amounts require a newly generated seed and matching updated add-on bundle.
Disabled check and reward categories can be expanded to inspect their descriptions
and retained settings. Their settings are read-only until enabled; inspection does
not add checks, reserve rewards or change the draft.

Starting loadout shows effective starting permissions separately from supplied
inventory, and owns the initial firearm/outfit/helmet/backpack tier controls.
The equipment reward card links to those controls. No Starting Weapons only
reports an active override when it is enabled; in class mode removing starter
firearms does not remove the selected firearm use permission.

Reward explorer entries expand to explain contents, delivery, repeat behaviour
and per-type reserved copies from the current budget. Varied stash layouts are
identified as variable, with the fixed layout shown only as a reference. Eligible
optional types are not promised copies or generated placements. The readable
budget groups required progression and reserved extras, lists filler-only checks,
and distinguishes all enabled content from the selected completion goal. Raw JSON
remains under an advanced disclosure.

Stash details distinguish ordinary container loot from protected psi-device
delivery into inventory on opening, and describe the varied value bonus and
configurable payout (5,000 RU by default). Equipment permissions identify their guaranteed baseline item
separately from optional supplies. Progressive tools and carry capacity explain
their caps. Generation rules, published identities and save formats are unchanged.
Native game acceptance remains for Owen; no game deployment is part of this change.

Affected verification on 5 December 2026 passed 111 Python tests and 58 frontend
regressions. The changed HTTP module measured 100% line and branch coverage.
Browser checks covered candidate preview/apply/undo, effective tier updates,
weapon-removal feedback, disabled check/reward inspection without budget changes,
explicit category enabling, the readable budget, and medical/psi reward details.
The local preview helper was backed up before updating its source/runtime paths.
Existing browser drafts and the active Owen/Mini session were preserved; neither
the game installations nor the local developer panel were changed.

The budget displays required progression, requested/convenience copies and spare
slots. Permissions and progressive tiers are calculated from checks and starting
settings, so their automatic minima cannot be removed with a slider. Separate
switches control exact quantities, varied spare-slot rewards and varied stash
contents. In weighted optional mode exact count controls are inactive. Invalid
counts or insufficient check capacity block YAML/seed export and clear stale
budget figures. See [reward variety](../rewards/reward-variety-and-controls.md) for content,
legacy compatibility and delivery limits.

## Generate and use

Enter a 1–16 character player name and an unsigned 64-bit decimal seed number.
Names are trimmed to match upstream slot naming. Archipelago is reserved for the
server and is rejected before generation, including case variants.
Generate downloads the actual upstream seed archive, including a spoiler.
The request snapshots the current settings, so later edits do not change an
in-flight run. There is one generator at a time, with a 180-second timeout.
The server requires matching APWorld source/catalogue in the selected runtime.

Local player YAML, generation log and outputs remain under unique folders in
`D:/GAMMAAPTools/generator-sessions`. Failed runs retain their logs there.
No automatic cleanup removes these records. Close the app before managing them.
The downloaded ZIP is an AP session artifact, not a replacement APWorld or mod.

For a multiworld, download the player YAML and combine it with the other players'
YAMLs using the existing Archipelago generation workflow. This first web version
generates one GAMMA slot directly; it does not host a multiworld server or accept
arbitrary uploaded player files. Follow the development guide to host and connect.

## Estimated playtime

Open **Playtime calculator** in the sidebar, or **Tune estimate** in the workbench's
headline time card. The calculator lives at `/playtime`; the old `/#playtime`
bookmark redirects there, including a fragment change on an already-open workbench.
The workbench retains only the headline time/session
summary. Assumption sliders, result ranges, session count, activity breakdown and
methodology are on the dedicated page.

The calculator reads this tab's generator draft and persists assumption edits
without replacing its player, precise seed number, preset, options or exclusions.
Return to the workbench to change checks, rewards or goal. Slider updates retain
the existing 150 ms debounce; superseded results/errors cannot overwrite a newer
estimate. Invalid or unavailable estimates clear the old numbers. Over-capacity
reward drafts retain their diagnostic estimates. Storage errors remain visible.
This move changes presentation only; the estimation model and AP rules are unchanged.

The calculator provides a goal-route range, a full-check range and a session
count. It exposes pace, travel, task, artefact, kill-rate, session-length and
additional multiplayer-wait assumptions. Model v1 uses six provisional goal
baselines, a half-hour allowance per AP equipment lock, and a provisional 60-hour
rank-completion floor. Highest kill/task totals count once; overlapping activities
use their maximum rather than summing every check. Full completion adds travel.

Bounds are 60–160% scenarios. They are **uncalibrated heuristics**, not measured
GAMMA playtime, confidence intervals, generation reachability proofs or guarantees.
Encounter luck, faction access, deaths, tasks and multiworld waiting can exceed
them. Reward placement, crashes and other mods are not simulated. Calibrate the
constants only after recording real playthroughs and keep the model versioned.

## Boundaries and tests

The HTTP boundary allows fixed assets/API routes, rejects foreign Host/Origin
headers, requires bounded JSON requests and never accepts filesystem paths or
shell commands from the browser. It deliberately exposes no LAN listener, CORS
access, game controls or arbitrary file downloads. A local user owns the process;
it is not an Internet-facing server. Source is split into catalogue projection,
playtime estimates, generation execution, HTTP transport and focused browser modules.
Incomplete request bodies are rejected, stalled bodies time out after five
seconds, and JSON nesting is capped at 16 levels before decoding. Quoted brackets
and escaped quotes do not count as nesting.

Regression tests exercise every preset's IDs, dynamic milestone IDs, invalid
options/pool sizes/names/assumptions/seeds, generation failures/timeouts/busy state,
runtime mismatch and real HTTP export/rejection paths. An untraced integration
case generates and inspects a real AP seed ZIP. Python per-module line and branch
coverage gates still apply. Browser interaction evidence is separate from these
tests and from GAMMA acceptance.

The expanded web matrix checks all ten presets at seed 0 and the maximum 64-bit
seed against exact generated IDs/settings, repeated-seed placements, concurrent
HTTP generation refusal and subsequent recovery. Node built-in regression
tests exercise draft/preview isolation, stale responses, preset copies, names and
seed bounds. They run with the complete verifier; no frontend test dependencies
or numeric JavaScript coverage claim are introduced.

The nested HTTP handler is kept together to make request/response ownership
explicit. Its factory exceeds the 40-line guideline because it defines the small
HTTP methods; it does not own generation or planner state. The synchronous
generation function keeps subprocess/log/output failure cleanup in one boundary.

## Active controls and compatibility fields

Selector labels describe their rules (for example, whole-category permissions,
all-zone activity requirements, or weighted optional rewards), rather than
calling them “legacy”. Numeric settings and published IDs remain stable. The
old opening-policy YAML spelling remains an alias for `unreserved`.

Fresh YAML omits ordinary trader checks, random starting permissions, saved-plan
ammo calibre, derived artefact overflow and the fixed faction. Those are not
editable generation features. The compatibility reader still accepts old slot
configurations. New shared-goodwill mode offers separate named-faction rewards
or allied rewards (stable values 0 and 2); an old all-eight generation request
is upgraded to allied mode, while an existing archive retains its old contract.

The pending allied-goodwill and helmet-armour changes are integrated in this
stack. Native acceptance and deployment remain separate. See the
[feature audit](generator-feature-audit.md) and [guarded repair](../interfaces/goodwill-repair.md).

Beard is included in the AP Shop category: twelve contracts, 100,000 RU total. The internal shop catalogue revision is hidden; old nine-contract seeds remain readable and are not expanded retroactively.


The **Psi helmet (uncalibrated)** reward category contains one reward: a protected
Cordon stash delivering the bad/uncalibrated native device. Sakharov calibration
is required before full psi protection and native X16 access; it does not itself
disable the Miracle Machine. Tool rewards remain separate. Existing archives
retain their calibrated reward. See [psi helmet rewards](../rewards/progression-stash-rewards.md).
