import test from "node:test";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { categoryCard, syncCategoryPanels } from "../../web/generator/category_cards.js";
import { noWeaponsNote, startingPermissions, showStartingPermissions } from "../../web/generator/loadout_summary.js";
import { presetFacts, presetPreviewer, showPresetComparison } from "../../web/generator/preset_picker.js";
import { rewardExplanation, rewardDetails } from "../../web/generator/reward_details.js";
import { showBudget } from "../../web/generator/budget_view.js";
import { parkCategorySettings, mountCategorySettings } from "../../web/generator/category_settings.js";
import { loadDraft, saveDraft } from "../../web/generator/draft_storage.js";
import { explorerKind, startExplorer } from "../../web/generator/explorer.js";
import { checkFacets, checkPage, matchingChecks, checkReferences, checkSummary, unlockLabel } from "../../web/generator/check_model.js";
import { checkCard } from "../../web/generator/check_cards.js";
import { startCheckExplorer } from "../../web/generator/check_explorer.js";
import { startPlaytime } from "../../web/generator/playtime.js";
import { advancedOptions, syncAdvanced, showSummary, showStepReport, loadoutOptions, bindDiscoverySelection, explainStaticControls } from "../../web/generator/ui.js";
import { configurationOwner, configurationVisible, discoveryEnabled, mergeDiscoveryExclusions, syncControlVisibility } from "../../web/generator/control_visibility.js";
import { rewardControls, syncRewardControls } from "../../web/generator/reward_controls.js";
import {
  DraftConfiguration,
  playMode,
  playerNameError,
  validSeed,
  rewardQuantityState,
  skillRewardWarning,
  categoryCount,
  categoryBadge,
  restoreOptions,
} from "../../web/generator/form_state.js";
import { orderedMilestones, profileMilestones, milestoneControls } from "../../web/generator/milestone_controls.js";
import { sortedDiscoveries, artefactTier, discoverySelector, questSelector } from "../../web/generator/discovery_controls.js";

const logicContext={regions:{cordon:{name:"Cordon",requirements:[],adjacent:["rostok"]},
  rostok:{name:"Rostok",requirements:[{text:"Requires Zone Key: Rostok.",items:["Zone Key: Rostok"],regions:[]}],adjacent:["cordon"]}},
  sources:{mutant:[{name:"Boar",regions:["cordon"]}]},events:{"Zone Key: Rostok":[{text:"Event guide fixture.",items:[],regions:[]}]}};
const logicCheck=(name="Kill 10",filler=false)=>({name,category:"checks_kill_milestones",logic_details:{
  requirements:[{text:"Expert Tools and ANY source region.",items:["Progressive Tools"],regions:["rostok"]}],
  placement:{filler_only:filler,reasons:filler?["Rare tail reserved for filler."]:[],blocked_items:["Workshop Access: Crafting"],restrictions:["Opening rewards excluded."]},
  detection:"Receive native kill credit.",source_group:""}});
const logicMetadata={checks:[{key:"checks_kill_milestones",label:"Kill totals"}],presets:{standard:{goal:0}},goals:[]};

test("check explorer searches requirements and travel keys, combines facets and sorts numeric thresholds",()=>{
  const result={checks:[logicCheck("Kill 100",true),logicCheck("Kill 25"),logicCheck()],logic_context:logicContext};
  assert.deepEqual(matchingChecks(result,logicMetadata).map(row=>row.name),["Kill 10","Kill 25","Kill 100"]);
  assert.equal(matchingChecks(result,logicMetadata,{search:"zone KEY: ROSTOK"}).length,3);
  assert.equal(matchingChecks(result,logicMetadata,{unlock:"Zone Key: Rostok",region:"rostok",policy:"filler"}).length,1);
  assert.equal(matchingChecks(result,logicMetadata,{policy:"progression"}).length,2);
  for (const filters of [{region:"cordon"},{category:"checks_maps"},{unlock:"PDA"},{search:"no match"}])
    assert.equal(matchingChecks(result,logicMetadata,filters).length,0);
  const facets=checkFacets(result,logicMetadata);
  assert.deepEqual(facets.unlocks,["Progressive Tools","Zone Key: Rostok"]);
  assert.deepEqual(facets.regions,[{key:"rostok",label:"Rostok"}]);
  assert.deepEqual(checkReferences(result.checks[0],logicContext).items,facets.unlocks);
  assert.deepEqual(checkPage(result.checks,999,2),{rows:[result.checks[2]],current:1,pages:2});
  assert.deepEqual(checkPage([],9),{rows:[],current:0,pages:1});
  assert.equal(checkPage(result.checks,-1).current,0);
});

test("summaries expose local key gates and reference traversal follows bounded story dependencies",()=>{
  const row=logicCheck();row.level="rostok";
  assert.match(checkSummary(row,logicContext),/^Requires Zone Key: Rostok/);
  row.logic_details.requirements=[];row.level="Menu";
  assert.match(checkSummary(row,logicContext),/No additional activity permission/);
  const context=structuredClone(logicContext);
  context.events["Zone Key: Rostok"]=[{text:"Calibrate.",items:["Psi helmet"],regions:["cordon"]}];
  context.events["Psi helmet"]=[{text:"Cycle fixture.",items:["Zone Key: Rostok"],regions:["rostok"]}];
  const refs=checkReferences(logicCheck(),context);
  assert.deepEqual(refs.items,["Progressive Tools","Zone Key: Rostok","Psi helmet"]);
  assert.deepEqual(refs.regions,["rostok","cordon"]);
  assert.equal(refs.travel.length,3);
  assert.equal(unlockLabel("Faction Goodwill: army",{discovery_types:[{token:"faction:army",name:"Military"}]}),"Faction Goodwill: Military");
  assert.equal(unlockLabel("Progressive Tools",{}),"Progressive Tools");
});

test("check cards render logic and native completion separately and treat all catalogue strings as text",()=>{
  const oldDocument=globalThis.document;const doc=rewardDocument();globalThis.document=doc;
  const content=node=>[node.textContent??"",...node.children.map(content)].join(" ");
  try {
    const row=logicCheck("<img src=x onerror=bad()>",true);row.logic_details.source_group="mutant";
    const card=checkCard(row,logicMetadata,logicContext),text=content(card);
    assert.equal(card.tag,"details");assert.match(text,/AP placement access/);
    assert.match(text,/What completes it in GAMMA/);assert.match(text,/Rare tail/);
    assert.match(text,/Zone Key: Rostok/);assert.match(text,/Boar/);
    assert.equal(card.children[0].children[0].children[1].textContent,row.name);
    assert.match(content(checkCard(logicCheck(),logicMetadata,logicContext)),/Progression and useful rewards are permitted/);
    const unrestricted=logicCheck();unrestricted.logic_details.requirements=[];
    unrestricted.logic_details.placement={filler_only:false,reasons:[],restrictions:[],blocked_items:[]};
    assert.match(content(checkCard(unrestricted,logicMetadata,logicContext)),/No extra activity prerequisite/);
  } finally {globalThis.document=oldDocument;}
});

test("check page uses saved draft, filters and pagination without mutating settings or generating a seed",async()=>{
  const oldDocument=globalThis.document,oldWindow=globalThis.window,oldOption=globalThis.Option;
  const doc=rewardDocument();globalThis.document=doc;
  const storage=draftStorage();saveDraft(navigationDraft,storage);globalThis.window={sessionStorage:storage};
  const html=readFileSync(new URL("../../web/generator/checks.html",import.meta.url),"utf8");
  for (const match of html.matchAll(/\bid="([^"]+)"/g)) {
    const element=doc.createElement("div");element.id=match[1];element.value="";
    element.scrollIntoView=()=>{};doc.root.append(element);
  }
  globalThis.Option=class {constructor(text,value){const row=doc.createElement("option");row.textContent=text;row.value=value;return row;}};
  const result={checks:Array.from({length:21},(_,i)=>logicCheck(`Kill ${i+1}`,i===20)),logic_context:logicContext,validation_error:"Over capacity"};
  const calls=[];
  try {
    await startCheckExplorer(async(url,request)=>{calls.push([url,request]);return {ok:true,json:async()=>url==="/api/metadata"?logicMetadata:result};});
    const get=id=>doc.getElementById(id);
    assert.equal(get("check-list").children.length,20);assert.equal(get("filler-total").textContent,1);
    assert.equal(get("next-page").disabled,false);
    get("next-page").listeners.click();assert.equal(get("check-list").children.length,1);
    get("previous-page").listeners.click();assert.equal(get("check-list").children.length,20);
    get("filter-policy").value="filler";get("filter-policy").listeners.change();
    assert.equal(get("check-list").children.length,1);assert.equal(get("next-page").disabled,true);
    get("search").value="nonsense";get("search").listeners.input();assert.equal(get("empty-results").hidden,false);
    get("reset-filters").listeners.click();assert.equal(get("check-list").children.length,20);
    assert.equal(get("empty-results").hidden,true);assert.match(get("connection").textContent,/Budget warning/);
    assert.deepEqual(JSON.parse(calls[1][1].body).options,navigationDraft.options);
    assert.deepEqual(calls.map(row=>row[0]),["/api/metadata","/api/preview"]);
    assert.deepEqual(loadDraft(storage).draft,{version:1,...navigationDraft});
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;globalThis.Option=oldOption;}
});

test("canonical no-weapons previews never make temporary omissions permanent", () => {
  const form = new DraftConfiguration();
  form.selectPreset({
    starting_firearms: 0,
    starting_melee: 2,
    no_starting_weapons: 0,
  });
  form.edit("no_starting_weapons", 1);
  form.accept(form.revision, {
    configuration: {
      starting_firearms: 1,
      starting_melee: 2,
      no_starting_weapons: 1,
    },
  });
  assert.equal(form.options.starting_firearms, 0);
  form.edit("no_starting_weapons", 0);
  assert.equal(form.result, null);
  assert.equal(form.options.starting_firearms, 0);
  assert.equal(form.options.starting_melee, 2);
});

test("late previews cannot re-enable generation for an obsolete draft", () => {
  const form = new DraftConfiguration();
  form.selectPreset({ checks_maps: 1 });
  const old = form.revision;
  form.edit("checks_maps", 0);
  assert.equal(form.accept(old, { network_checks: 33 }), false);
  assert.equal(form.result, null);
  assert.equal(form.accept(form.revision, { network_checks: 0 }), true);
  form.invalidate();
  assert.equal(form.result, null);
});

test("presets and milestone arrays are copied instead of changing the source preset", () => {
  const preset = { checks_maps: 1, kill_milestones: [10, 25] };
  const form = new DraftConfiguration();
  form.selectPreset(preset);
  form.options.kill_milestones.push(50);
  form.edit("checks_maps", 0);
  assert.deepEqual(preset, { checks_maps: 1, kill_milestones: [10, 25] });
});

test("bulk preset and profile changes can restore all overwritten choices and invalidate stale previews", () => {
  const form = new DraftConfiguration();
  assert.equal(form.undo(), false);
  form.selectPreset({kill_milestones:[7,31],medical_packages:12});
  form.checkpoint("preset change");
  form.selectPreset({kill_milestones:[10,25],medical_packages:4});
  const obsolete = form.revision;
  assert.equal(form.undo(), true);
  assert.deepEqual(form.options,{kill_milestones:[7,31],medical_packages:12});
  assert.equal(form.accept(obsolete,{validation_error:""}),false);
  assert.equal(form.canGenerate,false);
  form.accept(form.revision,{validation_error:"Too many rewards",network_checks:175});
  assert.equal(form.canGenerate,false);
  form.accept(form.revision,{validation_error:"",network_checks:175});
  assert.equal(form.canGenerate,true);
  for(let i=0;i<30;i++) form.checkpoint(`change ${i}`);
  assert.equal(form.history.length,20);
});

test("old browser drafts inherit the old shared values while explicit independent values remain", () => {
  const defaults={weapon_check_condition:65,armour_check_condition:65,kill_grind_profile:0,side_task_grind_profile:0};
  assert.deepEqual(restoreOptions(defaults,{equipment_check_condition:70,grind_profile:2}),
    {...defaults,equipment_check_condition:70,grind_profile:2,weapon_check_condition:70,
      armour_check_condition:70,kill_grind_profile:2,side_task_grind_profile:2});
  assert.equal(restoreOptions(defaults,{weapon_check_condition:0,equipment_check_condition:90}).weapon_check_condition,0);
  assert.deepEqual(restoreOptions(defaults,{}),defaults);
});

