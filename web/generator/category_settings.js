import { $, element, bindDiscoverySelection } from "./ui.js";
import { configurationOwner, discoveryCategories, mergeDiscoveryExclusions } from "./control_visibility.js";

export function parkCategorySettings() {
  document.querySelectorAll("[data-persistent-config]").forEach(node => {
    $("category-settings-staging").append(node);
  });
}

function discoverySelector(group, metadata, options, change) {
  const label = element("label", `Exclude ${group} types`, "category-field", metadata.help?.["discovery-exclusions"]);
  const select = document.createElement("select");
  select.multiple = true;
  select.size = 6;
  select.dataset.discoveryGroup = group;
  for (const row of metadata.discovery_types.filter(row => row.group === group)) {
    const option = new Option(row.token.split(":")[1].replaceAll("_", " "), row.token);
    option.selected = options.discovery_exclusions.includes(row.token);
    select.add(option);
  }
  const update = values => change("discovery_exclusions", mergeDiscoveryExclusions(values, options, group));
  bindDiscoverySelection(select, update);
  select.addEventListener("change", () => update(Array.from(select.selectedOptions, option => option.value)));
  label.append(select, element("small", "Click a type again to restore it. Repeated encounters do not advance distinct discoveries."));
  return label;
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
}
