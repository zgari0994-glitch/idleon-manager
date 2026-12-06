"""Research (W7) card block (Thread 11): corgan research-optimizer-v2 results (private runner), raw, only when they match the current save, else pending.
His UI defaults: 24h target, insight lookahead on, assume obs off. Tournament off (Zack, Thread 10). No pick, no reorder.
Guard only: gain under the worth-it bar (model/cogbar.py WORTH_IT_PCT) says 'fine, no changes'.
Gain = his hour-0 re-optimized Research EXP/hr vs the save's current EXP/hr (both his numbers)."""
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
    f = root / 'results' / 'corgan' / 'research.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if not j.get('snapshot'):
        return 'Research plan: pending (no results yet)'
    if j.get('unlocked') is False:
        return 'Research: not unlocked'
    if j.get('error'):
        return f"Research plan: corgan error on this save ({j['error']})"
    from cogbar import WORTH_IT_PCT
    g = j.get('gain_pct')
    head = (f"Research (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {save}, 24h, tournament off): "
            f"lv {j['research_level']}, {num(j['exp_hr_now'])}/hr now")
    if g is None:
        return head + '\n- no result from corgan'
    if g < WORTH_IT_PCT and not j.get('grid_steps'):
        return head + f"\n- Research: fine, no changes (best {g:+}% EXP/hr, under the {WORTH_IT_PCT}% bar)"
    out = [head + f", corgan {num(j['exp_hr_opt'])}/hr ({g:+}%); lv {j['final_level_24h']} after 24h"]
    gs, lm, sm = j.get('grid_steps') or [], j.get('lens_moves') or [], j.get('shape_moves') or []
    if gs: out += ['- Grid buys (his order):'] + [f'    {mv(s)}' for s in gs]
    if lm: out += ['- Lens moves:'] + [f"    {m['lens']}: obs {m['from_obs']} -> obs {m['to_obs']}" for m in lm]
    if sm: out += ['- Shape moves:'] + [f"    shape {m['shape']}: ({m['from']['x']:.0f},{m['from']['y']:.0f}) -> ({m['to']['x']:.0f},{m['to']['y']:.0f}) rot {m['to'].get('rot', 0)}" if m.get('from') else f"    shape {m['shape']}: place at ({m['to']['x']:.0f},{m['to']['y']:.0f}) rot {m['to'].get('rot', 0)}" for m in sm]
    return '\n'.join(out)


def text(root=R):
    import resultage
    return resultage.wrap(_text(root), root, 'research.json')

if __name__ == '__main__': print(text())