test("excluding every quest type shows zero enabled checks instead of the full candidate count", () => {
  const definition={key:"checks_quest_types",count:12};
  const options={checks_quest_types:1,quest_type_exclusions:Array.from({length:12},(_,i)=>String(i))};
  assert.equal(categoryCount(definition,{},options,null),null);
  assert.equal(categoryCount(definition,{},options,{check_counts:{},reward_counts:{}}),0);
});

test("independent milestone profiles and editable rows add, sort, merge duplicates and remove checks", () => {
  assert.deepEqual(orderedMilestones([50,5,25,5]),[5,25,50]);
  const metadata={grind_profiles:[{value:0,kills:[],tasks:[]},{value:1,kills:[5,15,30],tasks:[1,3,6]}]};
  assert.deepEqual(profileMilestones(metadata,"kill_grind_profile",1),[5,15,30]);
  assert.deepEqual(profileMilestones(metadata,"side_task_grind_profile",1),[1,3,6]);
  assert.equal(profileMilestones(metadata,"kill_grind_profile",0),null);
  assert.equal(profileMilestones(metadata,"kill_grind_profile",4),null);
  const previous=globalThis.document;
  const doc=rewardDocument();globalThis.document=doc;
  for(const id of ["kill-milestones","task-milestones"]) {const node=doc.createElement("div");node.id=id;doc.root.append(node);}
  const options={kill_milestones:[10,25],side_task_milestones:[3]};
  const edits=[];
  try {
    milestoneControls(options,(key,value)=>{options[key]=value;edits.push([key,value]);milestoneControls(options,()=>{});});
    const kills=doc.getElementById("kill-milestones");
    const input=kills.children[0].children[0].children[0];
    input.value="30";input.listeners.change();
    assert.deepEqual(edits[0],["kill_milestones",[25,30]]);
    assert.deepEqual(options.side_task_milestones,[3]);
    assert.equal(doc.getElementById("task-milestones").children[0].children[0].children[1].disabled,true);
    milestoneControls(options,(key,value)=>edits.push([key,value]));
    kills.children[1].listeners.click();
    assert.deepEqual(edits.at(-1),["kill_milestones",[25,30,31]]);
    kills.children[0].children[0].children[1].listeners.click();
    assert.deepEqual(edits.at(-1),["kill_milestones",[30]]);
    const current=kills.children[0].children[0].children[0];
    current.value="0";current.listeners.change();
    assert.equal(current.value,25);
    assert.match(current.validityMessage,/1 to 10000/);
  } finally {globalThis.document=previous;}
});

test("artefact sorting groups true tiers, follows recipe chains and labels rarity as a proxy", () => {
  const rows=[
    {token:"artefact:advanced",name:"A advanced",tier:3,upgrade_from:["basic"],spawn_weight:1},
    {token:"artefact:basic",name:"Z basic",tier:1,upgrade_from:[],spawn_weight:5},
    {token:"artefact:junk",name:"Junk",tier:0,spawn_weight:20},
    {token:"artefact:special",name:"Special",tier:null,spawn_weight:0},
  ];
  assert.deepEqual(sortedDiscoveries(rows).map(row=>row.tier),[0,1,3,null]);
  assert.deepEqual(sortedDiscoveries(rows,"chain").slice(-2).map(row=>row.name),["Z basic","A advanced"]);
  assert.equal(sortedDiscoveries(rows,"rarity")[0].name,"Special");
  assert.equal(sortedDiscoveries(rows,"name")[0].name,"A advanced");
  assert.equal(artefactTier(rows[3]),"Special / quest");
  const previous=globalThis.document, previousOption=globalThis.Option;
  const doc=rewardDocument();globalThis.document=doc;
  globalThis.Option=class {constructor(text,value){Object.assign(this,doc.createElement("option"));this.text=text;this.value=value;}};
  try {
    const options={discovery_exclusions:["artefact:basic"],quest_type_exclusions:["investigation"]};
    const metadata={discovery_types:rows.map(row=>({...row,group:"artefact"})),quest_types:[{key:"investigation",label:"Investigation"}]};
    const edits=[];
    const root=discoverySelector("artefact",metadata,options,(...edit)=>edits.push(edit));
    const select=root.children.find(node=>node.multiple);
    assert.equal(select.children[0].label,"Tier 0");
    assert.equal(select.options[1].text,"Tier 1 · Z basic");
    assert.equal(select.options[1].selected,true);
    const sort=root.children[0].children[0]; sort.value="rarity";sort.listeners.change();
    assert.equal(select.options[0].value,"artefact:special");
    assert.match(select.options[0].title,/not an encounter probability/);
    assert.equal(select.options.find(row=>row.value==="artefact:basic").selected,true);
    const quest=questSelector(metadata,options,(...edit)=>edits.push(edit));
    const picker=quest.children[0]; assert.equal(picker.options[0].selected,true);
    picker.options[0].selected=false;picker.listeners.change();
    assert.deepEqual(edits.at(-1),["quest_type_exclusions",[]]);
  } finally {globalThis.document=previous;globalThis.Option=previousOption;}
});

test("name rules catch blank, injection, reserved and overlong names before download", () => {
  for (const value of [
    "",
    " ",
    "Archipelago",
    "archipelago",
    " Archipelago ",
    "../name",
    "a".repeat(17),
    "name\nfield",
  ]) {
    assert.notEqual(playerNameError(value), "", value);
  }
  for (const value of ["Owen-AP_1", " Owen ", "a".repeat(16)])
    assert.equal(playerNameError(value), "");
});

test("seed validation handles zero and both sides of the 64-bit boundary without precision loss", () => {
  for (const value of ["0", "000", "18446744073709551615"])
    assert.equal(validSeed(value), true);
  for (const value of [
    "",
    "-1",
    "1.5",
    "１２",
    "1;calc",
    "18446744073709551616",
    "0".repeat(21),
  ])
    assert.equal(validSeed(value), false);
});

test("quota exclusions and custom thresholds remain draft choices when profiles resolve previews", () => {
  const preset={discovery_exclusions:["mutant:dog"],kill_milestones:[10,25],grind_profile:0};
  const form=new DraftConfiguration();
  form.selectPreset(preset);
  form.options.discovery_exclusions.push("faction:stalker");
  form.edit("grind_profile",1);
  assert.equal(form.accept(form.revision,{configuration:{kill_milestones:[5,15,30]}}),true);
  assert.deepEqual(form.options.kill_milestones,[10,25]);
  assert.deepEqual(preset.discovery_exclusions,["mutant:dog"]);
  form.edit("grind_profile",0);
  assert.deepEqual(form.options.kill_milestones,[10,25]);
});

test("advanced controls have labels, bounded values and preserve editable quota state", () => {
  const oldDocument = globalThis.document;
  const oldOption = globalThis.Option;
  const nodes = new Map();
  const makeNode = () => ({
    dataset: {}, attributes: {}, listeners: {}, children: [],
    append(...children) { this.children.push(...children); },
    add(child) { this.children.push(child); },
    replaceChildren(...children) { this.children = children; },
    setAttribute(key, value) { this.attributes[key] = value; },
    addEventListener(key, value) { this.listeners[key] = value; },
  });
  for (const id of ["advanced-options", "discovery-exclusions", "kill-milestones", "task-milestones"])
    nodes.set(id, makeNode());
  globalThis.document = {
    createElement: makeNode,
    getElementById: (id) => nodes.get(id),
    querySelectorAll: () => nodes.get("advanced-options").children.map((row) => row.children[0]),
  };
  globalThis.Option = class { constructor(text, value) { this.text = text; this.value = value; } };
  try {
    const options = {mutant_discovery_mode: 0, mutant_discovery_count: 15,
      grind_profile: 1, discovery_exclusions: ["mutant:dog"]};
    const edits = [];
    advancedOptions({advanced: [
      {key: "mutant_discovery_mode", label: "Mutant discovery mode", choices: ["Per type", "First N"]},
      {key: "mutant_discovery_count", label: "Mutant discovery count", maximum: 25},
      {key: "initial_firearm_class", label: "Inactive class selector", maximum: 4},
      {key: "shared_faction_goodwill", label: "Goodwill reward recipients",
        choices: ["Separate factions", "Allied factions"], choice_values: [0, 2]},
    ], discovery_types: [{token: "mutant:dog"}]}, options, (...edit) => edits.push(edit));
    const [mode, count, initial, goodwill] = document.querySelectorAll("[data-advanced]");
    assert.equal(document.querySelectorAll("[data-advanced]").length, 4);
    assert.equal(initial.dataset.option,"initial_firearm_class");
    assert.deepEqual(goodwill.children.map(row => row.value), [0, 2]);
    goodwill.value = "2"; goodwill.listeners.change();
    assert.equal(mode.attributes["aria-label"], "Mutant discovery mode");
    assert.equal(count.attributes["aria-label"], "Mutant discovery count");
    assert.equal(count.max, 25);
    syncAdvanced(options);
    assert.equal(count.disabled, true);
    assert.notEqual(nodes.get("task-milestones").disabled, true);
    syncAdvanced({...options, mutant_discovery_mode: 1, grind_profile: 0});
    assert.equal(count.disabled, false);
    assert.equal(count.value, 15);
    assert.notEqual(nodes.get("task-milestones").disabled, true);
    count.value = "12"; count.listeners.change();
    count.value = ""; count.listeners.change();
    assert.deepEqual(edits, [["shared_faction_goodwill", 2], ["mutant_discovery_count", 12], ["mutant_discovery_count", null]]);

  } finally {
    globalThis.document = oldDocument;
    globalThis.Option = oldOption;
  }
});

test("class loadout keeps ordinary starting choices separate from tier controls", () => {
  const previous = globalThis.document, oldOption = globalThis.Option;
  const nodes = new Map();
  const makeNode = () => ({dataset:{},children:[],listeners:{},
    append(...children) {this.children.push(...children);},
    add(child) {this.children.push(child);},
    replaceChildren(...children) {this.children=children;},
    addEventListener(key,fn) {this.listeners[key]=fn;}});
  for (const id of ["gear-options","quantity-options"]) nodes.set(id,makeNode());
  globalThis.document = {getElementById:(id)=>nodes.get(id),createElement:makeNode};
  globalThis.Option = class {constructor(text,value) {this.text=text;this.value=value;}};
  try {
    const metadata={gear:["starting_pda","starting_firearms","starting_melee","starting_tools"],quantities:[],
      advanced:[{key:"initial_firearm_class",label:"Initial firearm class",choices:["None","A","B","C","D"]}]};
    const edits=[];
    loadoutOptions(metadata,{equipment_class_progression:1,rewards_starting_gear_unlocks:1,
      starting_pda:2,initial_firearm_class:1},(...edit)=>edits.push(edit));
    const controls=nodes.get("gear-options").children.flatMap(row=>row.children);
    assert.deepEqual(controls.map(node=>node.dataset.option),["starting_pda"]);
    controls[0].value="1"; controls[0].listeners.change();
    assert.deepEqual(edits,[["starting_pda",1]]);
    loadoutOptions(metadata,{equipment_class_progression:0},()=>{});
    assert.equal(nodes.get("gear-options").children.length,4);
    loadoutOptions(metadata,{equipment_class_progression:1,rewards_starting_gear_unlocks:0},()=>{});
    assert.equal(nodes.get("gear-options").children.flatMap(row=>row.children).some(node=>node.dataset.option==="initial_firearm_class"),false);
  } finally {globalThis.document=previous;globalThis.Option=oldOption;}
});

const usabilityMetadata = {
  checks:[{key:"checks_maps",label:"Map arrivals"}],
  rewards:[{key:"rewards_zone_keys",label:"Zone keys"}],
  goals:[{value:2,label:"Disable Brain Scorcher"}],
  gear:["starting_firearms","starting_outfit","starting_helmet","starting_backpack","starting_pda"],
  advanced:[{key:"initial_firearm_class",choices:["None","Class A","Class B","Class C","Class D"]},
    {key:"initial_outfit_class",choices:["None","Novice","Light"]},
    {key:"initial_helmet_class",choices:["None","Novice / Light"]},
    {key:"initial_backpack_class",choices:["None","Basic"]}],
  presets:{standard:{goal:2,checks_maps:1,rewards_zone_keys:1,checks_side_task_milestones:1,side_task_milestones:[5,10,20]},
    explorer:{goal:2,checks_maps:1,rewards_zone_keys:0,checks_side_task_milestones:0}},
};

