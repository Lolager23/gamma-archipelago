"""Generation options; feature adapters declare availability as they are implemented."""

from dataclasses import dataclass

from Options import (
    Choice,
    DefaultOnToggle,
    OptionList,
    OptionSet,
    PerGameCommonOptions,
    Range,
    StartInventoryPool,
    Toggle,
    Visibility,
)

from gamma_archipelago.discovery import DEFAULT_EXCLUSIONS
from gamma_archipelago.quest_types import QUEST_TYPES


class CombinedStoryChecks(DefaultOnToggle):
    """One Following the Trail check; Barkeep or Aslan task completion qualifies.

    Disable only to retain the two-location manifest used by older seeds.
    New Free Stalker worlds use Barkeep's route without requiring Dead City.
    """

    display_name = "Combine alternative story branches"


class RegionalProgression(DefaultOnToggle):
    """Five initial mutant types, two per supported new region and tiered story readiness."""

    display_name = "Regional progression requirements"


class ProgressiveSpherePacing(Toggle):
    """Separate progressive reward copies across real logical spheres.

    Needs enough gated checks. Conflicting fixed placements fail generation.
    Starting inventory is exempt; disabling this retains unrestricted placement.
    """

    display_name = "One progressive tier per AP sphere"


class RewardsArtefacts(Toggle):
    """Useful physical artefacts from the supported non-quest roster."""

    display_name = "Artefact rewards"


class ArtefactRewards(Range):
    """Number of useful artefact rewards when explicit quantities are enabled."""

    display_name = "Artefact reward count"
    range_start = 0
    range_end = 4000
    default = 4


class EquipmentClassProgression(DefaultOnToggle):
    """Use cumulative firearm, outfit, helmet and backpack class permissions; knives stay usable."""

    display_name = "Equipment class progression"


class ProgressiveToolReceipts(DefaultOnToggle):
    """Receipts unlock and supply Basic, then Advanced, then Expert tools."""

    display_name = "Generic progressive tool rewards"


class InitialFirearmClass(Range):
    """Starting firearm permission: 0 none, 1 A, 2 B, 3 C, 4 D."""

    display_name = "Initial firearm class"
    range_start = 0
    range_end = 4
    default = 1


class InitialOutfitClass(InitialFirearmClass):
    """0 none, 1 Novice, 2 Light, 3 Medium/Scientific, 4 Heavy, 5 Exoskeleton."""

    display_name = "Initial outfit class"
    range_end = 5


class InitialHelmetClass(InitialFirearmClass):
    """0 none, 1 Novice/Light (including facemasks), 2 Medium, 3 Heavy, 4 Exoskeleton."""

    display_name = "Initial helmet class"


class InitialBackpackClass(InitialOutfitClass):
    """0 none, then Basic, Small, Small Military, Military and Tourist. Includes a free bag."""

    display_name = "Initial backpack class"


class EquipmentCheckCondition(Range):
    """Minimum repaired item condition for equipment/knife checks, in percent."""

    display_name = "Shared equipment condition (legacy compatibility)"
    visibility = Visibility.none
    range_start = 0
    range_end = 100
    default = 65


class WeaponCheckCondition(EquipmentCheckCondition):
    """Minimum average firearm-part condition, or knife condition, for an observed check."""

    display_name = "Weapon check minimum condition (%)"
    visibility = Range.visibility


class ArmourCheckCondition(EquipmentCheckCondition):
    """Minimum condition of the worn outfit or helmet for an observed armour check."""

    display_name = "Armour check minimum condition (%)"
    visibility = Range.visibility


class QuestTypeExclusions(OptionSet):
    """Side-task types omitted from new seeds. Investigation is excluded by default."""

    display_name = "Excluded quest types"
    valid_keys = frozenset(QUEST_TYPES)
    default = frozenset({"investigation"})


class QuestZoneLogic(DefaultOnToggle):
    """Require native Miracle Machine/Brain Scorcher shutdowns for northern travel."""

    display_name = "Quest-restricted northern zones"


class RewardQuantities(DefaultOnToggle):
    """Use explicit repeatable counts instead of a weighted optional pool."""

    display_name = "Explicit reward quantities"


