import { element } from "./ui.js";

const descriptions = {
  pilot: "A short transport smoke test, ending with Sidorovich. Not a representative full run.",
  explorer: "Travel and settlement discovery with stash and goodwill rewards; equipment and zone-key locks are off.",
  mvp: "A compact Brain Scorcher run with equipment permissions and a psi-device reward.",
  living_legend: "Broad checks and reward systems through Living Legend; later story-check arcs are off.",
  full_story: "All three story chains, broad checks and extensive access restrictions.",
  full_labs: "Broad progression with a goal of visiting all five supported X-Labs.",
  restricted: "The compact Brain Scorcher run with starter weapons removed and reduced supplies.",
  short: "A three-region goal, discovery and short task milestones, with a protected opening.",
  standard: "Exploration, hunting and artefacts through the Brain Scorcher, with equipment, zone and workshop progression.",
  extended: "A longer Living Legend run with story checks, more artefact discoveries and extended task milestones.",
};

export function presetFacts(metadata, name) {
  const options = metadata.presets[name];
  const enabled = definitions => definitions.filter(row => options[row.key] === 1).map(row => row.label);
  return {
    description: descriptions[name] ?? "An editable starting configuration.",
    goal: metadata.goals.find(row => row.value === Number(options.goal))?.label ?? "Custom goal",
    checks: enabled(metadata.checks),
    tasks: options.checks_side_task_milestones === 1 ? options.side_task_milestones.join(", ") : "Off",
  };
}

export function showPresetComparison(metadata) {
  const root = document.getElementById("preset-comparison");
  const table = element("table"), head = element("thead"), header = element("tr");
  for (const label of ["Preset / playstyle", "Completion goal", "AP access locks", "Side-task totals"])
    header.append(element("th", label));
  head.append(header); table.append(head);
  const body = element("tbody");
  for (const name of Object.keys(metadata.presets)) {
    const facts = presetFacts(metadata, name), row = element("tr");
    row.append(element("td", `${name.replaceAll("_", " ")} — ${facts.description}`), element("td", facts.goal),
      element("td", accessLocks(metadata, metadata.presets[name]).join(", ") || "None"), element("td", facts.tasks));
    body.append(row);
  }
  table.append(body); root.replaceChildren(table);
}

function accessLocks(metadata, options) {
  return metadata.rewards.filter(row => options[row.key] === 1 &&
    /gear_unlocks|zone_keys|quest_keys|progressive_tools|workshop_access|recipe_access|drug_making_tools|gunsmithing_tools|artefact_melter/.test(row.key)).map(row => row.label);
}

// Candidate requests never edit the draft; ignore late results after another selection.
export function presetPreviewer(metadata, preview) {
  let revision = 0;
  return async name => {
    const current = ++revision;
    const facts = presetFacts(metadata, name), options = metadata.presets[name];
    const root = document.getElementById("preset-description");
    root.replaceChildren(element("p", facts.description), element("p", `Goal: ${facts.goal}.`),
      element("p", `Checks: ${facts.checks.join(", ") || "None"}.`),
      element("p", `AP access locks: ${accessLocks(metadata, options).join(", ") || "None"}. Side-task totals: ${facts.tasks}.`));
    const estimate = element("p", "Calculating candidate duration…"); root.append(estimate);
    try {
      const result = await preview(structuredClone(options));
      if (current !== revision) return;
      estimate.textContent = result.validation_error ? `Candidate validation: ${result.validation_error}` :
        `${result.network_checks} checks · estimated goal route ${result.estimates.goal_hours.join("–")} h. Uncalibrated scenario using your current playtime assumptions.`;
    } catch (error) {
      if (current === revision) estimate.textContent = `Candidate estimate unavailable: ${error.message}. Your current draft is unchanged.`;
    }
  };
}
