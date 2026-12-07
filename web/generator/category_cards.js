function node(tag, className = "", text = "") {
  const value = document.createElement(tag);
  value.className = className;
  value.textContent = text;
  return value;
}

function expand(button, body, label, expanded) {
  button.setAttribute("aria-expanded", String(expanded));
  button.setAttribute("aria-label", `${expanded ? "Collapse" : "Expand"} ${label} settings`);
  button.title = `${expanded ? "Hide" : "Show"} settings without changing this category`;
  button.textContent = expanded ? "▾" : "▸";
  body.hidden = !expanded;
}

export function categoryCard(definition, options, change, kind) {
  const enabled = options[definition.key] === 1;
  const card = node("section", `category-card ${kind}-card`);
  card.dataset.categoryCard = definition.key;
  card.dataset.categoryLabel = definition.label;
  const header = node("div", "category-card-header");
  const label = node("label", "category-label");
  label.title = definition.description ?? "";
  const input = node("input");
  input.type = "checkbox";
  input.dataset.option = definition.key;
  input.checked = enabled;
  input.addEventListener("change", () => change(definition.key, Number(input.checked)));
  label.append(input, node("span", "", definition.label));
  const count = node("span", "category-count", enabled ? "—" : "Off");
  count.dataset.count = definition.key;
  count.title = enabled ? "Waiting for the configured settings preview." : "Disabled in this draft.";
  const button = node("button", "category-expand");
  button.type = "button";
  button.disabled = false;
  button.dataset.categoryExpand = definition.key;
  const panel = node("div", "category-panel");
  panel.id = `panel-${definition.key}`;
  const body = node("fieldset", "category-settings");
  body.id = `settings-${definition.key}`;
  body.disabled = !enabled;
  body.setAttribute("aria-label", `${definition.label} configuration`);
  card.dataset.enabled = String(enabled);
  button.setAttribute("aria-controls", panel.id);
  expand(button, panel, definition.label, enabled);
  button.addEventListener("click", () => {
    expand(button, panel, definition.label, button.getAttribute("aria-expanded") !== "true");
    body.hidden = panel.hidden;
  });
  header.append(label, count, button);
  if (definition.description) panel.append(node("p", "category-description", definition.description));
  const notice = node("p", "category-inactive", "Not included in this draft. Settings below are read-only until enabled.");
  const enable = node("button", "secondary category-enable", `Enable ${definition.label}`);
  enable.type = "button";
  enable.addEventListener("click", () => { input.checked = true; change(definition.key, 1); });
  notice.hidden = enable.hidden = enabled;
  panel.append(notice, enable, body);
  body.hidden = panel.hidden;
  card.append(header, panel);
  return {card, body};
}

export function syncCategoryPanels(options, root = document) {
  root.querySelectorAll("[data-category-card]").forEach(card => {
    const key = card.dataset.categoryCard;
    const enabled = options[key] === 1;
    const button = card.querySelector("[data-category-expand]");
    const panel = card.querySelector(".category-panel");
    const body = card.querySelector(".category-settings");
    const open = enabled && card.dataset.enabled !== "true" || button.getAttribute("aria-expanded") === "true";
    card.dataset.enabled = String(enabled);
    body.disabled = !enabled;
    card.querySelector(".category-label span").textContent = key === "checks_story_milestones" && options.content_progression === 0
      ? "Combined story checks (all three chains)" : card.dataset.categoryLabel;
    card.querySelector(".category-inactive").hidden = enabled;
    card.querySelector(".category-enable").hidden = enabled;
    const label = card.querySelector(".category-label span").textContent;
    expand(button, panel, label, open);
    body.hidden = panel.hidden;
  });
}
