// Presentation dependencies only. Hidden draft values remain owned by the form;
// Python still validates the complete configuration and owns generation rules.
export const discoveryCategories = {
  mutant: "checks_mutant_first_kills",
  faction: "checks_faction_first_kills",
  artefact: "checks_artefacts",
};

const any = (options, keys) => keys.some(key => options[key] === 1);
const toolRewards = ["rewards_progressive_tools", "rewards_drug_making_tools",
  "rewards_gunsmithing_tools", "rewards_artefact_melter"];
const dependencies = {
  shared_faction_goodwill: ["rewards_faction_reputation"],
  combined_skill_rewards: ["rewards_stat_levels"],
  equipment_class_progression: ["rewards_starting_gear_unlocks"],
  settlement_reputation_logic: ["checks_settlements"],
  grind_profile: ["checks_kill_milestones", "checks_side_task_milestones"],
  kill_milestones: ["checks_kill_milestones"],
  side_task_milestones: ["checks_side_task_milestones"],
  kill_grind_profile: ["checks_kill_milestones"],
  side_task_grind_profile: ["checks_side_task_milestones"],
  weapon_check_condition: ["checks_weapon_tiers", "checks_knife_tiers"],
  armour_check_condition: ["checks_armour_tiers"],
  zone_unlock_travel: ["rewards_zone_keys"],
  access_pacing: ["rewards_zone_keys"],
  randomized_stash_loot: ["rewards_loot_stashes", "rewards_progression_stashes"],
  permission_supplies: ["rewards_quest_keys", "rewards_zone_keys",
    "rewards_starting_gear_unlocks", "rewards_workshop_access", "rewards_recipe_access", ...toolRewards],
  reward_previews: ["checks_side_task_milestones", "checks_faction_standing"],
};

export function configurationOwner(key) {
  if (key === "weapon_check_condition") return "checks_weapon_tiers";
  const group = key.match(/^(mutant|faction|artefact)_(discovery_(mode|count)|filler_tail|extra_ceiling)$/);
  if (group) return discoveryCategories[group[1]];
  if (/^initial_.*_class$/.test(key)) return "rewards_starting_gear_unlocks";
  if (key === "progressive_tool_receipts") return "rewards_progressive_tools";
  return dependencies[key]?.length === 1 ? dependencies[key][0] : null;
}

export function configurationVisible(key, options) {
  if (key === "discovery_exclusions") return any(options, Object.values(discoveryCategories));
  const discovery = key.match(/^(mutant|faction|artefact)_(discovery_(mode|count)|filler_tail|extra_ceiling)$/);
  if (discovery) {
    if (options[discoveryCategories[discovery[1]]] !== 1) return false;
    if (discovery[2] === "discovery_mode") return true;
    if (options[`${discovery[1]}_discovery_mode`] !== 1) return false;
    return discovery[2] !== "extra_ceiling" || (options.content_progression === 1 &&
      options.rewards_artefact_melter === 1 && [0, 40].includes(options.artefact_discovery_count));
  }
  if (/^initial_.*_class$/.test(key))
    return options.rewards_starting_gear_unlocks === 1 && options.equipment_class_progression === 1;
  if (key === "tool_use_permissions") return options.content_progression === 1 && any(options, toolRewards);
  if (key === "progressive_tool_receipts")
    return options.content_progression === 1 && options.tool_use_permissions === 1 && options.rewards_progressive_tools === 1;
  if (key === "equipment_check_condition")
    return options.equipment_class_progression === 1 && any(options, ["checks_weapon_tiers", "checks_armour_tiers", "checks_knife_tiers", "checks_gear_upgrades"]);
  if (key === "basic_toolkits") return options.reward_quantities === 1;
  return !dependencies[key] || any(options, dependencies[key]);
}

export function discoveryEnabled(token, options) {
  return options[discoveryCategories[token.split(":", 1)[0]]] === 1;
}

export function mergeDiscoveryExclusions(values, options, group) {
  // Native multi-select keyboard actions may clear invisible selections. Preserve
  // exclusions from disabled categories while updating the visible selection.
  if (group) return [...new Set([
    ...options.discovery_exclusions.filter(token => !token.startsWith(`${group}:`)),
    ...values.filter(token => token.startsWith(`${group}:`)),
  ])];
  return [...new Set([
    ...options.discovery_exclusions.filter(token => !discoveryEnabled(token, options)),
    ...values.filter(token => discoveryEnabled(token, options)),
  ])];
}

export function syncControlVisibility(options) {
  const weaponCondition = document.querySelector?.('[data-config="weapon_check_condition"]');
  const weaponOwner = document.getElementById?.(`settings-${options.checks_weapon_tiers === 1 ? "checks_weapon_tiers" : "checks_knife_tiers"}`);
  if (weaponCondition && weaponOwner) weaponOwner.append(weaponCondition);
  document.querySelectorAll("[data-config]").forEach(node => {
    const owner = configurationOwner(node.dataset.config);
    // Inspect a disabled category using its retained settings, without editing
    // the draft or enabling it for generation. Other dependencies still apply.
    const inspecting = owner && options[owner] !== 1 && node.closest?.(".category-panel");
    node.hidden = !configurationVisible(node.dataset.config, inspecting ? {...options, [owner]: 1} : options);
  });
  document.querySelectorAll("[data-discovery-group]").forEach(select => {
    for (const option of select.options) {
      option.disabled = !discoveryEnabled(option.value, options);
      option.selected = options.discovery_exclusions.includes(option.value);
    }
  });
}
