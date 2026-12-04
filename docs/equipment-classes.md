# Equipment classes

Fresh generators use `equipment_class_progression: 1`. Enable equipment rewards
to gate use by class, rather than by one binary firearm or outfit permission.
Inventory ownership remains unrestricted. The four starting-class settings default
to 1 and accept 0 (no class permission) through their maximum.

| Setting | Cumulative tiers |
|---|---|
| `initial_firearm_class` | A, B, C, D, from native `repair_type` |
| `initial_outfit_class` | Novice, Light, Medium/Scientific, Heavy, Exoskeleton/Nosorog |
| `initial_helmet_class` | Light, Medium, Heavy, Exoskeleton |
| `initial_backpack_class` | Basic, Small, Small Military, Military, Tourist |

Each matching progressive reward adds one tier. All lower tiers remain usable.
Unknown gear in a recognized group requires that group's highest tier; unclassified
inventory remains untouched. The catalogue owns repair-type and backpack mappings.
An MP5 using the native pistol repair kit belongs to A even though its role is SMG.
Powered outfits are explicitly classified at the exoskeleton tier.

GAMMA's enabled "Helmets need armor repair kits" override assigns
`repair_type = outfit_novice` to `helm_bandana`, `helm_cloth_mask`,
`helm_rp_bala` and `helm_resp`. These are helmet items and use the Light helmet
permission (tier 1), including when that permission is granted at the start.
The shared repair-kit name does not make them outfits. Medium, Heavy,
Exoskeleton and unknown helmet repair types retain their existing requirements.

Only backpacks include a physical class item: the initial permitted backpack is
supplied if missing, and each reward supplies its matching backpack even when
optional permission supplies are off. Firearms, outfits and helmets are use
permissions; ordinary GAMMA acquisition still provides the physical gear.

Knife ownership and use are always permitted in this contract. A missing starter
knife is supplied. The old generic Melee permission is absent from fresh pools;
the four better-knife checks remain. Reaching a later knife, armour or firearm
repair grade also credits eligible skipped lower tiers. Weapon roles (shotgun,
rifle, sniper, machinegun) are separate facts, not a linear chain.

## Creation and checks

The native creation inventory and offer lists are filtered before their cells and
point costs are constructed. Locked clicks and an inconsistent final selection
are rejected before the native action. Faction/map/story restrictions continue
through the existing start wrapper. Post-spawn reconciliation covers native
default grants. Later earned inventory is never stripped by the initial plan.

`equipment_check_condition` defaults to 65, range 0–100 inclusive. This is item
condition, not the proportion of installed upgrade attachments. A small numerical
tolerance accepts an exact threshold after native floating-point rounding. Broken or invalid
items never count. Equipped outfits or helmets, active weapon/knife tiers and newly observed
upgrade installations use this threshold. Weapon roles, firearm repair classes,
armour tiers and knife tiers do not require Basic, Advanced or Expert tools to
earn their checks. For Class D only, regional AP placement logic and its PDA
projection require Expert Tools when tool rewards are enabled. This conservative
placement assumption never vetoes actual use of a qualifying Class D firearm;
Class A–C placement remains tool-free. Starting, bought or looted equipment can
already qualify without repair. Class permissions, condition and independent regional readiness
requirements still apply. Attachment installation totals retain the existing
conservative Expert-tool requirement because they observe a new upgrade action.

GAMMA's "Guns Have No Condition" add-on forces firearm engine condition to 83%,
so class-based sessions use the arithmetic mean of the weapon's required native
part conditions instead. The native `con_parts_list` and `parent_section` identify
the parts; the weapon body's saved condition and unrelated entries are excluded.
A native missing-part value of -1 contributes zero. Missing/unreadable or malformed
part data blocks a new check until valid data is available, without falling back
to the forced 83%. AP only reads existing part data; it never initializes or
rerolls parts. Weapons without a part system, legacy binary-permission sessions,
outfits, helmets and knives retain native item condition. The configured threshold
and its inclusive boundary still apply. Previously earned checks remain complete.

GAMMA's novice and trenchcoat outfits use `outfit_novice` and are permitted by
starting outfit tier 1. Outfit Light is tier 2; helmet Light is tier 1. Condition
requirements for earning equipment checks do not restrict carrying or equipping
an otherwise permitted class.

Fresh `progressive_tool_receipts: 1` replaces named Basic/Advanced/Expert rewards
with three identical Progressive Tools receipts. They unlock and supply Basic,
then Advanced, then Expert. Specialist kits retain their separate permissions.
The general Tools equipment lock is redundant in this contract and is retired.

The world derives class levels from starting settings and item counts; the game
derives them from the same settings and applied receipt history. No second saved
permission ledger exists. The tracker displays current class levels. Paced seed
analysis applies at most one reward per progressive class/tool chain per step;
logical AP spheres retain ordinary simultaneous collection.

## Compatibility and verification

