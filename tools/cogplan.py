"""Cog plan line for cards: corgan results (private runner) only if they match the current save, else pending."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
def text():
    save = (R / 'snapshots' / 'LATEST').read_text().strip()
    f = R / 'results' / 'corgan' / 'cogs.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if j.get('snapshot') != save:
        return f'Cog plan: pending (corgan runner has not finished for save {save})'
    out = [f"Cog plan (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {save}):"]
    for g, r in j['goals'].items():
        c = r['change_pct']
        out.append(f"- {g}: build {c['build']:+}%, con exp {c['conexp']:+}%, flaggy {c['flaggy']:+}%, {len(r['moves'])} moves, {len(r['tiny_moves'] or [])} tiny")
    out.append('Moves: results/corgan/cogs.json (goal pick comes with Tier A wiring)')
    return '\n'.join(out)
if __name__ == '__main__': print(text())
