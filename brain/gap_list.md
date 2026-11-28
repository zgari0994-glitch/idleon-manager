# GOAL gap list (Phase C finish 2026-11-28, save 20261128T0256)

Every GOAL block with coverage partial/none/my_read, a my_read rung, or a logged `# gap:`. Skipped: guild_bonuses (Zack: guild ignored); cog_board (Zack: Toolbox optimizer, no creator guidance needed); class_kill_talents (merged).
Zack 2026-11-28 picks: Data rows 6 10 14 27 34 47 49 54 57 58 + bug 48 first; then Source rows (find a creator claim) and Audit rows (find the dated source). Dropped: companions (ignored). Fixed: killroy owners. Resolved: weekly_boss. Kept: poppy (Poppy is still a live ballot/clicker task, only the odds gap is open).

Plan kinds: **Data** = map it (raw save / parser), **Source** = find a creator claim, **Audit** = partial with no gap logged, **Zack decides**.

| # | system | cov | my_read rungs | owner | gap | plan |
|---|---|---|---|---|---|---|
| 1 | achievements | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 3) |
| 2 | advice_fish | partial | 2 | sticles | WAITING CREATOR: no Griffy/Pulse order (Batch 3 search); Spelunk-first stays my read. | Waiting on creator. Zack decides 2026-11-28: keep Spelunk-first. Reminder (Zack handles): spend Advice Fish coins. |
| 3 | alchemy_bubbles | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 2) |
| 4 | alchemy_cauldrons | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 3) |
| 5 | alchemy_vials | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 3) |
| 6 | anvil | partial | 0 | every character (own anvil) | lookup.py has no 'anvil' system (data is characters[].anvil); tab level + item names not in parser. | Data: map from raw save, else in-game check |
| 7 | armor_sets | partial | 0 | stastic | (no gap logged) | Audited 2026-11-28 (group 3) |
| 8 | basketball | none | 1 | UNASSIGNED | WAITING CREATOR: no creator coverage (Batch 3 search). | Data fixed 2026-11-28: highscores.minigameHighscores[name=hoops]. No owner needed (Zack 2026-11-28). |
| 9 | bribes | sourced | 0 | stopher | (no gap logged) | Closed 2026-11-28: Flail is state 'available', price 99,999,999 coins vs 2.75e33 owned. Topher buys it NOW. |
| 10 | bubba | partial | 1 | stopher | CLOSED 2026-11-28 (fan): Tango44 Endgame Bubba Guide = full order; Megaflesh = optimizer app per gift, no fixed point. sources/findings/bubba_tango.md. Upgrade if Griffy/Pulse covers it. | Fan source (Discord tier). Santa Snake + Santas_Little_Helper owned (Zack 2026-11-28). |
| 11 | cape_vine | partial | 1 | CLOSED 2026-11-28 (Zack): no guide needed. Owned capes go in the vine; missing = not owned. Only duty: a newly owned cape not deposited -> remind to deposit it. | Closed. Know the buffs only. | Waiting on creator. Lead: Pulse cape timestamps. All owned capes deposited; 8 not owned (Zack 2026-11-28). |
| 12 | cards | partial | 0 | stronaut | (no gap logged) | Audited 2026-11-28 (group 1) |
| 13 | clam_work | partial | 1 | sticles (split: Tachio AFK, Tastic active) | WAITING CREATOR: first-page buy order (Batch 3 search). | Waiting on creator. Zack 2026-11-28: 10M = the gamble cost to promote a worker to the next tier. Closed. |
| 14 | colo_scores | partial | 0 | unassigned | ticket count not in parser; which golden foods drop where not in creator rows. | Data: map from raw save, else in-game check |
| 16 | cooking | partial | 0 | szemo | (no gap logged) | Audited 2026-11-28 (group 3) |
| 17 | coral_reef | partial | 0 | stachio | WAITING CREATOR: reef buy order; Pulse C (2026-09-25) is newest, shown over Griffy must (2025-11-10) as older. | Waiting on creator. Fishies: reef unlocked + 335 corals in save = rescue done. Closed. |
| 18 | crystal_spawn_chance | partial | 1 | unassigned | (no gap logged) | Dropped 2026-11-28: Zack reads crystal chance from AFK data. No owner needed. |
| 19 | dancing_coral | partial | 1 | stachio | WAITING CREATOR: dancing coral order (Batch 3 search). | Waiting on creator. Data 2026-11-28: Char Coral dropped by Coralcave Crab (save); Magni Pufferfin = Molten_Edge, Shimmerfin Deep (save). Closed. |
| 20 | darts | partial | 0 | unassigned | (no gap logged) | Audited 2026-11-28 (group 2) |
| 21 | death_note | partial | 0 | szemo + stopher | (no gap logged) | Audited 2026-11-28 (group 3) |
| 22 | divinity | partial | 0 | stabish | (no gap logged) | Audited 2026-11-28 (group 4) |
| 23 | divinity_coral_kid | partial | 1 | stabish | WAITING CREATOR: Coral Kid buy order (Batch 3 search). | Data closed 2026-11-28: data_map already coralReef.coralKidUpgrades (12 upgrades, total 16). |
| 24 | drop_rate | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 4) |
| 25 | equinox | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 4) |
| 26 | event_points_shop | partial | 0 | stotle | WAITING CREATOR: no Griffy/Pulse buy order beyond candles (web 2026-11-28: fan tier list only, gameslikefinder 2026-09-01). | Data closed 2026-11-28: _zack.web.eventShop. Reminder (Zack handles): spend event points at the event NPC. |
| 27 | family_bonuses | partial | 0 | UNASSIGNED | family bonus formula per class not in model, so no "level X for +Y" ranking; Shaman/Beast Master/Bubonic have  | Data: map from raw save, else in-game check |
| 28 | farming | partial | 0 | szemo | (no gap logged) | Audited 2026-11-28 (group 4) |
| 29 | friend_bonuses | sourced | 0 | Zack | (no gap logged) | Closed 2026-11-28: Piggy not doubling, 3 slots; Spearfish owned (Zack). |
| 30 | gallery | partial | 1 | stachio | WAITING CREATOR: podium upgrade order rung 4 (Batch 3 search). | Waiting on creator. |
| 31 | gaming | partial | 0 | stastic | (no gap logged) | Audited 2026-11-28 (group 1) |
| 32 | gemshop | partial | 0 | stotle | (no gap logged) | Audited 2026-11-28 (group 4) |
| 33 | hat_rack | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 4) |
| 34 | inventory | partial | 0 | stotle | carry bag tier per material not mapped (parser gives bag IDs, no names); slots 92-96 vs max unknown. | Data: map from raw save, else in-game check |
| 35 | jelly_operator | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 5) |
| 36 | killroy | partial | 0 | Tastic (warrior) / Tacular (archer) / Cat (mage), locked 2026-11-28 | (no gap logged) | Audited 2026-11-28 (group 5) |
| 37 | lab_bonuses | partial | 1 | stocat | WAITING CREATOR: T2 order + Banking Fury (Batch 3 search). | Waiting on creator. |
| 38 | lab_chips | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 5) |
| 39 | lab_jewels | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 5) |
| 40 | lab_mainframe | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 2) |
| 41 | meals | partial | 1 | szemo | WAITING CREATOR: Egg/Turkey speed meals after cannoli/giga chip. | T1-2 sourced Griffy/Pulse. Cauliflower ribbon T15 (Zack 2026-11-28), T18 in storage: place per rule (Yumi Peachring to T20 first). |
| 42 | menagerie | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 5) |
| 43 | meritocracy | partial | 0 | stotle | WAITING CREATOR: no meritocracy pick order (Batch 3 search). | Data closed 2026-11-28: multi reads 1.2 (meritocracyMultBreakdown), 28 weekly options with selected flag in voteBallot.meritocracyBonuses. |
| 44 | merits | partial | 0 | stronaut | WAITING CREATOR: last 3 merits only graded pre-W7 (Griffy 2025-04-29). | Waiting on creator. |
| 45 | minehead | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 2) |
| 46 | money | partial | 1 | stomatic | WAITING CREATOR: Baba Yaga / Slush money card priority (Batch 3 search). | Waiting on creator. |
| 47 | npc_tokens | sourced | 0 | UNASSIGNED | (no gap logged) | Closed 2026-11-28: per-char quests read. Open: Bellows 4 on Cat, Bish, Matic; Djonnut 3 not started on Bish; Djonnut 1-3 not started on Topher. |
| 48 | obols | sourced | 0 | EVERY CHARACTER (own obol slots, Zack 2026-11-28); system unowned | (no gap logged) | Closed 2026-11-28: live spec fixed to @<char>.obols.list|len, every character 21 filled (bad filter was the 0/3). Efaunt obol achievement still postponed. |
| 49 | palette | partial | 0 | stastic"   # Gaming owner (data_map gaming) | WAITING CREATOR: Pulse's 8 placements not tagged. | Data 2026-11-28: 3 active, 9 leveled, 2 black stars. Black stars = research; colors unlock by chance from plants next to selected colors (Zack 2026-11-28). |
| 50 | poppy | partial | 0 | stopher"   # clickers job (Owl, Bubba, Poppy), Zack 2026-11-28 | (no gap logged) | Closed 2026-11-28: Poppy comes from packs or shops (Zack). |
| 51 | prayers | partial | 0 | (unassigned) | WAITING CREATOR: no post-2022 on/off list (Batch 3 search). | Waiting on creator. Unending Energy curse = max AFK 10h, confirmed from Toolbox game data 2026-11-28. No owner needed. |
| 52 | printer | partial | 0 | every character (own prints) | (no gap logged) | Audited 2026-11-28 (group 5) |
| 53 | quests | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 1) |
| 54 | royal_armory | partial | 0 | stastic | WAITING CREATOR: no Griffy/Pulse armory buy order (web 2026-11-28: fan guides only). | Data 2026-11-28: 83 upgrades named. RGres names cosmetic: cards use the index, check dropped 2026-11-28. |
| 55 | sailing | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 6) |
| 56 | saltlick | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 6) |
| 57 | shrines | sourced | 0 | anyone"   # Zack 2026-11-28: anyone moves them | (no gap logged) | Closed 2026-11-28: Shrine Collective Bargaining Agreement owned (jade emporium unlocked). XP per level dropped, level + progress tracked. |
| 58 | snail_mail | partial | 0 | stastic"   # Gaming owner | Snail Mail balance not in parser (gaming.envelopes = 0.05, meaning unknown). Cap: none per Zack 2026-11-28 (pa | Data: map from raw save, else in-game check |
| 59 | spelunk | partial | 0 | stomatic | (no gap logged) | Audited 2026-11-28 (group 1) |
| 60 | stamps | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 6) |
| 61 | statues | partial | 0 | sticles | WAITING CREATOR: Kachow rule Griffy 2023 only; Onyx mechanics fan-only (Batch 3 search). | Waiting on creator. 100K statue quest = Monolith 3 (my read: quest order, fan DigitalTQ). Done: Zemo, Cat, Tastic, Bish, Tacular. Open: Ticles, Totle, Matic, Naut, Topher. Tachio: Monolith not started. |
| 62 | storage | partial | 0 | stotle | (no gap logged) | Audited 2026-11-28 (group 6) |
| 63 | summoning | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 6) |
| 64 | talents | partial | 0 | every character (own talents, Zack 2026-11-28) | no per-talent "below cap" list in lookup; super_talents batch 8 flags Topher + Totle reset candidates. | Audited 2026-11-28 (group 6) |
| 65 | the_button | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 2) |
| 66 | trapping | partial | 0 | stacular | (no gap logged) | Audited 2026-11-28 (group 1) |
| 67 | weekly_boss | sourced | 0 | stastic | done-state (d_*) not read by Toolbox | RESOLVED Zack 2026-11-28: no done-state needed; daily reminder on the runner card with both picks (5 Skulls + trophy run) |
| 68 | world_bosses | partial | 0 | stastic | (no gap logged) | Closed: Zack decided the in-game daily check is fine. |
| 69 | world_progress | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 2) |
| 70 | worship | partial | 2 | every_character | WAITING CREATOR: T2 wave 28 = my read; Citric target (Batch 3 search). | Waiting on creator. Data 2026-11-28: Equinox unlocked + Menagerie in save = T4 worship req met. Closed. |
| 71 | zenith_market | partial | 1 | sticles | WAITING CREATOR: tier 1/2 buy order (Batch 3 search). | Waiting on creator. |


