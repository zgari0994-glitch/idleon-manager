# Where to find it (stop guessing, stop asking Zack)
Go down this list and stop at the first hit.

1. **His numbers:** `python3 tools/lookup.py <system>` or `model/data.py` (Toolbox parse of the save). Raw save: snapshots/<save>/raw.json.gz.
2. **What creators say:** `brain/systems/<system>.md`, guide on top, every claim below. New video not tagged yet: sources/creators/<creator>/transcripts/, read it straight.
3. **A formula:** Toolbox `parsers/` (clone Morta1/IdleonToolbox, sparse: `git sparse-checkout set parsers data`).
4. **How the game really behaves** (timers, limits, what triggers what): the game's own code.
   - Built-in browser on his PC, open `https://www.legendsofidleon.com/ytGl5oc/N.js` directly, never the game page.
   - javascript_tool: `const s = await fetch('/ytGl5oc/N.js').then(r=>r.text()); [...s.matchAll(/PATTERN/g)].slice(0,5).map(m=>s.slice(m.index-300,m.index+500))`
   - Good patterns: a constant from Toolbox (21600), a function name (`_customBlock_Sailing`), an in-game string with underscores (`Mining_LV`).
   - File is 27 MB: return small slices only.
5. **Item pictures:** Toolbox `public/data/<ItemId>.png`.

Found something? Write it on that system's page the same turn.

Already solved: sailing trader (sailing.md), Dead DNA per trash (docs/decisions.md T209), Ore Muncher EXP (ore_munchers.md).
