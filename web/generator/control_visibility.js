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
  zone_unlock_travel: ["rewards_zone_keys"],
  access_pacing: ["rewards_zone_keys"],
  randomized_stash_loot: ["rewards_loot_stashes", "rewards_progression_stashes"],
  permission_supplies: ["rewards_quest_keys", "rewards_zone_keys",
    "rewards_starting_gear_unlocks", "rewards_workshop_access", "rewards_recipe_access", ...toolRewards],
  reward_previews: ["checks_side_task_milestones", "checks_faction_standing"],
};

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

export function mergeDiscoveryExclusions(values, options) {
  // Native multi-select keyboard actions may clear invisible selections. Preserve
  // exclusions from disabled categories while updating the visible selection.
  return [...new Set([
    ...options.discovery_exclusions.filter(token => !discoveryEnabled(token, options)),
    ...values.filter(token => discoveryEnabled(token, options)),
  ])];
}

export function syncControlVisibility(options) {
  document.querySelectorAll("[data-config]").forEach(node => {
    node.hidden = !configurationVisible(node.dataset.config, options);
  });
  for (const option of document.getElementById("discovery-exclusions").options) {
    option.hidden = option.disabled = !discoveryEnabled(option.value, options);
    option.selected = options.discovery_exclusions.includes(option.value);
  }
}
