# Step 38: bounded convenience rewards

Stacks on supply packages PR #46. APWorld `rewards_convenience` is off by default.
`carry_capacity_rewards` configures 0–4,000 useful carry rewards, subject to finite
check capacity. `carry_capacity_kg` configures 1–100 kg per receipt. Defaults remain
three +5 kg rewards and a +15 kg cap. In guaranteed-quantity mode the chosen count
must fit after progression and other requested rewards or generation is rejected.
Weighted mode preserves the original bounded allocation, fitting up to the chosen
count into reliable checks after progression. Neither mode randomly adds extra
carry copies. Zero count is supported. Starting gifts reduce generated copies;
starting-from-pool copies remain part of the requested count.

The web card shows both controls and the reserved kg total; both values export
to YAML and are bound to the seed configuration. The game derives its cumulative
cap from count × kg. The PDA displays the configured cap. These rewards remain
optional usefulness, not required access to a goal.

The active development profile's `weight.script` winner is GAMMA Arti Recipes
Overhaul. Its `add_weight(key, amount, force)` and `remove_weight(key)` functions
support named additive modifiers and recalculate both carry and walk limits. The
add-on uses only `gamma_archipelago_carry`, leaving the base and other named
modifiers owned by that API. The supported source was inspected directly. This
increment's convenience reward is carry capacity; other native convenience APIs
need their own explicit adapter before becoming new reward effects.

The desired bonus derives from central applied receipts. A bounded adapter cache
avoids repeated setters, and the named value is replaced rather than accumulated.
Save rollback, a new actor, disabled configuration or refused save reconciles the
owned key on the next bounded update. A failure after a possible keyed mutation
can retry idempotently; it does not acknowledge the receipt. Missing or refusing
weight APIs report a pending reward. No separate mutable carry progression is
saved, and no item is spawned.

The original `Carry Capacity +5 kg` identity (28051911) remains literal and is
selected at 5 kg. Other amounts use the new `Carry Capacity Increase` identity
(28051912); only the selected identity is allowed in Python and Lua manifests.
The new generic identity is excluded from archived manifests. Omitted settings
default to three and five, and defaults are omitted on the wire and from the
digest, preserving existing seed identities and save/receipt formats. Non-default
use requires a newly generated seed and matching world/client/add-on bundle.

The complete verifier passed: 944 covered tests, 39 untraced generator/server
tests and five Node tests (988 total), including 50 filled convenience/zone-key
seeds. Owned Python runtime modules reached 100% measured line/branch coverage;
Lua reached 100% measured executable lines. Lua branch coverage is not measured.

Native verification is **not run**, reserved for Owen: actual weight and walk
limits, other modifiers, option changes, actor/load transitions and rollback.
No game launch, deployment, installed-game write or developer-panel change is
included.

Configurable carry verification on 7 December 2026 passed 2,678 unit/Lua/focused
generation regressions. Another 540 consuming integration checks were exercised;
preset parity passed after adding the new defaults to all ten YAML presets.
The final ten focused carry tests and two preset checks passed together. The 60
frontend tests passed. Changed Python modules passed independent 95% line/branch
gates; changed Lua modules passed the executable-line gates (Lua branch coverage
is not measured). Browser checks covered independent count/amount edits, weighted
mode, zero copies, invalid amount rejection and YAML download. One disposable UI
seed ZIP was downloaded and inspected: seven generic carry placements, reward
count seven and 2 kg per reward. No server or game was started. This is not full
release or native engine acceptance evidence.
