import { $, element, range, title } from "./ui.js";

const assumptionLabels = {
  pace_percent: ["Time multiplier", "%"],
  map_minutes: ["Travel per map", "min"],
  task_minutes: ["Time per task", "min"],
  artefact_minutes: ["Time per artefact", "min"],
  kills_per_hour: ["Kills per hour", "/ h"],
  session_hours: ["Session length", "h"],
  multiworld_wait_minutes: ["Extra multiworld waiting", "min"],
};

export function assumptionOptions(definitions, values, change) {
  $("assumption-options").replaceChildren(
    ...Object.entries(definitions).map(([key, rule]) => {
      const label = element("label", "", "assumption-field", rule.description);
      const top = element("span", "", "range-label");
      const [name, unit] = assumptionLabels[key];
      const output = element("output", `${values[key]} ${unit}`);
      const input = document.createElement("input");
      input.id = `assumption-${key}`;
      input.type = "range";
      input.setAttribute("aria-label", name);
      input.min = rule.minimum;
      input.max = rule.maximum;
      input.step = 1;
      input.value = values[key];
      output.htmlFor = input.id;
      top.append(element("span", name), output);
      label.append(top, input);
      input.addEventListener("input", () => {
        output.textContent = `${input.value} ${unit}`;
        change(key, Number(input.value));
      });
      return label;
    }),
  );
}


export function showEstimates(result) {
  $("goal-range").textContent = result
    ? range(result.estimates.goal_hours)
    : "—";
  $("completion-range").textContent = result
    ? range(result.estimates.completion_hours)
    : "—";
  $("sessions-summary").textContent = result
    ? result.estimates.sessions.join("–")
    : "—";
  $("session-copy").textContent = result
    ? `At ${result.estimates.assumptions.session_hours} hours per session. Lower multipliers mean a faster run.`
    : "Adjust assumptions to calculate an estimate.";
  $("estimate-method").textContent =
    result?.estimates.method ?? "Fix settings to calculate an estimate.";
  $("breakdown").replaceChildren(
    ...Object.entries(result?.estimates.breakdown_hours ?? {}).map(
      ([key, value]) => {
        const row = element("div", "", "breakdown-row");
        row.append(element("span", title(key)), element("span", `${value} h`));
        return row;
      },
    ),
  );
}