class RandomizedStashLoot(DefaultOnToggle):
    """Vary white stash supplies and ammo counts within their named tier/calibre.

    Contents are fixed on receipt and do not reroll on opening or save/load.
    Orange progression supplies remain guaranteed.
    """

    display_name = "Randomized loot stash contents"


class VariedFiller(DefaultOnToggle):
    """Fill spare slots with enabled medicine, repair supplies, ammo, food and stashes.

    Requested packages and mandatory progression are reserved first. Basic
    Bandage/Medkit filler is a fallback only when all alternatives are disabled.
    """

    display_name = "Varied supply filler"


class StashCashRubles(Range):
    """Cash per claimed AP loot/progression stash package; zero disables the cash bonus."""

    display_name = "Cash per AP stash (RU)"
    range_start = 0
    range_end = 1000000
    default = 5000


class ArtefactExtraCeiling(Range):
    """Maximum distinct artefact check number; 41–60 appear only for non-filler demand."""

    display_name = "Conditional artefact ceiling"
    range_start = 0
    range_end = 60
    default = 60


class ArtefactOverflowCount(Range):
    """Internal derived count; generation recomputes this value before regions."""

    display_name = "Derived extra artefacts"
    range_start = 0
    range_end = 20
    default = 0
    visibility = Visibility.none


class RepeatableCount(Range):
    """Requested copies; generation rejects counts that exceed finite check capacity."""

    range_start = 0
    range_end = 4000
    default = 4


class BasicToolkits(RepeatableCount):
    """Extra physical Basic Toolkits; use permission remains a separate reward."""

    display_name = "Basic toolkits"
    default = 0


class MedicalPackages(RepeatableCount):
    """Guaranteed medical supply packages after required progression is reserved."""

    display_name = "Medical packages"


class MaintenancePackages(RepeatableCount):
    """Guaranteed maintenance packages after required progression is reserved."""

    display_name = "Maintenance packages"


class AmmunitionPackages(RepeatableCount):
    """Guaranteed ammunition packages for equipped weapons, with a 9x18 fallback."""

    display_name = "Ammunition packages"


class ExpeditionPackages(RepeatableCount):
    """Guaranteed expedition supply packages delivered to inventory."""

    display_name = "Expedition packages"


class BasicLootStashes(RepeatableCount):
    """Guaranteed Basic Loot Stashes distributed across the supported variants."""

    display_name = "Basic loot stashes"


class FieldLootStashes(RepeatableCount):
    """Guaranteed Field Loot Stashes distributed across the supported variants."""

    display_name = "Field loot stashes"


class AdvancedLootStashes(RepeatableCount):
    """Guaranteed Advanced Loot Stashes distributed across the supported variants."""

    display_name = "Advanced loot stashes"


class ExtraFactionGoodwill(RepeatableCount):
    """Additional goodwill rewards beyond the minimum needed by enabled checks."""

    display_name = "Extra faction goodwill"
    default = 0


class StatLevelRewards(RepeatableCount):
    """Number of skill rewards reserved in the pool; each upgrades every skill by default."""

    display_name = "Skill reward count"


class SkillRewardLevels(Range):
    """Levels per skill granted by each reward, limited by the native skill cap."""

    display_name = "Levels per skill reward"
    range_start = 1
    range_end = 30
    default = 3


class CarryCapacityRewards(RepeatableCount):
    """Carry rewards reserved in guaranteed-quantity mode; up to this count in weighted mode."""

    display_name = "Carry capacity reward count"
    default = 3


class CarryCapacityKg(Range):
    """Additional kilograms granted by each carry reward."""

    display_name = "Kilograms per carry reward"
    range_start = 1
    range_end = 100
    default = 5


class CombinedSkillRewards(DefaultOnToggle):
    """Each reward improves all four skills. Disable for legacy named-skill rewards."""

    display_name = "Combined skill rewards"


class ContentProgression(DefaultOnToggle):
    """Split story arcs, physical tool stashes and tiered distinct artefacts."""

    display_name = "Expanded content progression"


