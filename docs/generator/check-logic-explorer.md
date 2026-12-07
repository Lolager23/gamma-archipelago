# Check logic explorer

Open **Check explorer** from the local generator. It reads the current browser
draft and uses the same validated configuration as the seed workbench. A direct
link without a saved draft explicitly uses Standard. It does not inspect the
active game, reveal a seed's placements or change either player's progress.

Each card separates:

- **AP placement access:** equipment tiers and additional receipts from the
  configured starting tier; workshop, recipe, tool and story permissions; AP
  goodwill assumptions; all-region and alternative-source requirements.
- **Travel gates:** the zone key, calibration and native shutdown requirements
  of referenced regions, plus connected map neighbours. An owned destination key
  does not bypass intermediate regions. Local-event guides explain obtaining the
  psi device, Sakharov calibration, X16 and X19 requirements separately.
- **What completes it in GAMMA:** the actual observation, distinct-type counting,
  weapon-part condition, active knife condition, or outfit/helmet condition.
  Condition descriptions inherit the archived shared threshold and reflect the
  native zero threshold when the class-permission contract is disabled.
  Settlement goodwill and
  firearm repair tools are planning-only. The current adapter still applies
  north/goodwill routes to some late equipment checks; observed exoskeleton wear
  explicitly bypasses its AP route assumptions. These distinctions are stated
  on the relevant cards. Upgrade counters observe new installations after their
  initial per-item baseline, rather than counting pre-existing installations.
- **Reward policy:** filler-only protection and its reasons, or permission for
  progression/useful items subject to static exclusions and dependency-safe fill.
  Opening equipment/workshop permissions and expensive shop contracts have their
  own restrictions. Only enabled reward types appear in the exclusion list.

Generic discoveries include the reliable, non-excluded named source roster and
its supporting regions. Mutant quotas show the diversity budget: three types in
Cordon and two additional slots per reachable source region. Matching distinct
types to supported regions still matters; these are not spawn probabilities.

Search includes access clauses, reward restrictions, native completion and travel
or story dependencies. Category, referenced region, referenced unlock/event and
reward-policy filters combine. A reference can be in an alternative route; it
does not mean every listed key is required simultaneously. Cards paginate in
natural numeric order, and native disclosures support keyboard expansion.

This is a read-only explanation projection, not another progression solver.
It uses the shared catalogue, equipment, readiness, settlement, source and
protected-check helpers. Static item restrictions are compared against the real
APWorld's item rules for every enabled check/reward pair in representative
configurations. Access regressions exercise actual Class D and exoskeleton rules.
The API preserves existing catalogue fields and adds `logic_details` plus shared
`logic_context`; see [the preview contract](generator-preview-contract.md).

Some clause builders exceed the usual 40-line function target because readable
category tables and literal explanations account for most of their length. They
keep one responsibility each: equipment, practical readiness, travel, placement
policy or native observation. They neither evaluate live availability nor own
mutable game/session state; the world and game adapter retain those responsibilities.

Actual sphere order and reward placement are established when AP generates the
seed, including paced progression. This page does not assign sphere numbers or
claim current in-game availability. In-game acceptance remains Owen's responsibility.