const treeText = node => [node.textContent ?? "", ...(node.children ?? []).map(treeText)].join(" ");

test("loadout summary shows effective tiers, normal acquisition and only active weapon overrides",()=>{
  const options={equipment_class_progression:1,rewards_starting_gear_unlocks:1,
    initial_firearm_class:1,initial_outfit_class:1,initial_helmet_class:1,initial_backpack_class:1,
    starting_pda:2,no_starting_weapons:0};
  assert.match(startingPermissions(usabilityMetadata,options)[0][1],/Class A/);
  assert.match(startingPermissions(usabilityMetadata,options).find(([label])=>label==="PDA")[1],/AP permission required/);
  assert.match(startingPermissions(usabilityMetadata,options).find(([label])=>label==="Knife")[1],/always allowed/);
  assert.match(startingPermissions(usabilityMetadata,{...options,content_progression:1,tool_use_permissions:1}).at(-1)[1],/free kit.*repair supplies remain usable/);
  assert.doesNotMatch(noWeaponsNote(options),/overridden|removed/);
  assert.match(noWeaponsNote({...options,no_starting_weapons:1}),/permission is unchanged/);
  assert.match(noWeaponsNote({...options,equipment_class_progression:0,no_starting_weapons:1}),/firearms and melee items are removed/);
  assert.match(startingPermissions(usabilityMetadata,{...options,equipment_class_progression:0,
    no_starting_weapons:1,starting_firearms:0})[0][1],/Absent at start/);
  assert.match(startingPermissions(usabilityMetadata,{...options,rewards_starting_gear_unlocks:0})[0][1],/normal gear policy/);
  assert.match(startingPermissions(usabilityMetadata,{...options,initial_firearm_class:0})[0][1],/No use permission/);
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  try {
    const root=doc.createElement("dl");root.id="starting-permissions";doc.root.append(root);
    showStartingPermissions(usabilityMetadata,options);
    assert.match(treeText(root),/Class A.*Novice.*Basic.*AP permission required/);
  } finally {globalThis.document=previous;}
});

test("preset comparison and candidate estimates leave the draft untouched and ignore stale responses",async()=>{
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  for(const id of ["preset-description","preset-comparison"]) {const node=doc.createElement("div");node.id=id;doc.root.append(node);}
  const pending=[];const form=new DraftConfiguration();form.selectPreset({goal:2,medical_packages:9});
  const before=structuredClone(form.options),catalogue=structuredClone(usabilityMetadata);
  try {
    showPresetComparison(usabilityMetadata);
    assert.match(treeText(doc.getElementById("preset-comparison")),/AP access locks.*Zone keys.*5, 10, 20/);
    assert.equal(presetFacts(usabilityMetadata,"explorer").tasks,"Off");
    const preview=presetPreviewer(usabilityMetadata,options=>new Promise((resolve,reject)=>pending.push({resolve,reject,options})));
    const first=preview("standard"),second=preview("explorer");
    pending[1].resolve({network_checks:51,estimates:{goal_hours:[4,11]}});await second;
    pending[0].resolve({network_checks:88,estimates:{goal_hours:[12,33]}});await first;
    const text=treeText(doc.getElementById("preset-description"));
    assert.match(text,/51 checks.*4–11 h/);assert.doesNotMatch(text,/88 checks/);
    assert.deepEqual(form.options,before);assert.deepEqual(usabilityMetadata,catalogue);
    const failed=preview("standard");pending[2].reject(new Error("Planner offline"));await failed;
    assert.match(treeText(doc.getElementById("preset-description")),/Planner offline.*draft is unchanged/);
  } finally {globalThis.document=previous;}
});

test("reward details use catalogue contents and resolved reserved copies rather than category counts",()=>{
  const catalogue=JSON.parse(readFileSync(new URL("../../src/gamma_archipelago/catalog.json",import.meta.url),"utf8"));
  const row=catalogue.items.find(row=>row.name==="Medical Supply Package");
  const result={rewards:catalogue.items,pool_budget:{required_progression:{},guaranteed_useful:{[row.name]:4}},filler_choices:[{name:row.name}]};
  const text=rewardExplanation(row,result,{},usabilityMetadata).join(" ");
  assert.match(text,/0 required \+ 4 extra = 4 copies/);
  assert.match(text,/2 × Army Medkit.*1 × Scientific Medkit.*2 × Bandage/);
  assert.match(text,/physical items to your inventory/);assert.match(text,/Additional copies.*not guaranteed/);
  assert.match(rewardExplanation({...row,name:"Unused package"},result,{},usabilityMetadata)[0],/= 0 copies/);
  const skill=catalogue.items.find(row=>row.name==="Skill Levels: All Skills");
  assert.match(rewardExplanation(skill,result,{skill_reward_levels:5},usabilityMetadata).join(" "),/\+5 levels.*together.*caps at 30/);
});

test("reward explanations distinguish variable stashes, permission supplies and progressive gear",()=>{
  const catalogue=JSON.parse(readFileSync(new URL("../../src/gamma_archipelago/catalog.json",import.meta.url),"utf8"));
  const result={rewards:catalogue.items};
  const explain=(name,options={})=>rewardExplanation(catalogue.items.find(row=>row.name===name),result,options,usabilityMetadata).join(" ");
  assert.match(explain("Basic Loot Stash: Supplies",{randomized_stash_loot:1}),/physical stash.*not a guaranteed roll.*Fixed-layout reference/);
  assert.doesNotMatch(explain("Basic Loot Stash: Supplies",{randomized_stash_loot:0}),/not a guaranteed roll/);
  assert.match(explain("Psi Helmet: Uncalibrated"),/Cordon.*Sakharov/);
  assert.match(explain("Equipment Unlock: PDA",{permission_supplies:0}),/baseline equipment: 1 × PDA.*independent of optional permission supplies/);
  assert.match(explain("Equipment Unlock: PDA"),/Duplicate packets are ignored.*distinct equipment-permission receipts.*another baseline item/);
  assert.doesNotMatch(explain("Equipment Unlock: PDA"),/duplicate permissions do not grant/);
  assert.match(explain("Zone Key: Garbage",{permission_supplies:0}),/access only/);
  assert.match(explain("Basic Loot Stash: Supplies",{stash_cash_rubles:12345}),/12,345 RU, paid once/);
  assert.match(explain("Psi Helmet: Uncalibrated",{stash_cash_rubles:0}),/Cash bonus: disabled/);
  assert.match(explain("Tool Use: Basic Tools",{permission_supplies:0}),/Included supplies: 1 × Basic Toolkit/);
  assert.match(explain("Progressive Firearm Class"),/use permission by one tier.*does not supply/);
  assert.match(explain("Ammunition Supply Package"),/equipped weapon calibres.*three boxes/);
  assert.match(explain("Faction Goodwill: Allied Factions"),/\+250 goodwill.*Free Stalkers.*Ecologists.*3000/);
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  try {
    const safe=rewardDetails({name:"<img src=x>",effect:"supply_package",supplies:["<script>bad</script>"]},result,{},usabilityMetadata);
    assert.match(treeText(safe),/<script>bad<\/script>/i);
    assert.equal(safe.children.every(node=>["summary","p"].includes(node.tag)),true);
  } finally {globalThis.document=previous;}
});

test("stash explorer explains protected delivery, value bonuses and older calibrated rewards accurately",()=>{
  const catalogue=JSON.parse(readFileSync(new URL("../../src/gamma_archipelago/catalog.json",import.meta.url),"utf8"));
  const result={rewards:catalogue.items};
  const explain=name=>rewardExplanation(catalogue.items.find(row=>row.name===name),result,{},usabilityMetadata).join(" ");
  const ordinary=explain("Basic Loot Stash: Supplies");
  assert.match(ordinary,/open the container/);
  assert.match(ordinary,/twice.*nominal loot value.*Unique progression items stay single.*5,000 RU/);
  assert.doesNotMatch(ordinary,/directly to inventory/);
  const protectedReward=explain("Psi Helmet: Uncalibrated");
  assert.match(protectedReward,/Opening it delivers.*directly to inventory.*PDA notice/);
  assert.match(protectedReward,/uncalibrated device.*calibration task/);
  const older=explain("Progression Stash: Calibrated Psi Helmet");
  assert.match(older,/older reward supplies the calibrated device/);
  assert.doesNotMatch(older,/Take the uncalibrated/);
  assert.match(explain("Carry Capacity +5 kg"),/\+5 kg.*\+15 kg/);
  assert.match(explain("Progressive Tools"),/beyond it grant no additional tier or kit/);
  assert.match(explain("Artefact Melter"),/physical 1 × Artefact Melter to inventory/);
  assert.match(explain("Artefact: Ball"),/Contents: 1 × Artefact: Ball/);
  assert.doesNotMatch(explain("Zone Key: Garbage"),/Progressive copies/);
  for(const row of catalogue.items)
    assert.doesNotMatch(rewardExplanation(row,result,{},usabilityMetadata).join(" "),/Delivery follows the category contract/);
});

test("stash cash is editable independently of reward quantities and describes claim-time payment",()=>{
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  const metadata={rewards:[],reward_quantities:[],advanced:[{key:"stash_cash_rubles",label:"Cash per AP stash (RU)",maximum:1000000}],
    help:{stash_cash_rubles:"Paid once per claimed AP package. Zero disables cash."}};
  const options={reward_quantities:0,stash_cash_rubles:5000};
  const edits=[];
  try {
    rewardControls(metadata,options,(key,value)=>{options[key]=value;edits.push([key,value]);});
    const input=doc.getElementById("stash-cash-rubles");
    assert.equal(input.min,0);assert.equal(input.max,1000000);assert.equal(input.value,5000);
    assert.match(doc.getElementById("stash-cash-help").textContent,/claimed AP package.*Zero/);
    input.value="12345";input.listeners.input();
    input.value="0";input.listeners.input();
    input.value="";input.listeners.input();
    assert.deepEqual(edits,[["stash_cash_rubles",12345],["stash_cash_rubles",0],["stash_cash_rubles",null]]);
    assert.equal(options.reward_quantities,0);
  } finally {globalThis.document=previous;}
});

test("carry controls keep count and kilograms independent and report reserved total capacity",()=>{
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  const category="rewards_convenience",name="Carry Capacity Increase";
  const metadata={rewards:[{key:category,label:"Carry",count:1}],reward_quantities:[
    {key:"carry_capacity_rewards",label:"Carry reward count",category,maximum:4000,suggested_max:50,requires_quantities:false},
    {key:"carry_capacity_kg",label:"Kilograms per reward",category,minimum:1,maximum:100,suggested_max:20,requires_quantities:false},
  ]};
  const options={reward_quantities:0,[category]:1,carry_capacity_rewards:7,carry_capacity_kg:2};
  const result={rewards:[{name,category}],filler_choices:[],pool_budget:{required_progression:{},required_copies:0,guaranteed_useful:{[name]:7},filler_slots:3,network_checks:10}};
  try {
    rewardControls(metadata,options,(key,value)=>{options[key]=value;syncRewardControls(metadata,options,null);});
    syncRewardControls(metadata,options,result);
    assert.match(doc.getElementById("carry-capacity-summary").textContent,/7 reserved × 2 kg = \+14 kg/);
    assert.match(categoryBadge({key:category},metadata,options,result).description,/never added as random spare-slot rewards/);
    const amount=doc.root.querySelector('[data-reward-number="carry_capacity_kg"]');
    assert.equal(amount.disabled,false);
    const count=doc.root.querySelector('[data-reward-number="carry_capacity_rewards"]');
    assert.equal(count.disabled,false);
    amount.value="4";amount.listeners.input();
    assert.equal(options.carry_capacity_rewards,7);assert.equal(options.carry_capacity_kg,4);
    syncRewardControls(metadata,options,result);
    assert.match(doc.getElementById("carry-capacity-summary").textContent,/7 reserved × 4 kg = \+28 kg/);
    assert.match(rewardExplanation({name,effect:"convenience"},result,options,metadata).join(" "),/\+4 kg.*\+28 kg/);
  } finally {globalThis.document=previous;}
});

