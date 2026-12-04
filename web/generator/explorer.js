import { $, showRoster, explainStaticControls } from "./ui.js";
import { loadDraft } from "./draft_storage.js";
import { restoreOptions } from "./form_state.js";

export function explorerKind(path) {
  if (path === "/checks") return "checks";
  if (path === "/rewards") return "rewards";
  throw new Error("Unknown explorer page. Return to the seed workbench.");
}

export async function startExplorer(path, fetchPage = fetch) {
  const kind = explorerKind(path);
  const label = kind === "checks" ? "Check explorer" : "Reward explorer";
  $("roster").replaceChildren();
  $("roster-count").textContent = "Loading…";
  $("search-label").textContent = `Search ${kind}`;
  $("search").placeholder = `Search ${kind} by name, category or ${kind === "checks" ? "region" : "classification"}…`;
  $("detail-heading").textContent = kind === "checks" ? "Region / cost" : "Classification";
  document.title = `GAMMA · ${label}`;
  $("explorer-title").textContent = label;
  $("catalogue-heading").textContent = kind === "checks" ? "Enabled checks" : "Eligible rewards";
  document.querySelector(`a[href="/${kind}"]`).setAttribute("aria-current", "page");
  document.querySelector(`a[href="/${kind}"]`).classList.add("nav-active");
  const response = await fetchPage("/api/metadata");
  if (!response.ok) throw new Error("Planner could not load its catalogue.");
  const metadata = await response.json();
  explainStaticControls(metadata);
  const saved = loadDraft();
  $("draft-status").textContent = saved.error;
  $("draft-status").hidden = !saved.error;
  const options = restoreOptions(metadata.presets.standard, saved.draft?.options ?? {});
  $("draft-context").textContent = saved.draft ?
    `Current generator draft · ${saved.draft.name} · ${metadata.goals.find(row => row.value === Number(options.goal))?.label ?? "Custom goal"}` :
    "Standard preset · Open the seed workbench to configure your world.";
  const preview = await fetchPage("/api/preview", {method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({options, assumptions: saved.draft?.assumptions ?? {}})});
  const result = await preview.json();
  if (!preview.ok) throw new Error(result.error || "Configuration could not be previewed.");
  const render = () => showRoster(result, metadata, kind);
  $("search").addEventListener("input", render);
  render();
  $("connection").textContent = result.validation_error
    ? `Catalogue shown for an over-capacity draft: ${result.validation_error}`
    : "Showing this draft’s catalogue. Edit settings in the seed workbench.";
}

if (typeof window !== "undefined") startExplorer(window.location.pathname).catch(error => {
  $("connection").textContent = `Explorer unavailable: ${error.message}`;
  $("connection").className = "validation error";
  $("roster-count").textContent = "Unavailable";
});