class ToolUsePermissions(DefaultOnToggle):
    """Unlock kit use through AP and receive one free kit; looting/crafting never unlocks use."""

    display_name = "Tool-use permissions with free kits"


class RewardsDrugMakingTools(Toggle):
    """Add drug-making kit use permission and its free physical kit."""

    display_name = "Rewards: Drug-making kit permission"


class RewardsGunsmithingTools(Toggle):
    """Add gunsmithing tool use permission and its free physical kit."""

    display_name = "Rewards: Gunsmithing tools permission"


class InfiniteStamina(Toggle):
    """Restore actor stamina during active world frames; does not alter other stats."""

    display_name = "Infinite stamina"


class ChecksEmissions(Toggle):
    """Award a check for experiencing an emission while active in the world."""

    display_name = "Checks: Experience an emission"


class ChecksPsiStorms(Toggle):
    """Award a separate check for experiencing a Psi Storm in the world."""

    display_name = "Checks: Experience a Psi Storm"


class ChecksMortalSin(Toggle):
    """Include supported Mortal Sin missions after Living Legend."""

    display_name = "Checks: Mortal Sin"


class ChecksOperationAfterglow(Toggle):
    """Include supported Operation Afterglow missions after Mortal Sin."""

    display_name = "Checks: Operation Afterglow"


class RewardsArtefactMelter(Toggle):
    """Add the artefact melter reward, with use permission in fresh contracts."""

    display_name = "Rewards: Artefact Melter"


class PlayabilityLogic(DefaultOnToggle):
    """Limit knife grind, model AP goodwill and keep equipment permissions early."""

    display_name = "Playability and early equipment logic"


class ChecksMaps(DefaultOnToggle):
    """Enable maps checks."""

    display_name = "Checks: Maps"


class ChecksSettlements(Toggle):
    """Enable settlements checks."""

    display_name = "Checks: Settlements"


class ChecksMutantFirstKills(Toggle):
    """Enable mutant first kills checks."""

    display_name = "Checks: Mutant First Kills"


class ChecksFactionFirstKills(Toggle):
    """Enable faction first kills checks."""

    display_name = "Checks: Faction First Kills"


class ChecksArtefacts(Toggle):
    """Enable artefacts checks."""

    display_name = "Checks: Artefacts"


class QuestTypeRoster(DefaultOnToggle):
    """Current task roster; zero is reserved for reading pre-retirement sessions."""

    visibility = Visibility.none


class ChecksQuestTypes(Toggle):
    """Enable quest types checks."""

    display_name = "Checks: Quest Types"


class ChecksGearUpgrades(Toggle):
    """Enable gear upgrades checks."""

    display_name = "Checks: Gear Upgrades"


class ChecksArmourTiers(Toggle):
    """Enable armour tiers checks."""

    display_name = "Checks: Armour Tiers"


class ChecksWeaponTiers(Toggle):
    """Enable weapon tiers checks."""

    display_name = "Checks: Weapon Tiers"


class ChecksKnifeTiers(Toggle):
    """Enable knife tiers checks."""

    display_name = "Checks: Knife Tiers"


class ChecksDetectorTiers(Toggle):
    """Equip Echo, Bear, Grizzly/Veles and Svarog; higher tiers credit lower tiers."""

    display_name = "Checks: Artefact Detector Tiers"


class ChecksNvgTiers(Toggle):
    """Equip NVG generations 1, 2 and 3; higher generations credit lower ones."""

    display_name = "Checks: Night Vision Tiers"


class ChecksKillMilestones(Toggle):
    """Enable kill milestones checks."""

    display_name = "Checks: Kill Milestones"


class ChecksSideTaskMilestones(Toggle):
    """Enable side task milestones checks."""

    display_name = "Checks: Side Task Milestones"


class ChecksStoryMilestones(Toggle):
    """Enable story milestones checks."""

    display_name = "Checks: Story Milestones"


class ChecksRankMilestones(Toggle):
    """Enable rank milestones checks."""

    display_name = "Checks: Rank Milestones"


