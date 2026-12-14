import { element, title } from "./ui.js";

const supplyNames = {
  medkit_army: "Army Medkit", medkit_scientic: "Scientific Medkit", medkit: "Medkit",
  bandage: "Bandage", antirad: "Anti-radiation drugs", morphine: "Morphine", drug_antidot: "Antidote",
  gun_oil: "Gun Oil", solvent: "Solvent", glue_a: "Advanced Adhesive", sewing_kit_h: "Heavy Sewing Kit",
  duct_tape: "Duct Tape", bread: "Bread", water_drink: "Water", bad_psy_helmet: "Uncalibrated psi helmet",
  good_psy_helmet: "Calibrated psi helmet", detector_simple: "Echo Detector", device_pda_1: "PDA",
  device_torch_dummy: "Headlamp",
  itm_basickit: "Basic Toolkit", itm_advancedkit: "Advanced Toolkit", itm_expertkit: "Expert Toolkit",
  itm_drugkit: "Drug-making Kit", itm_ammokit: "Gunsmithing Tools", itm_artefactskit: "Artefact Melter",
};

export function contentList(sections, rewards) {
  const counts = new Map();
  for (const section of sections) counts.set(section, (counts.get(section) ?? 0) + 1);
  return [...counts].map(([section, count]) => {
    const name = supplyNames[section] ?? rewards.find(row => row.section === section ||
      row.effect === "artefact_reward" && row.supplies?.length === 1 && row.supplies[0] === section)?.name ??
      (section.startsWith("ammo_") ? section.slice(5).replaceAll("_", " ") + " ammunition box" : title(section));
    return `${count} × ${name}`;
  });
}

