import { $, explainStaticControls } from "./ui.js";
import { assumptionOptions, showEstimates } from "./playtime_ui.js";
import { explorerData } from "./explorer_data.js";
import { saveDraft } from "./draft_storage.js";

export async function startPlaytime(fetchPage=fetch, timers={
  schedule:(callback,delay)=>setTimeout(callback,delay),cancel:id=>clearTimeout(id),
}) {
  const loaded=await explorerData(fetchPage);
  const {metadata,context,options}=loaded;
  const draft=loaded.draft ?? {options,name:"GammaPlayer",seed:"20261119",preset:"standard"};
  let assumptions={...loaded.result.estimates.assumptions}, revision=0, timer;
  $("draft-context").textContent=context;
  explainStaticControls(metadata);
  const warning=error=>{
    $("draft-status").textContent=error;
    $("draft-status").hidden=!error;
  };
  const render=result=>{
    showEstimates(result);
    $("connection").textContent=result.validation_error
      ? `Budget warning: ${result.validation_error} Playtime estimates remain available.`
      : "Estimates use your current generator settings. Assumption changes are kept in your browser draft when storage is available.";
  };
  const refresh=async(expected)=>{
    try {
      const response=await fetchPage("/api/preview",{method:"POST",headers:{"Content-Type":"application/json"},
        body:JSON.stringify({options,assumptions})});
      const result=await response.json();
      if (!response.ok) throw new Error(result.error || "Playtime estimates could not be calculated.");
      if (expected===revision) render(result);
    } catch(error) {
      if (expected===revision) $("connection").textContent=`Estimate unavailable: ${error.message}`;
    }
  };
  const change=(key,value)=>{
    assumptions={...assumptions,[key]:value};
    warning(saveDraft({...draft,assumptions}));
    const expected=++revision;
    showEstimates(null);
    $("connection").textContent="Updating estimates…";
    timers.cancel(timer);
    timer=timers.schedule(()=>refresh(expected),150);
  };
  assumptionOptions(metadata.assumptions,assumptions,change);
  warning(loaded.draftError);
  render(loaded.result);
  return change;
}

if (typeof window!=="undefined") startPlaytime().catch(error=>{
  showEstimates(null);
  $("connection").textContent=`Calculator unavailable: ${error.message}`;
  $("connection").className="validation error";
});
