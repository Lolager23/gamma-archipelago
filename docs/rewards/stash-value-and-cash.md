# AP stash value and cash

Unclaimed AP packages keep their original, frozen contents and receive a varied
bonus with at least the same nominal item value. This targets twice the loot value,
not two copies of every item. Unique progression items remain single. Every newly
claimed AP package additionally pays the configured `stash_cash_rubles` amount;
the default remains 5,000 RU. The setting accepts whole amounts from zero to
1,000,000 RU, with zero disabling the cash bonus. It is shared by loot and
progression stashes and is per AP reward package, including when packages share
one physical container. Cash is separate from the loot-value target.
Already-claimed old packages are not reopened or paid retroactively.

The adapter freezes positive/zero native `cost` values for the approved original
sections and their tier/calibre supply pool. It preserves the original action
prefix, including any already-created object identities. A local receipt/session
PRNG selects additional supplies within the remaining value budget, with at most
64 bonus objects and less than one cheapest-item overshoot. Original randomized
contents/calibre remain unchanged. A zero-price quest item instead gets at least
5,000 RU of ordinary bonus supplies, while the quest item stays single.

The optional versioned `loot_value` price snapshot lives in the existing stash
record and regenerates its exact approved section plan during save validation.
Later price changes, reopening and save/load never reroll it. Unsupported/malformed
prices or an impossible bounded budget leave the reward pending with an error.
Nominal prices are a tuning estimate, not a guarantee of twice the resale proceeds:
native condition, charges, trader relationships and pricing still apply.

The original `loot_version` remains intact for baseline/fixed and random version-1
plans. Old unclaimed records receive the bonus before opening/continued creation;
their existing action prefix is preserved. Other items already in that physical
world/quest stash are not valued, removed, duplicated or claimed by AP.

The first actual AP-item acquisition claims an ordinary package; protected direct
inventory delivery claims after its full saved plan completes. Its saved cash
cash target is absolute and confirmed through the native money getter. Failed
setters retry the same target; successful claims never repay after spending,
reopening or normal save/load. At the engine balance cap the complete payout waits
until sufficient room exists. Native mutation and saving are not an atomic
exactly-once transaction; retain the pre-update backup and do not downgrade a new
plan without restoring its matching save/bundle.

AP and native stash markers remain separate, but containers are shared rather than
reserved. Native reward/quest content can coexist. Another mod deleting a container
or removing already-created AP loot is not automatically repaired by respawning it.
Multiple AP packages at one box retain individual plans and cash entitlements.
Creation budgets remain 64 objects per opening and eight per timed update.

The generator exposes **Cash per AP stash (RU)** in Reward pool settings and the
reward explorer describes each package's cash amount and claim-time payment.
The amount exports to player YAML, is bound to the seed configuration and is
frozen into each saved stash plan. Save validation checks the saved amount
against that seed's setting. A zero-cash claim completes without reading or
mutating native money. Non-default amounts require a newly generated seed and
matching updated world/client/add-on bundle.

No AP item/location ID or receipt order changes. Omitted/default 5,000 RU settings
retain the original configuration digest and wire format; custom amounts change
the digest. All ten bundled YAML presets include the explicit default.
Native GAMMA acceptance remains for Owen and Mini; no agent launches/loads the game.

Verification on 7 December 2026 exercised 2,695 unit/Lua/focused integration checks:
2,694 passed initially, with one outdated metadata assertion rejecting currency
fields. After updating that assertion, all 31 relevant configuration, cash and
preset checks passed. All 61 frontend tests passed. Changed Python modules passed
their independent line/branch gates; both changed Lua modules reached 100%
executable-line coverage (Lua branch coverage is not measured).

Cash regressions include zero/custom/maximum amounts, ordinary and protected
progression claims, save/load, frozen plans, retries without duplicate payments,
and zero-cash claims with native money APIs unavailable. Browser checks confirmed
default/custom/zero inputs, invalid-value export blocking and weighted-mode use.
A downloaded YAML and one disposable generated seed archive both retained
12,345 RU. No game or server was started, and no installed bundle was changed.
Full release and native engine acceptance were not run.
