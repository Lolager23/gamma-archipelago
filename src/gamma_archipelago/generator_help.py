"""Player-facing explanations for every generator setting and section."""

from .configuration import CHECK_OPTIONS, GEAR_OPTIONS, QUANTITY_OPTIONS, REWARD_OPTIONS
from .reward_quantities import DEFAULT_COUNTS, GROUPS

ADVANCED = {
    "weapon_check_condition": (
        "Minimum repaired condition for firearm and knife checks. Firearms use the average "
        "condition of their weapon parts; knives use item condition. 0–100%."
    ),
    "armour_check_condition": (
        "Minimum condition of the worn outfit or helmet for an armour-tier check. "
        "Independent of weapon checks. 0–100%."
    ),
    "kill_grind_profile": (
        "Replace kill-total milestones with Short, Standard or Extended defaults. "
        "Editing any total selects Custom. Undo restores your previous list."
    ),
    "side_task_grind_profile": (
        "Replace side-task totals independently of kill totals. Each milestone is editable; "
        "editing selects Custom. Undo restores your previous list."
    ),
    "quest_type_exclusions": (
        "Quest types that do not create checks. Investigation is excluded by default in new "
        "configurations; archived seeds keep their existing checks and identity."
    ),
    "psi_helmet_revision": (
        "Internal reward contract. Fresh seeds use the uncalibrated AP psi device; "
        "older configurations keep their calibrated reward and original manifest."
    ),
    "quest_type_roster": (
        "Internal task roster contract. Fresh worlds omit Vehicle; archived "
        "configurations without this field keep its original check and identity."
    ),
    "shop_contract_revision": (
        "Internal catalogue revision. Fresh defaults include Beard's three Zaton "
        "contracts; older configurations retain their nine-contract manifest."
    ),
    "combined_story_checks": (
        "Use one Following the Trail check for Barkeep or Aslan by default. "
        "The alternate contract retains the two published entries for older "
        "seeds; completing either native route credits those legacy entries."
    ),
    "shared_faction_goodwill": (
        "Choose separate named-faction rewards or shared allied rewards. "
        "Each allied reward gives +250 to Free Stalkers, Clear Sky, Duty, "
        "Freedom and Ecologists. Mercenaries, Military and Bandits retain "
        "their own rewards. Existing all-eight sessions remain readable."
    ),
    "varied_filler": (
        "Fill spare reward slots with enabled ammunition, supplies and stash "
        "varieties. With explicit quantities on, disabling this uses bandages and medkits; "
        "with quantities off, weighted optional rewards still apply. "
        "Guaranteed counts are unchanged."
    ),
    "randomized_stash_loot": (
        "Vary an AP stash's quantities and contents within its tier and "
        "calibre. Its assigned contents stay fixed across reloads."
    ),
    "progressive_sphere_pacing": (
        "Constrain actual AP placement to one progressive tier per chain per "
        "sphere. This affects seed placement, not just the displayed step "
        "report."
    ),
    "regional_progression": (
        "Use reachable regions, equipment and story requirements to estimate "
        "feasible activities, rather than requiring every zone for global "
        "checks."
    ),
    "equipment_class_progression": (
        "Use cumulative firearm, outfit, helmet and backpack tiers. Starting "
        "tier plus received progressive rewards determines what can be "
        "equipped."
    ),
    "progressive_tool_receipts": (
        "Each Progressive Tools receipt advances Basic, Advanced, then "
        "Expert use permission and its free kit, in that order."
    ),
    "initial_firearm_class": (
        "Highest firearm repair class usable at the start. Lower classes are "
        "included; progressive firearm rewards unlock subsequent classes."
    ),
    "initial_outfit_class": (
        "Highest outfit tier usable at the start. Novice is the first tier; "
        "higher permissions include all lower tiers."
    ),
    "initial_helmet_class": (
        "Highest helmet tier usable at the start. Novice facemasks and light "
        "helmets share the first Novice / Light tier; there is no additional "
        "novice reward."
    ),
    "initial_backpack_class": (
        "Highest backpack tier usable at the start. The permitted tier "
        "includes a free backpack; later progressive rewards advance the "
        "usable tier."
    ),
    "equipment_check_condition": (
        "Minimum repaired condition for equipment checks. Weapons use "
        "average weapon-part condition; outfits and helmets use their item "
        "condition. This is not installed upgrades."
    ),
    "quest_zone_logic": (
        "Account for native quest-restricted routes and northern psi fields. "
        "Receiving a zone key alone does not complete native shutdown "
        "quests."
    ),
    "tool_use_permissions": (
        "Require AP permission to use supported workshop kits and provide a "
        "free kit when unlocked. Ordinary looting and crafting of kits "
        "remain possible."
    ),
    "reward_quantities": (
        "Reserve exact repeatable reward counts after required progression "
        "is budgeted. Disable for weighted optional rewards, where "
        "exact counts are inactive."
    ),
    "artefact_extra_ceiling": (
        "Maximum distinct artefact checks allowed when useful rewards need "
        "more space: normally 40, optionally extended to 41–60. Requires a "
        "40-type generic base and melter rewards. It does not spawn extra "
        "artefacts or add checks for filler."
    ),
    "artefact_overflow_count": (
        "Internal count of extra artefact checks calculated from non-filler "
        "demand. The generator recomputes this; it is not a player setting."
    ),
    "content_progression": (
        "Enable tiered artefact/tool contracts and separate story arcs. "
        "Disabling combines the story categories and removes the expanded "
        "artefact/tool tier contract. Existing seed formats stay readable."
    ),
    "infinite_stamina": (
        "Restore player stamina through the game adapter while in a ready "
        "game world. This does not change health, carry capacity or movement "
        "speed."
    ),
    "playability_logic": (
        "Apply practical equipment and progression requirements to placement "
        "and protect early equipment delivery. This is a solver assumption, "
        "not a blanket ban on early accomplishments."
    ),
    "settlement_reputation_logic": (
        "Require AP-earned neutral access for hostile settlements in "
        "placement logic. Physically entering a hostile settlement can still "
        "complete its check."
    ),
    "ap_start": (
        "New seeds enforce their configured Free Stalker faction and preset "
        "starting location through the native character-selection adapter."
    ),
    "starting_faction": (
        "The supported AP starting faction is fixed to Free Stalkers. This "
        "is a restriction, not an editable faction choice."
    ),
    "starting_location": (
        "Select Rookie Village, Clear Sky Base or Rostok lodging house. "
        "Random chooses one of these presets once using the seed; it does "
        "not reroll on loading."
    ),
    "random_starting_unlock": (
        "Retired for new seeds. Older sessions retain any already-granted "
        "starting permission; new generation never adds a random equipment "
        "unlock."
    ),
    "mutant_filler_tail": (
        "Reserve the last X generic distinct-mutant milestones for filler, "
        "protecting progression from rare final discoveries. Requires "
        "generic mutant checks."
    ),
    "artefact_filler_tail": (
        "Reserve the last X generic distinct-artefact milestones for filler. "
        "This does not change which artefact types count or spawn."
    ),
    "opening_policy": (
        "Reserve a feasible opening around the configured starting region "
        "before general AP fill. The unreserved setting removes this "
        "extra opening protection."
    ),
    "access_pacing": (
        "Optionally prefer an early reachable hub key. Other keys remain "
        "subject to normal AP randomized placement and real access "
        "requirements."
    ),
    "combat_logic": (
        "Select weapon-only, firearm-only or firearm-and-protection "
        "requirements for combat checks and opening reservations. "
        "Regional practical logic adds its own stronger requirements for "
        "larger and rarer combat milestones."
    ),
    "grind_profile": (
        "Resolve kill and side-task totals to Short, Standard or Extended "
        "thresholds. Choose Custom to edit the comma-separated milestone "
        "fields yourself."
    ),
    "generation_preview": (
        "Include no report, a summary report, or a report with placement "
        "spoilers in the generated ZIP. Load its JSON into the step "
        "calculator to inspect actual steps."
    ),
    "supply_ammo_calibre": (
        "Legacy ammunition fallback retained for older plans. Fresh "
        "ammunition rewards choose equipped weapon calibres and fall back to "
        "9x18 when none apply."
    ),
    "permission_supplies": (
        "For permissions with optional supplies, choose permission alone or "
        "permission plus its configured starter items. Dedicated tool and "
        "class rewards retain their own supply contracts."
    ),
    "scouting_mode": (
        "Enable server-backed scouting for local rewards or shared AP "
        "location hints. Disabled means no scouting requests or scouting "
        "display."
    ),
    "reward_previews": (
        "Show the next milestone's reward where supported by server scouting "
        "metadata. This reveals rewards; it does not complete checks or "
        "bypass requirements."
    ),
    "mutant_discovery_mode": (
        "Choose named mutant checks or milestones for the first N distinct "
        "supported mutant types. Repeated kills of one type do not advance "
        "distinct discoveries."
    ),
    "faction_discovery_mode": (
        "Choose named faction checks or milestones for the first N distinct "
        "factions killed. Repeated kills from one faction do not advance "
        "distinct discoveries."
    ),
    "artefact_discovery_mode": (
        "Choose named artefact checks or milestones for the first N distinct "
        "supported artefact types. Repeated copies of one artefact do not "
        "advance the quota."
    ),
    "mutant_discovery_count": (
        "Number of distinct mutant discoveries that award checks in generic "
        "mode. Zero uses the qualifying roster after exclusions; regional "
        "and equipment logic still applies."
    ),
    "faction_discovery_count": (
        "Number of distinct faction discoveries that award checks in generic "
        "mode. Zero uses the qualifying roster after exclusions."
    ),
    "artefact_discovery_count": (
        "Number of distinct artefact discoveries that award checks in "
        "generic mode. Content progression caps the normal base at 40; "
        "optional overflow is budgeted separately."
    ),
    "optional_check_policy": (
        "For fragile or unreliable checks, allow only filler, omit the "
        "checks entirely, or permit progression/useful rewards despite the "
        "risk."
    ),
    "combined_skill_rewards": (
        "Each skill reward improves all four skills together. Disable to use "
        "the older individually named skill rewards instead."
    ),
    "skill_reward_levels": (
        "Levels granted to each affected skill by one reward. Each skill "
        "stops at its native cap; GAMMA caps at 30 and excess levels are not "
        "banked."
    ),
    "carry_capacity_kg": (
        "Additional carry capacity in kilograms per received reward, from 1 to 100. "
        "The total bonus is bounded by the carry reward count times this amount."
    ),
    "stash_cash_rubles": (
        "Roubles paid once when each AP loot or progression stash package is claimed. "
        "Zero disables cash. This is separate from stash loot value and is per AP "
        "reward package, even when several packages share one physical container. "
        "Previously saved cash plans keep their frozen amount."
    ),
    "pda_tracker": (
        "Enable the in-game AP tracker for check status, progression, "
        "regional lists and supported chat/hint actions. This does not grant "
        "a PDA equipment permission."
    ),
}