class SupplyAmmoCalibre(Choice):
    """Legacy calibre for existing saved plans; new packages use equipped weapons or 9x18."""

    display_name = "Saved-plan ammunition calibre (compatibility only)"
    visibility = Visibility.none
    option_9x18 = 0
    option_9x19 = 1
    option_545 = 2
    option_556 = 3
    option_762 = 4
    default = 0


class RewardsSupplyMedical(Toggle):
    """Enable bounded useful medical supply packages in the optional filler pool."""

    display_name = "rewards supply medical"


class RewardsSupplyMaintenance(Toggle):
    """Enable bounded useful maintenance supply packages in the optional filler pool."""

    display_name = "rewards supply maintenance"


class RewardsSupplyAmmunition(Toggle):
    """Enable bounded useful ammunition supply packages in the optional filler pool."""

    display_name = "rewards supply ammunition"


class RewardsSupplyExpedition(Toggle):
    """Enable bounded useful expedition supply packages in the optional filler pool."""

    display_name = "rewards supply expedition"


class RewardsConvenience(Toggle):
    """Configurable carry-capacity rewards using the supported keyed weight API."""

    display_name = "Rewards: Convenience"


class OpeningPolicy(Choice):
    """Reserve reliable Cordon opening checks, or add no extra opening reservations."""

    display_name = "Opening protection"
    option_unreserved = 0
    alias_legacy_or_challenge = 0
    option_protected = 1
    default = 0


class AccessPacing(Choice):
    """Normal Archipelago fill, or request one early major-hub key without fixed locations."""

    display_name = "Zone access pacing"
    option_archipelago = 0
    alias_random_frontier = 0
    option_hubs_first = 1
    default = 0


class CombatLogic(Choice):
    """Conservative AP permission assumptions; never a guarantee of native equipment condition."""

    display_name = "Combat readiness logic"
    option_any_weapon = 0
    option_firearm = 1
    option_firearm_and_protection = 2
    default = 0


class GrindProfile(Choice):
    """Resolve kill/side-task thresholds from a profile, or retain custom lists."""

    display_name = "Shared grind profile (legacy compatibility)"
    visibility = Visibility.none
    option_custom = 0
    option_short = 1
    option_standard = 2
    option_extended = 3
    default = 0


class KillGrindProfile(GrindProfile):
    """Preset kill totals; editing individual totals selects Custom."""

    display_name = "Kill-total profile"
    visibility = Choice.visibility


class SideTaskGrindProfile(GrindProfile):
    """Preset side-task totals independent of kill totals."""

    display_name = "Side-task-total profile"
    visibility = Choice.visibility


class GenerationPreview(Choice):
    """Optional JSON report in the generated archive; placements explicitly reveal spoilers."""

    display_name = "Generation preview report"
    option_disabled = 0
    option_summary = 1
    option_spoiler_placements = 2
    default = 0


class PermissionSupplies(Toggle):
    """Attach one-time bounded supplies to supported permission receipts; default off."""

    display_name = "Permission plus supplies"


class RewardsWorkshopAccess(Toggle):
    """Separate AP permissions for repair, upgrades and crafting at supported native routes."""

    display_name = "Rewards: Workshop access"


class RewardsRecipeAccess(Toggle):
    """AP permission for general, medical, ammunition and artefact recipe groups."""

    display_name = "Rewards: Recipe access"


class RewardsProgressiveTools(Toggle):
    """Three progressive basic/advanced/expert workshop permissions; physical tools still apply."""

    display_name = "Rewards: Progressive tools"


class RewardsLootStashes(Toggle):
    """Enable loot stashes rewards."""

    display_name = "Rewards: Loot Stashes"


class RewardsProgressionStashes(Toggle):
    """An uncalibrated psi device in Cordon; calibrate it through Sakharov in Yantar."""

    display_name = "Rewards: Psi Helmet (Uncalibrated)"


class RewardsQuestKeys(Toggle):
    """Enable quest keys rewards."""

    display_name = "Rewards: Quest Keys"


class RewardsFactionReputation(Toggle):
    """Enable faction reputation rewards."""

    display_name = "Rewards: Faction Reputation"


class RewardsStatLevels(Toggle):
    """Enable stat levels rewards."""

    display_name = "Rewards: Stat Levels"