test("budget renders all-content requirements and filler restrictions, clears stale values and keeps raw JSON advanced",()=>{
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  for (const id of ["budget-preview","budget-json"]) {const node=doc.createElement("div");node.id=id;doc.root.append(node);}
  try {
    const result={network_checks:87,pool_budget:{required_copies:54,required_progression:{PDA:1},
      guaranteed_useful:{"Skill Levels: All Skills":4,Medical:20},filler_slots:9,filler_only_checks:6},
      checks:[{name:"Military Base",logic_details:{placement:{filler_only:true,reasons:["Hostile settlement"]}}}],notes:["No placements yet."]};
    showBudget(result,usabilityMetadata);
    const text=treeText(doc.getElementById("budget-preview"));
    assert.match(text,/54 required \+ 24 extras \+ 9 spare = 87 checks/);
    assert.match(text,/optional checks beyond your goal/);assert.match(text,/Military Base: Hostile settlement/);
    assert.ok(doc.getElementById("budget-preview").querySelector(".budget-groups"));
    assert.doesNotMatch(text,/required_copies|guaranteed_useful/);
    assert.match(doc.getElementById("budget-json").textContent,/required_copies/);
    showBudget(null,usabilityMetadata);assert.doesNotMatch(treeText(doc.getElementById("budget-preview")),/54 required/);
    assert.equal(doc.getElementById("budget-json").textContent,"No current preview.");
  } finally {globalThis.document=previous;}
});

test("disabled category enable action is explicit and initial tiers mount once in Starting loadout",()=>{
  const previous=globalThis.document,doc=rewardDocument();globalThis.document=doc;
  const options={rewards_starting_gear_unlocks:0};const changes=[];
  try {
    for(const id of ["loadout-class-options","advanced-options"]) {const node=doc.createElement("div");node.id=id;doc.root.append(node);}
    const {card,body}=categoryCard({key:"rewards_starting_gear_unlocks",label:"Equipment",count:4},options,(key,value)=>changes.push([key,value]),"reward");doc.root.append(card);
    card.querySelector(".category-enable").listeners.click();assert.deepEqual(changes,[["rewards_starting_gear_unlocks",1]]);
    const node=doc.createElement("label");node.dataset.config="initial_firearm_class";doc.getElementById("advanced-options").append(node);
    mountCategorySettings({discovery_types:[],quest_types:[]},options,()=>{});
    mountCategorySettings({discovery_types:[],quest_types:[]},options,()=>{});
    assert.equal(node.parentElement.id,"loadout-class-options");
    assert.equal(doc.root.querySelectorAll('[data-config="initial_firearm_class"]').length,1);
    assert.equal(body.disabled,true);
    const metadata={advanced:[{key:"initial_firearm_class",label:"Firearm tier",choices:["None","A"]}],discovery_types:[],quest_types:[]};
    const oldOption=globalThis.Option;
    globalThis.Option=class {constructor(text,value){const node=doc.createElement("option");node.textContent=text;node.value=value;return node;}};
    try {
      for(let i=0;i<3;i++) {advancedOptions(metadata,options,()=>{});mountCategorySettings(metadata,options,()=>{});}
      assert.equal(doc.root.querySelectorAll('[data-config="initial_firearm_class"]').length,1);
      assert.equal(doc.getElementById("loadout-class-options").children.length,1);
    } finally {globalThis.Option=oldOption;}
  } finally {globalThis.document=previous;}
});


const medicalCount = {key:"medical_packages", label:"Medical packages", suggested_max:50,
  maximum:4000, category:"rewards_supply_medical"};

test("skill cap warning uses levels per skill with a strict threshold above 25", () => {
  const options={reward_quantities:1,rewards_stat_levels:1,combined_skill_rewards:1,
    stat_level_rewards:4,skill_reward_levels:3};
  assert.equal(skillRewardWarning(options), ""); // Four skills do not multiply the per-skill total.
  assert.equal(skillRewardWarning({...options,stat_level_rewards:5,skill_reward_levels:5}), "");
  assert.match(skillRewardWarning({...options,stat_level_rewards:13,skill_reward_levels:2}), /26 levels to each skill/);
  const warning=skillRewardWarning({...options,stat_level_rewards:9});
  assert.match(warning,/27 levels to each skill/);
  assert.match(warning,/cap at level 30/);
  assert.match(warning,/exceed 30 grants only the remaining levels/);
  assert.match(skillRewardWarning({...options,combined_skill_rewards:0,stat_level_rewards:33}),/up to 27 levels to a skill/);
  assert.equal(skillRewardWarning({...options,combined_skill_rewards:0,stat_level_rewards:32}), "");
  assert.match(skillRewardWarning({...options,stat_level_rewards:4000,skill_reward_levels:30}),/120000 levels to each skill/);
});

test("skill cap warning suppresses disabled, weighted and invalid drafts", () => {
  const options={reward_quantities:1,rewards_stat_levels:1,combined_skill_rewards:1,
    stat_level_rewards:10,skill_reward_levels:3};
  for (const patch of [{rewards_stat_levels:0},{reward_quantities:0},{stat_level_rewards:0},
    ...[null,-1,1.5,4001,NaN,Infinity,"10"].map(value=>({stat_level_rewards:value})),
    ...[null,0,-1,1.5,31,NaN,Infinity,"3"].map(value=>({skill_reward_levels:value}))])
    assert.equal(skillRewardWarning({...options,...patch}), "");
});

test("skill level amount is independent of reward count mode and respects positive native caps", () => {
  const definition={key:"skill_reward_levels",label:"Levels per skill reward",minimum:1,
    maximum:30,suggested_max:10,category:"rewards_stat_levels",requires_quantities:false};
  const options={reward_quantities:0,rewards_stat_levels:1,skill_reward_levels:3};
  assert.equal(rewardQuantityState(definition,options).enabled,true);
  assert.equal(rewardQuantityState(definition,options).valid,true);
  for (const value of [0,-1,31,1.5,NaN])
    assert.equal(rewardQuantityState(definition,{...options,skill_reward_levels:value}).valid,false);
  const manual=rewardQuantityState(definition,{...options,skill_reward_levels:25});
  assert.equal(manual.valid,true); assert.equal(manual.sliderMaximum,25);
  assert.equal(rewardQuantityState(definition,{...options,rewards_stat_levels:0}).enabled,false);
});

test("reward counts allow manual values above suggestions but reject invalid transport counts", () => {
  const options={reward_quantities:1,rewards_supply_medical:1,medical_packages:72};
  assert.deepEqual(rewardQuantityState(medicalCount,options),
    {value:72,valid:true,maximum:4000,sliderMaximum:72,enabled:true});
  for (const value of [null,-1,1.5,4001,NaN,Infinity,"72"])
    assert.equal(rewardQuantityState(medicalCount,{...options,medical_packages:value}).valid,false);
  assert.equal(rewardQuantityState(medicalCount,{...options,medical_packages:4000}).valid,true);
  assert.equal(rewardQuantityState(medicalCount,{...options,rewards_supply_medical:0}).enabled,false);
  assert.equal(rewardQuantityState(medicalCount,{...options,reward_quantities:0}).enabled,false);
});

