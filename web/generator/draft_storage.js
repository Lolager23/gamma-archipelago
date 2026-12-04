const key = "gamma-ap-generator-draft-v1";
const limit = 65536;
const object = value => value !== null && typeof value === "object" && !Array.isArray(value);

function valid(value) {
  return object(value) && value.version === 1 && object(value.options) &&
    object(value.assumptions) && Number.isInteger(value.options.goal) &&
    ["kill_milestones", "side_task_milestones", "discovery_exclusions"].every(field => Array.isArray(value.options[field])) &&
    ["name", "seed", "preset"].every(field => typeof value[field] === "string");
}

function storageError(error) {
  if (!["SecurityError", "QuotaExceededError"].includes(error.name)) throw error;
  return "Browser draft storage is unavailable. Explorer pages may use the Standard preset instead of your edits.";
}

export function loadDraft(storage) {
  try {
    const text = (storage ?? window.sessionStorage).getItem(key);
    if (text === null) return {draft: null, error: ""};
    if (text.length > limit) return {draft: null, error: "Saved draft is too large. Using the Standard preset."};
    const draft = JSON.parse(text);
    return valid(draft) ? {draft, error: ""} :
      {draft: null, error: "Saved draft has an unsupported format. Using the Standard preset."};
  } catch (error) {
    return {draft: null, error: error instanceof SyntaxError ?
      "Saved draft could not be read. Using the Standard preset." : storageError(error)};
  }
}

export function saveDraft(draft, storage) {
  const text = JSON.stringify({version: 1, ...draft});
  if (text.length > limit) return "Draft is too large to preserve between pages. Reduce the configuration before navigating.";
  try {
    (storage ?? window.sessionStorage).setItem(key, text);
    return "";
  } catch (error) {
    return storageError(error);
  }
}
