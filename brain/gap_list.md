# GOAL gap list (Phase C finish 2026-11-28, save 20261128T0256)

Every GOAL block with coverage partial/none/my_read, a my_read rung, or a logged `# gap:`. Skipped: guild_bonuses (Zack: guild ignored); cog_board (Zack: Toolbox optimizer, no creator guidance needed); class_kill_talents (merged).
Zack 2026-11-28 picks: Data rows 6 10 14 27 34 47 49 54 57 58 + bug 48 first; then Source rows (find a creator claim) and Audit rows (find the dated source). Dropped: companions (ignored). Fixed: killroy owners. Resolved: weekly_boss. Kept: poppy (Poppy is still a live ballot/clicker task, only the odds gap is open).

Plan kinds: **Data** = map it (raw save / parser), **Source** = find a creator claim, **Audit** = partial with no gap logged, **Zack decides**.

| # | system | cov | my_read rungs | owner | gap | plan |
|---|---|---|---|---|---|---|
| 1 | achievements | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 3) |
| 2 | advice_fish | partial | 2 | sticles | WAITING CREATOR: no Griffy/Pulse order (Batch 3 search); Spelunk-first stays my read. | Waiting on creator. Zack decides: keep Spelunk-first. In-game: coin balance (Advice Fish screen). |
| 3 | alchemy_bubbles | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 2) |
| 4 | alchemy_cauldrons | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 3) |
| 5 | alchemy_vials | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 3) |
| 6 | anvil | partial | 0 | every character (own anvil) | lookup.py has no 'anvil' system (data is characters[].anvil); tab level + item names not in parser. | Data: map from raw save, else in-game check |
| 7 | armor_sets | partial | 0 | stastic | (no gap logged) | Audited 2026-11-28 (group 3) |
| 8 | basketball | none | 1 | UNASSIGNED | WAITING CREATOR: no creator coverage (Batch 3 search). | Data fixed 2026-11-28: highscores.minigameHighscores[name=hoops] (totalPoints 317, upgrades cost/level). Zack decides: owner (UNASSIGNED). |
| 9 | bribes | sourced | 0 | stopher | (no gap logged) | Closed 2026-11-28: Flail is state 'available', price 99,999,999 coins vs 2.75e33 owned. Topher buys it NOW. |
| 10 | bubba | partial | 1 | stopher | WAITING CREATOR: no full upgrade order / Megaflesh point (Batch 3 search). | Waiting on creator. Lead: Tango Bubba guide (Pulse Discord), Zack can paste it. In-game: Santa's Little Helper, packs, coins. |
| 11 | cape_vine | partial | 1 | stachio | WAITING CREATOR: which cape gets the golden vine (Batch 3 search). | Waiting on creator. Lead: Pulse UcgdzLvBLMc 00:02, UAOXC4FBJas 00:04 (Zack screenshot). In-game: pack/event cape ownership. |
| 12 | cards | partial | 0 | stronaut | (no gap logged) | Audited 2026-11-28 (group 1) |
| 13 | clam_work | partial | 1 | sticles (split: Tachio AFK, Tastic active) | WAITING CREATOR: first-page buy order (Batch 3 search). | Waiting on creator. In-game: worker class 10M promotion figure, locked unlock conditions. |
| 14 | colo_scores | partial | 0 | unassigned | ticket count not in parser; which golden foods drop where not in creator rows. | Data: map from raw save, else in-game check |
| 16 | cooking | partial | 0 | szemo | (no gap logged) | Audited 2026-11-28 (group 3) |
| 17 | coral_reef | partial | 0 | stachio | WAITING CREATOR: reef buy order; Pulse C (2026-09-25) is newest, shown over Griffy must (2025-11-10) as older. | Waiting on creator. In-game: rescued Lil' Fishies. |
| 18 | crystal_spawn_chance | partial | 1 | unassigned | WAITING CREATOR: no creator breakdown (Batch 3 search). | Waiting on creator. In-game: crystal chance per source. Zack decides: owner (unassigned). |
| 19 | dancing_coral | partial | 1 | stachio | WAITING CREATOR: dancing coral order (Batch 3 search). | Waiting on creator. In-game: Char Coral drop source, Magni Puffin (Gilded Coral) map. |
| 20 | darts | partial | 0 | unassigned | (no gap logged) | Audited 2026-11-28 (group 2) |
| 21 | death_note | partial | 0 | szemo + stopher | (no gap logged) | Audited 2026-11-28 (group 3) |
| 22 | divinity | partial | 0 | stabish | (no gap logged) | Audited 2026-11-28 (group 4) |
| 23 | divinity_coral_kid | partial | 1 | stabish | WAITING CREATOR: Coral Kid buy order (Batch 3 search). | Data closed 2026-11-28: data_map already coralReef.coralKidUpgrades (12 upgrades, total 16). |
| 24 | drop_rate | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 4) |
| 25 | equinox | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 4) |
| 26 | event_points_shop | partial | 0 | stotle | WAITING CREATOR: no Griffy/Pulse buy order beyond candles (web 2026-11-28: fan tier list only, gameslikefinder 2026-09-01). | Data closed 2026-11-28: shop read from _zack.web.eventShop. In-game: points balance. |
| 27 | family_bonuses | partial | 0 | UNASSIGNED | family bonus formula per class not in model, so no "level X for +Y" ranking; Shaman/Beast Master/Bubonic have  | Data: map from raw save, else in-game check |
| 28 | farming | partial | 0 | szemo | (no gap logged) | Audited 2026-11-28 (group 4) |
| 29 | friend_bonuses | sourced | 0 | Zack | (no gap logged) | Closed 2026-11-28: multiplier 1 = Piggy not doubling, 3 slots, 3 IdleOnLech bonuses read. In-game: Spearfish owned? |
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
| 41 | meals | partial | 1 | szemo | WAITING CREATOR: Egg/Turkey speed meals after cannoli/giga chip. | T1-2 sourced Griffy/Pulse 2026-11-28. In-game: rank 19 meal + cauliflower tier. |
| 42 | menagerie | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 5) |
| 43 | meritocracy | partial | 0 | stotle | WAITING CREATOR: no meritocracy pick order (Batch 3 search). | Data closed 2026-11-28: multi reads 1.2 (meritocracyMultBreakdown), 28 weekly options with selected flag in voteBallot.meritocracyBonuses. |
| 44 | merits | partial | 0 | stronaut | WAITING CREATOR: last 3 merits only graded pre-W7 (Griffy 2025-04-29). | Waiting on creator. |
| 45 | minehead | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 2) |
| 46 | money | partial | 1 | stomatic | WAITING CREATOR: Baba Yaga / Slush money card priority (Batch 3 search). | Waiting on creator. |
| 47 | npc_tokens | sourced | 0 | UNASSIGNED | (no gap logged) | Closed 2026-11-28: per-char quests read. Open: Bellows 4 on Cat, Bish, Matic; Djonnut 3 not started on Bish; Djonnut 1-3 not started on Topher. |
| 48 | obols | sourced | 0 | EVERY CHARACTER (own obol slots, Zack 2026-11-28); system unowned | (no gap logged) | Closed 2026-11-28: live spec fixed to @<char>.obols.list|len, every character 21 filled (bad filter was the 0/3). Efaunt obol achievement still postponed. |
| 49 | palette | partial | 0 | stastic"   # Gaming owner (data_map gaming) | WAITING CREATOR: Pulse's 8 placements not tagged. | Data 2026-11-28: 3 active, 9 leveled, 2 black stars. In-game: color unlock condition, black star source. |
| 50 | poppy | partial | 0 | stopher"   # clickers job (Owl, Bubba, Poppy), Zack 2026-11-28 | (no gap logged) | Closed 2026-11-28: fish balance + levels in kangaroo (fish 3.35e19, bonuses, resetBonuses). In-game: pet Poppy drop source/odds. |
| 51 | prayers | partial | 0 | (unassigned) | WAITING CREATOR: no post-2022 on/off list (Batch 3 search). | Waiting on creator. In-game: Unending 10h curse. Zack decides: owner (unassigned). |
| 52 | printer | partial | 0 | every character (own prints) | (no gap logged) | Audited 2026-11-28 (group 5) |
| 53 | quests | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 1) |
| 54 | royal_armory | partial | 0 | stastic | WAITING CREATOR: no Griffy/Pulse armory buy order (web 2026-11-28: fan guides only). | Data 2026-11-28: 83 upgrades with names + costResourceRawName. In-game: RGres0-34 resource names (Armory hover). |
| 55 | sailing | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 6) |
| 56 | saltlick | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 6) |
| 57 | shrines | sourced | 0 | anyone"   # Zack 2026-11-28: anyone moves them | (no gap logged) | Closed 2026-11-28: level + progress read (lowest 22-24, all on map 150). In-game: XP per level, Collective Agreement owned? |
| 58 | snail_mail | partial | 0 | stastic"   # Gaming owner | Snail Mail balance not in parser (gaming.envelopes = 0.05, meaning unknown). Cap: none per Zack 2026-11-28 (pa | Data: map from raw save, else in-game check |
| 59 | spelunk | partial | 0 | stomatic | (no gap logged) | Audited 2026-11-28 (group 1) |
| 60 | stamps | partial | 0 | stopher | (no gap logged) | Audited 2026-11-28 (group 6) |
| 61 | statues | partial | 0 | sticles | WAITING CREATOR: Kachow rule Griffy 2023 only; Onyx mechanics fan-only (Batch 3 search). | Waiting on creator. In-game: 100K statue quest done? |
| 62 | storage | partial | 0 | stotle | (no gap logged) | Audited 2026-11-28 (group 6) |
| 63 | summoning | partial | 0 | stocat | (no gap logged) | Audited 2026-11-28 (group 6) |
| 64 | talents | partial | 0 | every character (own talents, Zack 2026-11-28) | no per-talent "below cap" list in lookup; super_talents batch 8 flags Topher + Totle reset candidates. | Audited 2026-11-28 (group 6) |
| 65 | the_button | partial | 0 | sticles | (no gap logged) | Audited 2026-11-28 (group 2) |
| 66 | trapping | partial | 0 | stacular | (no gap logged) | Audited 2026-11-28 (group 1) |
| 67 | weekly_boss | sourced | 0 | stastic | done-state (d_*) not read by Toolbox | RESOLVED Zack 2026-11-28: no done-state needed; daily reminder on the runner card with both picks (5 Skulls + trophy run) |
| 68 | world_bosses | partial | 0 | stastic | (no gap logged) | Closed: Zack decided the in-game daily check is fine. |
| 69 | world_progress | partial | 0 | UNASSIGNED | (no gap logged) | Audited 2026-11-28 (group 2) |
| 70 | worship | partial | 2 | every_character | WAITING CREATOR: T2 wave 28 = my read; Citric target (Batch 3 search). | Waiting on creator. In-game: Worship req to unlock Equinox/Menagerie. |
| 71 | zenith_market | partial | 1 | sticles | WAITING CREATOR: tier 1/2 buy order (Batch 3 search). | Waiting on creator. |


