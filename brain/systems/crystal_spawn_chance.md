---
name: crystal_spawn_chance
description: Crystal Spawn Chance: state, how it works, links, plan, today
---
# Crystal Spawn Chance

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
- Open gaps: 28: Biggie Hours (babaHour) + King Doot (babaMummy): Baba Yaga line, Death Note 'Mini boss', 24h respawn (Toolbox monster data). Not on the Toolbox dashboard, no location in Toolbox wiki. Need: where/how they spawn, whether there's a reason to run them (Death Note rank, drops), then plan on Tastic. Zack: Tastic owns every world boss + Emperor; key-based bosses need tracking
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 10 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # crystals -> drops/candy; Monolith farming
goal: "Substantial crystal spawn chance + ~30x drop rate before farming the Monolith requirement"
coverage: partial
ladder:
  - {tier: 1, target: "Ticles, Naut, Tachio: check Non Predatory Loot Box points, Poop + Demon Genie equipped (doubled), picnic star talent; lift 0.674% to 1.46%", source: "Griffy (sources) + my_read (which is missing)", date: "2025-06-07"}   # yCkTzQzeLn8 00:03:35-00:03:53; YLtD_LcK9ZQ 00:01:15-00:03:49 (active kills only)
  - {tier: 2, target: "Monolith farmer: ~30x drop rate + solid crystal chance (minimum ~10-15x)", source: "Griffy", date: "2026-11-07"}   # __0_dvPFI_E 00:28:35; older: 2026-07-19 auto-draft
objective: {rung: 1, now: 3, target: 0, eta_days: null}   # characters below 1.46%
check: {cadence: weekly, who: "unassigned", look_at: "characters[].crystalSpawnChance"}
buffs: []
triggers:
  - {when: "all 10 non-Totle chars at 1.46%+", then: "rung 2"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Ticles/Naut/Tachio in game: Non Predatory Loot Box, Poop + Demon Genie cards (doubled), picnic star talent", stat: "crystal %", gain_pct: 117, unblocks: [], source: "Griffy 2025-06-07 yCkTzQzeLn8 00:03:35 (sources) + my_read", active_min: 5, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Exalt the Crystalline stamp (2x: 64.2% -> 128%), run Choco Chip (75% crystal respawn) on the crystal farmer", stat: "crystal %", gain_pct: null, unblocks: [], source: "Griffy 2026-10-28 C2oiRVIpmq8 00:28:02; Griffy 2025-05-14 gLMTu-KUyX8 00:09:38", active_min: 5, wait_hr: null, cost: null, urgent: false}
# my read: Totle 4.46% is the best crystal farmer. Griffy rates the daily-first-kill crystal merit F (2025-04-29).
# Creator rule of thumb (Griffy 2024-10-06, 2025-12-08, 2026-10-28 C2oiRVIpmq8 00:31:23): crystal mobs hit hard; don't build crystal chance on a character that can't kill them. Crystals only spawn on active kills (Griffy 2023-05-08).
# Fan (flag, skipped): gameslikefinder, DigitalTQ list the same sources.
# GAP: crystal chance breakdown per source not in parser; which source the 3 low chars lack = in-game check. Owner unassigned (Zack 2026-11-28).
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
# T260 queue 96 stages block. Stage tag per row = my read (no creator names crystal stages; AutoReview does not rate it); rows from the approved GOAL ladder above
# Save 20261220T2226: crystal % Tastic 9.62, Totle 7.04, Tachio 5.94, Bish 1.18, everyone else 2.25. Poop card 0 on all 11; Demon Genie only on Tastic (367.5) + Tachio (183.75)
# FLAGS for spec review (ladder not changed): r1 passed for Ticles/Naut/Tachio (2.25/2.25/5.94 vs 1.46) but Bish 1.18 is the only one under 1.46, not on the r1 list; objective stale (3 below -> 1 below); GOAL comment "Totle 4.46% best farmer" stale (Tastic 9.62 now best); r2 drop rate has no save path (dropRate not in parsed save), no drivers
stages:
  - {stage: "Late W6", label: "Ticles, Naut, Tachio: Non Predatory Loot Box points, Poop + Demon Genie equipped (doubled), picnic star talent; lift 0.674% to 1.46%", note: "Ladder r1", source: "Griffy", date: "2025-06-07",
     drivers: [{name: "Ticles crystal chance %", data: "characters[name=Autisticles].crystalSpawnChance.breakdown.totalValue", target: 1.46}, {name: "Naut crystal chance %", data: "characters[name=Autistronaut].crystalSpawnChance.breakdown.totalValue", target: 1.46}, {name: "Tachio crystal chance %", data: "characters[name=Autistachio].crystalSpawnChance.breakdown.totalValue", target: 1.46}, {name: "Bish crystal chance % (not on r1 list, flag)", data: "characters[name=Autistabish].crystalSpawnChance.breakdown.totalValue", target: 1.46}]}
  - {stage: "Early W7", label: "Monolith farmer: ~30x drop rate + solid crystal chance (minimum ~10-15x)", note: "Ladder r2; drop rate not in parsed save, no drivers", source: "Griffy", date: "2026-11-07"}
```
<!-- STAGES:END -->
# gap: WAITING CREATOR: no creator breakdown (Batch 3 search).