function rewardDocument() {
  const descendants=(node)=>node.children.flatMap(child=>[child,...descendants(child)]);
  const matches=(node,selector)=>{
    if (selector==="input[type=checkbox]") return node.tag==="input"&&node.type==="checkbox";
    if (selector.startsWith(".")) {
      const [className,tag]=selector.slice(1).split(" ");
      return tag ? node.tag===tag && node.parentElement?.className.split(" ").includes(className) : node.className.split(" ").includes(className);
    }
    const match=selector.match(/^\[data-([a-z-]+)(?:="([^"]*)")?\]$/);
    if (!match) return false;
    const key=match[1].replace(/-([a-z])/g,(_,letter)=>letter.toUpperCase());
    return key in node.dataset&&(match[2]===undefined||node.dataset[key]===match[2]);
  };
  const node=(tag)=>({tag,tagName:tag.toUpperCase(),className:"",children:[],dataset:{},attributes:{},listeners:{},parentElement:null,
    classList:{toggle(){}},
    get options(){return this.children.flatMap(child=>child.tagName === "OPTGROUP" ? child.children : [child]);},
    get selectedOptions(){return this.options.filter(child=>child.selected);},
    setCustomValidity(value){this.validityMessage=value;},reportValidity(){},
    add(child){this.append(child);},
    focus(){},
    append(...children){for (const child of children) {
      if (child.parentElement) child.parentElement.children=child.parentElement.children.filter(node=>node!==child);
      child.parentElement=this;this.children.push(child);
    }},
    replaceChildren(...children){for (const child of this.children) child.parentElement=null;this.children=[];this.append(...children);},
    setAttribute(key,value){this.attributes[key]=value;},
    getAttribute(key){return this.attributes[key]??null;},
    addEventListener(key,fn){this.listeners[key]=fn;},
    querySelectorAll(selector){return descendants(this).filter(child=>matches(child,selector));},
    querySelector(selector){return this.querySelectorAll(selector)[0]??null;}});
  const root=node("div");root.id="reward-workbench";
  return {root,createElement:node,activeElement:null,querySelectorAll:selector=>root.querySelectorAll(selector),
    getElementById(id){return [root,...descendants(root)].find(child=>child.id===id)??null;}};
}

test("reward inputs stay synchronized without shrinking a dragged range or losing disabled choices", () => {
  const previous=globalThis.document;
  const doc=rewardDocument();globalThis.document=doc;
  try {
    const metadata={rewards:[{key:"rewards_supply_medical",label:"Medical",count:7}],reward_quantities:[medicalCount]};
    const options={reward_quantities:1,rewards_supply_medical:1,medical_packages:4};
    const edits=[];
    rewardControls(metadata,options,(key,value)=>{options[key]=value;edits.push([key,value]);syncRewardControls(metadata,options,null);});
    const number=doc.root.querySelector('[data-reward-number="medical_packages"]');
    const slider=doc.root.querySelector('[data-reward-slider="medical_packages"]');
    assert.equal(number.max,4000);
    number.value="72";number.listeners.input();
    assert.equal(slider.max,72);assert.equal(slider.value,72);
    slider.value="20";slider.listeners.input();
    assert.equal(number.value,20);assert.equal(slider.max,72);
    options.rewards_supply_medical=0;syncRewardControls(metadata,options,null);
    assert.equal(number.disabled,true);assert.equal(number.value,20);
    assert.equal(doc.root.querySelector('[data-reward-configuration="rewards_supply_medical"]').disabled,true);
    assert.equal(doc.root.querySelector('[data-reward-quantity="medical_packages"]').hidden,false);
    assert.notEqual(doc.root.querySelector('[data-reward-category="rewards_supply_medical"]').children[0].hidden,true);
    assert.equal(doc.root.querySelector('[data-count="rewards_supply_medical"]').textContent,"—");
    options.rewards_supply_medical=1;syncRewardControls(metadata,options,null);
    assert.equal(number.disabled,false);assert.equal(number.value,20);
    assert.equal(doc.root.querySelector('[data-reward-configuration="rewards_supply_medical"]').hidden,false);
    assert.equal(doc.root.querySelector('[data-reward-quantity="medical_packages"]').hidden,false);
    number.value="";number.listeners.input();
    assert.equal(options.medical_packages,null);assert.equal(number.attributes["aria-invalid"],"true");
    assert.deepEqual(edits,[["medical_packages",72],["medical_packages",20],["medical_packages",null]]);
  } finally {globalThis.document=previous;}
});

test("skill card renders independent count and levels controls with the right lower bounds", () => {
  const previous=globalThis.document;
  const doc=rewardDocument();globalThis.document=doc;
  try {
    const levelControl={key:"skill_reward_levels",label:"Levels per skill reward",minimum:1,
      maximum:30,suggested_max:10,category:"rewards_stat_levels",requires_quantities:false};
    const countControl={key:"stat_level_rewards",label:"Skill reward count",maximum:4000,
      suggested_max:30,category:"rewards_stat_levels"};
    const metadata={rewards:[{key:"rewards_stat_levels",label:"Skills",count:1}],
      reward_quantities:[countControl,levelControl]};
    const options={reward_quantities:0,rewards_stat_levels:1,combined_skill_rewards:1,stat_level_rewards:4,skill_reward_levels:3};
    rewardControls(metadata,options,(key,value)=>{options[key]=value;syncRewardControls(metadata,options,null);});
    const number=doc.root.querySelector('[data-reward-number="skill_reward_levels"]');
    assert.equal(number.min,1); assert.equal(number.disabled,false); assert.equal(number.value,3);
    assert.equal(doc.root.querySelector('[data-reward-quantity="skill_reward_levels"]').hidden,false);
    assert.equal(doc.root.querySelector('[data-reward-quantity="stat_level_rewards"]').hidden,true);
    assert.equal(doc.root.querySelector('[data-reward-number="stat_level_rewards"]').disabled,true);
    const warning=doc.getElementById("skill-cap-warning");
    assert.equal(warning.hidden,true);
    assert.equal(warning.attributes["aria-live"],"polite");
    number.value="0";number.listeners.input();
    assert.equal(number.attributes["aria-invalid"],"true");
    assert.match(doc.root.querySelector('[data-reward-hint="skill_reward_levels"]').textContent,/1 to 30/);
    number.value="25";number.listeners.input();
    assert.equal(doc.root.querySelector('[data-reward-slider="skill_reward_levels"]').max,25);
    assert.equal(warning.hidden,true); // Exact totals are inactive in weighted mode.
    options.reward_quantities=1;syncRewardControls(metadata,options,null);
    assert.equal(warning.hidden,false);
    assert.match(warning.textContent,/100 levels to each skill/);
    options.stat_level_rewards=1;syncRewardControls(metadata,options,null);
    assert.equal(warning.hidden,true); // Exactly 25 does not warn.
    number.value="26";number.listeners.input();
    assert.equal(warning.hidden,false);
    assert.match(warning.textContent,/26 levels to each skill/);
    number.value="";number.listeners.input();
    assert.equal(warning.hidden,true);
    number.value="26";number.listeners.input();
    options.rewards_stat_levels=0;syncRewardControls(metadata,options,null);
    assert.equal(number.disabled,true);
    assert.equal(warning.hidden,true);
    assert.match(doc.root.querySelector('[data-reward-hint="skill_reward_levels"]').textContent,/Enable this reward category/);
  } finally {globalThis.document=previous;}
});

test("reward cards show automatic minima and clear stale budgets on invalid previews", () => {
  const previous=globalThis.document;
  const doc=rewardDocument();globalThis.document=doc;
  try {
    const metadata={rewards:[{key:"rewards_supply_medical",label:"Medical",count:7},
      {key:"future_reward",label:"Future category",count:1}],reward_quantities:[medicalCount]};
    const options={reward_quantities:1,rewards_supply_medical:1,medical_packages:4};
    rewardControls(metadata,options,()=>{});
    assert.equal(doc.root.querySelectorAll("[data-reward-category]").length,2);
    const result={pool_budget:{required_copies:2,guaranteed_useful:{Medical:4},filler_slots:7,network_checks:13,
      required_progression:{Medical:2}},rewards:[{name:"Medical",category:"rewards_supply_medical"}],filler_choices:[{},{}]};
    syncRewardControls(metadata,{...options,varied_filler:1},result);
    assert.match(doc.getElementById("reward-budget-summary").textContent,/2 required \+ 4 requested.*7 spare = 13/);
    assert.match(doc.root.querySelector('[data-required-category="rewards_supply_medical"]').textContent,/2 required copies/);
    syncRewardControls(metadata,options,null,"Counts exceed the check pool");
    assert.match(doc.getElementById("reward-budget-summary").textContent,/Counts exceed the check pool/);
    assert.doesNotMatch(doc.root.querySelector('[data-required-category="rewards_supply_medical"]').textContent,/2 required/);
  } finally {globalThis.document=previous;}
});

test("step report shows separate paced and logical lists using safe text", () => {
  const previous = globalThis.document;
  const node = () => ({children: [], append(...children) {this.children.push(...children);},
    replaceChildren(...children) {this.children=children;}});
  const container=node();
  globalThis.document={getElementById:()=>container,createElement:node};
  try {
    assert.throws(()=>showStepReport({}), /actual GAMMA/);
    const analysis={steps:[{step:1,checks:1,local_events:[],available_checks:[{location:"<img>",item:"PDA",recipient:1}]}],
      goal_step:1,unreachable_checks:0,time_estimate:"Uncalibrated"};
    showStepReport({kind:"actual_generated_seed",paced_steps:analysis,logical_spheres:analysis});
    assert.equal(container.children.filter(n=>n.textContent==="AP progression: one tier per chain per step").length,1);
    assert.equal(container.children.filter(n=>n.textContent==="Raw Archipelago logical spheres (unpaced)").length,1);
    assert.equal(container.children[2].children[1].children[0].textContent,"<img> -> PDA (player 1)");
    delete analysis.steps[0].available_checks;
    showStepReport({kind:"actual_generated_seed",paced_steps:analysis,logical_spheres:analysis});
    assert.match(container.children[2].children[1].children[0].textContent,/spoilers/);
  } finally {globalThis.document=previous;}
});

test("AP progression keeps paced results separate from raw spheres", () => {
  const previous=globalThis.document;
  const node=()=>({children:[],append(...children){this.children.push(...children);},
    replaceChildren(...children){this.children=children;}});
  const container=node();
  globalThis.document={getElementById:()=>container,createElement:node};
  const report=(name)=>({steps:[{step:1,checks:1,local_events:[],
    available_checks:[{location:name,item:"Tools",recipient:1}]}],goal_step:1,
    unreachable_checks:0,time_estimate:"Uncalibrated"});
  try {
    showStepReport({kind:"actual_generated_seed",paced_steps:report("paced check"),
      logical_spheres:report("raw check")});
    assert.equal(container.children[0].textContent,"AP progression: one tier per chain per step");
    assert.match(container.children[2].children[1].children[0].textContent,/^paced check/);
    assert.equal(container.children[3].textContent,"Raw Archipelago logical spheres (unpaced)");
    assert.match(container.children[5].children[1].children[0].textContent,/^raw check/);
  } finally {globalThis.document=previous;}
});


test("clicking the only excluded discovery again clears it without Ctrl", () => {
  const options=[{tagName:"OPTION",value:"mutant:dog",selected:true},
                 {tagName:"OPTION",value:"mutant:boar",selected:false}];
  let handler,focused=0;const changes=[];
  const select={options,focus(){focused++;},addEventListener(name,fn){assert.equal(name,"mousedown");handler=fn;}};
  bindDiscoverySelection(select,value=>changes.push(value));
  const click=target=>({target,button:0,preventDefault(){this.prevented=true;}});
  const event=click(options[0]);handler(event);
  assert.deepEqual(changes.at(-1),[]);assert.equal(event.prevented,true);
  handler(click(options[1]));handler(click(options[0]));
  assert.deepEqual(changes.at(-1),["mutant:dog","mutant:boar"]);
  for (const patch of [{button:2},{ctrlKey:true},{shiftKey:true},{metaKey:true},{target:{tagName:"SELECT"}}])
    handler({...click(options[0]),...patch});
  assert.equal(changes.length,3);assert.equal(focused,3);
});

test("disabled and pending categories never substitute static candidate counts", () => {
  const definition={key:"checks_mutant_first_kills",count:25};
  const metadata={discovery_types:[{group:"mutant",token:"mutant:dog"},{group:"mutant",token:"mutant:boar"}]};
  const options={checks_mutant_first_kills:0,mutant_discovery_mode:1,mutant_discovery_count:15,discovery_exclusions:[]};
  const result={check_counts:{checks_mutant_first_kills:0},reward_counts:{}};
  assert.equal(categoryCount(definition,metadata,options,result),0);
  assert.equal(categoryCount(definition,metadata,{...options,checks_mutant_first_kills:1},result),0);
  assert.equal(categoryCount(definition,metadata,{...options,mutant_discovery_mode:0,discovery_exclusions:["mutant:dog"]},result),0);
  assert.equal(categoryCount(definition,metadata,{...options,checks_mutant_first_kills:1,mutant_discovery_count:0},null),null);
  assert.equal(categoryCount({key:"checks_maps",count:33},metadata,{},result),0);
  assert.equal(categoryCount({key:"checks_kill_milestones",count:4},metadata,{checks_kill_milestones:1,kill_milestones:[5,15]},null),null);
  assert.equal(categoryCount({key:"checks_artefacts",count:66},{discovery_types:[]},{checks_artefacts:1,artefact_discovery_mode:1,artefact_discovery_count:60,content_progression:1},null),null);
  assert.equal(categoryCount({key:"rewards_stat_levels",count:1},metadata,{},result),0);
  assert.equal(categoryBadge(definition,metadata,options,result).value,"Off");
  assert.equal(categoryBadge(definition,metadata,{...options,checks_mutant_first_kills:1},null).value,"—");
});

test("reward badges count reserved copies independently of eligible types, levels and spare-slot randomness",()=>{
  const definition={key:"rewards_faction_reputation",label:"Faction goodwill",count:10};
  const result={rewards:[
    ...Array.from({length:8},(_,i)=>({name:`Faction ${i}`,category:definition.key})),
    {name:"Allied",category:definition.key}, {name:"Other",category:"rewards_stat_levels"},
  ],pool_budget:{required_progression:{Allied:12,"Faction 5":5,"Faction 6":5,"Faction 7":5},guaranteed_useful:{}}};
  const options={[definition.key]:1,reward_quantities:1};
  const badge=categoryBadge(definition,{},options,result);
  assert.equal(badge.count,27);assert.equal(badge.unit,"reserved");
  assert.match(badge.description,/27 reserved reward copies: 27 required \+ 0 extra/);
  assert.match(badge.description,/9 eligible item types, not copies/);
  result.pool_budget.guaranteed_useful={Allied:4,Other:100};
  assert.equal(categoryCount(definition,{},options,result),31);
  assert.equal(categoryCount(definition,{},options,{...result,pool_budget:undefined}),null);
  assert.equal(categoryCount(definition,{},options,{...result,rewards:undefined}),null);
  const weighted=categoryBadge(definition,{}, {...options,reward_quantities:0},
    {...result,pool_budget:{...result.pool_budget,guaranteed_useful:{}}});
  assert.equal(weighted.count,27);assert.match(weighted.description,/final count is known only after generation/);
  const skills={key:"rewards_stat_levels",label:"Skills",count:1};
  result.pool_budget.guaranteed_useful={Other:4};
  assert.equal(categoryCount(skills,{}, {rewards_stat_levels:1,skill_reward_levels:30},result),4);
});

test("configured check badges follow actual exclusions and overflow, while combined story ownership never loses locations",()=>{
  const checks=[{category:"checks_artefacts"}, {category:"checks_artefacts"},
    {category:"checks_story_milestones",display_category:"checks_story_milestones"},
    {category:"checks_story_milestones",display_category:"checks_mortal_sin"},
    {category:"checks_story_milestones",display_category:"checks_operation_afterglow"}];
  const result={checks,check_counts:{checks_artefacts:66},check_display_counts:{checks_artefacts:40}};
  const options={checks_artefacts:1,checks_story_milestones:1,checks_mortal_sin:0,checks_operation_afterglow:0,content_progression:0};
  assert.equal(categoryCount({key:"checks_artefacts",count:66},{},options,result),2);
  assert.equal(categoryCount({key:"checks_story_milestones",count:20},{},options,result),3);
  assert.equal(categoryCount({key:"checks_mortal_sin",count:22},{},options,result),0);
  assert.equal(categoryCount({key:"checks_story_milestones",count:20},{},{...options,content_progression:1},result),1);
});

test("static control explanations apply to headings and words above entries", () => {
  const previous=globalThis.document;const label={};
  const input={dataset:{help:"player"},tagName:"INPUT",closest(){return label;}};
  const heading={dataset:{help:"workbench"},tagName:"H2"};
  globalThis.document={querySelectorAll(){return [input,heading];}};
  try {
    explainStaticControls({help:{player:"Your Archipelago player slot name.",workbench:"Build and inspect a local seed."}});
    assert.equal(label.title,"Your Archipelago player slot name.");
    assert.equal(heading.title,"Build and inspect a local seed.");
  } finally {globalThis.document=previous;}
});


test("category-owned settings disappear independently while shared settings keep their consumers", () => {
  const cases = [
    ["shared_faction_goodwill", "rewards_faction_reputation"],
    ["combined_skill_rewards", "rewards_stat_levels"],
    ["equipment_class_progression", "rewards_starting_gear_unlocks"],
    ["settlement_reputation_logic", "checks_settlements"],
    ["kill_milestones", "checks_kill_milestones"],
    ["side_task_milestones", "checks_side_task_milestones"],
    ["zone_unlock_travel", "rewards_zone_keys"],
    ["access_pacing", "rewards_zone_keys"],
    ["grind_profile", "checks_kill_milestones", "checks_side_task_milestones"],
    ["reward_previews", "checks_side_task_milestones", "checks_faction_standing"],
    ["randomized_stash_loot", "rewards_loot_stashes", "rewards_progression_stashes"],
    ["permission_supplies", "rewards_zone_keys", "rewards_quest_keys", "rewards_starting_gear_unlocks",
      "rewards_recipe_access", "rewards_workshop_access", "rewards_progressive_tools",
      "rewards_drug_making_tools", "rewards_gunsmithing_tools", "rewards_artefact_melter"],
  ];
  for (const [key,...categories] of cases) {
    const disabled=Object.fromEntries(categories.map(category=>[category,0]));
    assert.equal(configurationVisible(key,disabled),false,key);
    for (const category of categories)
      assert.equal(configurationVisible(key,{...disabled,[category]:1}),true,`${key}: ${category}`);
  }
  for (const key of ["goal","starting_location","infinite_stamina","generation_preview","pda_tracker"])
    assert.equal(configurationVisible(key,{}),true,key);
});

test("discovery settings require their category and generic-only controls require generic mode", () => {
  for (const [group,category] of [["mutant","checks_mutant_first_kills"],
    ["faction","checks_faction_first_kills"],["artefact","checks_artefacts"]]) {
    const options={[category]:1,[`${group}_discovery_mode`]:1,content_progression:1};
    for (const suffix of ["discovery_mode","discovery_count",...(group!=="faction"?["filler_tail"]:[])]) {
      const key=`${group}_${suffix}`;
      assert.equal(configurationVisible(key,options),true,key);
      assert.equal(configurationVisible(key,{...options,[category]:0}),false,key);
      assert.equal(configurationVisible(key,{...options,[`${group}_discovery_mode`]:0}),suffix==="discovery_mode",key);
    }
    assert.equal(discoveryEnabled(`${group}:example`,options),true);
    assert.equal(configurationVisible("discovery_exclusions",options),true);
  }
  assert.equal(configurationVisible("discovery_exclusions",{}),false);
  assert.equal(discoveryEnabled("unknown:example",{}),false);
  const artefacts={checks_artefacts:1,artefact_discovery_mode:1,content_progression:1,
    rewards_artefact_melter:1,artefact_discovery_count:40};
  assert.equal(configurationVisible("artefact_extra_ceiling",artefacts),true);
  for (const patch of [{content_progression:0},{rewards_artefact_melter:0},{artefact_discovery_count:15}])
    assert.equal(configurationVisible("artefact_extra_ceiling",{...artefacts,...patch}),false);
  assert.equal(configurationVisible("artefact_extra_ceiling",{...artefacts,artefact_discovery_count:0}),true);
});

test("tool, equipment and quantity settings follow their active modes without changing the draft", () => {
  const form=new DraftConfiguration();
  form.selectPreset({rewards_progressive_tools:1,content_progression:1,tool_use_permissions:1,
    progressive_tool_receipts:1,rewards_starting_gear_unlocks:1,equipment_class_progression:1,
    initial_firearm_class:2,reward_quantities:1,checks_knife_tiers:1});
  assert.equal(configurationVisible("progressive_tool_receipts",form.options),true);
  for (const key of ["content_progression","tool_use_permissions","rewards_progressive_tools"]) {
    assert.equal(configurationVisible("progressive_tool_receipts",{...form.options,[key]:0}),false);
  }
  for (const category of ["rewards_progressive_tools","rewards_drug_making_tools",
    "rewards_gunsmithing_tools","rewards_artefact_melter"])
    assert.equal(configurationVisible("tool_use_permissions",{content_progression:1,[category]:1}),true);
  assert.equal(configurationVisible("tool_use_permissions",{content_progression:1}),false);
  assert.equal(configurationVisible("tool_use_permissions",{rewards_progressive_tools:1}),false);
  assert.equal(configurationVisible("equipment_check_condition",form.options),true);
  for (const key of ["checks_weapon_tiers","checks_armour_tiers","checks_gear_upgrades"])
    assert.equal(configurationVisible("equipment_check_condition",{...form.options,checks_knife_tiers:0,[key]:1}),true);
  assert.equal(configurationVisible("equipment_check_condition",{...form.options,checks_knife_tiers:0}),false);
  assert.equal(configurationVisible("equipment_check_condition",{...form.options,equipment_class_progression:0}),false);
  assert.equal(configurationVisible("basic_toolkits",form.options),true);
  assert.equal(configurationVisible("basic_toolkits",{reward_quantities:0}),false);
  form.edit("rewards_starting_gear_unlocks",0);
  assert.equal(configurationVisible("initial_firearm_class",form.options),false);
  form.edit("rewards_starting_gear_unlocks",1);
  assert.equal(configurationVisible("initial_firearm_class",form.options),true);
  assert.equal(form.options.initial_firearm_class,2);
  assert.equal(configurationVisible("initial_firearm_class",{...form.options,equipment_class_progression:0}),false);
});

test("visible configuration and discovery options update immediately and retain hidden exclusions", () => {
  const previous=globalThis.document;
  const controls=["mutant_discovery_count","shared_faction_goodwill","discovery_exclusions"].map(config=>({dataset:{config}}));
  const choices=["mutant:dog","faction:bandit","artefact:af_medusa"].map(value=>({value}));
  globalThis.document={querySelectorAll:selector=>selector==="[data-config]"?controls:[{options:choices}]};
  const options={checks_mutant_first_kills:1,checks_faction_first_kills:0,checks_artefacts:0,
    mutant_discovery_mode:1,rewards_faction_reputation:0,
    discovery_exclusions:["mutant:dog","faction:bandit","artefact:af_medusa"]};
  const snapshot=structuredClone(options);
  try {
    syncControlVisibility(options);
    assert.deepEqual(options,snapshot);
    assert.deepEqual(controls.map(node=>node.hidden),[false,true,false]);
    assert.deepEqual(choices.map(node=>[node.disabled,node.selected]),[[false,true],[true,true],[true,true]]);
    // Native keyboard selection cleared everything, including invisible types.
    options.discovery_exclusions=mergeDiscoveryExclusions([],options);
    assert.deepEqual(options.discovery_exclusions,["faction:bandit","artefact:af_medusa"]);
    options.checks_faction_first_kills=1;
    syncControlVisibility(options);
    assert.equal(choices[1].disabled,false);assert.equal(choices[1].selected,true);
    assert.deepEqual(mergeDiscoveryExclusions(["faction:bandit","mutant:dog"],options),
      ["artefact:af_medusa","faction:bandit","mutant:dog"]);
    options.checks_faction_first_kills=0;options.checks_mutant_first_kills=0;
    syncControlVisibility(options);
    assert.equal(controls[2].hidden,true);
  } finally {globalThis.document=previous;}
});


function draftStorage() {
  const values=new Map();
  return {getItem:key=>values.get(key)??null,setItem:(key,value)=>values.set(key,value)};
}
const navigationDraft={options:{goal:4,checks_maps:1,rewards_supply_medical:0,
  medical_packages:7,kill_milestones:[10,25],side_task_milestones:[5,10],
  discovery_exclusions:["mutant:dog"]},assumptions:{pace_percent:80},
  name:"ReviewPlayer",seed:"18446744073709551615",preset:"living_legend"};

test("explorer navigation preserves editable settings and full-precision seed without a cached preview", () => {
  const storage=draftStorage();
  assert.deepEqual(loadDraft(storage),{draft:null,error:""});
  assert.equal(saveDraft(navigationDraft,storage),"");
  const loaded=loadDraft(storage);
  assert.equal(loaded.error,"");
  assert.deepEqual(loaded.draft,{version:1,...navigationDraft});
  loaded.draft.options.medical_packages=9;
  assert.equal(loadDraft(storage).draft.options.medical_packages,7);
});

test("invalid drafts and denied browser storage produce an explicit fallback instead of silently losing edits", () => {
  for (const text of ["{", "x".repeat(65537), "null", "[]", JSON.stringify({version:2}),
    JSON.stringify({version:1,options:[],assumptions:{},name:"Owen",seed:"1",preset:"pilot"})]) {
    const result=loadDraft({getItem:()=>text});
    assert.equal(result.draft,null);assert.match(result.error,/Standard preset/);
  }
  for (const name of ["SecurityError","QuotaExceededError"]) {
    const error=Object.assign(new Error("storage denied"),{name});
    assert.match(loadDraft({getItem(){throw error;}}).error,/storage is unavailable/);
    assert.match(saveDraft(navigationDraft,{setItem(){throw error;}}),/storage is unavailable/);
  }
  const storage=draftStorage();saveDraft(navigationDraft,storage);
  assert.match(saveDraft({...navigationDraft,name:"x".repeat(65536)},storage),/too large/);
  assert.deepEqual(loadDraft(storage).draft,{version:1,...navigationDraft});
  assert.throws(()=>loadDraft({getItem(){throw new Error("unexpected");}}),/unexpected/);
  assert.throws(()=>saveDraft(navigationDraft,{setItem(){throw new Error("unexpected");}}),/unexpected/);
});

function explorerDocument() {
  const nodes=new Map();
  const node=()=>({children:[],attributes:{},listeners:{},value:"",classList:{add(){}},
    append(...children){this.children.push(...children);},
    replaceChildren(...children){this.children=children;},
    setAttribute(key,value){this.attributes[key]=value;},
    addEventListener(key,value){this.listeners[key]=value;}});
  const html=readFileSync(new URL("../../web/generator/explorer.html",import.meta.url),"utf8");
  for (const match of html.matchAll(/\bid="([^"]+)"/g)) nodes.set(match[1],node());
  return {nodes,document:{createElement:node,querySelectorAll:()=>[],querySelector:()=>node(),
    getElementById:id=>nodes.get(id)??null}};
}

test("separate explorer routes show only their own rows and use the saved draft on the server", async () => {
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const storage=draftStorage();saveDraft(navigationDraft,storage);
  const metadata={presets:{standard:{goal:0}},goals:[{value:4,label:"Living Legend"}],
    checks:[{key:"checks_maps",label:"Map arrivals"}],rewards:[{key:"rewards_supply_medical",label:"Medical"}],
    levels:{cordon:"Cordon"},help:{}};
  const result={checks:[{name:"<check>",category:"checks_maps",level:"cordon",price:2500}],
    rewards:[{name:"Medical package",category:"rewards_supply_medical",classification:"useful"}]};
  try {
    globalThis.window={sessionStorage:storage};
    for (const [path,kind,heading,name,detail] of [["/checks","checks","Enabled checks","<check>","Cordon · 2,500 RU"],
      ["/rewards","rewards","Eligible rewards","Medical package","Useful"]]) {
      const {nodes,document}=explorerDocument();globalThis.document=document;
      const calls=[];
      await startExplorer(path,async (url,request)=>{
        calls.push([url,request]);return {ok:true,json:async()=>url==="/api/metadata"?metadata:result};
      });
      assert.equal(explorerKind(path),kind);
      assert.deepEqual(JSON.parse(calls[1][1].body),{options:navigationDraft.options,assumptions:navigationDraft.assumptions});
      assert.equal(nodes.get("catalogue-heading").textContent,heading);
      assert.equal(nodes.get("search-label").textContent,`Search ${kind}`);
      assert.match(nodes.get("draft-context").textContent,/ReviewPlayer.*Living Legend/);
      assert.equal(nodes.get("roster").children.length,1);
      assert.equal(nodes.get("roster").children[0].children[0].textContent,name);
      assert.equal(nodes.get("roster").children[0].children[2].textContent,detail);
      nodes.get("search").value="no match";nodes.get("search").listeners.input();
      assert.match(nodes.get("roster").children[0].children[0].textContent,/No matching entries/);
      assert.equal(nodes.get("roster-count").textContent,"0 shown");
      assert.deepEqual(loadDraft(storage).draft,{version:1,...navigationDraft});
    }
    assert.throws(()=>explorerKind("/unknown"),/Unknown explorer/);
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;}
});

test("direct explorer links use an explicit Standard fallback and invalid previews never show stale rows", async () => {
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const {nodes,document}=explorerDocument();globalThis.document=document;
  const metadata={presets:{standard:{goal:0}},goals:[],checks:[],rewards:[],levels:{},help:{}};
  try {
    globalThis.window={sessionStorage:draftStorage()};
    await startExplorer("/checks",async (url,request)=>{
      if (request) assert.deepEqual(JSON.parse(request.body),{options:{goal:0},assumptions:{}});
      return {ok:true,json:async()=>url==="/api/metadata"?metadata:{checks:[]}};
    });
    assert.match(nodes.get("draft-context").textContent,/Standard preset/);
    assert.equal(nodes.get("draft-status").hidden,true);
    await assert.rejects(startExplorer("/checks",async()=>({ok:false})),/could not load/);
    assert.deepEqual(nodes.get("roster").children,[]);
    await assert.rejects(startExplorer("/checks",async url=>({ok:url==="/api/metadata",
      json:async()=>url==="/api/metadata"?metadata:{error:"Invalid settings"}})),/Invalid settings/);
    globalThis.window.sessionStorage={getItem:()=>"{"};
    await startExplorer("/checks",async url=>({ok:true,json:async()=>url==="/api/metadata"?metadata:{checks:[]}}));
    assert.match(nodes.get("draft-status").textContent,/could not be read/);
    assert.equal(nodes.get("draft-status").hidden,false);
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;}
});


test("headline reward copies follow reserved quantities while variety and total slots stay distinct", () => {
  const previous=globalThis.document;
  const nodes=new Map();
  const node=()=>({children:[],append(...children){this.children.push(...children);},
    replaceChildren(...children){this.children=children;}});
  const html=readFileSync(new URL("../../web/generator/index.html",import.meta.url),"utf8");
  for (const match of html.matchAll(/\bid="([^"]+)"/g)) nodes.set(match[1],node());
  globalThis.document={getElementById:id=>nodes.get(id)??null,querySelectorAll:()=>[],createElement:node};
  const metadata={goals:[{value:4,label:"Living Legend"}],checks:[],rewards:[]};
  const result={preview_kind:"settings_only",network_checks:20,reward_slots:20,
    reward_types:10,required_rewards:2,pool_budget:{required_copies:2,
      guaranteed_useful:{Medical:4,Carry:3},filler_slots:11},
    estimates:{goal_hours:[1,2],completion_hours:[2,4],sessions:[1,2],
      assumptions:{session_hours:2},method:"estimate",breakdown_hours:{}}};
  try {
    showSummary(result,metadata,{goal:4});
    assert.equal(nodes.get("reward-total").textContent,9);
    assert.equal(nodes.get("required-total").textContent,"2 required + 7 extra copies");
    assert.equal(nodes.get("reward-variety").textContent,"10 eligible types · 11 spare slots");
    const increased={...result,pool_budget:{...result.pool_budget,
      guaranteed_useful:{Medical:6,Carry:3},filler_slots:9}};
    showSummary(increased,metadata,{goal:4});
    assert.equal(nodes.get("reward-total").textContent,11);
    assert.equal(nodes.get("reward-variety").textContent,"10 eligible types · 9 spare slots");
    assert.equal(nodes.get("slots-summary").textContent,20);
    // Disabled rewards and weighted mode use the server's resolved allocation,
    // never preserved but inactive numeric drafts.
    showSummary({...result,reward_types:3,pool_budget:{...result.pool_budget,
      guaranteed_useful:{Carry:3},filler_slots:15}},metadata,
      {goal:4,reward_quantities:0,rewards_supply_medical:0,medical_packages:4000});
    assert.equal(nodes.get("reward-total").textContent,5);
    assert.equal(nodes.get("reward-variety").textContent,"3 eligible types · 15 spare slots");
    showSummary({...result,required_rewards:5,pool_budget:{required_copies:5,
      guaranteed_useful:{},filler_slots:15}},metadata,{goal:4});
    assert.equal(nodes.get("reward-total").textContent,5);
    assert.equal(nodes.get("required-total").textContent,"5 required + 0 extra copies");
    showSummary(null,metadata,{goal:4});
    assert.equal(nodes.get("reward-total").textContent,"—");
    assert.equal(nodes.get("required-total").textContent,"Check configuration below");
    assert.equal(nodes.get("reward-variety").textContent,"Reward variety and spare slots unavailable");
  } finally {globalThis.document=previous;}
});


test("category arrows expand beside the count without changing enablement or pool choices", () => {
  const previous=globalThis.document;const doc=rewardDocument();globalThis.document=doc;
  const options={checks_mutant_first_kills:0,mutant_discovery_count:15};const changes=[];
  try {
    const {card,body}=categoryCard({key:"checks_mutant_first_kills",label:"First mutant kills",count:15,
      description:"Distinct discoveries."},options,(key,value)=>{changes.push([key,value]);options[key]=value;syncCategoryPanels(options,doc.root);},"check");
    doc.root.append(card);
    const [label,count,button]=card.children[0].children;
    const checkbox=label.children[0];
    assert.equal(count.dataset.count,"checks_mutant_first_kills");
    assert.equal(button.getAttribute("aria-controls"),body.parentElement.id);
    assert.equal(button.disabled,false);assert.equal(body.hidden,true);
    const before = structuredClone(options);
    button.listeners.click();
    assert.equal(body.hidden,false);assert.equal(body.disabled,true);
    assert.deepEqual(options,before);assert.deepEqual(changes,[]);
    syncCategoryPanels(options,doc.root);assert.equal(body.hidden,false);
    checkbox.checked=true;checkbox.listeners.change();
    assert.equal(button.getAttribute("aria-expanded"),"true");assert.equal(body.hidden,false);
    button.listeners.click();
    assert.equal(button.getAttribute("aria-expanded"),"false");assert.equal(body.hidden,true);
    assert.equal(checkbox.checked,true);assert.equal(options.checks_mutant_first_kills,1);
    syncCategoryPanels(options,doc.root);
    assert.equal(body.hidden,true); // A preview refresh must preserve the manual collapse.
    button.listeners.click();assert.equal(body.hidden,false);
    checkbox.checked=false;checkbox.listeners.change();assert.equal(body.hidden,false);assert.equal(body.disabled,true);
    checkbox.checked=true;checkbox.listeners.change();assert.equal(body.hidden,false);
    assert.deepEqual(changes,[["checks_mutant_first_kills",1],["checks_mutant_first_kills",0],["checks_mutant_first_kills",1]]);
    assert.equal(options.mutant_discovery_count,15);
  } finally {globalThis.document=previous;}
});

test("reward collapse survives quantity updates and re-enabling restores the retained count", () => {
  const previous=globalThis.document;const doc=rewardDocument();globalThis.document=doc;
  const options={reward_quantities:1,rewards_supply_medical:1,medical_packages:4};
  const metadata={rewards:[{key:"rewards_supply_medical",label:"Medical",count:7}],reward_quantities:[medicalCount]};
  try {
    rewardControls(metadata,options,(key,value)=>{options[key]=value;syncRewardControls(metadata,options,null);});
    const button=doc.root.querySelector('[data-category-expand="rewards_supply_medical"]');
    const body=doc.root.querySelector('[data-reward-configuration="rewards_supply_medical"]');
    const number=doc.root.querySelector('[data-reward-number="medical_packages"]');
    button.listeners.click();assert.equal(body.hidden,true);
    options.medical_packages=7;syncRewardControls(metadata,options,null);
    assert.equal(body.hidden,true);assert.equal(number.value,7);
    options.rewards_supply_medical=0;syncRewardControls(metadata,options,null);
    assert.equal(button.disabled,false);assert.equal(body.disabled,true);assert.equal(number.value,7);
    options.rewards_supply_medical=1;syncRewardControls(metadata,options,null);
    assert.equal(body.hidden,false);assert.equal(number.value,7);
    assert.equal(doc.root.querySelector('[data-count="rewards_supply_medical"]').textContent,"—");
  } finally {globalThis.document=previous;}
});

test("single-category settings have one owner while multi-category controls remain shared", () => {
  for (const [key,owner] of [["mutant_discovery_count","checks_mutant_first_kills"],
    ["faction_discovery_mode","checks_faction_first_kills"],["artefact_extra_ceiling","checks_artefacts"],
    ["kill_milestones","checks_kill_milestones"],["side_task_milestones","checks_side_task_milestones"],
    ["initial_firearm_class","rewards_starting_gear_unlocks"],["initial_helmet_class","rewards_starting_gear_unlocks"],
    ["shared_faction_goodwill","rewards_faction_reputation"],["combined_skill_rewards","rewards_stat_levels"],
    ["progressive_tool_receipts","rewards_progressive_tools"],["zone_unlock_travel","rewards_zone_keys"],
    ["settlement_reputation_logic","checks_settlements"]]) assert.equal(configurationOwner(key),owner,key);
  for (const key of ["equipment_check_condition","tool_use_permissions","grind_profile","permission_supplies",
    "reward_previews","randomized_stash_loot","pda_tracker","generation_preview"])
    assert.equal(configurationOwner(key),null,key);
});

test("category setting placement is singular and discovery pickers preserve other groups' exclusions", () => {
  const previous=globalThis.document,oldOption=globalThis.Option;
  const doc=rewardDocument();globalThis.document=doc;
  globalThis.Option=class {constructor(text,value){const option=doc.createElement("option");option.textContent=text;option.value=value;return option;}};
  const options={checks_mutant_first_kills:1,checks_faction_first_kills:1,checks_artefacts:1,
    rewards_starting_gear_unlocks:1,equipment_class_progression:1,initial_firearm_class:0,
    discovery_exclusions:["mutant:dog","faction:bandit","artefact:af_medusa"]};
  const metadata={advanced:[{key:"mutant_discovery_count",label:"Distinct mutant count",maximum:25},
    {key:"initial_firearm_class",label:"Starting firearm tier",choices:["None","A","B","C","D"]},
    {key:"grind_profile",label:"Grind profile",choices:["Custom","Short"]}],
    discovery_types:[{group:"mutant",token:"mutant:dog"},{group:"faction",token:"faction:bandit"},
      {group:"artefact",token:"artefact:af_medusa"}],help:{}};
  const addContainer=id=>{const node=doc.createElement("div");node.id=id;doc.root.append(node);return node;};
  try {
    const staging=addContainer("category-settings-staging");addContainer("advanced-options");
    const persistent=doc.createElement("label");persistent.dataset.config="kill_milestones";persistent.dataset.persistentConfig="";
    const input=doc.createElement("input");input.value="5, 15";let calls=0;
    input.addEventListener("input",()=>calls++);persistent.append(input);staging.append(persistent);
    const keys=["checks_mutant_first_kills","checks_faction_first_kills","checks_artefacts","checks_kill_milestones","rewards_starting_gear_unlocks"];
    let cards=[];
    const createCards=()=>{cards=keys.map(key=>categoryCard({key,label:key,count:1},options,()=>{},key.startsWith("checks_")?"check":"reward").card);doc.root.append(...cards);};
    const change=(key,value)=>{options[key]=value;};
    createCards();advancedOptions(metadata,options,change);mountCategorySettings(metadata,options,change);
    const tier=doc.root.querySelector('[data-config="initial_firearm_class"]');
    assert.equal(tier.parentElement.id,"settings-rewards_starting_gear_unlocks");
    const select=tier.children[0];select.value="0";select.listeners.change();assert.equal(options.initial_firearm_class,0);
    assert.equal(persistent.parentElement.id,"settings-checks_kill_milestones");
    assert.equal(doc.getElementById("advanced-options").children.length,1);
    assert.equal(doc.getElementById("advanced-options").children[0].dataset.config,"grind_profile");
    const mutant=doc.root.querySelector('[data-discovery-group="mutant"]');
    mutant.children[0].selected=false;mutant.listeners.change();
    assert.deepEqual(options.discovery_exclusions,["faction:bandit","artefact:af_medusa"]);
    mutant.listeners.mousedown({target:mutant.children[0],button:0,preventDefault(){}});
    assert.deepEqual(options.discovery_exclusions,["faction:bandit","artefact:af_medusa","mutant:dog"]);
    mountCategorySettings(metadata,options,change);
    assert.equal(doc.root.querySelectorAll("[data-discovery-group]").length,3);
    parkCategorySettings();assert.equal(persistent.parentElement,staging);
    // Preset rendering replaces cards, but persistent inputs keep their one listener.
    for (const card of cards) doc.root.children=doc.root.children.filter(child=>child!==card);
    createCards();advancedOptions(metadata,options,change);mountCategorySettings(metadata,options,change);
    assert.equal(doc.root.querySelectorAll('[data-config="initial_firearm_class"]').length,1);
    assert.equal(doc.root.querySelectorAll("[data-discovery-group]").length,3);
    assert.equal(persistent.parentElement.id,"settings-checks_kill_milestones");
    assert.equal(input.value,"5, 15");input.listeners.input();assert.equal(calls,1);
  } finally {globalThis.document=previous;globalThis.Option=oldOption;}
});

function playtimeDocument() {
  const doc=rewardDocument();
  const html=readFileSync(new URL('../../web/generator/playtime.html',import.meta.url),'utf8');
  for (const match of html.matchAll(/\bid="([^"]+)"/g)) {
    const element=doc.createElement('div');element.id=match[1];doc.root.append(element);
  }
  return doc;
}
const timeResult=(hours=10)=>({estimates:{goal_hours:[hours,hours*2],completion_hours:[hours*2,hours*4],
  sessions:[2,4],assumptions:{session_hours:3},method:'Scenario bounds, not measured time.',breakdown_hours:{map_travel:5}},validation_error:''});