## Batch 1 (Data) done 2026-11-28, save 20261128T0256
Mapped to parser paths (model/data_map.yaml live:, GOAL now_path): 6 anvil (points, names), 10 bubba, 14 colo tickets, 27 family values, 34 inventory slots + bags, 47 npc per-char quests, 48 obols (bug fixed, 21/21 all), 49 palette, 57 shrines, 58 snail level.
Still in-game checks: anvil tab level (Anvil tab row), Santa's Little Helper (Gem Shop), max inventory slots, palette unlock condition (Gaming > Palette), RGres names (Armory hover), shrine XP per level, Snail Mail balance (Gaming > Snail). Family formula still missing (partial).


## Gap sweep 2026-11-28 (save 20261128T0256)
Every gap left is WAITING CREATOR. Not gaps: the two lists below.
### In-game checks answered (Zack 2026-11-28)
- Spearfish companion: owned (friend slot) | Santas_Little_Helper: owned
- cauliflower ribbon T15 (T8+ done); a T18 ribbon is in storage
- palette colors unlock by chance from plants: unknown colors touching the selected ones
- none of the 8 undeposited capes owned: all owned capes are deposited
No in-game checks left.
### Reminders (Zack handles)
- spend Advice Fish coins (Advice Doodlefish, Doodle Reef W7: drop down the Coral Steps on the left, fish shows on the last platform; Zack 2026-11-28, location DigitalTQ fan 2026-09-09) | spend event points
### Quests to finish
- Monolith 3 (loot 100K statues, 10,000 Kachow each): Ticles, Totle, Matic, Naut, Topher; Tachio Monolith 1-3 not started
- Bellows 4: Cat, Bish, Matic | Djonnut 3: Bish | Djonnut 1-3: Topher
### Zack decided 2026-11-28
- advice_fish keeps Spelunk-first; basketball, crystal_spawn_chance, prayers need no owner; crystal check dropped
### Leads Zack can feed in (closes a WAITING row)
- DROPPED 2026-11-28 (Zack): cape lead not needed, cape_vine closed
- DONE 2026-11-28: Tango Bubba guide logged (sources/findings/bubba_tango.md)


## Creator re-check 2026-11-28 18:45 (Q&A thread)
- No Griffy/Pulse upload found newer than what is tagged (Griffy 2026-11-07, Pulse 2026-11-16). Every WAITING CREATOR row stays waiting.
- Fan only, no order: zenith_market (DigitalTQ upgrade list 2026-04-02), royal_armory (gameslikefinder/DigitalTQ 2026-09), event_points_shop (gameslikefinder 2026-09-01).
- Re-check when a new Griffy/Pulse video is tagged.
