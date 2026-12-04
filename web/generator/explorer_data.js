import { loadDraft } from "./draft_storage.js";
import { restoreOptions } from "./form_state.js";

export async function explorerData(fetchPage = fetch) {
  const response = await fetchPage("/api/metadata");
  if (!response.ok) throw new Error("Planner could not load its catalogue.");
  const metadata = await response.json();
  const saved = loadDraft();
  const options = restoreOptions(metadata.presets.standard, saved.draft?.options ?? {});
  const preview = await fetchPage("/api/preview", {method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({options, assumptions: saved.draft?.assumptions ?? {}})});
  const result = await preview.json();
  if (!preview.ok) throw new Error(result.error || "Configuration could not be previewed.");
  const context = saved.draft ?
    `Current generator draft · ${saved.draft.name} · ${metadata.goals.find(row => row.value === Number(options.goal))?.label ?? "Custom goal"}` :
    "Standard preset · Open the seed workbench to configure your world.";
  return {metadata, result, context, draftError: saved.error, draft: saved.draft, options};
}
