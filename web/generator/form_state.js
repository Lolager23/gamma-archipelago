// Draft choices belong to the form. Canonical previews never overwrite them.
export class DraftConfiguration {
  options = {};
  result = null;
  revision = 0;
  history = [];

  checkpoint(label) {
    this.history.push({label, options: structuredClone(this.options)});
    if (this.history.length > 20) this.history.shift();
  }

  undo() {
    const previous = this.history.pop();
    if (!previous) return false;
    this.options = previous.options;
    this.invalidate();
    return true;
  }

  get canGenerate() { return Boolean(this.result && !this.result.validation_error); }

  invalidate() {
    this.result = null;
    this.revision += 1;
  }

  selectPreset(values) {
    this.options = structuredClone(values);
    this.invalidate();
  }

  edit(name, value) {
    this.options[name] = value;
    this.invalidate();
  }

  accept(revision, result) {
    if (revision !== this.revision) return false;
    this.result = result;
    return true;
  }
}

export function playerNameError(value) {
  if (!/^[A-Za-z0-9_ -]{1,16}$/.test(value) || !value.trim()) {
    return "Use a player name of 1–16 letters, numbers, spaces, underscores or hyphens.";
  }
  return value.trim().toLowerCase() === "archipelago"
    ? "Player name Archipelago is reserved for the server."
    : "";
}

export function validSeed(value) {
  return /^\d{1,20}$/.test(value) && BigInt(value) <= 18446744073709551615n;
}

export function rewardQuantityState(definition, options) {
  const value = options[definition.key];
  const maximum = definition.maximum;
  const valid = Number.isSafeInteger(value) && value >= (definition.minimum ?? 0) && value <= maximum;
  return {
    value,
    valid,
    maximum,
    sliderMaximum: Math.max(definition.suggested_max, valid ? value : 0),
    enabled: (definition.requires_quantities === false || options.reward_quantities === 1) &&
      (!definition.category || options[definition.category] === 1),
  };
}

export function skillRewardWarning(options) {
  if (options.rewards_stat_levels !== 1 || options.reward_quantities !== 1) return "";
  const count = options.stat_level_rewards;
  const levels = options.skill_reward_levels;
  if (!Number.isSafeInteger(count) || count < 0 || count > 4000 ||
      !Number.isSafeInteger(levels) || levels < 1 || levels > 30) return "";
  const combined = options.combined_skill_rewards === 1;
  const total = (combined ? count : Math.ceil(count / 4)) * levels;
  if (total <= 25) return "";
  const amount = combined ? `${total} levels to each skill` : `up to ${total} levels to a skill`;
  return `These rewards grant ${amount}. Skills cap at level 30: any reward that would exceed 30 grants only the remaining levels.`;
}

export function categoryCount(definition, metadata, options, result) {
  const key = definition.key;
  if (result && options[key] === 1)
    return result.check_display_counts?.[key] ?? result.check_counts?.[key] ?? result.reward_counts?.[key] ?? 0;
  const group = {checks_mutant_first_kills:"mutant", checks_faction_first_kills:"faction", checks_artefacts:"artefact"}[key];
  if (group) {
    const excluded = new Set(options.discovery_exclusions ?? []);
    const qualifying = metadata.discovery_types.filter(row => row.group === group && !excluded.has(row.token)).length;
    if (options[`${group}_discovery_mode`] !== 1) return qualifying;
    const count = options[`${group}_discovery_count`] || qualifying;
    return group === "artefact" && options.content_progression === 1 ? Math.min(40, count) : count;
  }
  const thresholds = {checks_kill_milestones:"kill_milestones", checks_side_task_milestones:"side_task_milestones"}[key];
  if (key === "checks_quest_types") return definition.count - (options.quest_type_exclusions?.length ?? 0);
  return thresholds ? options[thresholds].length : definition.count;
}

export function restoreOptions(defaults, saved) {
  const options = {...defaults, ...saved};
  for (const key of ["weapon_check_condition", "armour_check_condition"])
    if (!(key in saved)) options[key] = saved.equipment_check_condition ?? defaults[key];
  for (const key of ["kill_grind_profile", "side_task_grind_profile"])
    if (!(key in saved)) options[key] = saved.grind_profile ?? defaults[key];
  return options;
}