CHECKS = {
    "checks_detector_tiers": (
        "Equip Echo, Bear, Grizzly/Veles and Svarog detector tiers. Higher tiers "
        "credit lower checks. Placement uses the declared crafting/tool route; "
        "a permitted detector obtained early from trade or loot still counts."
    ),
    "checks_nvg_tiers": (
        "Equip NVG generations one, two and three. Higher generations credit "
        "lower checks. Placement uses crafting/tool requirements, while native "
        "equip observations accept permitted early trade or loot devices. "
        "Ordinary headlamps do not qualify as NVGs."
    ),
    "checks_emissions": (
        "Award one check for experiencing an emission in a ready game world; "
        "loading-screen observations are ignored."
    ),
    "checks_psi_storms": (
        "Award one check for experiencing a Psi Storm in a ready game world; "
        "this is separate from an ordinary emission."
    ),
    "checks_mortal_sin": (
        "Include the Mortal Sin story arc's supported mission completions. "
        "It is separate from Living Legend and Operation Afterglow."
    ),
    "checks_operation_afterglow": (
        "Include supported Operation Afterglow mission completions. These "
        "are not required by the Living Legend-only goal."
    ),
    "checks_maps": (
        "Award one check on first entering each supported map. Reachability "
        "still depends on enabled zone keys and native quest restrictions."
    ),
    "checks_settlements": (
        "Award first-entry checks near supported major settlement areas. "
        "Reputation affects safe AP placement assumptions, not physical "
        "entry detection."
    ),
    "checks_mutant_first_kills": (
        "Award checks for distinct mutant types, either named or generic "
        "according to discovery settings. Repeated kills can still count "
        "toward kill totals."
    ),
    "checks_faction_first_kills": (
        "Award checks for distinct stalker factions killed. Named/generic "
        "discovery settings and exclusions determine which checks exist."
    ),
    "checks_artefacts": (
        "Award checks for collecting distinct supported artefact types. "
        "Generic quotas, detector permissions, exclusions and melter/recipe "
        "rules affect placement."
    ),
    "checks_quest_types": (
        "Award one check for each supported completed side-task type, rather "
        "than for every repeated task of that type."
    ),
    "checks_gear_upgrades": (
        "Award supported gear-upgrade milestones. Native upgrade difficulty "
        "determines Basic, Advanced or Expert toolkit requirements."
    ),
    "checks_armour_tiers": (
        "Award checks for qualifying worn outfits or helmets. Either route "
        "can complete the matching tier at the configured condition "
        "threshold; a higher tier also credits eligible lower tiers."
    ),
    "checks_weapon_tiers": (
        "Award supported firearm class and role checks when the equipped "
        "weapon's average part condition meets the configured threshold."
    ),
    "checks_knife_tiers": (
        "Award checks for obtaining/equipping supported knife upgrades. "
        "Ordinary knife use remains allowed in class-progression mode."
    ),
    "checks_kill_milestones": (
        "Award checks at the configured cumulative enemy-kill totals. "
        "Placement and step pacing apply practical weapon and regional "
        "requirements."
    ),
    "checks_side_task_milestones": (
        "Award checks at the configured totals of completed side tasks. "
        "Repeated supported tasks can contribute to these cumulative totals."
    ),
    "checks_story_milestones": (
        "Include supported Living Legend story completions. The two later "
        "arcs have separate category switches."
    ),
    "checks_rank_milestones": (
        "Award supported Stalker-rank milestones. Placement uses the "
        "configured AP-goodwill proxy; progression rewards are excluded from "
        "rank checks."
    ),
    "checks_shops": (
        "Retired ordinary trader purchase checks. Existing seed IDs remain "
        "readable, but new seeds do not generate these checks."
    ),
    "checks_shop_purchases": (
        "Add purchasable Archipelago contracts at supported traders. "
        "Spending roubles buys an AP check; these are separate from ordinary "
        "trader purchases."
    ),
    "checks_faction_standing": (
        "Award supported faction-goodwill milestones. AP reputation rewards "
        "and the selected goodwill contract determine placement "
        "requirements."
    ),
}

