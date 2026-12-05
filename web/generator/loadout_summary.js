// Describe permissions separately from physical inventory; generation stays in Python.
export function noWeaponsNote(options) {
  if (options.no_starting_weapons !== 1)
    return "Starting weapons follow the permissions and loadout choices above.";
  return options.equipment_class_progression === 1
    ? "No starting firearms is enabled: starter firearms are removed, but your firearm class permission is unchanged. Knife use remains allowed and a missing starter knife is supplied."
    : "No starting weapons is enabled: starter firearms and melee items are removed. Turning it off restores your loadout choices.";
}

export function startingPermissions(metadata, options) {
  const classes = options.equipment_class_progression === 1;
  const lockedClasses = classes && options.rewards_starting_gear_unlocks === 1;
  const rows = [];
  if (classes) {
    for (const group of ["firearm", "outfit", "helmet", "backpack"]) {
      const key = `initial_${group}_class`;
      const definition = metadata.advanced.find(row => row.key === key);
      const tier = definition?.choices?.[options[key]] ?? "Not selected";
      rows.push([group === "firearm" ? "Firearms" : group[0].toUpperCase() + group.slice(1),
        lockedClasses ? tier === "None" ? "No use permission at start" : `${tier}; lower tiers included` :
          "Class rewards disabled; normal gear policy applies"]);
    }
  }
  for (const key of metadata.gear) {
    if (classes && ["starting_firearms", "starting_outfit", "starting_helmet", "starting_backpack", "starting_melee", "starting_tools"].includes(key)) continue;
    const label = key.replace("starting_", "").replace(/^pda$/, "PDA");
    const value = !classes && options.no_starting_weapons === 1 && ["starting_firearms", "starting_melee"].includes(key)
      ? Math.max(1, options[key]) : options[key];
    rows.push([label[0].toUpperCase() + label.slice(1),
      ["Normal starting gear; use allowed", "Absent at start; use allowed when acquired", "AP permission required to equip/use"][value] ?? "Not selected"]);
  }
  if (classes) rows.push(["Knife", "Use always allowed; a missing starter knife is supplied"]);
  rows.push(["Toolkits", options.content_progression === 1 && options.tool_use_permissions === 1 ?
    "Enabled toolkit categories require AP use permissions; each unlock supplies a free kit. Ordinary inventory repair supplies remain usable." :
    "Native toolkit requirements apply; ordinary inventory repair supplies remain usable."]);
  return rows;
}

export function showStartingPermissions(metadata, options) {
  const tiers = document.getElementById("initial-tier-settings");
  if (tiers) tiers.hidden = options.equipment_class_progression !== 1 || options.rewards_starting_gear_unlocks !== 1;
  const root = document.getElementById("starting-permissions");
  root.replaceChildren();
  for (const [label, description] of startingPermissions(metadata, options)) {
    const row = document.createElement("div");
    const name = document.createElement("dt"), value = document.createElement("dd");
    name.textContent = label; value.textContent = description;
    row.append(name, value); root.append(row);
  }
}
