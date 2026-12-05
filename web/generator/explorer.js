import { $, showRoster, explainStaticControls } from "./ui.js";
import { explorerData } from "./explorer_data.js";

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
  const {metadata, result, context, draftError, options} = await explorerData(fetchPage);
  explainStaticControls(metadata);
  $("draft-status").textContent = draftError;
  $("draft-status").hidden = !draftError;
  $("draft-context").textContent = context;
  const render = () => showRoster(result, metadata, kind, options);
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