class RewardsZoneKeys(Toggle):
    """Enable zone keys rewards."""

    display_name = "Rewards: Zone Keys"


class RewardsStartingGearUnlocks(Toggle):
    """Enable starting gear unlocks rewards."""

    display_name = "Rewards: Starting Gear Unlocks"


class Goal(Choice):
    """Choose the actual completion condition. Unimplemented goals reject generation."""

    display_name = "Goal"
    option_pilot_tour = 0
    option_psi_protection = 1
    option_brain_scorcher = 2
    option_meet_strelok = 3
    option_living_legend = 4
    option_all_x_labs = 5
    option_talk_sidorovich = 6
    option_mortal_sin = 7
    option_operation_afterglow = 8
    default = 0


class ArchipelagoStart(Choice):
    """New seeds require an Archipelago-controlled Free Stalker start."""

    display_name = "Archipelago start"
    option_required = 1
    default = 1

    visibility = Visibility.none


class StartingFaction(Choice):
    """Supported starting faction. Other factions are unavailable for AP starts."""

    display_name = "Starting faction"
    option_free_stalkers = 0
    default = 0

    visibility = Visibility.none


class StartingLocation(Choice):
    """Use a native Free Stalker starting preset. Random is fixed by the generated seed."""

    display_name = "Starting location"
    option_rookie_village = 0
    option_hidden_base = 1
    option_lodging_house = 2
    option_random_location = 3
    default = 0


class RandomStartingUnlock(Toggle):
    """Read published seed settings; new generation never grants a random starting item."""

    display_name = "Retired random starting unlock (compatibility only)"
    visibility = Visibility.none  # Retained for old seed data; new generation forces this off.


class StartingGear(Choice):
    """Normal gear, absent initially, or omitted with an AP equip/use lock.

    AP-locked gear found later can be carried and traded. Its permission is
    required to equip or use it; the reward still grants baseline equipment.
    """

    display_name = "Starting equipment mode"
    option_normal = 0
    option_absent = 1
    option_ap_locked = 2
    default = 0


class StartingQuantity(Range):
    """Percentage of ordinary starting supplies or money retained."""

    display_name = "Starting quantity percent"
    range_start = 0
    range_end = 100
    default = 100


class StartingDetector(StartingGear):
    """Choose ordinary, absent or AP-locked detector use at the start."""

    display_name = "Starting detector"


class StartingPda(StartingGear):
    """Choose ordinary, absent or AP-locked PDA use at the start."""

    display_name = "Starting PDA"


class StartingFirearms(StartingGear):
    """Starting firearm policy; cumulative classes take precedence when enabled."""

    display_name = "Starting firearms"


class StartingMelee(StartingGear):
    """Starting melee policy; class mode always permits and supplies a knife."""

    display_name = "Starting melee"


class StartingOutfit(StartingGear):
    """Starting outfit policy; cumulative classes take precedence when enabled."""

    display_name = "Starting outfit"


class StartingHelmet(StartingGear):
    """Starting helmet policy; cumulative classes take precedence when enabled."""

    display_name = "Starting helmet"


class StartingBackpack(StartingGear):
    """Starting backpack policy; cumulative classes take precedence when enabled."""

    display_name = "Starting backpack"


class StartingTools(StartingGear):
    """Starting tool policy for retained whole-category equipment contracts."""

    display_name = "Starting tools"


class StartingUtilities(StartingGear):
    """Choose ordinary, absent or AP-locked utility equipment at the start."""

    display_name = "Starting utilities"


class StartingAmmo(StartingQuantity):
    """Percentage of native starting ammunition retained."""

    display_name = "Starting ammunition (%)"


class StartingMedicine(StartingQuantity):
    """Percentage of native starting medicine retained."""

    display_name = "Starting medicine (%)"


class StartingFood(StartingQuantity):
    """Percentage of native starting food retained."""

    display_name = "Starting food (%)"


class StartingMoney(StartingQuantity):
    """Percentage of native starting money retained."""

    display_name = "Starting money (%)"


class NoStartingWeapons(Toggle):
    """Omit both firearms and melee weapons unless individually AP-locked."""

    display_name = "No Starting Weapons"


