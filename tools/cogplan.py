"""Cog plan for cards: corgan results (private runner) only if they match the current save, else pending.
Raw output: every goal corgan runs, own numbers, no pick. Guard: a goal under the worth-it bar (model/cogbar.py) says 'fine, no changes', no moves."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'model'))
sys.path.insert(0, str(R / 'tools'))


def text():
    save = (R / 'snapshots' / 'LATEST').read_text().strip()
    f = R / 'results' / 'corgan' / 'cogs.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if not j.get('snapshot'):
        return 'Cog plan: pending (no results yet)'
    from resultage import note
    old = note(j['snapshot'], save)
    from cogbar import gain, WORTH_IT_PCT
    out = [f"Cog board (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {j['snapshot']}{old}, best of {j.get('runs', 1)} runs, worth-it bar {WORTH_IT_PCT}% per goal):"]
    if any('error' in r for r in j['goals'].values()):  # Thread 9: crash inside corgan's optimizer (brother board), reported to corgan later
        return 'Cog plan: corgan error on this board'
    for g, r in j['goals'].items():
        c, gn = r['change_pct'], gain(g, r)
        if gn < WORTH_IT_PCT:
            out.append(f"- {g}: fine, no changes (best plan {gn:+}% is under the bar)"); continue
        out.append(f"- {g}: {gn:+}% | build {c['build']:+}%, con exp {c['conexp']:+}%, flaggy {c['flaggy']:+}%, {len(r['moves'])} moves, {len(r.get('tiny_moves') or [])} tiny{' [kept: same board, no better plan found]' if r.get('kept') else ''}")
    out.append('Moves: results/corgan/cogs.json (cards page lists them)')
    return '\n'.join(out)


if __name__ == '__main__': print(text())
