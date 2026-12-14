import {
  $,
  categoryOptions,
  loadoutOptions,
  showSummary,
  advancedOptions,
  syncAdvanced,
  showStepReport,
  explainStaticControls,
} from "./ui.js";
import { syncCategoryPanels } from "./category_cards.js";
import { parkCategorySettings, mountCategorySettings } from "./category_settings.js";
import { syncControlVisibility } from "./control_visibility.js";
import { loadDraft, saveDraft } from "./draft_storage.js";
import { redirectLegacyCalculator } from "./legacy_navigation.js";
import { noWeaponsNote, showStartingPermissions } from "./loadout_summary.js";
import { presetPreviewer, showPresetComparison } from "./preset_picker.js";
import { rewardControls, syncRewardControls } from "./reward_controls.js";
import { milestoneControls, milestoneGroups, profileMilestones } from "./milestone_controls.js";
import {
  DraftConfiguration,
  playMode,
  playerNameError,
  validSeed,
  restoreOptions,
} from "./form_state.js";

let metadata,
  assumptions,
  previewPreset,
  appliedPreset = "standard",
  timer,
  generating = false;
const form = new DraftConfiguration();

async function request(path, body) {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    const data = await response.json();
    throw new Error(data.error || `Request failed (${response.status})`);
  }
  return response;
}

function body() {
  return {
    options: form.options,
    assumptions,
    name: $("player").value,
    seed: $("seed").value,
  };
}

function enableActions() {
  const nameError = playerNameError($("player").value);
  const seedValid = validSeed($("seed").value);
  $("play-mode").disabled = generating;
  $("export").disabled = !form.canGenerate || nameError || generating;
  $("generate").disabled =
    !form.canGenerate || nameError || !seedValid || generating;
  if (form.result) {
    $("validation").className = form.result.validation_error ? "validation error" : "validation";
    $("validation").textContent = form.result.validation_error || (nameError
      ? nameError
      : !seedValid
        ? "Enter a seed from 0 to 18446744073709551615."
        : "Configuration valid. Ready to generate.");
  }
}

async function refresh(expected) {
  try {
    const response = await request("/api/preview", body());
    const data = await response.json();
    if (!form.accept(expected, data)) return;
    renderGear();
    $("connection").textContent =
      "Connected to your local Archipelago planner.";
    enableActions();
  } catch (error) {
    if (expected !== form.revision) return;
    form.result = null;
    if (error instanceof TypeError) {
      $("connection").textContent =
        "Local planner is unavailable. Restart it, then change a setting to retry.";
    }
    $("validation").className = "validation error";
    $("validation").textContent = error.message;
    syncRewardControls(metadata, form.options, null, error.message);
    enableActions();
  }
  showSummary(form.result, metadata, form.options);
}

function persistDraft() {
  const error = saveDraft({...body(), preset: appliedPreset, mode: $("play-mode").value});
  $("draft-status").textContent = error;
  $("draft-status").hidden = !error;
}

function schedule() {
  persistDraft();
  clearTimeout(timer);
  enableActions();
  $("validation").textContent = "Checking settings…";
  $("preset-status").textContent = "Custom configuration";
  const previous = form.history.at(-1);
  $("undo-settings").hidden = !previous;
  $("undo-settings").textContent = previous ? `Undo ${previous.label}` : "Undo";
  showSummary(null, metadata, form.options);
  const current = form.revision;
  timer = setTimeout(() => refresh(current), 150);
}

function changeOption(key, value) {
  if (milestoneGroups[key]) {
    const values = profileMilestones(metadata, key, value);
    if (values) {
      form.checkpoint(`${key === "kill_grind_profile" ? "kill" : "side-task"} profile`);
      form.edit(milestoneGroups[key][0], values);
    }
  }
  form.edit(key, value);
  for (const [profile, [list]] of Object.entries(milestoneGroups))
    if (key === list) form.edit(profile, 0);
  if (milestoneGroups[key] || ["kill_milestones", "side_task_milestones"].includes(key))
    milestoneControls(form.options, changeOption);
  if (["equipment_class_progression", "rewards_starting_gear_unlocks"].includes(key)) {
    loadoutOptions(metadata, form.options, changeOption);
  }
  renderGear();
  schedule();
}

