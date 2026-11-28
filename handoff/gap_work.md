# Gap work queue (Zack 2026-11-28), pick up cold in a fresh thread
Save at queue time: 20261128T0256. Rules: CLAUDE.md usage budget, one batch script per step, dry run, one commit at the end of each batch.

Batch 1 (Data) DONE 2026-11-28 (see brain/gap_list.md): rows 6 anvil, 10 bubba, 14 colo, 27 family_bonuses, 34 inventory, 47 npc_tokens, 49 palette, 54 royal_armory, 57 shrines, 58 snail_mail + bug 48 obols (slots read 0/3, parser path wrong).
  Method: find each value in raw save / tb_parsed (python queries, never read whole), add the path to model/data_map.yaml + GOAL now_path, else mark 'in-game check' with the exact screen. Show Zack a table (row, found path or not, value now) before committing.
Batch 2 (Source + Audit, first pass ~3-5 calls): match every my_read / undated rung against the creator claims already tagged in sources/ (dated, Griffy > Pulse = Nocturne > Toolbox/wiki). Auto-resolve hits, list leftovers.
Batch 3+ (leftovers, ~2-3 calls per system via web search): one system at a time, Zack picks the order. Fan sources flagged; no claim found = 'my read' + logged gap, Zack decides.


## Batch 3 progress (2026-11-28)
Done: lab_bonuses 247275b, prayers 2513e97, statues 34e3fbf, worship 9030083, bubba bef6ab7, crystal_spawn_chance 6c55599, dancing_coral 111bcd9, divinity_coral_kid ebfe007, advice_fish ec893e2, cape_vine 26afd44, clam_work fa3705d, coral_reef e12f4fd, gallery 3711cdd, money 28a5c9e, zenith_market 4618a63, basketball 229e43c, meritocracy 9808041, merits a0d9d1c, meritocracy tier list (this commit).
Next (Zack 2026-11-28): Audit rows, 35 systems / 70 rungs (Toolbox/AutoReview/Zack only, need a dated Griffy/Pulse/Nocturne claim or my_read + gap). Match against tagged claims in sources/creators (no web search), ~6 systems per script, commit per group, ~15-20 calls over 2 threads. Start: 4 clean ones (cards, gaming, quests, trapping = mark audited) + spelunk (main goal), then light rows (1-2 rungs), then full rows. Skip cog_board, companions, guild_bonuses.
Audit group 1 DONE 2026-11-28: cards, gaming, quests, trapping (all rungs already dated, marked audited), spelunk (rungs 3-4 game data, amber buy order -> my_read + gap). Next: light rows (1-2 rungs).
Resolved 2026-11-28: Tachio is a Beginner (Zack); clam_work AFK + reroll moved to Totle (Voidwalker Lv 828).
