import { element } from "./ui.js";

function itemTable(title, items) {
  const section = element("section"), table = element("table");
  section.append(element("h3", title));
  const head = element("thead"), row = element("tr");
  row.append(element("th", "Reward"), element("th", "Copies")); head.append(row); table.append(head);
  const body = element("tbody");
  for (const [name, count] of Object.entries(items ?? {})) {
    const entry = element("tr"); entry.append(element("td", name), element("td", String(count))); body.append(entry);
  }
  table.append(body); section.append(Object.keys(items ?? {}).length ? table : element("p", "None."));
  return section;
}

export function showBudget(result, metadata) {
  const root = document.getElementById("budget-preview");
  root.replaceChildren();
  const raw = document.getElementById("budget-json");
  if (raw) raw.textContent = result ? JSON.stringify({kind: result.preview_kind, budget: result.pool_budget,
    opening_permissions: result.opening_permissions, thresholds: result.resolved_thresholds,
    discovery: result.discovery_rosters, notes: result.notes}, null, 2) : "No current preview.";
  if (!result) {
    root.append(element("p", "Budget unavailable while settings are being checked. Fix any configuration errors to continue."));
    return;
  }
  const budget = result.pool_budget;
  const extras = Object.values(budget.guaranteed_useful).reduce((sum, copies) => sum + copies, 0);
  root.append(element("p", `${budget.required_copies} required + ${extras} extras + ${budget.filler_slots} spare = ${budget.network_checks ?? result.network_checks} checks.`, "budget-equation"));
  if (result.validation_error) root.append(element("p", result.validation_error, "validation error"));
  root.append(element("p", "Required means reserved for this draft’s enabled checks and access rules, including optional checks beyond your goal. It does not mean you must collect every unlock to finish the goal. This preview contains no reward placements."));
  const groups = element("div", "", "budget-groups");
  groups.append(itemTable("Required unlocks and progression", budget.required_progression),
    itemTable("Reserved extra / convenience rewards", budget.guaranteed_useful)); root.append(groups);
  root.append(element("h3", "Spare capacity and restricted checks"),
    element("p", `${budget.filler_only_checks ?? 0} checks accept filler only. Spare slots are remaining reward capacity; filler-only checks are placement restrictions, not additional slots.`));
  const restricted = (result.checks ?? []).filter(row => row.logic_details?.placement?.filler_only);
  const list = element("ul");
  for (const check of restricted) list.append(element("li", `${check.name}: ${(check.logic_details.placement.reasons ?? []).join(" ") || "Filler-only placement policy."}`));
  root.append(list);
  const link = element("a", "Inspect access requirements and completion rules in Check explorer"); link.href = "/checks"; root.append(link);
  root.append(element("h3", "Enabled activities"));
  const activities = element("ul");
  for (const [key, count] of Object.entries(result.check_display_counts ?? result.check_counts ?? {}))
    if (count) activities.append(element("li", `${metadata.checks.find(row => row.key === key)?.label ?? key}: ${count} checks`));
  root.append(activities);
  if (result.notes?.length) {
    const details = element("details"), notes = element("ul"); details.append(element("summary", "Placement and discovery assumptions"));
    for (const note of result.notes) notes.append(element("li", note)); details.append(notes); root.append(details);
  }
}