export function rewardExplanation(row, result, options, metadata) {
  const budget = result.pool_budget;
  const required = budget?.required_progression?.[row.name] ?? 0;
  const extra = budget?.guaranteed_useful?.[row.name] ?? 0;
  const copies = required + extra;
  const lines = [`Reserved in this draft: ${required} required + ${extra} extra = ${copies} ${copies === 1 ? "copy" : "copies"}. Eligible types are not copy counts; eligible optional rewards may be absent.`];
  if (result.validation_error) lines.push(`This draft is not exportable yet: ${result.validation_error}`);
  const category = metadata.rewards.find(definition => definition.key === row.category);
  if (category?.description) lines.push(category.description);
  const permission = row.effect === "unlock";
  const tool = Boolean(row.tool_section);
  if (row.effect === "loot_stash" || row.effect === "progression_stash") {
    lines.push("Delivery: an AP-marked physical stash. Travel to it and open the container to claim the reward.");
    if (row.protect_psi) lines.push(`The psi-device stash is in Cordon. Opening it delivers its protected contents directly to inventory, with a PDA notice. ${row.psi_helmet_revision === 1 ? "Take the uncalibrated device to Sakharov’s native calibration task in Yantar." : "This older reward supplies the calibrated device."}`);
    lines.push("Each stash adds a varied bonus targeting twice its original nominal loot value. Unique progression items stay single; resale prices can differ. The listed base contents exclude that bonus.");
    const cash = options.stash_cash_rubles ?? 5000;
    lines.push(cash === 0 ? "Cash bonus: disabled for this stash package." :
      `Cash bonus: ${cash.toLocaleString("en-GB")} RU, paid once when this AP stash package is claimed. This is separate from its loot value.`);
    const variable = row.effect === "loot_stash" && options.randomized_stash_loot === 1;
    if (variable) lines.push("Contents vary within the named stash tier and calibre. Assigned contents stay fixed across reloads. The fixed layout below is a reference, not a guaranteed roll.");
    lines.push(`${variable ? "Fixed-layout reference" : "Base contents"}: ${contentList(row.contents ?? [], result.rewards).join(", ") || "See the category contract above"}.`);
  } else if (row.effect === "equipment_class") {
    const group = row.class_group === "firearms" ? "firearm" : row.class_group;
    const definition = metadata.advanced?.find(value => value.key === `initial_${group}_class`);
    lines.push(`Delivery: advances your cumulative ${group} use permission by one tier, up to its cap. Tiers: ${(definition?.choices ?? []).join(" → ")}.`);
    lines.push(row.class_group === "backpack" ? "Each unlocked backpack tier includes a free backpack." : "This permission does not supply a firearm, outfit or helmet; acquire the physical gear normally.");
  } else if (row.effect === "progressive_tools") {
    lines.push("Delivery: advances Basic, then Advanced, then Expert tools. With tool-use permissions enabled, each tier includes its use permission and a free kit; native workshop requirements still apply.");
  } else if (permission) {
    lines.push("Delivery: a permanent AP permission, not native quest completion. Physical ownership alone does not grant an AP-locked use permission.");
    if (row.baseline) {
      lines.push(`Included baseline equipment: ${contentList([row.baseline], result.rewards).join(", ")}. This grant is independent of optional permission supplies.`);
    } else if (tool || options.permission_supplies === 1) {
      const supplies = row.supplies ?? [];
      if (supplies.length) lines.push(`Included supplies: ${contentList(supplies, result.rewards).join(", ")}.`);
    } else lines.push("Optional permission supplies are off; this reward grants access only.");
  } else if (row.effect === "skill") {
    lines.push(`Delivery: +${options.skill_reward_levels ?? 3} levels to ${row.skill === "all" ? "Strength, Endurance, Survival and Scavenging together" : title(row.skill ?? "the named skill")}. Each skill caps at 30; excess levels are not banked.`);
  } else if (row.effect === "supply_package" || row.effect === "artefact_reward" || row.section) {
    lines.push("Delivery: physical items to your inventory when the game applies the received reward.");
    if (row.calibre_supplies) lines.push("Ammunition follows supported full-quality types for equipped weapon calibres: three boxes per supported type, with a 9x18 fallback. The equipped weapons at delivery determine the contents.");
    else lines.push(`Contents: ${contentList(row.supplies ?? [row.section].filter(Boolean), result.rewards).join(", ")}.`);
  } else if (row.effect === "reputation") {
    const recipient = row.faction === "allied" ? "Free Stalkers, Clear Sky, Duty, Freedom and Ecologists" :
      metadata.discovery_types?.find(value => value.token === `faction:${row.faction}`)?.name ?? row.faction;
    lines.push(`Delivery: +${row.bonus} goodwill to ${recipient}, capped at ${row.cap} per faction. Repeated rewards can increase goodwill until those native caps.`);
  } else if (row.effect === "convenience") {
    lines.push(`Delivery: +${options.carry_capacity_kg ?? 5} kg carry capacity per reward. Maximum cumulative AP bonus: +${(options.carry_capacity_rewards ?? 3) * (options.carry_capacity_kg ?? 5)} kg. This adds to other carry modifiers and spawns no item.`);
  } else if (row.effect === "artefact_melter") {
    lines.push(`Delivery: a physical ${contentList([row.melter_section], result.rewards).join(", ")} to inventory. New tool-use contracts use a separate permission reward with a free kit instead.`);
  } else lines.push("Delivery follows the category contract above; this catalogue is not a live receipt or placement report.");
  const repeatable = ["supply_package", "loot_stash", "skill", "reputation", "convenience", "artefact_reward", "artefact_melter"].includes(row.effect) || row.section;
  lines.push(repeatable ? "Each received copy applies separately. Native caps still apply to stat and goodwill rewards." :
    row.effect === "progression_stash" ? "The protected progression item stays single within each stash. Claiming it does not complete a native quest." :
    ["equipment_class", "progressive_tools"].includes(row.effect) ? "Progressive copies advance successive tiers up to the maximum; copies beyond it grant no additional tier or kit." :
      row.baseline ? "Duplicate packets are ignored; additional distinct equipment-permission receipts can supply another baseline item." :
      "A permanent permission stays unlocked after receipt; duplicate permissions do not grant another free kit or optional supply bundle.");
  if (result.filler_choices?.some(choice => choice.name === row.name)) lines.push("Additional copies are eligible for spare-slot selection; they are not guaranteed by this preview.");
  return lines;
}

export function rewardDetails(row, result, options, metadata) {
  const details = element("details", "", "reward-explanation");
  details.append(element("summary", "Contents, delivery and copies"));
  for (const text of rewardExplanation(row, result, options, metadata)) details.append(element("p", text));
  return details;
}
