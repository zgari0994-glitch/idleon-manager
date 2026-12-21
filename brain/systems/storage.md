---
name: storage
description: Storage: state, how it works, links, plan, today
---
# Storage

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: misc/storage (guide L184)
- AutoReview: Storage
- Planner: NONE (nothing checks this yet)
- Creator rows: 148
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Every storage chest and bag owned (46/50 chests); never lose loot to full storage"
coverage: partial   # audit 2026-11-28: r1-r3 Griffy buy every bag/chest/stamp from shops
ladder:
  - {tier: 1, target: "Inventory Bag D on every character missing it (Baba Yaga quest, Zack rule)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Vendor bags: Loot Luggage + Rucksack Of Riches on characters missing them", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Storage chests 46 -> 50", source: "Toolbox", date: "2026-11-28"}
objective: {rung: 1, now: "46/50 chests, 539 slots", target: null, eta_days: null}
check: {cadence: weekly, who: "Autistotle", look_at: "free slots, missing bags per character"}
buffs: []
triggers:
  - {when: "Baba Yaga up", then: "kill her on the next character in card order missing Bag D"}
  - {when: "storage tight", then: "dump cereal/butterflies first, easy to re-farm (Griffy 2026-10-28)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: qol, do: "Buy missing Loot Luggage from the vendor on each character that lacks it", stat: "slots", gain_pct: null, unblocks: [], source: "AutoReview", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: 4th Anniversary Bag is limited/unbuyable now; which 4 chests are locked not named
# audit 2026-11-28: r1 Bag D every character: Griffy 2024-04-27 25bteJumfjg 00:02:03 (inventory space S tier). Baba Yaga route = Zack rule.
# audit 2026-11-28: r2 Vendor bags: Griffy 2025-10-31 Gkwf75q4NUk 00:44:04 (buy bags, stamps, storage in every shop, bags on every character).
# audit 2026-11-28: r3 Storage chests 46 -> 50: same Griffy 2025-10-31 + Griffy 2022-08-25 9_xLy8t0MNA 00:13:18 (cheap, better than teleports).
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
# T264 queue 96 stages block. Stage tag per row = my read (no creator names storage stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 47/50 chests unlocked (locked: Holiday, Valenslime, Buried Treasure), 545 storage slots; Inventory Bag D missing on Naut (94 slots) and Tachio (92); Loot Luggage only on Tastic (97 slots); Rucksack of Riches missing only on Tacular (95)
# The save's bag entry has 'acquired' only when owned, so a missing bag reads as DataMissing; missing bags are tracked by that character's inventory slot count instead
# FLAGS for spec review (ladder not changed): objective stale (46/50, 539 slots -> 47/50, 545); r2 Loot Luggage missing on 10 of 11 (GOAL task says buy from vendor); GOAL gap "which 4 chests are locked" now answerable (3 locked, named above)
stages:
  - {stage: "Late W6", label: "Inventory Bag D on every character missing it (Baba Yaga)", note: "Ladder r1", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Naut inventory slots", data: "characters[name=Autistronaut].inventorySlots"}, {name: "Tachio inventory slots", data: "characters[name=Autistachio].inventorySlots"}, {name: "Tastic Bag D", data: "characters[name=Autistastic].invBagsUsed[displayName=Inventory_Bag_D].acquired", target: true}]}
  - {stage: "Late W6", label: "Vendor bags: Loot Luggage + Rucksack of Riches where missing", note: "Ladder r2", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Tastic Loot Luggage", data: "characters[name=Autistastic].invBagsUsed[displayName=Loot_Luggage].acquired", target: true}, {name: "Tacular inventory slots", data: "characters[name=Autistacular].inventorySlots"}, {name: "Zemo inventory slots", data: "characters[name=Autiszemo].inventorySlots"}]}
  - {stage: "Early W7", label: "Storage chests 46 -> 50", note: "Ladder r3", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Storage slots", data: "account.storage.slots.breakdown.totalValue"}, {name: "Holiday Chest", data: "account.storage.storageChests[displayName=Holiday_Chest].unlocked", target: true}, {name: "Valenslime Chest", data: "account.storage.storageChests[displayName=Valenslime_Chest].unlocked", target: true}, {name: "Buried Treasure Chest", data: "account.storage.storageChests[displayName=Buried_Treasure_Chest].unlocked", target: true}]}
```
<!-- STAGES:END -->