## Batch 1 (Data) done 2026-11-28, save 20261128T0256
Mapped to parser paths (model/data_map.yaml live:, GOAL now_path): 6 anvil (points, names), 10 bubba, 14 colo tickets, 27 family values, 34 inventory slots + bags, 47 npc per-char quests, 48 obols (bug fixed, 21/21 all), 49 palette, 57 shrines, 58 snail level.
Still in-game checks: anvil tab level (Anvil tab row), Santa's Little Helper (Gem Shop), max inventory slots, palette unlock condition (Gaming > Palette), RGres names (Armory hover), shrine XP per level, Snail Mail balance (Gaming > Snail). Family formula still missing (partial).


## Gap sweep 2026-11-28 (save 20261128T0256)
Every gap left is WAITING CREATOR. Not gaps: the two lists below.
### In-game checks (Zack, one pass)
- Spearfish owned (friend slots) | Collective Agreement owned + shrine XP per level | 100K statue quest done
- Poppy pet drop source | palette color unlock + black star source | RGres0-34 names (Armory hover)
- Advice Fish coin balance | event points balance | Lil Fishies rescued | Char Coral source + Magni Puffin map
- clam worker 10M promotion | crystal chance per source | Worship req for Equinox/Menagerie | Unending 10h curse
- rank 19 meal + cauliflower tier | Santa's Little Helper, packs, coins (Bubba) | pack/event cape ownership
### Zack decides
- advice_fish: keep Spelunk-first while no source
- owners: basketball, crystal_spawn_chance, prayers (unassigned)
### Leads Zack can feed in (closes a WAITING row)
- Pulse cape names at UcgdzLvBLMc 00:02 / UAOXC4FBJas 00:04 (screenshot) -> cape_vine
- Tango Bubba guide from Pulse Discord (paste) -> bubba