import { $, element } from "./ui.js";

export const milestoneGroups = {
  kill_grind_profile: ["kill_milestones", "kills", "kill-milestones", "Enemies defeated"],
  side_task_grind_profile: ["side_task_milestones", "tasks", "task-milestones", "Side tasks completed"],
};

export function orderedMilestones(values) {
  return [...new Set(values)].sort((a, b) => a - b);
}

export function profileMilestones(metadata, key, value) {
  const profile = metadata.grind_profiles.find(row => row.value === value);
  return value && profile ? structuredClone(profile[milestoneGroups[key][1]]) : null;
}

export function milestoneControls(options, change) {
  for (const [key, , id, name] of Object.values(milestoneGroups)) {
    const root = $(id);
    const list = element("div", "", "milestone-list");
    options[key].forEach((value, index) => {
      const row = element("div", "", "milestone-row");
      const input = document.createElement("input");
      input.type = "number"; input.min = 1; input.max = 10000; input.step = 1;
      input.value = value;
      input.setAttribute("aria-label", `${name}: check ${index + 1}`);
      input.addEventListener("change", () => {
        const number = Number(input.value);
        if (!Number.isInteger(number) || number < 1 || number > 10000) {
          input.setCustomValidity("Enter a whole number from 1 to 10000.");
          input.reportValidity(); input.value = value; return;
        }
        input.setCustomValidity("");
        change(key, orderedMilestones(options[key].map((old, i) => i === index ? number : old)));
      });
      const remove = element("button", "Remove", "secondary");
      remove.type = "button"; remove.disabled = options[key].length <= 1;
      remove.setAttribute("aria-label", `Remove ${name.toLowerCase()} check at ${value}`);
      remove.addEventListener("click", () => change(key, options[key].filter((_, i) => i !== index)));
      row.append(input, remove); list.append(row);
    });
    const add = element("button", "Add another check", "secondary");
    add.type = "button";
    const next = Math.max(0, ...options[key]) + 1;
    add.disabled = options[key].length >= 20 || next > 10000;
    add.addEventListener("click", () => change(key, [...options[key], next]));
    root.replaceChildren(list, add, element("small", "Checks are ordered by total; equal totals merge. Editing a check switches this category to Custom; other categories stay unchanged."));
  }
}
