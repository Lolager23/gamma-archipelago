import { explorerData } from "./explorer_data.js";
import { checkFacets, matchingChecks, checkPage, unlockLabel } from "./check_model.js";
import { checkCard } from "./check_cards.js";

const $=id=>document.getElementById(id);

function selectOptions(id,rows) {
  for (const row of rows) $(id).append(new Option(row.label,row.key));
}

export async function startCheckExplorer(fetchPage=fetch) {
  const {metadata,result,context,draftError}=await explorerData(fetchPage);
  $("draft-context").textContent=context;
  $("draft-status").textContent=draftError;
  $("draft-status").hidden=!draftError;
  const facets=checkFacets(result,metadata);
  selectOptions("filter-category",facets.categories);
  selectOptions("filter-region",facets.regions);
  selectOptions("filter-unlock",facets.unlocks.map(name=>({key:name,label:unlockLabel(name,metadata)})));
  const filler=result.checks.filter(row=>row.logic_details.placement.filler_only).length;
  $("check-total").textContent=result.checks.length;
  $("progression-total").textContent=result.checks.length-filler;
  $("filler-total").textContent=filler;
  let page=0;
  const render=()=>{
    const filters={search:$("search").value,category:$("filter-category").value,
      region:$("filter-region").value,unlock:$("filter-unlock").value,policy:$("filter-policy").value};
    const matches=matchingChecks(result,metadata,filters), slice=checkPage(matches,page);
    page=slice.current;
    $("check-list").replaceChildren(...slice.rows.map(row=>checkCard(row,metadata,result.logic_context)));
    $("roster-count").textContent=`${matches.length} of ${result.checks.length} checks`;
    $("page-status").textContent=`Page ${page+1} of ${slice.pages}`;
    $("previous-page").disabled=page===0;
    $("next-page").disabled=page+1===slice.pages;
    $("empty-results").hidden=matches.length!==0;
  };
  for (const id of ["search","filter-category","filter-region","filter-unlock","filter-policy"])
    $(id).addEventListener(id==="search" ? "input" : "change",()=>{page=0;render();});
  $("reset-filters").addEventListener("click",()=>{
    for (const id of ["search","filter-category","filter-region","filter-unlock","filter-policy"]) $(id).value="";
    page=0;render();
  });
  $("previous-page").addEventListener("click",()=>{page--;render();$("catalogue").scrollIntoView({block:"start"});});
  $("next-page").addEventListener("click",()=>{page++;render();$("catalogue").scrollIntoView({block:"start"});});
  $("connection").textContent=result.validation_error ? `Budget warning: ${result.validation_error} Logic explanations remain available.` :
    "Using your current draft. Edit settings in the seed workbench, then return here to refresh the explanations.";
  render();
}

if (typeof window!=="undefined") startCheckExplorer().catch(error=>{
  $("connection").textContent=`Check explorer unavailable: ${error.message}`;
  $("connection").className="validation error";
  $("roster-count").textContent="Unavailable";
});
