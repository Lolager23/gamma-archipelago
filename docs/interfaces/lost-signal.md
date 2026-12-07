# Lost Signal destinations and recovery

This increment builds on the Investigation placement correction in PR #115.
With an expanded AP save and zone-key rewards enabled, new native `fate_task`
jobs select only destinations in their own configured map roster that have an
open AP approach. The same read-only access graph used by the tracker supplies
connectivity. Native Tasks QoL north/south blacklists and real emitter shutdown
flags remain authoritative; a zone key cannot bypass those restrictions. A
remote key without an open connecting route is insufficient.

The supported baseline is Anomaly 1.5.3 and the inspected active GAMMA Tasks QoL
`tasks_fate` / `blacklist_helper` providers. Their public initialization effect,
task-prerequisite query and task-grant entry point receive AP wrappers. Other
task families and games without AP zone locks retain their delegates. The native
effect has an inaccessible per-NPC destination cache that can override even a
filtered parameter list. The AP path therefore initializes the supported native
quest-variable contract directly. No vendor script or game asset is bundled or
replaced. Native quest updates, body/PDA spawning, dialogue completion and rewards
continue to use the original game routines.

If no eligible destination exists, prerequisites suppress the offer. Acceptance
also rejects a stale destination, missing preview or different quest giver.
Repeated previews reuse a still-valid offer in the native quest variables;
unknown task parameters or unavailable APIs produce bounded errors. Parameters
are read from native configuration as data and are never executed. Hook ownership
is rechecked during the bounded game poll, while candidate selection happens only
when the native game requests a job or the player explicitly requests recovery.

## Repair an existing locked job

After installing the update, load the existing matching AP save into the world.
Open **Options > Mod Configuration Menu > Archipelago > Reroll a locked Lost Signal
destination**. Save before using the action, then save normally after checking
the new destination. No new AP session or character is required.

The action supports the ordinary `simulation_task_52` Lost Signal job, including
jobs accepted before this update. It preserves its giver, frequency, initialization
time, status, items and AP progress. Only the destination and initial travel stage
change. A matching usable job that already
points to an accessible map is left alone, preventing repeated optional rerolls.
The destination is stored in the existing native quest variables and follows
ordinary game save/load; loading an earlier game save restores its earlier job.

Recovery refuses cancelled, completed, forced-failed and storyline jobs. It also
refuses the search stage, a selected spawn point or any spawned/recovered body,
quest PDA or discovery flag. This includes the window before scheduled body
creation sets its discovery flags.
It does not delete ALife entities, remove items, abandon a job, reset its cooldown,
complete an AP check or acknowledge a receipt. With no eligible map, nothing is
changed. A native write exception reports an uncertain result rather than retrying
the mutation automatically. The next request reads the native destination again.

The world must have passed the loading-screen dismissal gate. Explicit MCM/dialogue
actions can run while paused; automatic notices, weather and stamina polling still
require their original unpaused readiness check. Connection loss does not discard
earned AP access: the action uses the validated permissions in the loaded save.
Native job errors outside a loaded dialogue are logged without PDA popups; an
explicit MCM request still receives local feedback.

## Placement and compatibility

Investigation keeps its published ID, original seed placements and filler-only
policy from PR #115. Native filtering improves job selection without promising a
particular giver will offer the job or that a spawn opportunity exists on demand.
The AP server, companion protocol, AP save schema and received-item history are
unchanged. The existing native quest-variable owner stores the offer; no second
AP quest ledger or persistent target cache is added.

Native acceptance is **not run**, reserved for Owen. Verify new offers with one
open destination and with none, correct frequency and task text, an older locked
Darkscape job, refusal after body/PDA creation, subsequent native completion,
save/reload, paused MCM use and offline permissions. Source/regression evidence
does not establish engine acceptance. This source PR does not deploy, restart a
game/server, modify the private developer panel or touch the normal installation.