class KillMilestones(OptionList):
    """Finite, strictly increasing cumulative kill thresholds."""

    display_name = "Kill milestones"
    default = [10, 25, 50, 100]


class SideTaskMilestones(OptionList):
    """Finite, strictly increasing completed side-task thresholds."""

    display_name = "Side-task milestones"
    default = [5, 10, 20, 40]


class ZoneUnlockTravel(Toggle):
    """Offer one optional settlement trip per zone key; never travel automatically."""

    display_name = "One-time travel after zone unlock"


class PdaTracker(DefaultOnToggle):
    """Enable tracker content in the AP PDA tab; disabled seeds show a disabled page."""

    display_name = "Archipelago PDA tracker"


class ScoutingMode(Choice):
    """Disable scouting, reveal rewards locally, or also create persistent AP location hints."""

    display_name = "PDA scouting and location hints"
    option_disabled = 0
    option_local = 1
    option_shared_hints = 2
    default = 0


class RewardPreviews(Toggle):
    """Show the actual next side-task and faction-standing check reward in the PDA."""

    display_name = "Next milestone reward previews"


class ChecksShops(Toggle):
    """One paid purchase check at each supported named trader; never one per repeat purchase."""

    display_name = "Checks: First ordinary trader purchase"
    visibility = (
        Visibility.none
    )  # Published IDs remain readable; new seeds do not create these checks.


class PsiHelmetRevision(Range):
    """Internal contract: archives keep calibrated delivery; fresh seeds use uncalibrated."""

    display_name = "Psi helmet reward revision (internal)"
    range_start = 0
    range_end = 1
    default = 1
    visibility = Visibility.none


class ShopContractRevision(Range):
    """Internal version: new worlds include Beard; archives keep their manifest."""

    display_name = "Shop contract catalogue revision (internal)"
    range_start = 0
    range_end = 1
    default = 1
    visibility = Visibility.none


class ChecksShopPurchases(Toggle):
    """Buy three named AP checks each at Sidorovich, Barman, Sakharov and Beard.

    Each trader offers checks costing 2,500, 7,500 and 15,000 RU (100,000 RU total).
    The Archipelago shop button is in the trader window. Purchases are saved once;
    these are separate locations from the first ordinary trader purchase checks.
    Named NPC availability follows the missable service-check policy.
    """

    display_name = "Checks: Buy Archipelago shop contracts"


class ChecksFactionStanding(Toggle):
    """Finite goodwill thresholds reached with any supported non-hostile faction."""

    display_name = "Checks: Faction standing"


class SharedFactionGoodwill(Choice):
    """Share twelve rewards among allied factions; hostile bases retain dedicated rewards.

    Legacy all-eight mode remains available for existing seeds and configurations.
    """

    display_name = "Shared allied-faction goodwill"
    option_faction_specific = 0
    option_all_eight_factions = 1
    alias_legacy_all_factions = 1
    option_allied_factions = 2
    alias_true = 1
    alias_false = 0
    alias_on = 1
    alias_off = 0
    alias_yes = 1
    alias_no = 0
    default = 2


class SettlementReputationLogic(DefaultOnToggle):
    """Model neutral goodwill for safe AP placement; unsupported bases are filler-only.

    Physical base entry completes the check regardless of actual faction hostility.
    """

    display_name = "Hostile settlement reputation logic"


class DiscoveryMode(Choice):
    """Generic distinct discoveries by default; named per-type checks remain optional."""

    display_name = "Discovery mode"
    option_per_type = 0
    option_first_n_distinct = 1
    default = 1


class MutantDiscoveryMode(DiscoveryMode):
    """Named mutant checks or first N distinct mutant discoveries."""

    display_name = "Mutant discovery mode"


class FactionDiscoveryMode(DiscoveryMode):
    """Named faction checks or first N distinct faction discoveries."""

    display_name = "Faction discovery mode"


class ArtefactDiscoveryMode(DiscoveryMode):
    """Named artefact checks or first N distinct artefact discoveries."""

    display_name = "Artefact discovery mode"