function renderGear() {
  const classes = form.options.equipment_class_progression === 1;
  $("no-weapons-label").textContent = classes ? "No starting firearms (knife remains available)" : "No starting weapons (firearms and melee)";
  $("no-weapons-note").textContent = noWeaponsNote(form.options);
  showStartingPermissions(metadata, form.options);
  syncAdvanced(form.options);
  syncControlVisibility(form.options);
  syncRewardControls(metadata, form.options, form.result);
  syncCategoryPanels(form.options);
  document.querySelectorAll("#gear-options select").forEach((node) => {
    const key = node.dataset.option;
    const overridden =
      Boolean(form.options.no_starting_weapons) &&
      ["starting_firearms", "starting_melee"].includes(key);
    node.value = overridden
      ? Math.max(1, form.options[key])
      : form.options[key];
    node.disabled = overridden || (/^initial_.*_class$/.test(key) && form.options.rewards_starting_gear_unlocks !== 1);
  });
}

function loadPreset() {
  if (Object.keys(form.options).length) {
    form.checkpoint("preset change");
    form.history.at(-1).preset = appliedPreset;
  }
  appliedPreset = $("preset").value;
  form.selectPreset(metadata.presets[$("preset").value]);
  renderConfiguration();
  $("preset-status").textContent = "Preset configuration";
}

function renderConfiguration() {
  parkCategorySettings();
  const options = form.options;
  categoryOptions("check-options", metadata.checks, options, changeOption);
  rewardControls(metadata, options, changeOption);
  loadoutOptions(metadata, options, changeOption);
  advancedOptions(metadata, options, changeOption);
  mountCategorySettings(metadata, options, changeOption);
  renderGear();
  $("goal").value = options.goal;
  milestoneControls(options, changeOption);
  $("no-weapons").checked = options.no_starting_weapons === 1;
  $("unlock-travel").checked = options.zone_unlock_travel === 1;
  schedule();
}

function selectMode(value) {
  const output = playMode(value);
  $("play-mode").value = output.mode;
  $("generate").textContent = output.button;
  $("generate").title = output.setup;
  $("mode-description").textContent = output.description;
  $("mode-setup").textContent = output.setup;
  $("export").hidden = output.mode === "standalone";
  $("generation-status").textContent = "";
}

async function download(path) {
  const snapshot = structuredClone(body());
  const output = playMode($("play-mode").value);
  if (path.endsWith("generate")) snapshot.mode = output.mode;
  generating = true;
  enableActions();
  $("generation-status").textContent = path.endsWith("generate")
    ? "Generating with Archipelago… This can take up to three minutes. Keep this tab open."
    : "Preparing your player YAML…";
  try {
    const response = await request(path, snapshot);
    const blob = await response.blob();
    const filename =
      response.headers
        .get("Content-Disposition")
        ?.match(/filename="([^"]+)"/)?.[1] ?? "gamma-download.zip";
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = filename;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    $("generation-status").textContent =
      `Downloaded ${filename}. ${path.endsWith("generate") ? output.downloaded : "Add it to an Archipelago player-files folder to generate a session."}`;
  } catch (error) {
    $("generation-status").textContent = error.message;
  } finally {
    generating = false;
    enableActions();
  }
}

