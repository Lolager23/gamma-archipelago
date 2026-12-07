# Implementation and PR index

The subsequent [Steps 31–40 delivery index](expansion-two-acceptance.md) records
the new tracker/reward/pacing increments. Owen then authorized sequential source
review/fixes/merges; see the [review record](expansion-two-merge-review.md) and
canonical PR states. Native acceptance remains **not run**. The thirty merged
increments below retain their historical status and evidence.

All thirty increments below have been reviewed, verified and merged individually,
along with MCM #3, planning #4, diagnostic probes #2 and the local generator #35.
The [merge audit](history/merge-review-record.md) records exact reviewed heads, merge
commits, fixes and evidence. This final status reconciliation is PR #36.
Merged implementation and engine acceptance are distinct; this is not a public release.

Every row has automated evidence and a step document. Expanded in-game acceptance
is **not run**, reserved for Owen after merge. Earlier accepted pilot reload and
third-map triggers remain user acceptance, separate from captured server evidence.

| Step | Increment | PR |
|---|---|---|
| 01 | Pilot acceptance/recovery evidence | [#5](https://github.com/Lolager23/gamma-archipelago/pull/5) |
| 02 | Content and callback inventory | [#6](https://github.com/Lolager23/gamma-archipelago/pull/6) |
| 03 | Named PDA transfer messages | [#7](https://github.com/Lolager23/gamma-archipelago/pull/7) |
| 04 | Session restart/recovery | [#8](https://github.com/Lolager23/gamma-archipelago/pull/8) |
| 05 | Independent category options | [#9](https://github.com/Lolager23/gamma-archipelago/pull/9) |
| 06 | Initial loadout omissions | [#10](https://github.com/Lolager23/gamma-archipelago/pull/10) |
| 07 | All map checks | [#11](https://github.com/Lolager23/gamma-archipelago/pull/11) |
| 08 | Settlement checks | [#12](https://github.com/Lolager23/gamma-archipelago/pull/12) |
| 09 | Mutants, factions and kill totals | [#13](https://github.com/Lolager23/gamma-archipelago/pull/13) |
| 10 | Artefact checks | [#14](https://github.com/Lolager23/gamma-archipelago/pull/14) |
| 11 | Quest types, side totals and story | [#15](https://github.com/Lolager23/gamma-archipelago/pull/15) |
| 12 | Equipment tiers and upgrades | [#16](https://github.com/Lolager23/gamma-archipelago/pull/16) |
| 13 | Stalker Rank checks | [#17](https://github.com/Lolager23/gamma-archipelago/pull/17) |
| 14 | White loot stashes | [#18](https://github.com/Lolager23/gamma-archipelago/pull/18) |
| 15 | Orange progression stash claims | [#19](https://github.com/Lolager23/gamma-archipelago/pull/19) |
| 16 | Faction goodwill/trader eligibility | [#20](https://github.com/Lolager23/gamma-archipelago/pull/20) |
| 17 | Haruka skill levels | [#21](https://github.com/Lolager23/gamma-archipelago/pull/21) |
| 18 | Quest progression keys | [#22](https://github.com/Lolager23/gamma-archipelago/pull/22) |
| 19 | AP equipment permissions | [#23](https://github.com/Lolager23/gamma-archipelago/pull/23) |
| 20 | Zone/transition keys | [#24](https://github.com/Lolager23/gamma-archipelago/pull/24) |
| 21 | Optional unlock travel | [#25](https://github.com/Lolager23/gamma-archipelago/pull/25) |
| 22 | Psi-protection goal | [#26](https://github.com/Lolager23/gamma-archipelago/pull/26) |
| 23 | Brain Scorcher goal | [#27](https://github.com/Lolager23/gamma-archipelago/pull/27) |
| 24 | Meet Strelok goal | [#28](https://github.com/Lolager23/gamma-archipelago/pull/28) |
| 25 | Living Legend goal | [#29](https://github.com/Lolager23/gamma-archipelago/pull/29) |
| 26 | All Labs goal | [#30](https://github.com/Lolager23/gamma-archipelago/pull/30) |
| 27 | Presets, balance and seed matrix | [#31](https://github.com/Lolager23/gamma-archipelago/pull/31) |
| 28 | Expanded mixed-game server tests | [#32](https://github.com/Lolager23/gamma-archipelago/pull/32) |
| 29 | Save/identity/package hardening | [#33](https://github.com/Lolager23/gamma-archipelago/pull/33) |
| 30 | Private v1 candidate and handoff | [#34](https://github.com/Lolager23/gamma-archipelago/pull/34) |

Each PR links its exact behaviour, save policy and acceptance document. Full
presets expose 257 network checks and 87 potential item IDs, with finite subsets
selected by options. Local events never become extra network locations.

The additional [generator web app PR #35](https://github.com/Lolager23/gamma-archipelago/pull/35)
was reviewed and merged after #34. Its [guide](generator/generator-web-app.md) covers local seed generation,
catalogue displays and provisional playtime estimates.

The [v1 checklist](verification/version-one-release.md) owns release gates; the
[acceptance matrix](verification/multiworld-acceptance.md) owns playtests. Earlier planning and
pilot documents remain as dated design/evidence; this index describes the
implemented candidate, not acceptance of the finished game.
