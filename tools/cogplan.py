"""Cog plan for cards: corgan results (private runner) only if they match the current save, else pending.
The goal shown first is model/cogpick.py's pick (follows the main goal, my read). Under the worth-it bar: 'fine, no changes', no moves."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'model'))


def text():
    save = (R / 'snapshots' / 'LATEST').read_text().strip()
    f = R / 'results' / 'corgan' / 'cogs.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if j.get('snapshot') != save:
        return f'Cog plan: pending (corgan runner has not finished for save {save})'
    from cogpick import pick, gain, WORTH_IT_PCT
    g0, why = pick()
    gn = gain(g0, j['goals'][g0])
    if gn < WORTH_IT_PCT:
        return f"Cog board: fine, no changes (pick {g0}, my read: {why}; best plan {gn:+}% is under the {WORTH_IT_PCT}% bar; save {save})"
    out = [f"Cog plan (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {save}, best of {j.get('runs', 1)} runs):"]
    for g in sorted(j['goals'], key=lambda k: k != g0):
        r = j['goals'][g]; c = r['change_pct']
        tag = f"PICK {g} (my read: {why})" if g == g0 else f"- {g}"
        out.append(f"{tag}: build {c['build']:+}%, con exp {c['conexp']:+}%, flaggy {c['flaggy']:+}%, {len(r['moves'])} moves, {len(r['tiny_moves'] or [])} tiny{' [kept: same board, no better plan found]' if r.get('kept') else ''}")
    out.append('Moves: results/corgan/cogs.json (cards page lists them)')
    return '\n'.join(out)


if __name__ == '__main__': print(text())