REWARDS = {
    "rewards_artefacts": (
        "Add physical, supported non-quest artefacts to the repeatable "
        "reward pool; their quantity is configurable."
    ),
    "rewards_drug_making_tools": (
        "Include the drug-making kit's use permission and a free kit. Extra "
        "kits can still be looted or crafted."
    ),
    "rewards_gunsmithing_tools": (
        "Include gunsmithing-tools use permission and a free kit. Ordinary "
        "acquisition does not independently grant permission."
    ),
    "rewards_artefact_melter": (
        "Include the melter's use permission and free kit. The melter and "
        "artefact recipes are part of later distinct-artefact logic."
    ),
    "rewards_supply_medical": (
        "Include repeatable packages of configured medical supplies "
        "delivered to inventory after ordered receipt application."
    ),
    "rewards_supply_maintenance": (
        "Include repeatable maintenance-supply packages. Inventory repair "
        "items retain their separate native use rules."
    ),
    "rewards_supply_ammunition": (
        "Include ammunition packages for equipped weapon calibres, with "
        "three boxes per supported type and 9x18 fallback."
    ),
    "rewards_supply_expedition": (
        "Include repeatable expedition packages containing the configured "
        "travel and survival supplies."
    ),
    "rewards_convenience": (
        "Include cumulative carry-capacity rewards. Choose the number of rewards "
        "and kilograms per reward below. The adapter reconciles its own bounded "
        "capacity bonus through GAMMA's weight API."
    ),
    "rewards_workshop_access": (
        "Include permissions for supported crafting, repair and upgrade "
        "workshop actions. They are budgeted with early equipment access."
    ),
    "rewards_recipe_access": (
        "Include permissions for supported recipe groups. Native recipes, "
        "components and toolkit requirements still apply."
    ),
    "rewards_progressive_tools": (
        "Include progressive Basic, Advanced and Expert toolkit permissions "
        "and the corresponding free tool deliveries."
    ),
    "rewards_loot_stashes": (
        "Include AP stash rewards at Basic, Field and Advanced tiers. They "
        "use AP markers and their configured randomized loot/value "
        "contracts."
    ),
    "rewards_progression_stashes": (
        "Receive one uncalibrated psi helmet in a protected Cordon stash. "
        "Claim it, then use Sakharov’s native upgrade task in Yantar for "
        "calibrated protection. Miracle Machine and Brain Scorcher shutdowns "
        "still follow their normal quest requirements. Tool rewards are separate."
    ),
    "rewards_quest_keys": (
        "Gate supported quest-chain permissions behind AP rewards. Receiving "
        "permission does not automatically complete the native story "
        "missions."
    ),
    "rewards_faction_reputation": (
        "Include shared allied-faction rewards or separate named-faction "
        "rewards. Hostile factions retain dedicated rewards in allied mode. "
        "Native per-faction caps still apply."
    ),
    "rewards_stat_levels": (
        "Include configurable skill rewards. Fresh defaults are four "
        "combined rewards granting three levels to every skill; each skill "
        "caps independently."
    ),
    "rewards_zone_keys": (
        "Require zone access keys for supported travel. Native quest "
        "restrictions can still apply after a key is received."
    ),
    "rewards_starting_gear_unlocks": (
        "Include equipment permissions. Class progression uses cumulative "
        "tiers; whole-category mode uses group permissions. Inventory ownership "
        "alone does not grant equip/use access."
    ),
}