class MutantDiscoveryCount(Range):
    """Quota count; zero means all non-excluded mutant types. Used only in quota mode."""

    display_name = "Distinct mutant quota"
    range_start = 0
    range_end = 25
    default = 18


class FactionDiscoveryCount(MutantDiscoveryCount):
    """Quota count; zero means all non-excluded factions."""

    display_name = "Distinct faction quota"
    range_end = 13
    default = 0


class ArtefactDiscoveryCount(MutantDiscoveryCount):
    """Quota count; zero means all non-excluded artefact types."""

    display_name = "Distinct artefact quota"
    range_end = 66

    default = 40


class MutantFillerTail(Range):
    """Final X generic mutant discoveries accept filler only, with no progression/useful rewards."""

    display_name = "Filler-only final mutant discoveries"
    range_start = 0
    range_end = 25
    default = 0


class ArtefactFillerTail(MutantFillerTail):
    """Final X generic artefact discoveries accept filler only; X cannot exceed the quota."""

    display_name = "Filler-only final artefact discoveries"
    range_end = 66


class DiscoveryExclusions(OptionSet):
    """Excluded canonical types. Borya, Bibliotekar and Rat are excluded by default.

    Custom modpacks may explicitly replace this list; existing seeds retain theirs.
    """

    display_name = "Excluded discovery types"
    default = frozenset(DEFAULT_EXCLUSIONS)


class OptionalCheckPolicy(Choice):
    """Treatment of fragile named-shop and faction-standing checks."""

    display_name = "Missable service check policy"
    option_exclude_progression = 0
    option_omit = 1
    option_allow_progression = 2
    default = 0


