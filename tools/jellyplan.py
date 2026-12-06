"""Jelly card block: corgan Jelly Operator results (private runner), raw, only when they match the current save, else pending.
Objectives as corgan ships them (Zack, Thread 7): planJellyUpgradePurchases 'clear', optimizeJellyLayout 'dps'. No pick, no reorder.
Guard only: layout gain under the worth-it bar (model/cogbar.py WORTH_IT_PCT) says 'fine, no changes'."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'tools'))
sys.path.insert(0, str(R / 'model'))


def num(x):
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if abs(x) >= d: return f'{x / d:.2f}{s}'
    return f'{x:.0f}'


def mv(m):
    return m if isinstance(m, str) else json.dumps(m, separators=(',', ':'))


def _text(root=R):
    save = (root / 'snapshots' / 'LATEST').read_text().strip()
    f = root / 'results' / 'corgan' / 'jelly.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if not j.get('snapshot'):
        return 'Jelly plan: pending (no results yet)'
    if j.get('unlocked') is False:
        return 'Jelly: not unlocked'
    from cogbar import WORTH_IT_PCT
    p, L = j['plan'], j['layout_plan']
    lock = f" (locked since save {p['made_for_snapshot']})" if p.get('locked') else ''
    cd = p.get('projectedClearDays')
    out = [f"Jelly Operator (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {save}):",
           f"- Boss {j['boss']}: corgan projected clear {'n/a' if cd is None else f'{cd:.1f} days'}{lock}"]
    g = L.get('gain_pct')
    if g is None:
        out.append('- Jelly layout: no layout result from corgan')
    elif g < WORTH_IT_PCT:
        out.append(f"- Jelly layout: fine, no changes (best {g:+}% dps, under the {WORTH_IT_PCT}% bar)")
    else:
        out.append(f"- Jelly layout: {g:+}% dps, {len(L.get('moves') or [])} moves:")
        out += [f'    {mv(m)}' for m in L.get('moves') or []]
    out.append(f"- Today's next steps (corgan's order; bloodcells now {num(j['progress']['bloodcells'])}):")
    out += [f"    {s['step']}. {s['name']}: {num(s['cost'])}" for s in j.get('next_steps') or []] or [f"    (none from corgan; stopReason {p.get('stopReason')})"]
    return '\n'.join(out)


def text(root=R):
    import resultage
    return resultage.wrap(_text(root), root, 'jelly.json')

if __name__ == '__main__': print(text())
