const collate = new Intl.Collator("en", {numeric:true, sensitivity:"base"});
export const checkCategory = row => row.display_category ?? row.category;

export function unlockLabel(name,metadata) {
  const faction=name.startsWith("Faction Goodwill: ") ? name.slice("Faction Goodwill: ".length) : "";
  const display=metadata.discovery_types?.find(row=>row.token===`faction:${faction}`);
  return display ? `Faction Goodwill: ${display.name}` : name;
}

export function checkSummary(row,context) {
  const parts=row.logic_details.requirements.slice(0,2).map(part=>{
    const names=part.regions.map(id=>context.regions[id].name);
    return part.text+(names.length && names.length<=3 ? ` ${names.join(" / ")}.` : "");
  });
  const region=context.regions[row.level];
  if (region) parts.unshift(...region.requirements.map(part=>part.text));
  return parts.slice(0,3).join(" ") || "No additional activity permission; travel requirements still apply.";
}

export function checkReferences(row, context) {
  // Follow explanatory references, never evaluate them as an availability predicate.
  const parts=[...row.logic_details.requirements], regions=new Set(), items=new Set(), travel=[];
  for (let index=0;index<parts.length;index++) {
    const part=parts[index];
    const append=entries=>{parts.push(...entries);travel.push(...entries);};
    for (const id of part.regions) if (!regions.has(id)) {
      regions.add(id);append(context.regions[id].requirements);
    }
    for (const name of part.items) if (!items.has(name)) {
      items.add(name);append(context.events?.[name] ?? []);
    }
  }
  return {regions:[...regions], items:[...items], travel};
}

export function matchingChecks(result, metadata, filters = {}) {
  const labels = Object.fromEntries(metadata.checks.map(row=>[row.key,row.label]));
  const query = (filters.search ?? "").trim().toLowerCase();
  return result.checks.filter(row => {
    const {regions,items,travel} = checkReferences(row,result.logic_context);
    const detail = row.logic_details, policy = detail.placement;
    if (filters.category && checkCategory(row) !== filters.category) return false;
    if (filters.region && !regions.includes(filters.region)) return false;
    if (filters.unlock && !items.includes(filters.unlock)) return false;
    if (filters.policy && policy.filler_only !== (filters.policy === "filler")) return false;
    const text = [row.name,labels[checkCategory(row)],detail.detection,...items,
      ...regions.map(id=>result.logic_context.regions[id].name),
      ...[...detail.requirements,...travel].map(part=>part.text),
      ...policy.reasons,...policy.restrictions,...policy.blocked_items].join(" ").toLowerCase();
    return text.includes(query);
  }).sort((a,b)=>collate.compare(a.name,b.name));
}

export function checkFacets(result, metadata) {
  const refs = result.checks.map(row=>checkReferences(row,result.logic_context));
  const unique = values => [...new Set(values)].sort(collate.compare);
  return {
    categories:metadata.checks.filter(group=>result.checks.some(row=>checkCategory(row)===group.key)),
    regions:unique(refs.flatMap(row=>row.regions)).map(id=>({key:id,label:result.logic_context.regions[id].name}))
      .sort((a,b)=>collate.compare(a.label,b.label)),
    unlocks:unique(refs.flatMap(row=>row.items)),
  };
}

export function checkPage(rows, page, size = 20) {
  const pages = Math.max(1,Math.ceil(rows.length/size));
  const current = Math.max(0,Math.min(page,pages-1));
  return {rows:rows.slice(current*size,(current+1)*size),current,pages};
}
