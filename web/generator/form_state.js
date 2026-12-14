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
  if (options[key] !== 1) return 0;
  // A pending/failed preview has no trustworthy configured counts. Do not fall
  // back to static catalogue sizes or duplicate Python's quota/capacity rules.
  if (!result) return null;
  if (key.startsWith("checks_")) {
    if (result.checks) return result.checks.filter(row => checkCountOwner(row, options) === key).length;
    return result.check_display_counts?.[key] ?? result.check_counts?.[key] ?? 0;
  }
  if (!result.pool_budget || !result.rewards) return null;
  const names = new Set(result.rewards.filter(row => row.category === key).map(row => row.name));
  return [result.pool_budget.required_progression, result.pool_budget.guaranteed_useful]
    .reduce((total, counts) => total + Object.entries(counts ?? {})
      .reduce((sum, [name, copies]) => sum + (names.has(name) ? copies : 0), 0), 0);
}

export function checkCountOwner(row, options) {
  // The combined contract lets the first story switch include all three arcs.
  // Explorer facets still describe the chronological arc of each location.
  if (options.content_progression === 0 && options.checks_story_milestones === 1 &&
      row.category === "checks_story_milestones") return row.category;
  return row.display_category ?? row.category;
}

export function categoryBadge(definition, metadata, options, result) {
  const key = definition.key, reward = key.startsWith("rewards_");
  const count = categoryCount(definition, metadata, options, result);
  const unit = reward ? "reserved" : count === 1 ? "check" : "checks";
  if (options[key] !== 1)
    return {count, value:"Off", unit:"", description:"Disabled: contributes no checks or reserved reward copies to this draft."};
  if (count === null)
    return {count, value:"—", unit, description:"Waiting for a current settings preview. No static catalogue count is substituted."};
  if (!reward) return {count, value:String(count), unit,
    description:`${count} configured network ${count === 1 ? "check" : "checks"}, after exclusions, story grouping, discovery quotas and optional-check policy. Each holds one reward.`};
  const rows = result.rewards.filter(row => row.category === key);
  const required = rows.reduce((sum, row) => sum + (result.pool_budget.required_progression?.[row.name] ?? 0), 0);
  const extra = count - required;
  return {count, value:String(count), unit,
    description:`${count} reserved reward copies: ${required} required + ${extra} extra / convenience. ` +
      `${rows.length} eligible item types, not copies. ` +
      (key === "rewards_convenience" ? "Carry rewards are reserved here and never added as random spare-slot rewards." :
        options.reward_quantities === 0 ? "Weighted optional rewards may add more; their final count is known only after generation." :
        "Spare-slot selection may add enabled filler variants; those copies are not included here.")};
}

export function restoreOptions(defaults, saved) {
  const options = {...defaults, ...saved};
  for (const key of ["weapon_check_condition", "armour_check_condition"])
    if (!(key in saved)) options[key] = saved.equipment_check_condition ?? defaults[key];
  for (const key of ["kill_grind_profile", "side_task_grind_profile"])
    if (!(key in saved)) options[key] = saved.grind_profile ?? defaults[key];
  return options;
}

// Output format belongs to this browser draft, never to the APWorld options.
export function playMode(value) {
  if (value === "standalone") return {
    mode: "standalone",
    button: "Generate standalone mod ZIP",
    description: "One player. Progress lives in your game save. No server or companion needed during play.",
    setup: "Install the ZIP as a separate MO2 mod alongside GAMMA Archipelago. Enable only one seed at a time. Keep it enabled when resuming that save.",
    downloaded: "Install this seed ZIP in MO2 alongside the matching game mod, then start a new character.",
  };
  return {
    mode: "archipelago",
    button: "Generate seed ZIP",
    description: "Generate one player’s server ZIP, or download YAML to combine with friends’ player files in Archipelago.",
    setup: "Disable any standalone seed mod. Start the server and companion separately, then launch GAMMA through Mod Organizer.",
    downloaded: "The ZIP contains the seed and spoiler. No game or server was started.",
  };
}
