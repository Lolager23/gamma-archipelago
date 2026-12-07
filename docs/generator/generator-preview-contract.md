# Local settings preview contract

POST /api/preview accepts the existing options and assumptions object. Well-typed
settings with an overfilled optional reward budget return HTTP 200 with the normal
current-settings preview plus validation_error and a pool_budget containing
useful_requested, useful_shortfall, total_shortfall and filler_only_checks. This
is a diagnostic preview, not approval to generate. The browser must disable YAML
export and seed generation while validation_error is nonempty. Those two endpoints
continue to validate strictly and reject an overfilled pool with HTTP 400.
Malformed options and unsupported contracts continue to return HTTP 400. Existing
successful preview fields retain their meaning. No server/session is started.

Saved regression requests exercise the real local handler and the same strict
Python budgeting boundary; no external API or hosted workspace is involved.

## Check logic explanations

The preview adds `logic_details` to each enabled network check, preserving the
existing catalogue `logic` field. It contains `requirements`
(a conjunction of explanatory clauses, each with `text`, canonical reward `items`
and region `regions` references), `placement` (`filler_only`, `reasons`,
`blocked_items` and `restrictions`), and the native `detection` explanation.
Clauses explicitly describe alternatives and counts; they are presentation data,
not executable rules or a second inventory/state owner. Starting class permissions
are reflected in the required additional receipt counts.

The additive `logic_context` contains shared region travel requirements, local
`events` acquisition clauses, and the
reliable, non-excluded discovery source rosters. Source regions are opportunities
used by the world, not spawn probabilities. The generic mutant explanation also
states the regional diversity cap. Local calibration and shutdown events are
identified as game events, not network reward slots.

The check explorer filters by category, referenced region/unlock/event and filler policy.
It distinguishes AP planning requirements from native completion. It does not
claim a check is currently reachable, reveal item placements or promise that a
particular item can be filled there. The upstream reachability fill must still
prevent dependency cycles; static placement permission alone does not prove that.
The settings preview has no live game/server state. No generation, session switch
or game mutation occurs. Existing preview fields and the reward explorer remain
compatible. Tests compare explanation policies with actual APWorld item rules.

Each check also includes a `display_category`. The additive `check_display_counts`
maps every check toggle to its displayed count, including zero. The three story
chains use their own display categories; canonical `category` and `check_counts`
remain unchanged for compatibility and playtime estimation. Older clients can
ignore these fields; UI consumers fall back to canonical categories/counts when
reading an older preview.