@dataclass
class GammaOptions(PerGameCommonOptions):
    progressive_sphere_pacing: ProgressiveSpherePacing
    regional_progression: RegionalProgression
    rewards_artefacts: RewardsArtefacts
    artefact_rewards: ArtefactRewards
    equipment_class_progression: EquipmentClassProgression
    progressive_tool_receipts: ProgressiveToolReceipts
    initial_firearm_class: InitialFirearmClass
    initial_outfit_class: InitialOutfitClass
    initial_helmet_class: InitialHelmetClass
    initial_backpack_class: InitialBackpackClass
    equipment_check_condition: EquipmentCheckCondition
    weapon_check_condition: WeaponCheckCondition
    armour_check_condition: ArmourCheckCondition
    kill_grind_profile: KillGrindProfile
    side_task_grind_profile: SideTaskGrindProfile
    quest_type_exclusions: QuestTypeExclusions
    quest_zone_logic: QuestZoneLogic
    basic_toolkits: BasicToolkits
    reward_quantities: RewardQuantities
    randomized_stash_loot: RandomizedStashLoot
    stash_cash_rubles: StashCashRubles
    varied_filler: VariedFiller
    artefact_extra_ceiling: ArtefactExtraCeiling
    artefact_overflow_count: ArtefactOverflowCount
    medical_packages: MedicalPackages
    maintenance_packages: MaintenancePackages
    ammunition_packages: AmmunitionPackages
    expedition_packages: ExpeditionPackages
    basic_loot_stashes: BasicLootStashes
    field_loot_stashes: FieldLootStashes
    advanced_loot_stashes: AdvancedLootStashes
    extra_faction_goodwill: ExtraFactionGoodwill
    stat_level_rewards: StatLevelRewards
    skill_reward_levels: SkillRewardLevels
    carry_capacity_rewards: CarryCapacityRewards
    carry_capacity_kg: CarryCapacityKg
    combined_skill_rewards: CombinedSkillRewards

    content_progression: ContentProgression
    tool_use_permissions: ToolUsePermissions
    rewards_drug_making_tools: RewardsDrugMakingTools
    rewards_gunsmithing_tools: RewardsGunsmithingTools
    infinite_stamina: InfiniteStamina
    checks_emissions: ChecksEmissions
    checks_psi_storms: ChecksPsiStorms
    checks_mortal_sin: ChecksMortalSin
    checks_operation_afterglow: ChecksOperationAfterglow
    rewards_artefact_melter: RewardsArtefactMelter
    playability_logic: PlayabilityLogic
    settlement_reputation_logic: SettlementReputationLogic
    shared_faction_goodwill: SharedFactionGoodwill
    combined_story_checks: CombinedStoryChecks
    ap_start: ArchipelagoStart
    starting_faction: StartingFaction
    starting_location: StartingLocation
    random_starting_unlock: RandomStartingUnlock
    mutant_filler_tail: MutantFillerTail
    artefact_filler_tail: ArtefactFillerTail
    opening_policy: OpeningPolicy
    access_pacing: AccessPacing
    combat_logic: CombatLogic
    grind_profile: GrindProfile
    generation_preview: GenerationPreview
    start_inventory_from_pool: StartInventoryPool
    rewards_convenience: RewardsConvenience
    supply_ammo_calibre: SupplyAmmoCalibre
    rewards_supply_medical: RewardsSupplyMedical
    rewards_supply_maintenance: RewardsSupplyMaintenance
    rewards_supply_ammunition: RewardsSupplyAmmunition
    rewards_supply_expedition: RewardsSupplyExpedition
    permission_supplies: PermissionSupplies
    rewards_workshop_access: RewardsWorkshopAccess
    rewards_recipe_access: RewardsRecipeAccess
    rewards_progressive_tools: RewardsProgressiveTools
    mutant_discovery_mode: MutantDiscoveryMode
    mutant_discovery_count: MutantDiscoveryCount
    faction_discovery_mode: FactionDiscoveryMode
    faction_discovery_count: FactionDiscoveryCount
    artefact_discovery_mode: ArtefactDiscoveryMode
    artefact_discovery_count: ArtefactDiscoveryCount
    discovery_exclusions: DiscoveryExclusions
    optional_check_policy: OptionalCheckPolicy
    checks_shops: ChecksShops
    checks_shop_purchases: ChecksShopPurchases
    shop_contract_revision: ShopContractRevision
    psi_helmet_revision: PsiHelmetRevision
    checks_faction_standing: ChecksFactionStanding
    scouting_mode: ScoutingMode
    reward_previews: RewardPreviews
    checks_maps: ChecksMaps
    checks_settlements: ChecksSettlements
    checks_mutant_first_kills: ChecksMutantFirstKills
    checks_faction_first_kills: ChecksFactionFirstKills
    checks_artefacts: ChecksArtefacts
    checks_quest_types: ChecksQuestTypes
    quest_type_roster: QuestTypeRoster
    checks_gear_upgrades: ChecksGearUpgrades
    checks_armour_tiers: ChecksArmourTiers
    checks_weapon_tiers: ChecksWeaponTiers
    checks_knife_tiers: ChecksKnifeTiers
    checks_detector_tiers: ChecksDetectorTiers
    checks_nvg_tiers: ChecksNvgTiers
    checks_kill_milestones: ChecksKillMilestones
    checks_side_task_milestones: ChecksSideTaskMilestones
    checks_story_milestones: ChecksStoryMilestones
    checks_rank_milestones: ChecksRankMilestones
    rewards_loot_stashes: RewardsLootStashes
    rewards_progression_stashes: RewardsProgressionStashes
    rewards_quest_keys: RewardsQuestKeys
    rewards_faction_reputation: RewardsFactionReputation
    rewards_stat_levels: RewardsStatLevels
    rewards_zone_keys: RewardsZoneKeys
    rewards_starting_gear_unlocks: RewardsStartingGearUnlocks
    zone_unlock_travel: ZoneUnlockTravel
    pda_tracker: PdaTracker
    goal: Goal
    no_starting_weapons: NoStartingWeapons
    starting_detector: StartingDetector
    starting_pda: StartingPda
    starting_firearms: StartingFirearms
    starting_melee: StartingMelee
    starting_outfit: StartingOutfit
    starting_helmet: StartingHelmet
    starting_backpack: StartingBackpack
    starting_tools: StartingTools
    starting_utilities: StartingUtilities
    starting_ammo: StartingAmmo
    starting_medicine: StartingMedicine
    starting_food: StartingFood
    starting_money: StartingMoney
    kill_milestones: KillMilestones
    side_task_milestones: SideTaskMilestones