FIELDS = {
    "pace_percent": (
        "Multiplier for estimated playtime only. Below 100 percent models "
        "faster play; it does not change AP logic or native game difficulty."
    ),
    "map_minutes": (
        "Estimated minutes per enabled map for travel in the planning model. "
        "This does not change movement speed or available routes."
    ),
    "task_minutes": (
        "Estimated minutes per side task for the playtime calculator, "
        "independent of actual task generation or AP requirements."
    ),
    "artefact_minutes": (
        "Estimated minutes per artefact check in the playtime model. It does "
        "not change artefact spawn rates or distinct-type requirements."
    ),
    "kills_per_hour": (
        "Assumed enemy kills per hour when estimating combat time. This "
        "changes the estimate, not kill milestones or mutant spawns."
    ),
    "session_hours": (
        "Length of one play session used to convert estimated goal hours "
        "into a session-count range."
    ),
    "multiworld_wait_minutes": (
        "Additional waiting time estimated for items from other players. It "
        "does not alter server delivery timing or item placement."
    ),
    "Supplies for the journey": (
        "Repeatable inventory packages for medicine, maintenance, ammunition "
        "and survival supplies. Quantities reserve copies after progression "
        "requirements."
    ),
    "Stashes & artefacts": (
        "Physical stash and artefact rewards, including loot tiers and "
        "protected progression deliveries. Native container and acquisition "
        "rules still apply."
    ),
    "Progression & access": (
        "Permissions and keys for equipment, zones, stories, workshop "
        "actions, recipes and tool use. Required quantities follow the "
        "enabled logic."
    ),
    "Faction, skills & carry": (
        "Goodwill, skill-level and carry-capacity rewards. Each system keeps "
        "its own native cap and reward contract."
    ),
    "Other rewards": (
        "Additional supported reward categories not included in the named "
        "groups above; their category descriptions explain their effects."
    ),
    "Extra basic toolkits": (
        "Additional physical Basic Toolkits in the reward pool. These are "
        "not extra progressive tool-use permissions."
    ),
    "preset": (
        "Load a complete starting configuration. Editing it makes a custom "
        "draft; selecting a preset again replaces the current settings."
    ),
    "player": (
        "Your Archipelago slot name, used when connecting the companion. Use "
        "1–16 letters, numbers, spaces, underscores or hyphens."
    ),
    "seed": (
        "A reproducible unsigned 64-bit generation number. The same "
        "settings, players and generator version are also needed to "
        "reproduce placements."
    ),
    "goal": (
        "The native achievement that completes this player's AP world. Later "
        "optional checks can remain after the selected goal."
    ),
    "discovery-exclusions": (
        "Click a type to exclude it; click it again to restore it. "
        "Exclusions remove named checks or qualifying types from generic "
        "quotas, not the creatures or artefacts from the game."
    ),
    "kill-milestones": (
        "Editable cumulative enemy-kill thresholds, sorted by magnitude. Add or remove "
        "individual checks; editing selects Custom for kills only. Repeated enemy types count."
    ),
    "task-milestones": (
        "Editable cumulative side-task totals, sorted by magnitude. Add or remove individual "
        "checks; editing selects Custom for tasks only. These are separate from quest types."
    ),
    "no-weapons": (
        "Remove starting weapons through the loadout policy. In "
        "class-progression mode ordinary knife use is always allowed and a "
        "missing starter knife is supplied."
    ),
    "unlock-travel": (
        "Offer one optional trip to a supported settlement when its zone is "
        "unlocked. The reward does not force travel or complete the "
        "settlement's check remotely."
    ),
    "step-file": (
        "Open the actual-seed preview JSON from a generated ZIP. This "
        "displays analysis locally and does not start or replace an AP "
        "session."
    ),
    "search": (
        "Filter the enabled-check or eligible-reward list by name, category "
        "or region. Searching does not change the generated pool."
    ),
    "roster-kind": (
        "Switch between the currently enabled checks and eligible reward "
        "types. This is a settings preview, not the seed's placed rewards."
    ),
    "workbench": (
        "Configure a local Archipelago world, inspect its budget and export "
        "YAML or a generated seed. This page never launches or deploys the "
        "game."
    ),
    "checks": (
        "Choose which supported accomplishments award AP checks. Each "
        "generated network check holds one reward. Badges show configured "
        "checks after exclusions; disabled categories show Off."
    ),
    "rewards": (
        "Choose reward categories and quantities. Required progression is "
        "budgeted first, then requested useful copies, then filler. Badges "
        "count reserved copies; random spare-slot rewards are additional."
    ),
    "loadout": (
        "Choose starting gear permissions, supplied quantities and initial "
        "class tiers. Owning restricted gear does not permit equipping or "
        "using it."
    ),
    "advanced": (
        "Configure tracker presentation, distinct discoveries, placement "
        "requirements and pacing. Some settings apply only when their parent "
        "feature is enabled."
    ),
    "catalogue": (
        "Inspect enabled check names and eligible reward types for these "
        "settings. Actual placements are only known after generation."
    ),
    "budget": (
        "Show the calculated progression minimum, requested rewards, filler "
        "capacity and regional/discovery assumptions for this settings "
        "draft."
    ),
    "steps": (
        "Inspect actual generated-seed logical spheres and paced steps. "
        "Reports with placement spoilers also reveal check/reward names."
    ),
    "playtime": (
        "Adjust provisional planning assumptions. Time estimates are "
        "heuristics, not measured run times or guarantees about encounter "
        "availability."
    ),
    "totals": (
        "Network checks equal reward slots. Eligible reward types count "
        "distinct possible items, not the number of item copies in the seed."
    ),
    "generate": (
        "Generate and download one player's real AP seed ZIP using the local "
        "runtime. This does not start a server, companion or game."
    ),
    "export": (
        "Download this player's YAML settings for standalone or multiworld "
        "generation. This does not generate or switch the active seed."
    ),
    "name": (
        "The check or reward's published name. Location and item identities "
        "remain stable for seed compatibility."
    ),
    "category": "The independently toggleable check or reward group to which this entry belongs.",
    "detail": (
        "For checks, the associated map and any shop price; for rewards, the "
        "AP item classification used during placement."
    ),
}


