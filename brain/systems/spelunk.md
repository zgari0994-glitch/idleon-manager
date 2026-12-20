---
name: spelunk
description: Spelunk: state, how it works, links, plan, today
---
# Spelunk

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistomatic
- Toolbox: world-7/spelunking (guide L162)
- AutoReview: Spelunking
- Planner: model/spelunking.py
- Creator rows: 548
- Findings: none
- Checklist: [[spelunk]]: main goal and never once said "go dig / level / play the minigame". Must be a step
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: blocker   # main account goal system
goal: "Spelunking caves: Chucklemire (DONE) -> Lunarheim -> Bizarrio; each cave boss unlocks an account bonus"
coverage: partial   # audit 2026-11-28: rungs 3-4 = game data (Toolbox boss rewards), cave order fixed by the game; buy order = my_read
ladder:
  - {tier: 1, target: "POW 900K (Pillar Coral fish)", source: "Zack", date: "2026-11-21", done: true}   # DONE
  - {tier: 2, target: "Chucklemire boss (Teal Summoning)", source: "Toolbox", date: "2026-11-27", done: true}   # DONE
  - {tier: 3, target: "Lunarheim boss: +30 meal max Lv, +1 super talent pt, +2 gallery slots", source: "Toolbox", date: "2026-11-27"}
  - {tier: 4, target: "Bizarrio boss: Ethereal sigils, +0.2% Prisma bubble mult each", source: "Toolbox", date: "2026-11-27"}
now_path: "spelunking.cavesUnlocked"
objective: {rung: 3, now: "5 caves, best Lv 29/32/40/51/60", target: "Lunarheim boss", eta_days: null}
check: {cadence: daily, who: "Autistomatic", look_at: "deepest cave Lv, stamina, amber shop next buy (57.8T amber)"}
buffs:
  - {source: "Lore chapters: 2.82/11x POW (25.65%), 172/2200% eff (7.83%), 0/11x amber", world: 7, owned: true, now: null, next: null, owner: "Autistomatic"}
triggers:
  - {when: "Lunarheim boss down", then: "meals +30 max Lv -> cooking; +1 super talent pt; +2 gallery slots -> Tachio"}
  - {when: "Bizarrio boss down", then: "Ethereal sigils -> alchemy owner"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {do: "Push Lunarheim: amber shop buys ranked by POW per amber", stat: "POW", gain_pct: null, unblocks: ["cooking", "super_talents", "gallery"], source: "my_read", active_min: null, wait_hr: null, cost: null, urgent: false}
# GAP: no creator amber-shop buy order for our stage; Lunarheim boss POW requirement not in parser
# audit 2026-11-28: searched tagged Griffy/Pulse/Nocturne claims: none on Lunarheim, Bizarrio or amber shop order. POW-per-amber ranking = my read (Toolbox numbers).
# supports pushing the deepest cave: Pulse 2026-11-01 7EkdEAkWYng 00:05:39 (all characters on the final cavern after the Pit of Pages fix)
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

<!-- STAGES:START -->
```yaml
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview does not rate Spelunking here); rows from the approved GOAL ladder above (r1 + r2 marked done), then Pulse claims
# Save 20261220T1548: 6 caves unlocked; best cave levels 50/105/110/125/107/84, cave 7 at 0; lore bosses 1-6 defeated (Lunarheim's +30 meal LV / +1 super talent pt / +2 gallery slots is live), boss 7 (Ethereal sigils) not; POW 8.13e18; amber 1.18e24, +7.99e14 amber gain
# FLAGS for spec review (ladder not changed): r3 passed (Lunarheim boss defeated); objective stale (6 caves with bests 50-125, not 5 with 29-60); GAP still open: Bizarrio boss POW requirement not in the parser
stages:
  - {stage: "Mid W7", label: "Lunarheim boss: +30 meal max LV, +1 super talent pt, +2 gallery slots", note: "Ladder r3", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Lunarheim boss (lore boss 6) defeated", data: "account.spelunking.loreBosses.5.defeated"}, {name: "Cave 6 best level", data: "account.spelunking.bestCaveLevels.5"}]}
  - {stage: "Late W7", label: "Bizarrio boss: Ethereal sigils, +0.2% Prisma bubble mult each", note: "Ladder r4; all characters on the final cavern (Pulse 11-01)", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Bizarrio boss (lore boss 7) defeated", data: "account.spelunking.loreBosses.6.defeated"}, {name: "Cave 7 best level", data: "account.spelunking.bestCaveLevels.6"}, {name: "Caves unlocked", data: "account.spelunking.cavesUnlocked"}, {name: "Spelunking POW", data: "account.spelunking.power.value"}]}
  - {stage: "Late W7", label: "Amber runs: go deep, punch out before getting trapped; daily amber over extra depth", note: "Pulse 11-10 Final Cavern run then amber runs; Pulse 11-14 amber income far above depth", source: "Pulse", date: "2026-11-14",
     drivers: [{name: "Amber gain", data: "account.spelunking.amberGain.value"}, {name: "Amber owned", data: "account.spelunking.currentAmber"}]}
```
<!-- STAGES:END -->
