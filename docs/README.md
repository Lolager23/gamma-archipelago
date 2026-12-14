# Documentation

Start with the [play mode comparison](../README.md#choose-how-to-play).
The [local generator](generator/generator-web-app.md) supports both modes.

- [Standalone setup and save recovery](standalone.md) covers solo play with a seed mod.
- [Archipelago hosting and joining](../README.md#archipelago) covers server play. Each GAMMA player needs the [packaged companion](portable-client.md).
- The [v0.3.0-beta.1 release and upgrade guide](releases/v0.3.0-beta.1.md) covers standalone and Archipelago server play.
- The [v0.2.0-beta.1 release and upgrade guide](releases/v0.2.0-beta.1.md) applies to the server-only prerelease.

Contributors should read the [architecture](architecture.md),
[coding standard](coding-standard.md), [Git workflow](git-workflow.md) and
[testing policy](testing-policy.md).

The [workspace layout](workspace-layout.md) explains where source, installed mods,
local sessions, backups and verification evidence belong. Feature descriptions
state implemented contracts; acceptance records retain the dates and limits of
their evidence. Moving a document does not complete its outstanding game checks.

## Development, plans and policy

- [Architecture](architecture.md)
- [Branch-by-branch work](branch-roadmap.md)
- [Game callback probes](callback-probes.md)
- [Coding standard](coding-standard.md)
- [Development environment](development-environment.md)
- [Build, test and deploy GAMMA Archipelago](development-guide.md)
- [Execution plan](execution-plan.md)
- [Expanded randomiser: staged checklist](expansion-plan.md)
- [Expansion two: delivery and native acceptance](expansion-two-acceptance.md)
- [Second expansion: source review and merge validation](expansion-two-merge-review.md)
- [Expansion two: tracker, rewards and pacing](expansion-two-plan.md)
- [Git workflow](git-workflow.md)
- [Implementation and PR index](implementation-status.md)
- [Licence and redistribution review](licence-review.md)
- [Installing the packaged companion](portable-client.md)
- [Player-selected Anomaly and GAMMA paths](portable-installations.md)
- [Randomisation and product goals](randomisation-plan.md)
- [Resources and baseline policy](resources.md)
- [Development and release verification](testing-policy.md)
- [Verification record](verification-record.md)
- [Source and local workspace layout](workspace-layout.md)

## Checks and their native triggers

- [Step 07: all supported maps](checks/all-map-checks.md)
- [Step 10: artefact acquisition checks](checks/artefact-checks.md)
- [Step 09: combat checks](checks/combat-checks.md)
- [Step 33: configurable distinct discoveries](checks/discovery-quotas.md)
- [Equipment checks without repair tools](checks/equipment-check-tool-independence.md)
- [Step 12: equipment use and installed upgrades](checks/equipment-checks.md)
- [Step 13: Stalker Rank milestones](checks/rank-checks.md)
- [Step 08: major settlement checks](checks/settlement-checks.md)
- [Step 11: task types, side jobs and story milestones](checks/task-checks.md)

## Rewards, permissions and delivery

- [Step 38: bounded convenience rewards](rewards/convenience-rewards.md)
- [Step 14: optional loot stashes](rewards/loot-stash-rewards.md)
- [Step 36: permission supplies and delivery state](rewards/permission-supplies.md)
- [Psi helmet reward](rewards/progression-stash-rewards.md)
- [Step 34: progressive tool permissions](rewards/progressive-tools.md)
- [Step 18: quest progression permissions](rewards/quest-progression-keys.md)
- [Step 16: faction goodwill rewards](rewards/reputation-rewards.md)
- [Reward variety and generator controls](rewards/reward-variety-and-controls.md)
- [Shared faction goodwill and existing-run conversion](rewards/shared-goodwill.md)
- [Buyable Archipelago shop checks](rewards/shop-purchases.md)
- [Step 17: Haruka skill levels](rewards/skill-level-rewards.md)
- [Step 19: optional starting equipment permissions](rewards/starting-gear-unlocks.md)
- [AP stash value and cash](rewards/stash-value-and-cash.md)
- [Step 37: useful supply packages](rewards/supply-packages.md)
- [Tool use permissions and free kits](rewards/tool-use-permissions.md)
- [Step 35: workshop and recipe access](rewards/workshop-access.md)
- [Step 20: zone access keys](rewards/zone-access-keys.md)
- [Step 21: optional one-time unlock travel](rewards/zone-unlock-travel.md)

## Progression and placement logic

- [AP starts, purchases and transition safety](progression/ap-playthrough-guards.md)
- [Step 27: presets and generation matrix](progression/configuration-and-balance.md)
- [Practical content progression](progression/content-progression.md)
- [Equipment and workshop delivery before zone-key chains](progression/early-equipment.md)
- [Equipment classes](progression/equipment-classes.md)
- [Generation budgets, openings and previews](progression/generation-pacing.md)
- [Step 26: visit all named laboratories](progression/goal-all-x-labs.md)
- [Step 23: disable the Brain Scorcher](progression/goal-brain-scorcher.md)
- [Step 25: finish Living Legend](progression/goal-living-legend.md)
- [Step 24: meet Strelok](progression/goal-meet-strelok.md)
- [Step 22: calibrated psi-protection goal](progression/goal-psi-protection.md)
- [Inventory repair permissions](progression/inventory-repair-permissions.md)
- [Practical progression expansion](progression/playability-expansion.md)
- [Native quest-restricted northern travel](progression/quest-zone-logic.md)
- [Regional activity logic](progression/regional-activity-logic.md)
- [Ten random Full Story generation samples](progression/regional-seed-analysis.md)
- [Regional diversity, story readiness and artefact rewards](progression/regional-story-balance.md)
- [Settlement reputation access](progression/settlement-reputation.md)
- [Step 06: restricted starting loadouts](progression/starting-loadout.md)
- [Equipment classes and quest-safe progression](progression/tiered-progression-plan.md)

## Generator and analysis

- [Check logic explorer](generator/check-logic-explorer.md)
- [Discovery and milestone settings](generator/generator-discovery-settings.md)
- [Generator feature audit — 4 December 2026](generator/generator-feature-audit.md)
- [Local settings preview contract](generator/generator-preview-contract.md)
- [Reward quantities and paced seed analysis](generator/generator-quantities.md)
- [Local APWorld seed workbench](generator/generator-web-app.md)

## PDA, MCM and communication

- [Game snapshot configuration binding](interfaces/bridge-protocol.md)
- [Step 05: generation configuration contract](interfaces/category-options.md)
- [Manual repair of the existing Owen/Mini goodwill conversion](interfaces/goodwill-repair.md)
- [Lost Signal destinations and recovery](interfaces/lost-signal.md)
- [Archipelago Mod Configuration Menu](interfaces/mod-configuration-menu.md)
- [PDA reward messages](interfaces/pda-reward-messages.md)
- [Step 31: PDA tracker and regional checklist](interfaces/pda-tracker.md)
- [Step 32: scouting, hints and finite service checks](interfaces/scouting-and-services.md)
- [Step 04: session recovery](interfaces/session-recovery.md)

## Compatibility and release acceptance

- [GAMMA compatibility investigation — 19 November 2026](verification/gamma-compatibility-investigation.md)
- [External Archipelago index compatibility](verification/index-verification.md)
- [Step 28: expanded multiworld verification](verification/multiworld-acceptance.md)
- [Native session error review — 25 November 2026](verification/native-session-errors.md)
- [Step 29: compatibility and release hardening](verification/release-hardening.md)
- [Step 30: v1 candidate and maintenance handoff](verification/version-one-release.md)

## Historical investigations and merge records

These describe earlier pilots, retired checks or reviews at a particular revision.
Use the current feature documents and verification policy for new work.

- [Generator merge review — 4 December 2026](history/generator-merge-review.md)
- [Sequential PR review and merge record](history/merge-review-record.md)
- [Ordinary shop purchase detection](history/ordinary-shop-purchases.md)
- [Step 01: pilot acceptance](history/pilot-acceptance.md)
- [Quick pilot: talk to Sidorovich](history/pilot-sidorovich.md)
