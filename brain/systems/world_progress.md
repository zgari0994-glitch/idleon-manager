---
name: world_progress
description: World Progress: state, how it works, links, plan, today
---
# World Progress

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Pinchy high, Pinchy low, Pinchy all
- Planner: NONE (nothing checks this yet)
- Creator rows: 47
- Findings: none
- Open gaps: 28: Biggie Hours (babaHour) + King Doot (babaMummy): Baba Yaga line, Death Note 'Mini boss', 24h respawn (Toolbox monster data). Not on the Toolbox dashboard, no location in Toolbox wiki. Need: where/how they spawn, whether there's a reason to run them (Death Note rank, drops), then plan on Tastic. Zack: Tastic owns every world boss + Emperor; key-based bosses need tracking
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 9 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # later W7 maps unlock spelunking progression, Glimbo trades, research mining (Griffy)
goal: "Push W7 maps to the next useful unlock, then pause (Griffy)"
coverage: partial   # audit 2026-11-28: rung = parser fact (game data), no creator needed
ladder:
  - {tier: 1, target: "W1-W6 finished", source: "Toolbox (parser)", date: "2026-11-28"}   # done
  - {tier: 2, target: "Push W7 instead of leveling every skill to 100; void tools on everyone first", source: "Griffy", date: "2026-01-29"}   # dliS5ZjijlA 01:39:59
  - {tier: 3, target: "Push to Litterfish (Billy), maybe Demon Blob (Meritocracy), then pause", source: "Griffy", date: "2026-04-23"}   # kD7KZ5zX6Ss 00:26:02
  - {tier: 4, target: "Later map goals: spelunking progression, Glimbo trades, research mining minigame", source: "Griffy", date: "2026-04-23"}   # kD7KZ5zX6Ss 00:27:02
objective: {rung: 3, now: "W7 not finished; current map not in parser", target: "Litterfish", eta_days: null}
check: {cadence: weekly, who: "UNASSIGNED", look_at: "finishedWorlds + W7 map kills (not in parser yet)"}
buffs:
  - {source: "Kills per kill ballot week", world: 2, owned: true, now: null, next: null, owner: "Autistotle"}   # Griffy 2026-01-29 dliS5ZjijlA 01:43:06
triggers:
  - {when: "kills per kill wins the ballot", then: "push week: best fighter on the next W7 portal"}
  - {when: "a W7 map gate blocks spelunking", then: "map push becomes the blocker"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Confirm current W7 map in game and whether Litterfish is reached", stat: "unlock", gain_pct: null, unblocks: [spelunk, glimbo, research], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:26:02", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Old auto draft had Blood Marrow 291->294 as 'now'; that's an AutoReview talent line, not map progress (removed).
# Pinchy = reference only, owned by no one. gap: W7 map progress not in parser; owner unassigned.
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
# T264 queue 96 stages block. Stage tag per row = my read (no creator names W7 map stages); rows from the approved GOAL ladder above
# Save 20261220T2226: World 1-6 finished, World 7 not; 9 of 11 AFK on W7 maps 305-321 (5 on Mantaray, map 321), Tachio on 72; Litterfish card 4,786 found, Mantaray card 2,467; equipped Void Imperium tools: Zemo (pick + axe), Tacular (pick); everyone else on Prehistoric, Platinum or lower
# FLAGS for spec review (ladder not changed): r1 passed; r3 passed (Litterfish reached, roster farms past it on Mantaray), objective stale (rung 3, "current map not in parser": AFK map is in the save as mapIndex); "Demon Blob" matches no monster name in the save; r2 void tools on 2 of 11 only (equipped tools can depend on preset)
stages:
  - {stage: "Late W6", label: "W1-W6 finished", note: "Ladder r1", source: "Toolbox (parser)", date: "2026-11-28",
     drivers: [{name: "World 6 finished", data: "account.finishedWorlds.World6", target: true}, {name: "World 7 finished", data: "account.finishedWorlds.World7"}]}
  - {stage: "Early W7", label: "Push W7, void tools on everyone first", note: "Ladder r2", source: "Griffy", date: "2026-01-29",
     drivers: [{name: "Zemo pickaxe", data: "characters[name=Autiszemo].tools.0.name"}, {name: "Cat pickaxe", data: "characters[name=Autistocat].tools.0.name"}, {name: "Ticles pickaxe", data: "characters[name=Autisticles].tools.0.name"}, {name: "Zemo AFK map", data: "characters[name=Autiszemo].mapIndex"}]}
  - {stage: "Early W7", label: "Push to Litterfish (Billy), maybe Demon Blob, then pause", note: "Ladder r3", source: "Griffy", date: "2026-04-23",
     drivers: [{name: "Litterfish cards", data: "account.cards.Litterfish.amount"}, {name: "Mantaray cards", data: "account.cards.Mantaray.amount"}]}
  - {stage: "Mid W7", label: "Later map goals: spelunking, Glimbo trades, research mining", note: "Ladder r4", source: "Griffy", date: "2026-04-23",
     drivers: [{name: "Bish AFK map", data: "characters[name=Autistabish].mapIndex"}]}
```
<!-- STAGES:END -->
