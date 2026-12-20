---
name: prayers
description: Prayers: state, how it works, links, plan, today
---
# Prayers

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: world-3/prayers (guide L99)
- AutoReview: Prayers
- Planner: model/prayers.py
- Creator rows: 265
- Findings: none
- Checklist: [[prayers]]: clear on/off guidance (Shiny Snitch line contradicted itself)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # prayers boost every system; TD unlocks feed new ones
goal: "Clear on/off per character, then level the prayers that matter"
coverage: partial
ladder:
  - {tier: 1, target: "On/off per card. Trapper: Skilled Dimwit + Unending Energy while placing traps, then off (snapshotted). Skillers: Skilled Dimwit (+ Royal Sampler for bigger 3D print). Shiny Snitch line only after T3 unlocks it", source: "Griffy IDdtbGoXI1o @00:02:06/@00:04:30 (2022-06-16); Griffy TU3ZHFyVHlI @00:08:56 (2022-04-06)", date: "2022-06-16"}
  - {tier: 2, target: "Midas Minded 35 -> 50, Unending Energy 40 -> 50", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Shiny Snitch unlocked (Goblin Gorefest wave 81)", source: "Griffy", date: "2026-11-07"}
objective: {rung: 2, now: "Midas 35, Unending 40", target: 50, eta_days: null}
check: {cadence: daily, who: "every_character", look_at: "equipped prayers vs card on/off list"}
buffs:
  - {source: "soul income (worship), 5% soul reserve", world: 3, owned: true, now: null, next: null, owner: "Autistabish"}
triggers:
  - {when: "worship unlocks a prayer", then: "add it to the on/off list"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Verify Unending Energy curse text at the Prayer Rock; if max AFK 10h, take it off anyone parked AFK past 10h", stat: "AFK", gain_pct: null, unblocks: [], source: "fan (gameslikefinder/DigitalTQ), verify", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Level Unending Energy to 50", stat: "AFK", gain_pct: null, unblocks: [], source: "Toolbox", active_min: 1, wait_hr: null, cost: null, urgent: false}
# OWNER GAP: unassigned in jobs.yaml
# GAP: no post-2022 creator on/off list; Unending Energy 10h AFK curse is fan-only (gameslikefinder/DigitalTQ), verify at the Prayer Rock
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)
- Prayers snapshot at placement: equip for the trap or skill start, then swap (Griffy 2022-06-16).

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
# gap: WAITING CREATOR: no post-2022 on/off list (Batch 3 search).

<!-- STAGES:START -->
```yaml
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: all 19 prayers at max level. Equipped: Tacular Royal Sampler + Shiny Snitch + Skilled Dimwit; 10 of 11 chars carry Skilled Dimwit + Royal Sampler; Tachio none
# FLAGS for spec review (ladder not changed): r2 passed (Midas Minded 50, Unending Energy 50); r3 passed (Shiny Snitch 50, equipped on Tacular); objective line stale (Midas 35, Unending 40)
stages:
  - {stage: "Early W6", label: "On/off per card", note: "Ladder r1: trapper runs Skilled Dimwit + Unending Energy while placing traps, then off; skillers Skilled Dimwit (+ Royal Sampler for bigger prints); Shiny Snitch only after it unlocks", source: "Griffy 2022-06-16 IDdtbGoXI1o 00:02:06", date: "2022-06-16",
     drivers: [{name: "Tacular prayer 1", data: "characters.5.activePrayers.0.name"}, {name: "Tacular prayer 2", data: "characters.5.activePrayers.1.name"}, {name: "Tacular prayer 3", data: "characters.5.activePrayers.2.name"}, {name: "Totle prayer 1", data: "characters.6.activePrayers.0.name"}, {name: "Totle prayer 2", data: "characters.6.activePrayers.1.name"}]}
  - {stage: "Late W6", label: "Midas Minded + Unending Energy 50", note: "Ladder r2", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Midas Minded level", data: "account.prayers.7.level", target: 50}, {name: "Unending Energy level", data: "account.prayers.2.level", target: 50}]}
  - {stage: "Early W7", label: "Shiny Snitch unlocked", note: "Ladder r3: Goblin Gorefest wave 81 unlocks it (Griffy believes); more shiny quantity for less shiny chance", source: "Griffy 2026-11-07 __0_dvPFI_E 00:21:19", date: "2026-11-07",
     drivers: [{name: "Shiny Snitch level", data: "account.prayers.3.level", target: 50}]}
```
<!-- STAGES:END -->