const timeMetadata={presets:{standard:{goal:4,kill_milestones:[10],side_task_milestones:[5],discovery_exclusions:[]}},
  goals:[{value:4,label:'Living Legend'}],help:{},assumptions:{session_hours:{default:2,minimum:1,maximum:12,description:'Time per playing session.'}}};
function previewClock() {
  let pending;
  return {schedule:callback=>{pending=callback;return 1;},cancel:()=>{pending=null;},
    flush:()=>{const callback=pending;pending=null;return callback();}};
}

test('playtime calculator has its own route and all planning pages link to it',()=>{
  const home=readFileSync(new URL('../../web/generator/index.html',import.meta.url),'utf8');
  assert.doesNotMatch(home,/id="playtime"|id="assumption-options"|id="goal-range"/);
  for (const file of ['index.html','checks.html','explorer.html','playtime.html']) {
    const html=readFileSync(new URL(`../../web/generator/${file}`,import.meta.url),'utf8');
    assert.match(html,/href="\/playtime"/);assert.doesNotMatch(html,/href="\/?#playtime"/);
  }
  const page=readFileSync(new URL('../../web/generator/playtime.html',import.meta.url),'utf8');
  assert.match(page,/id="assumption-options"/);assert.match(page,/id="sessions-summary"/);
});

