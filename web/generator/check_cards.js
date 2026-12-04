import { checkCategory, checkReferences, checkSummary, unlockLabel } from "./check_model.js";

function node(tag,text,className="") {
  const element=document.createElement(tag);
  element.textContent=text;
  if (className) element.className=className;
  return element;
}

function list(values) {
  const ul=node("ul","");
  for (const value of values) ul.append(node("li",value));
  return ul;
}

function disclosure(title,body) {
  const details=node("details", "", "logic-disclosure");
  details.append(node("summary",title),body);
  return details;
}

function requirementList(parts,context) {
  const ul=node("ul","","logic-requirements");
  for (const part of parts) {
    const li=node("li",part.text);
    if (part.regions.length) {
      const names=part.regions.map(id=>context.regions[id].name);
      li.append(node("p",names.join(" · "),"logic-region-names"));
    }
    ul.append(li);
  }
  return ul;
}

function travelDetails(regions,context) {
  const body=node("div","","logic-travel");
  body.append(node("p","Each region also needs a reachable route through the connected map graph. Owning its key alone does not bypass intermediate regions or story gates.","section-note"));
  for (const id of regions) {
    const region=context.regions[id], section=node("div","");
    section.append(requirementList(region.requirements,context));
    if (!region.requirements.length) section.append(node("p","No additional AP entrance item gate."));
    section.append(node("p",`Connected regions: ${region.adjacent.map(key=>context.regions[key].name).join(" · ")}`,"section-note"));
    const regionGuide=disclosure(region.name,section);
    regionGuide.open=regions.length<=3;
    body.append(regionGuide);
  }
  const guide=disclosure(`Travel gates · ${regions.length} referenced region(s)`,body);
  guide.open=regions.length<=3;
  return guide;
}

function sourceDetails(group,context) {
  const body=node("div", "", "logic-sources");
  body.append(node("p","Only reliable, non-excluded source types are listed. A listed region supports an opportunity, not a guaranteed spawn or encounter probability.","section-note"));
  for (const row of context.sources[group]) {
    const entry=node("p", "", "logic-source");
    entry.append(node("strong",row.name),node("span",row.regions.map(id=>context.regions[id].name).join(" · ")));
    body.append(entry);
  }
  return disclosure(`Supported ${group} source types · ${context.sources[group].length}`,body);
}

function eventDetails(items,context) {
  const events=items.filter(name=>context.events?.[name]);
  if (!events.length) return null;
  const body=node("div", "", "logic-travel");
  body.append(node("p","These are local game events, not AP network reward slots. Their referenced regions have the travel gates listed above.","section-note"));
  for (const name of events) {
    body.append(node("h4",name),requirementList(context.events[name],context));
  }
  return disclosure("How to obtain the required story events",body);
}

export function checkCard(row,metadata,context) {
  const detail=row.logic_details, policy=detail.placement;
  const card=node("details","","logic-card");
  const summary=node("summary",""), heading=node("div","","logic-card-heading");
  const category=metadata.checks.find(group=>group.key===checkCategory(row))?.label ?? row.category;
  heading.append(node("span",category,"eyebrow"),node("h3",row.name));
  const badge=node("span",policy.filler_only ? "Filler only" : "Progression permitted",
    `logic-policy ${policy.filler_only ? "filler" : "progression"}`);
  heading.append(badge);
  const refs=checkReferences(row,context);
  summary.append(heading,node("p",checkSummary(row,context),"logic-preview"),
    node("span","View access, reward policy and completion", "logic-expand"));
  card.append(summary);
  const body=node("div","","logic-card-body"), access=node("section",""), observed=node("section","");
  access.append(node("h4","AP placement access"),node("p","All clauses below apply. Alternatives within a clause are marked EITHER / OR.","section-note"));
  access.append(detail.requirements.length ? requirementList(detail.requirements,context) : node("p","No extra activity prerequisite in these settings."));
  if (refs.regions.length) access.append(travelDetails(refs.regions,context));
  const eventGuide=eventDetails(refs.items,context);
  if (eventGuide) access.append(eventGuide);
  if (detail.source_group) access.append(sourceDetails(detail.source_group,context));
  observed.append(node("h4","What completes it in GAMMA"),node("p",detail.detection),node("h4","What rewards can be placed here"));
  observed.append(node("p",policy.filler_only ? "Filler only. Progression and useful rewards are excluded." :
    "Progression and useful rewards are permitted by this check’s general policy. The restrictions below and AP’s dependency-safe fill still apply."));
  if (policy.reasons.length) observed.append(list(policy.reasons));
  if (policy.restrictions.length) observed.append(list(policy.restrictions));
  if (policy.blocked_items.length) observed.append(disclosure(`Static reward exclusions · ${policy.blocked_items.length} enabled types`,list(policy.blocked_items.map(name=>unlockLabel(name,metadata)))));
  observed.append(node("p","This is a settings explanation, not a live availability report or a generated reward placement. An unlock cannot be placed behind its own requirement.","section-note"));
  body.append(access,observed);card.append(body);
  return card;
}
