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
  const header = node("div", "category-card-header");
  const label = node("label", "category-label");
  label.title = definition.description ?? "";
  const input = node("input");
  input.type = "checkbox";
  input.dataset.option = definition.key;
  input.checked = enabled;
  input.addEventListener("change", () => change(definition.key, Number(input.checked)));
  label.append(input, node("span", "", definition.label));
  const count = node("span", "category-count", String(definition.count));
  count.dataset.count = definition.key;
  count.title = kind === "reward" ? "Eligible reward types; copies are configured below." : "Candidate checks in this category.";
  const button = node("button", "category-expand");
  button.type = "button";
  button.dataset.categoryExpand = definition.key;
  button.disabled = !enabled;
  const body = node("div", "category-settings");
  body.id = `settings-${definition.key}`;
  button.setAttribute("aria-controls", body.id);
  expand(button, body, definition.label, enabled);
  button.addEventListener("click", () => expand(button, body, definition.label,
    button.getAttribute("aria-expanded") !== "true"));
  header.append(label, count, button);
  if (definition.description) body.append(node("p", "category-description", definition.description));
  card.append(header, body);
  return {card, body};
}

export function syncCategoryPanels(options, root = document) {
  root.querySelectorAll("[data-category-card]").forEach(card => {
    const key = card.dataset.categoryCard;
    const enabled = options[key] === 1;
    const button = card.querySelector("[data-category-expand]");
    const body = card.querySelector(".category-settings");
    const open = enabled && (button.disabled || button.getAttribute("aria-expanded") === "true");
    button.disabled = !enabled;
    const label = card.querySelector(".category-label span").textContent;
    expand(button, body, label, open);
  });
}
