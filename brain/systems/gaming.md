---
name: gaming
description: Gaming: state, how it works, links, plan, today
---
# Gaming

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-5/gaming (guide L123)
- AutoReview: Gaming
- Planner: model/gaming.py
- Creator rows: 397
- Findings: none
- Checklist: [[gaming]]: daily check, fertilizer vs mutation vs imports, Royalty box path, Rat King vs saving for the next superbit, 5Q red bits (Duper page), an active-day plan, back burner but checked daily
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT synthesis 2026-11-28 batch 1 (claims DB, save 20261128T0256): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent       # back burner but checked daily
goal: "Bits up toward the next Superbits (27 of 72 owned), then Duper/Zuper; Snail and imports kept rolling"
coverage: partial       # method sourced; exact Superbits order not in claims (gap logged); audit 2026-11-28: 4 rungs dated Pulse/Griffy, rung 4 target 25 = 2024 bingo square (older)
ladder:
  - {tier: 1, target: "sprout time toward ~0.1s by pushing speed and base bit value about equally (Sprout Speed 528, Value 452)", source: "Pulse", date: "2026-11-07"}
  - {tier: 2, target: "next Superbits, 27 -> 28+ of 72 (extra bits matter while W7 Superbits are unfinished)", source: "Griffy 2026-02-14; Toolbox", date: "2026-11-28"}
  - {tier: 3, target: "Zuper Bits node: +25% lumi gains; takes substantial time", source: "Pulse 2026-10-16; Griffy 2026-02-21", date: "2026-10-16"}
  - {tier: 4, target: "Snail 14 -> 25", source: "Griffy (recommends Snail 2026-07-29; 25 is a 2024 bingo square)", date: "2024-10-17"}
objective: {rung: 2, now: 27, target: 28, eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "log book, sprinkler, snail, mutation after each harvest, cheapest import"}
method:
  - {rule: "alternate growth-time and base-value upgrades; attempt mutations whenever possible", source: "Griffy", date: "2026-10-16"}
  - {rule: "collect one plant, upgrade, then collect the rest; sprinkler after full harvest", source: "Griffy", date: "2026-09-21"}
  - {rule: "imports: Autumn Squirrel strong, nuts mostly into plant growth; Elegant Seashell good for bits", source: "Griffy", date: "2026-11-07"}
  - {rule: "don't hard-focus Kitsune when other imports are much cheaper (older: 2026-10-04 keep pushing Kitsune)", source: "Griffy", date: "2026-11-07"}
  - {rule: "Nugget week: push nuggets, a main way to raise bit income (best nugget 37.2K)", source: "Pulse", date: "2026-11-11"}
  - {rule: "pellet doublers: Prisma + exalted stamp doublers are no-brainers; black star or two for the palette", source: "Pulse", date: "2026-11-12"}
buffs:
  - {source: "timed system: one line only (Meritocracy bits option when behind, Pulse 2026-11-05)", world: 5, owned: null, now: null, next: null, owner: "Autistastic"}
triggers:
  - {when: "a Superbits upgrade is affordable", then: "buy it before imports (my read)"}
  - {when: "Nugget event week", then: "push nuggets"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Daily: log book, sprinkler, snail, mutate after harvest", stat: "bits", gain_pct: null, unblocks: [], source: "Griffy 2023-11-20 + 2026-02-06", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Alternate Sprout Speed / Sprout Value buys", stat: "bits/hr", gain_pct: null, unblocks: [], source: "Pulse 2026-11-07; Griffy 2026-10-16", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Buy the cheapest of Autumn Squirrel / Elegant Seashell / Snail", stat: "bits", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07", active_min: 1, wait_hr: null, cost: null, urgent: false}
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 11-14: wants exact buy lists from live currency (what, how many levels, costs).

<!-- STAGES:START -->
```yaml
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Sprout Speed 667, Sprout Value 553, sprout grow time 2,751s (45.85 min); 37 of 72 Superbits unlocked; cheapest locked is Lucky Snail (6e65 bits, 4.41e65 owned); Lumi Gainz (Zuper, 1.25x lumi) locked; Snail 18
# Superbits count has no single save path, so r2 drivers are bits owned + the cheapest locked Superbit (pick = my read, by cost)
# FLAGS for spec review (ladder not changed): r2 passed (37 Superbits, ladder 27 -> 28); objective stale (37, not 27); r1 "~0.1s" doesn't match the save scale (grow time 2,751s), no target set; r1 and r4 now-numbers stale (Speed 667 / Value 553, not 528 / 452; Snail 18, not 14)
stages:
  - {stage: "Late W6", label: "Sprout time down by pushing speed and base value about equally", note: "Ladder r1; alternate growth-time and base-value buys (Griffy 2026-10-16)", source: "Pulse 2026-11-07", date: "2026-11-07",
     drivers: [{name: "Sprout Speed level", data: "account.gaming.fertilizerUpgrades.1.level"}, {name: "Sprout Value level", data: "account.gaming.fertilizerUpgrades.0.level"}, {name: "Sprout grow seconds", data: "account.gaming.sproutGrowSeconds"}]}
  - {stage: "Early W7", label: "Next Superbits (extra bits matter while W7 Superbits are unfinished)", note: "Ladder r2", source: "Griffy 2026-02-14; Toolbox", date: "2026-11-28",
     drivers: [{name: "Bits owned", data: "account.gaming.bits"}, {name: "Lucky Snail unlocked (cheapest locked)", data: "account.gaming.superbitsUpgrades.28.unlocked"}]}
  - {stage: "Late W7", label: "Zuper Bits node: +25% lumi gains", note: "Ladder r3; takes substantial time", source: "Pulse 2026-10-16; Griffy 2026-02-21", date: "2026-10-16",
     drivers: [{name: "Lumi Gainz unlocked", data: "account.gaming.superbitsUpgrades.69.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Snail 14 -> 25", note: "Ladder r4; 25 is a 2024 bingo square (older), Griffy recommends Snail 2026-07-29", source: "Griffy 2024-10-17", date: "2024-10-17",
     drivers: [{name: "Snail level", data: "account.gaming.snailLevel", target: 25}]}
```
<!-- STAGES:END -->
