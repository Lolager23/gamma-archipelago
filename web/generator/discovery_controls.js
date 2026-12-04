import { element, bindDiscoverySelection } from "./ui.js";
import { mergeDiscoveryExclusions } from "./control_visibility.js";

function chainKey(row, rows, visited = new Set()) {
  if (visited.has(row.token)) return row.name;
  const next = new Set([...visited, row.token]);
  const parents = (row.upgrade_from ?? []).map(key => rows.find(other => other.token === `artefact:${key}`)).filter(Boolean);
  return parents.length ? `${parents.map(parent => chainKey(parent, rows, next)).sort()[0]} / ${row.name}` : row.name;
}

export function sortedDiscoveries(rows, mode = "tier") {
  const tier = row => row.tier === null || row.tier === undefined ? 99 : row.tier;
  return [...rows].sort((a, b) => {
    if (mode === "chain") return chainKey(a, rows).localeCompare(chainKey(b, rows));
    if (mode === "rarity") return (a.spawn_weight ?? 0) - (b.spawn_weight ?? 0) || a.name.localeCompare(b.name);
    if (mode === "name") return a.name.localeCompare(b.name);
    return tier(a) - tier(b) || a.name.localeCompare(b.name);
  });
}

export function artefactTier(row) {
  return row.tier === null || row.tier === undefined ? "Special / quest" : `Tier ${row.tier}`;
}

export function discoverySelector(group, metadata, options, change) {
  const root = element("div", "", "category-field");
  const label = element("label", `Exclude ${group} types`, "", metadata.help?.["discovery-exclusions"]);
  const select = document.createElement("select");
  select.id = `exclude-${group}`; label.htmlFor = select.id;
  select.setAttribute("aria-label", `Exclude ${group} types`);
  select.multiple = true; select.size = 8; select.dataset.discoveryGroup = group;
  const rows = metadata.discovery_types.filter(row => row.group === group);
  const render = mode => {
    select.replaceChildren();
    let parent = select, previous;
    for (const row of sortedDiscoveries(rows, mode)) {
      if (group === "artefact" && mode === "tier" && previous !== artefactTier(row)) {
        previous = artefactTier(row); parent = document.createElement("optgroup");
        parent.label = previous; select.append(parent);
      }
      const text = group === "artefact" ? `${artefactTier(row)} · ${row.name}` : row.name;
      const option = new Option(text, row.token);
      option.selected = options.discovery_exclusions.includes(row.token);
      if (group === "artefact") option.title = `${row.name}: dynamic spawn-table weight ${row.spawn_weight ?? 0}. This is a relative table-frequency proxy, not an encounter probability.`;
      parent.append(option);
    }
  };
  if (group === "artefact") {
    const sortLabel = element("label", "Sort artefacts");
    const sort = document.createElement("select");
    sort.setAttribute("aria-label", "Sort artefacts");
    for (const [value, text] of [["tier", "Tier (default)"], ["name", "Name"], ["chain", "Upgrade chain"], ["rarity", "Rarity: lowest dynamic spawn weight first"]])
      sort.add(new Option(text, value));
    sort.addEventListener("change", () => render(sort.value));
    sortLabel.append(sort); root.append(sortLabel);
    root.append(element("small", "Rarity uses GAMMA dynamic spawn-table frequency, not exact odds. Zero-weight artefacts may still come from anomalies, quests or crafting."));
  }
  render("tier");
  const update = values => change("discovery_exclusions", mergeDiscoveryExclusions(values, options, group));
  bindDiscoverySelection(select, update);
  select.addEventListener("change", () => update(Array.from(select.selectedOptions, option => option.value)));
  root.append(label, select, element("small", "Click a selected type again to restore it. Repeated encounters do not advance distinct discoveries."));
  return root;
}

export function questSelector(metadata, options, change) {
  const label = element("label", "Exclude quest types", "category-field", "Excluded quest types never create checks in a new seed. Investigation is excluded by default because its availability is less reliable.");
  const select = document.createElement("select");
  select.multiple = true; select.size = 7;
  select.setAttribute("aria-label", "Exclude quest types");
  for (const row of metadata.quest_types ?? []) {
    const option = new Option(row.label, row.key);
    option.selected = (options.quest_type_exclusions ?? []).includes(row.key);
    select.add(option);
  }
  const update = values => change("quest_type_exclusions", values);
  bindDiscoverySelection(select, update);
  select.addEventListener("change", () => update(Array.from(select.selectedOptions, option => option.value)));
  label.append(select, element("small", "Selected types are excluded. Click again to include them."));
  return label;
}
