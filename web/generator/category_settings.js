import { $ } from "./ui.js";
import { configurationOwner, discoveryCategories } from "./control_visibility.js";
import { discoverySelector, questSelector } from "./discovery_controls.js";

export function parkCategorySettings() {
  document.querySelectorAll("[data-persistent-config]").forEach(node => {
    $("category-settings-staging").append(node);
  });
}

export function mountCategorySettings(metadata, options, change) {
  document.querySelectorAll("[data-config]").forEach(node => {
    if (/^initial_.*_class$/.test(node.dataset.config) && $("loadout-class-options")) {
      $("loadout-class-options").append(node);
      return;
    }
    const owner = configurationOwner(node.dataset.config);
    if (owner && $(`settings-${owner}`)) $(`settings-${owner}`).append(node);
  });
  for (const [group, category] of Object.entries(discoveryCategories)) {
    const body = $(`settings-${category}`);
    if (body && !body.querySelector(`[data-discovery-group="${group}"]`))
      body.append(discoverySelector(group, metadata, options, change));
  }
  const quests = $("settings-checks_quest_types");
  if (quests) quests.append(questSelector(metadata, options, change));
  const equipment = $("settings-rewards_starting_gear_unlocks");
  if (equipment && !equipment.querySelector("[data-loadout-link]")) {
    const link = document.createElement("button");
    link.type = "button"; link.dataset.loadoutLink = "";
    link.className = "secondary";
    link.textContent = "Edit initial equipment tiers in Starting loadout";
    link.addEventListener("click", () => { $("tab-loadout").click(); $("tab-loadout").focus(); });
    equipment.append(link);
  }
}
