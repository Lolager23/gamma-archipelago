# Generator merge review — 4 December 2026

Owen authorized sequential review, corrections and merging of #139, #140 and
#141, while preserving the active session, developer panel and normal game.
This is source review and automated verification, not native gameplay acceptance.

## #139 — discovery settings and capacity

Reviewed configuration/wire compatibility, category selection, independent
condition/profile settings, native threshold consumers, UI controls and pool
capacity diagnostics. The catalogue adds presentation metadata without changing
existing catalogue fields or published IDs. No blocking source issue was found.
Windows/Linux verification passed at the reviewed head
`eac913a27aa4975edca4a0782d3309096981166a`; the prospective merge tree equalled
that tested source tree. Merged as `d4d51fba994aa4f82d3b94ec4cb9cc5a9ae286b9`.

## #140 — check logic explorer

Reviewed the shared-rule explanation projection, static placement policy parity,
alternative-route filtering, bounded reference traversal, DOM text handling and
native completion descriptions. Four reproducing cases failed before correction:
knife descriptions omitted their active-use/condition trigger, and condition
descriptions did not reflect archived shared-threshold inheritance or the native
zero threshold when the equipment-class contract is disabled.

The descriptions now match those native paths. This changes explanatory text,
not game gates or observed checks. Review also reproduced Full Story displaying
zero for Mortal Sin/Afterglow and filtering all three chains as Living Legend.
The preview now supplies separate display categories/counts while retaining
canonical categories/counts for logic, compatibility and playtime estimation.
Affected verification against the merged main
base passed lint, format, typing, catalogue build, 111 Python cases and 44 Node
cases. Changed Python modules passed their independent coverage gates; the
corrected explanation module reached 100% line and branch coverage. Current-head
Windows/Linux CI and merge-tree equality are checked before merging.

The corrected #140 head `df71478e84004b389ff1806ddf945a909abc6340` passed both
CI jobs and merged as `64ea51a9adfa82f4fc60cbec64b7e30cc71c2986`; its merge tree
equalled the reviewed/tested head.

## #141 — dedicated playtime page

Reviewed draft preservation, estimation-only assumptions, response ordering,
browser timer bindings, asset routing and legacy navigation. A reproducing
workbench test failed because legacy bookmarks only redirected at initial load,
not when the fragment changed on an already-open page. A small navigation module
now handles both entry paths without reading or mutating draft data.

The reviewed main changes were merged into this PR. The test-file conflict was
resolved by retaining both the story-category regressions and all calculator
regressions; the resulting 51 Node cases pass. Affected verification against main
also passed lint, format, typing, catalogue build and 111 Python cases, with 100%
line/branch coverage for the changed HTTP module. Current-head Windows/Linux CI
and prospective merge-tree equality remain the final merge gates. The active
planner, game, companion and user AP server are not restarted by this review.

## Isolation and evidence

Reviews use a separate checkout and private AP test runtime under GAMMAAPTools.
Reports, reviewed-head metadata and merge-tree records remain outside Git.
No installed game/mod/APWorld/companion files, active server/session data, saves,
profiles or local developer-panel files were changed. The original source
checkout's existing untracked `.codex/` directory is preserved. No game was
launched or loaded, and no full release sweep was requested or run.
