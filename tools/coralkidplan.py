"""Coral Kid card block (Thread 15): corgan Coral Divinity advisor results (private runner), raw, only when they match the current save, else pending.
Shows his numbers as-is: banked points, rank-up odds, each upgrade's cost, effect before -> after, and his 'safe' flag
(affordable without dropping spirals). No pick, no reorder. Claim-time rates count only chars parked at Divinity (or Lab with link);
'if parked' totals are his steady per-char rates summed."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]


def num(x):
    if x is None: return 'n/a'
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if abs(x) >= d: return f'{x / d:.2f}{s}'
    return f'{x:.4g}'


def text(root=R):
    save = (root / 'snapshots' / 'LATEST').read_text().strip()
    f = root / 'results' / 'corgan' / 'coralkid.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if j.get('snapshot') != save:
        return f'Coral Kid plan: pending (corgan runner has not finished for save {save})'
    if j.get('error'):
        return f"Coral Kid plan: corgan error on this save ({j['error']})"
    if j.get('unlocked') is False:
        return 'Coral Kid: not unlocked'
    pr = j.get('parked_rates') or []
    parked = sum(c['points_hr'] or 0 for c in pr)
    best = max(pr, key=lambda c: c['points_hr'] or 0, default=None)
    out = [f"Coral Kid (corgan {j['corgan_commit'][:7]}{', FALLBACK commit' if j.get('corgan_fallback') else ''}, save {save}): "
           f"{num(j['points'])} div points banked, {j['spirals_now']} spirals, God Rank {j['rank']}",
           f"- Divinity points now (claim-time): {num(j.get('claim_point_rate_hr'))}/hr"
           + (f"; if parked: {num(parked)}/hr total, best {best['name']} {num(best['points_hr'])}/hr" if best else '')]
    ru, op = j.get('rank_up'), (j.get('offering_plan') or {}).get('rankEstimate') or {}
    if ru:
        out.append(f"- Rank {j['rank']} -> {j['rank'] + 1}: expected spend {num(op.get('expectedSpend'))} "
                   f"(~{op.get('expectedAttempts', 0):.1f} tries){', safe now' if ru.get('safe') else ', not affordable now'}")
    out.append('- Upgrades (corgan cost, effect now -> next, safe = buy without losing spirals):')
    for u in j.get('upgrades') or []:
        if not u.get('unlocked'): continue
        cur = 'spirals' if u['currency'] == 'spirals' else 'pts'
        cf = f", class EXP +{u['class_factor_gain_pct']}%" if u.get('class_factor_gain_pct') else ''
        out.append(f"    {u['name']} lv {u['level']}: {num(u['cost'])} {cur}, {num(u['effect_before'])} -> {num(u['effect_after'])}{cf}"
                   + (' SAFE' if u.get('safe') else ''))
    locked = [u['name'] for u in j.get('upgrades') or [] if not u.get('unlocked')]
    if locked: out.append(f"- Still locked: {', '.join(locked)} (total levels {j.get('total_levels')})")
    return '\n'.join(out)


if __name__ == '__main__': print(text())