Published IDs are retained. New class rewards use new item IDs 28053001–28053004.
Old configurations omit the new fields, default to zero and retain their digest,
binary gear permissions and named-tool behaviour. Existing sessions are not
upgraded in place. Initial free supplies use the central loadout plan; backpack
rewards use existing ordered delivery plans. Definite creation failure retries;
uncertain creation blocks automatic replay. Spawning and saving are not atomic.

Native acceptance is pending: creation at all four zero/default/max settings,
point accounting, equip/use guards, backpack grant/reload, knife availability,
condition boundaries and skipped-tier credit. Mocked engine tests establish adapter
behaviour only. No installed files, current session or private panel are changed
by this source work.

## Alternative armour-check routes

Each armour-tier check accepts either the matching worn outfit or helmet:
Light outfit / Light helmet, Medium or Scientific outfit / Medium helmet,
Heavy outfit / Heavy helmet, and Exoskeleton or Nosorog outfit / Exoskeleton helmet.
Outfit permissions have an extra Novice tier; a Heavy outfit needs outfit class 4,
while a Heavy helmet needs helmet class 3. The other progression chain is not
required. AP placement and the PDA use that same alternative, including old
binary-permission sessions. Story and generic-mutant readiness requirements still
use their separately declared outfit prerequisites.

Native observation reads outfit slot 7 and helmet slot 12. The item must be worn,
permitted and at the configured condition threshold. Helmet checks use the known
native repair tiers in the shared catalogue, including GAMMA's novice facemasks
as Light; unknown helmet repair tiers cannot claim an unproven higher check.
A higher qualifying tier credits enabled lower tiers, and saved completions remain
monotonic after gear removal, degradation or load. Existing regional requirements
are retained. IDs, manifests, configuration digests and receipt history are unchanged;
new placements need a newly generated world, not a reset of an existing session.

## Optional detector and night-vision tier checks (29 November 2026)

`checks_detector_tiers` and `checks_nvg_tiers` are independent APWorld and generator
checkboxes. Both are enabled in fresh Living Legend, Full Story and Full Labs
presets; they are off in the small presets and in the raw APWorld defaults.
The generator previews the selected check counts and includes the toggles in YAML.

| Option | Equipped-device checks | New location IDs |
|---|---|---|
| `checks_detector_tiers` | Echo, Bear, Grizzly/Veles, Svarog | 28052761–28052764 |
| `checks_nvg_tiers` | NVG Generation 1, 2, 3 | 28052771–28052773 |

Equip the item in its native detector slot (9) or torch/NVG slot (10). Carrying,
buying or receiving a device alone does not complete a check. Any higher tier
also completes enabled lower-tier checks, and the existing central saved check
set retains that progress after switching devices or reloading. Known sections
and native `DET_*` classes / `nv_effect` metadata identify the tiers; unrelated
RF/anomaly detectors, ordinary headlamps and unknown effects do not qualify.
A device must have valid positive native condition, but no 65% firearm repair
threshold or tool permission is required. Native battery/activation rules remain
GAMMA's responsibility; these are equip checks, not a charge or activation test.

Placement and the PDA require Detector permission for detector checks and
Utilities permission for NVG checks when that starting group is AP locked. These
use a conservative Cordon crafting route, without an all-zones gate. They are
excluded from the special guaranteed-opening reservation candidates; buying/crafting higher devices can still require ordinary
GAMMA resources. Placement/PDA additionally require enabled Tools, General recipe
and Crafting workshop permissions for crafted tiers: Bear and NVG 1 need Basic,
Grizzly/Veles and NVG 2 need Advanced, Svarog and NVG 3 need Expert. Native equip
observations still count devices bought/looted early without those craft permissions.
The paced step calculator advances each category one tier per
step. These options add checks, not new AP detector/NVG tier-use restrictions or
new device-tier reward items. Existing binary detector/utilities permissions remain.

The existing `Equipment Unlock: Utilities` reward (28051609) now grants the player
headlamp `device_torch_dummy`, replacing the handheld `device_flashlight` baseline.
The parent `device_torch` is a native base section and is not the player grant.
The established per-receipt creation guard is retained. A previously completed
receipt is not replayed or replaced; pending/future receipts use the new headlamp
after the add-on update. Existing flashlights are not removed.

Read-only baseline inspection covered the active DEV Wildkins DAO Svarog override,
Anomaly `items_devices.ltx`, `item_device` detector/torch slots, and the effective
Artefacts Reinvention crafting definitions and Grizzly inheritance. The explicit
section/generation mapping matches the enabled Devices of Anomaly and Beef NVG
setup. This is source evidence; native acceptance is **not run**, reserved for Owen.

Both added settings are zero-default, omitted from old-compatible wire snapshots
when off, and omitted from the digest at zero. Old configurations retain their
check IDs and session identity. New enabled categories require a fresh seed and
matching world, companion and add-on; an existing multiworld cannot gain network
locations without regeneration. Published IDs are not recycled. No new saved
state ledger or save-schema migration is introduced. No active session, private
developer panel or game installation is changed by the source PR.
