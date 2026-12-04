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