test('calculator changes only assumptions, keeps the full draft and updates the separate result panel',async()=>{
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const doc=playtimeDocument();globalThis.document=doc;
  const storage=draftStorage();saveDraft(navigationDraft,storage);globalThis.window={sessionStorage:storage};
  const calls=[],clock=previewClock();
  try {
    const change=await startPlaytime(async(url,request)=>{calls.push([url,request]);return {ok:true,json:async()=>url==='/api/metadata'?timeMetadata:timeResult(request&&JSON.parse(request.body).assumptions.session_hours===4?20:10)};},clock);
    assert.equal(doc.getElementById('goal-range').textContent,'10–20 h');
    assert.equal(doc.getElementById('sessions-summary').textContent,'2–4');
    const slider=doc.getElementById('assumption-session_hours');slider.value='4';slider.listeners.input();
    assert.equal(doc.getElementById('goal-range').textContent,'—');
    assert.equal(slider.parentElement.children[0].children[1].textContent,'4 h');
    await clock.flush();
    assert.equal(doc.getElementById('goal-range').textContent,'20–40 h');
    assert.equal(doc.getElementById('estimate-method').textContent,timeResult().estimates.method);
    assert.deepEqual(loadDraft(storage).draft,{version:1,...navigationDraft,assumptions:{session_hours:4}});
    assert.deepEqual(JSON.parse(calls.at(-1)[1].body).options,navigationDraft.options);
    assert.deepEqual(calls.map(row=>row[0]),['/api/metadata','/api/preview','/api/preview']);
    assert.equal(typeof change,'function');
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;}
});

