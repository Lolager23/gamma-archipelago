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
}