function bindControls() {
  $("play-mode").addEventListener("change", () => {
    selectMode($("play-mode").value);
    persistDraft();
  });
  $("undo-settings").addEventListener("click", () => {
    const previousPreset = form.history.at(-1)?.preset;
    if (form.undo()) {
      if (previousPreset) appliedPreset = previousPreset;
      renderConfiguration();
    }
  });
  $("preset").addEventListener("change", () => previewPreset($("preset").value));
  $("apply-preset").addEventListener("click", loadPreset);
  $("goal").addEventListener("change", () =>
    changeOption("goal", Number($("goal").value)),
  );
  $("no-weapons").addEventListener("change", () =>
    changeOption("no_starting_weapons", Number($("no-weapons").checked)),
  );
  $("unlock-travel").addEventListener("change", () =>
    changeOption("zone_unlock_travel", Number($("unlock-travel").checked)),
  );
  ["player", "seed"].forEach((id) =>
    $(id).addEventListener("input", () => {persistDraft(); enableActions();}),
  );
  $("random-seed").addEventListener("click", () => {
    $("seed").value = String(crypto.getRandomValues(new Uint32Array(1))[0]);
    persistDraft();
    enableActions();
  });
  $("export").addEventListener("click", () => download("/api/yaml"));
  $("step-file").addEventListener("change", async (event) => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 16 * 1024 * 1024) throw new Error("Report is too large (16 MiB limit).");
      showStepReport(JSON.parse(await file.text()));
      $("step-status").textContent = "Actual seed analysis loaded locally. This does not start a session.";
    } catch (error) { $("step-status").textContent = error.message; }
  });
  $("generate").addEventListener("click", () => download("/api/generate"));
  const tabs = [...document.querySelectorAll("[data-tab]")];
  tabs.forEach((button, index) => {
    button.addEventListener("click", () => {
      tabs.forEach((tab) => {
        const selected = tab === button;
        tab.setAttribute("aria-selected", String(selected));
        tab.tabIndex = selected ? 0 : -1;
        $(`${tab.dataset.tab}-pane`).hidden = !selected;
      });
    });
    button.addEventListener("keydown", (event) => {
      if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key))
        return;
      event.preventDefault();
      const next =
        event.key === "Home"
          ? 0
          : event.key === "End"
            ? tabs.length - 1
            : (index + (event.key === "ArrowRight" ? 1 : -1) + tabs.length) %
              tabs.length;
      tabs[next].click();
      tabs[next].focus();
    });
    button.tabIndex = index === 0 ? 0 : -1;
  });
}

async function start() {
  try {
    const response = await fetch("/api/metadata");
    if (!response.ok) throw new Error("Planner could not load its catalogue.");
    metadata = await response.json();
    explainStaticControls(metadata);
    Object.keys(metadata.presets).forEach((name) =>
      $("preset").add(
        new Option(
          name.replaceAll("_", " ").replace(/\b\w/g, (c) => c.toUpperCase()),
          name,
        ),
      ),
    );
    $("preset").value = "standard";
    metadata.goals.forEach((row) =>
      $("goal").add(new Option(row.label, row.value)),
    );
    const saved = loadDraft();
    assumptions = {...Object.fromEntries(
      Object.entries(metadata.assumptions).map(([key, value]) => [
        key,
        value.default,
      ]),
    ), ...saved.draft?.assumptions};
    showPresetComparison(metadata);
    previewPreset = presetPreviewer(metadata, async options =>
      (await request("/api/preview", {options, assumptions})).json());
    selectMode(saved.draft?.mode);
    bindControls();
    if (saved.draft) {
      const draft = saved.draft;
      $("preset").value = metadata.presets[draft.preset] ? draft.preset : "standard";
      appliedPreset = $("preset").value;
      $("player").value = draft.name;
      $("seed").value = draft.seed;
      form.selectPreset(restoreOptions(metadata.presets.standard, draft.options));
      renderConfiguration();
      $("preset-status").textContent = "Restored configuration";
    } else loadPreset();
    previewPreset($("preset").value);
    if (saved.error) {
      $("draft-status").textContent = saved.error;
      $("draft-status").hidden = false;
    }
  } catch (error) {
    $("connection").textContent =
      `Could not connect: ${error.message} Start tools/run_generator_web.py and open its local address.`;
  }
}

if (!redirectLegacyCalculator(window)) start();