def descriptions() -> dict[str, str]:
    result = {**ADVANCED, **CHECKS, **REWARDS, **FIELDS}
    result.update(
        {
            key: "Choose normal gear, no starting item, or an AP equip/use lock for "
            + key.removeprefix("starting_")
            + (
                ". Class progression replaces the applicable group controls with "
                "cumulative initial tiers."
            )
            for key in GEAR_OPTIONS
        }
    )
    result.update(
        {
            "no_starting_weapons": result["no-weapons"],
            "zone_unlock_travel": result["unlock-travel"],
            "kill_milestones": result["kill-milestones"],
            "side_task_milestones": result["task-milestones"],
            "discovery_exclusions": result["discovery-exclusions"],
        }
    )
    result.update(
        {
            key: "Percentage of the native starting "
            + key.removeprefix("starting_")
            + (
                " allocation to keep, from zero to 100 percent. It is not a "
                "repeatable AP reward count."
            )
            for key in QUANTITY_OPTIONS
        }
    )
    for key in DEFAULT_COUNTS:
        result[key] = (
            "Number of guaranteed repeatable "
            + key.replace("_", " ")
            + (
                ". Each skill reward's level amount is set separately."
                if key == "stat_level_rewards"
                else (
                    ". Required progression is budgeted separately; counts must fit the "
                    "available check pool."
                )
            )
        )
    assert set(CHECK_OPTIONS + REWARD_OPTIONS) <= result.keys()
    assert set(GROUPS) <= result.keys()
    return result
