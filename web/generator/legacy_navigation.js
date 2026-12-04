// Bookmarks may change only the fragment after the workbench has already started.
export function redirectLegacyCalculator(browserWindow) {
  const redirect=()=>{
    const legacy=browserWindow.location.hash==="#playtime";
    if (legacy) browserWindow.location.replace("/playtime");
    return legacy;
  };
  browserWindow.addEventListener("hashchange",redirect);
  return redirect();
}
