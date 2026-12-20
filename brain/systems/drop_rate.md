---
name: drop_rate
description: Drop Rate: state, how it works, links, plan, today
---
# Drop Rate

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Drop Rate
- Planner: NONE (nothing checks this yet)
- Creator rows: 662
- Findings: none
- Open gaps: 26: Which islands benefit from drop rate (Tastic owns islands) | 28: Biggie Hours (babaHour) + King Doot (babaMummy): Baba Yaga line, Death Note 'Mini boss', 24h respawn (Toolbox monster data). Not on the Toolbox dashboard, no location in Toolbox wiki. Need: where/how they spawn, whether there's a reason to run them (Death Note rank, drops), then plan on Tastic. Zack: Tastic owns every world boss + Emperor; key-based bosses need tracking
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # cards, statues, crystals all ride on DR
goal: "Total DR to 30x for Marble statues (Griffy 2026-09-27), via cards first (Pulse S tier)"
coverage: partial   # audit 2026-11-28: r1 Nocturne passive DR cards, r2 Nocturne Gold Charm; r3-r4 already Griffy
ladder:
  - {tier: 1, target: "DR cards: Crystal Glunko 0 -> 7? stars, Ancient Golem 3 -> 7, Domeo Magmus 3 -> 7", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Guild Gold Charm 25 -> 50", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Golden Cakes (one of the largest sources)", source: "Griffy", date: "2026-11-07"}
  - {tier: 4, target: "30x total drop rate", source: "Griffy", date: "2026-09-27"}
objective: {rung: 1, now: null, target: null, eta_days: null}   # account DR total not in the lookup excerpt
check: {cadence: weekly, who: "UNASSIGNED", look_at: "DR total vs 30x; plunderous kills stop ~1,000"}
buffs:
  - {source: "Glimmerwick Candles on events", world: 0, owned: null, now: null, next: null, owner: "UNASSIGNED"}
triggers:
  - {when: "DR >= 30x", then: "start Marble statue progression (statues owner)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Farm Crystal Glunko card (shared with cards rung 3)", stat: "drop rate", gain_pct: null, unblocks: [cards, statues], source: "Pulse", active_min: 5, wait_hr: null, cost: null, urgent: false}
# OWNER GAP; gaps 26 + 28 open; AutoReview "(0 -> 7)" means card stars 0 of 7 tiers
# audit 2026-11-28: r1 DR cards (Domeo Magmus, Ancient Golem): Nocturne 2025-04-27 mpiBSlozwp0 00:10:47 (passive DR cards: Domeo 9%, Ancient Golem 24%). Crystal Glunko star target = my read.
# audit 2026-11-28: r2 Guild Gold Charm 25 -> 50: Nocturne 2025-04-27 mpiBSlozwp0 00:09:46 (Gold Charm ~20% total DR). Note guild is dropped (brother's guild), so this rung is passive only.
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names drop rate stages; Griffy ties 30x to Marble statues); rows from the approved GOAL ladder above
# Save 20261220T2226: DR cards (parser stars 0-6) Crystal Glunko 0 (0 cards), Ancient Golem 2 (65,645 of 90,001), Domeo Magmus 4; Guild Gold Charm 0 of 50 (every guild bonus 0); drop rate (Toolbox formula, %) Tastic 2,369, everyone else 1,144-1,205
# Card target 6 = parser max (maxStars 6); reading the ladder's "7" as tier 7 = parser 6 is my read
# FLAGS for spec review (ladder not changed): r1 Ancient Golem reads 2 (ladder says 3) and Domeo 4 (ladder says 3), so the star scale differs or moved; r2 Gold Charm 0 not 25 (guild is dropped, every guild bonus 0), rung can't move; r3 Golden Cakes have no D.get path (item count only), no driver; r4 unit unclear (Toolbox % vs x), no target; owner still unassigned
stages:
  - {stage: "Late W6", label: "DR cards: Crystal Glunko, Ancient Golem, Domeo Magmus to 7 stars", note: "Ladder r1; Nocturne 2025-04-27 passive DR cards", source: "Nocturne", date: "2025-04-27",
     drivers: [{name: "Crystal Glunko card stars", data: "account.cards.Crystal_Glunko.stars", target: 6}, {name: "Ancient Golem card stars", data: "account.cards.Ancient_Golem.stars", target: 6}, {name: "Domeo Magmus card stars", data: "account.cards.Domeo_Magmus.stars", target: 6}]}
  - {stage: "Late W6", label: "Guild Gold Charm 25 -> 50", note: "Ladder r2; guild dropped, passive only", source: "Nocturne", date: "2025-04-27",
     drivers: [{name: "Gold Charm level", data: "account.guild.guildBonuses[name=Gold_Charm].level", target: 50}]}
  - {stage: "Early W7", label: "Golden Cakes (one of the largest sources)", note: "Ladder r3; no save path for the stack, no driver", source: "Griffy", date: "2026-11-07"}
  - {stage: "Mid W7", label: "30x total drop rate (then Marble statues)", note: "Ladder r4", source: "Griffy", date: "2026-09-27",
     drivers: [{name: "Tastic drop rate (Toolbox formula)", data: "account._zack.web.dropRate[name=Autistastic].dropRate"}, {name: "Tachio drop rate (Toolbox formula)", data: "account._zack.web.dropRate[name=Autistachio].dropRate"}]}
```
<!-- STAGES:END -->
