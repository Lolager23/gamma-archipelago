# Step 17: Haruka skill levels

`rewards_stat_levels` enables useful skill rewards. Fresh seeds default to four
copies of **Skill Levels: All Skills**, each granting three levels in Strength,
Endurance, Survival and Scavenging together. The APWorld and generator expose
`stat_level_rewards` (0–4000 copies, subject to check capacity) and
`skill_reward_levels` (1–30 levels per receipt). These values are independent.
Each skill respects the inspected native Haruka 15-level or GAMMA 30-level cap.
Missing tables/functions, invalid numeric data or an incompatible cap refuse
delivery before acknowledgement; all four skill targets are validated first.

A saved receipt plan computes the target levels, previous/next XP requirements and
stat increments from the native skill tables. It preserves accumulated experience
and raises it to at least the completed level's threshold. Strength, Endurance
and Survival call their explicit native recalculation functions; Scavenging is
read directly by native consumers. Failure retries the same values, avoiding a
second grant. Every retry validates the current native schema. Once a saved
target level exists, retries only recalculate effects, preserving XP, later levels
and stat changes earned during normal play. Reapplying a target also preserves
any higher accumulated XP. Haruka owns ordinary XP, stat effects and its save data;
AP owns only its receipt plans. A capped reward is consumed without exceeding the
native cap; other skills in the same receipt can still gain their remaining levels.

The combined reward has new ID 28051405. Published named-skill IDs 28051401–28051404
are retained for older seeds and `combined_skill_rewards=0`. Missing new settings
preserve the original named-skill/one-level behavior, digest and wire representation.
Existing applied receipts and pending saved targets are not topped up or replayed.
Combined plans add per-skill targets to the existing receipt-plan owner; no new
save schema, migration or independent reward ledger is introduced. Generating a
combined seed requires the matching APWorld, companion and game bundle.

Historical Step 17 verification (stack base #20): 464 covered tests and two real-server cases, all per-module gates
passed, 100% measured Python lines/branches and Lua executable lines. Tests cover
all skills, XP boundaries, invalid schemas, absent integration, cap, recalculation
failure and save/load without duplicate levels. Lua branch coverage is not
measured. Actual stat/UI changes are not run, reserved for Owen after merge.
No game launch, deployment or protected-install changes were performed.


## Merge-review save and client compatibility hardening

Saved individual and combined skill targets are validated before copying or
applying them. Valid legacy individual plans and pending four-skill plans retain
their absolute targets and ordered receipt history. Malformed nesting, missing
skill groups, nonnumeric targets, invalid receipt indices and plans attached to
non-skill receipts are refused before native mutation. No schema migration runs.
Eight new reproducing cases previously accepted inconsistent saved targets;
shape-validation regressions now retain safe refusal and valid partial retries.

The companion's raw pre-class manifest reader also excludes later versioned
allied/combined-skill rewards (and version-tagged psi devices). Modern contracts
still require their complete selected manifest. Two regression cases reproduced
legacy raw-manifest rejection; corrected client cases pass without accepting a
new contract downgraded to an old manifest. Current sessions are not rewritten.
