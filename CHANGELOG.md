# Change log

## 0.3.0b1 — experimental prerelease, 14 December 2026

- Generate a standalone seed mod for one player. Install it alongside the game
  add-on to play without a running server, companion or Python process.
- Track standalone checks and deliveries in the save, look up local hints in
  the PDA and reject mismatched seeds when resuming.
- Keep Archipelago server play as the default, with multiworld YAML export.
- Configure carry capacity reward counts, weight per reward and stash cash.
  Review category counts and reward totals in the local generator.
- Follow separate [setup instructions](README.md#choose-how-to-play) for each
  mode. See the [v0.3.0-beta.1 upgrade guide](docs/releases/v0.3.0-beta.1.md)
  before updating an existing campaign.

## 0.2.0b1 — experimental prerelease, 7 December 2026

- Rework the local generator with expandable category settings, editable milestone
  lists, named discovery exclusions, reward quantities, undo, clearer check logic
  and separate check, reward and playtime pages.
- Add configurable combined skill rewards and capped level application, Beard's
  AP shop contracts, detector/NVG checks and an uncalibrated psi-device reward for
  new configurations while retaining supported legacy seed identities.
- Fix native faction/story-NPC observations, helmet armour checks, settlement
  entry, donation/recovery task detection and tracker navigation/hints. Add the
  AP-aware Lost Signal target filter and explicit reroll recovery.
- Improve stash value, supply packages, ammunition selection, goodwill handling
  and migration support from the earlier playtest. Existing seeds retain their
  generated rewards and options; do not regenerate a seed to update its adapter.
- Make the APWorld standalone, correct AP core/option/item-link contracts and
  bound progressive-sphere repair with rollback. Preserve byte-reproducible
  packaging across tested Python patch versions.
- Prefer unused progressive-chain spheres during bounded repair, avoiding wasted
  trials on moving collisions between occupied spheres. Permit validated swaps
  with unlocked GAMMA progression when early slots contain keys rather than
  filler. Retain the same trace limit, access/recipe validation, foreign-world
  progression protection and full 1,000-seed-per-preset release checks.
- Group documentation, retain nested guides in release bundles and add a local
  workspace retention policy. Include MIT licensing for owned code in every
  component, with the Archipelago icon's separate CC BY-NC 4.0 notice retained.

The public tag is `v0.2.0-beta.1`; Python/package version is `0.2.0b1`.
APWorld compatibility metadata remains 1.0.0, distinct from the distribution
version. The supported baseline remains Anomaly 1.5.3, the isolated GAMMA build
installed on 18 November 2026, Archipelago 0.6.8 and Python 3.12.
Expanded engine acceptance and in-world co-op compatibility are not claimed.

## 1.0.0rc1 — private, unaccepted candidate

- Implement fourteen check categories and seven reward categories behind
  independent APWorld options, with finite published IDs and validated manifests.
- Add calibrated protection, Scorcher shutdown, Strelok encounter, Living Legend
  completion and the frozen five-lab tour as distinct goals.
- Add initial omissions, AP equipment permissions, exclusive orange psi claims,
  local zone-key exploration chains and optional previewed settlement trips.
- Add named PDA transfers, no-PDA queues, durable checks and bounded restart
  recovery; retain supported legacy pilot and expanded-seed formats.
- Add strict ID typing, bounded plain save validation, refused-save persistence,
  pending creation markers, isolated CLI imports and companion packaging.
- Add six presets, 6,000 seeds per verifier run, category combinations, real
  mixed-game server/restart cases, coverage gates and Windows/Linux CI.

APWorld metadata version is 1.0.0; companion version is 1.0.0rc1. No IDs are
recycled and no public v1 tag/release is created. Engine acceptance, independent
review and the owner's licence decision remain pending.

## Earlier pilot

Three arrivals and basic rewards established transport. Owen accepted ordinary
reload and the third pilot map on their shared trigger; captured server evidence
remained separate. The current map category has 33 checks while the development
tour goal still names Cordon, Garbage and Rostok. Legacy seeds keep their manifest.
