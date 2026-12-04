# Psi helmet reward

The generator and APWorld call this category **Psi helmet (uncalibrated)**.
`rewards_progression_stashes` remains the serialized option name for compatibility.
There is one active reward in the category. Tool kits, workshop permissions and
other stash tiers have separate categories; they are not bundled with this toggle.

Fresh seeds use **Psi Helmet: Uncalibrated**, item ID **28051205**. Receiving it
reveals the protected Cordon `esc_treasure_3` cache near Rookie Village. Opening
the recorded cache delivers `bad_psy_helmet` directly to inventory, preserving the
existing saved action plan, rainbow progression marker, reward-value bonus and
5,000 RU payout. It needs no PDA to claim physically. The delivery notice names
the uncalibrated item. Failed/uncertain creation and save rollback retain the
existing delivery safeguards; inventory creation and saving are not atomic.

Claiming grants AP acquisition permission for psi devices. The historical saved
flag `calibrated_psi` is retained as that permission, **not** evidence of calibration.
The native psi-protection goal still inspects a usable `good_psy_helmet` in inventory.
Before the AP claim, the fresh contract guards both bad and good devices against
bypassing the selected reward. Afterward, Sakharov can perform the native upgrade.

## Calibration and placement

Take the uncalibrated device to Sakharov in Yantar and follow his upgrade dialogue.
The inspected active economy script consumes the bad device, normally charges
10,000 RU (unless the native free-upgrade info portion applies), starts its native
calibration task and records the waiting time. Claiming the completed upgrade
creates `good_psy_helmet` and assigns the native Miracle Machine/Brain Scorcher
shutdown tasks. AP does not skip that dialogue, payment, wait or quest work.

The AP graph models separate local events:

1. Claim the Cordon stash, requiring the received uncalibrated reward.
2. Obtain calibrated protection from Sakharov, requiring the claim, Yantar access
   and a PDA permission if that group was AP-locked.
3. Enter protected labs/routes and perform their normal shutdown/story requirements.

These events have no network location IDs and consume no reward slots. The
native X16 timer restrictor still requires **good** protection until the Miracle
Machine is off; an uncalibrated device alone is therefore insufficient in AP
placement logic. Radar/X19 and the psi-protection goal also retain calibrated
requirements. Native calibration and disabling the Miracle Machine are separate
steps. Normal money earning and the native wait remain solver assumptions.

## Existing seeds and saves

Published item **28051201**, `Progression Stash: Calibrated Psi Helmet`, retains
its name, contents and behavior. A missing/zero internal `psi_helmet_revision`
keeps that contract and its old configuration digest/wire representation. Fresh
generation selects revision 1 and the new ID; each manifest includes exactly one
of the two psi rewards. The companion and Lua adapter use the same selection.
No migration, live reward replacement, automatic release or inventory removal
runs. Current Owen/Mini manifests and configuration identities are checked read-only.
Use matching world, companion and add-on packages for newly generated seeds.

Automated coverage, generator/client traffic and compatibility evidence are
recorded in the verification record and PR. Native in-game acceptance is **not
run** and remains Owen's: claim the cache, upgrade with Sakharov, confirm payment
and waiting, verify direct-delivery text, then complete X16 and reload the save.