test('calculator debounces rapid edits and rejects stale results and stale failures',async()=>{
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const doc=playtimeDocument();globalThis.document=doc;globalThis.window={sessionStorage:draftStorage()};
  const clock=previewClock(),pending=[];let initialized=false;
  try {
    const change=await startPlaytime(async url=>{
      if (url==='/api/metadata') return {ok:true,json:async()=>timeMetadata};
      if (!initialized) {initialized=true;return {ok:true,json:async()=>timeResult()};}
      return new Promise(resolve=>pending.push(resolve));
    },clock);
    change('session_hours',4);change('session_hours',5);
    assert.equal(pending.length,0);
    const older=clock.flush();assert.equal(pending.length,1);
    change('session_hours',6);const newer=clock.flush();
    pending[1]({ok:true,json:async()=>timeResult(30)});await newer;
    pending[0]({ok:true,json:async()=>timeResult(1)});await older;
    assert.equal(doc.getElementById('goal-range').textContent,'30–60 h');
    change('session_hours',7);const failedOld=clock.flush();
    change('session_hours',8);const successfulNew=clock.flush();
    pending[3]({ok:true,json:async()=>timeResult(40)});await successfulNew;
    pending[2]({ok:false,json:async()=>({error:'Old error'})});await failedOld;
    assert.equal(doc.getElementById('goal-range').textContent,'40–80 h');
    assert.doesNotMatch(doc.getElementById('connection').textContent,/Old error/);
    change('session_hours',9);const failedNew=clock.flush();
    pending[4]({ok:false,json:async()=>({error:'Invalid assumption'})});await failedNew;
    assert.equal(doc.getElementById('goal-range').textContent,'—');
    assert.match(doc.getElementById('connection').textContent,/Invalid assumption/);
    const draft=loadDraft().draft;
    assert.deepEqual(draft.options,timeMetadata.presets.standard);assert.equal(draft.assumptions.session_hours,9);
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;}
});

test('calculator keeps capacity diagnostics and reports failed browser storage',async()=>{
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const doc=playtimeDocument();globalThis.document=doc;
  const storage={getItem:()=>{throw Object.assign(new Error(),{name:'SecurityError'});},setItem:()=>{throw Object.assign(new Error(),{name:'QuotaExceededError'});}};
  globalThis.window={sessionStorage:storage};const clock=previewClock();
  try {
    const change=await startPlaytime(async url=>({ok:true,json:async()=>url==='/api/metadata'?timeMetadata:{...timeResult(),validation_error:'Over capacity'}}),clock);
    assert.match(doc.getElementById('draft-context').textContent,/Standard preset/);
    assert.equal(doc.getElementById('draft-status').hidden,false);
    assert.match(doc.getElementById('connection').textContent,/Budget warning/);
    change('session_hours',4);await clock.flush();
    assert.match(doc.getElementById('draft-status').textContent,/storage is unavailable/);
    assert.equal(doc.getElementById('goal-range').textContent,'10–20 h');
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;}
});

test('calculator default timers call browser functions without an invalid object receiver',async()=>{
  const oldDocument=globalThis.document,oldWindow=globalThis.window;
  const oldSchedule=globalThis.setTimeout,oldCancel=globalThis.clearTimeout;
  const doc=playtimeDocument();globalThis.document=doc;globalThis.window={sessionStorage:draftStorage()};
  let queued,cancels=0;
  globalThis.setTimeout=function(callback,delay){assert.equal(this,undefined);assert.equal(delay,150);queued=callback;return 1;};
  globalThis.clearTimeout=function(){assert.equal(this,undefined);cancels++;};
  try {
    const change=await startPlaytime(async url=>({ok:true,json:async()=>url==='/api/metadata'?timeMetadata:timeResult()}));
    change('session_hours',4);await queued();
    assert.equal(cancels,1);assert.equal(doc.getElementById('goal-range').textContent,'10–20 h');
  } finally {globalThis.document=oldDocument;globalThis.window=oldWindow;globalThis.setTimeout=oldSchedule;globalThis.clearTimeout=oldCancel;}
});

test('workbench redirects a legacy playtime bookmark reached by a same-document hash change',async()=>{
  const oldWindow=globalThis.window,oldFetch=globalThis.fetch;
  const listeners={},destinations=[];
  const page={location:{hash:'#catalogue',replace:path=>destinations.push(path)},
    addEventListener:(event,callback)=>{listeners[event]=callback;}};
  globalThis.window=page;globalThis.fetch=()=>new Promise(()=>{});
  try {
    await import('../../web/generator/app.js?legacy-hash-navigation');
    assert.equal(typeof listeners.hashchange,'function');
    page.location.hash='#playtime';listeners.hashchange();
    assert.deepEqual(destinations,['/playtime']);
  } finally {globalThis.window=oldWindow;globalThis.fetch=oldFetch;}
});

test('legacy calculator navigation redirects initial bookmarks and leaves other anchors alone',async()=>{
  const {redirectLegacyCalculator}=await import('../../web/generator/legacy_navigation.js');
  for (const hash of ['#playtime','#catalogue','#playtime-other','']) {
    const destinations=[],listeners={};
    const page={location:{hash,replace:path=>destinations.push(path)},
      addEventListener:(event,callback)=>{listeners[event]=callback;}};
    assert.equal(redirectLegacyCalculator(page),hash==='#playtime');
    assert.deepEqual(destinations,hash==='#playtime'?['/playtime']:[]);
    page.location.hash='#catalogue';listeners.hashchange();
    assert.equal(destinations.length,hash==='#playtime'?1:0);
  }
});

test('story category badges prefer display counts while canonical counts stay compatible',()=>{
  const metadata={checks:[],rewards:[]};
  const result={check_counts:{checks_story_milestones:52},check_display_counts:{checks_story_milestones:20,checks_mortal_sin:22,checks_operation_afterglow:10}};
  for (const [key,count] of Object.entries(result.check_display_counts))
    assert.equal(categoryCount({key,count:99},metadata,{[key]:1},result),count);
});

test('story explorer filters separate all chains despite the shared native category',()=>{
  const row=logicCheck('Story: Mortal Sin');row.category='checks_story_milestones';row.display_category='checks_mortal_sin';
  const metadata={checks:[{key:'checks_story_milestones',label:'Living Legend'},{key:'checks_mortal_sin',label:'Mortal Sin'}]};
  const result={checks:[row],logic_context:logicContext};
  assert.equal(matchingChecks(result,metadata,{category:'checks_mortal_sin'}).length,1);
  assert.equal(matchingChecks(result,metadata,{category:'checks_story_milestones'}).length,0);
  assert.deepEqual(checkFacets(result,metadata).categories,[metadata.checks[1]]);
});

test("standalone is an explicit output choice and survives explorer navigation", () => {
  assert.equal(playMode().mode, "archipelago");
  assert.equal(playMode("unknown").mode, "archipelago");
  let saved;
  const storage = {setItem: (_, text) => {saved = text;}, getItem: () => saved};
  const options = {goal: 1, kill_milestones: [], side_task_milestones: [], discovery_exclusions: []};
  saveDraft({mode: "standalone", name: "Owen", seed: "1", preset: "standard", assumptions: {}, options}, storage);
  const {draft} = loadDraft(storage);
  const solo = playMode(draft.mode);
  assert.equal(solo.mode, "standalone");
  assert.deepEqual(draft.options, options);
  assert.match(solo.setup, /MO2/);
  assert.match(solo.button, /standalone/);
  assert.match(playMode("archipelago").setup, /Disable any standalone/);
});
