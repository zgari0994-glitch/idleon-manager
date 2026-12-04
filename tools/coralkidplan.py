"""Coral Kid card block (Thread 15): corgan Coral Divinity advisor results (private runner), raw, only when they match the current save, else pending.
Shows his numbers as-is: banked points, rank-up odds, each upgrade's cost, effect before -> after, and his 'safe' flag
(affordable without dropping spirals). No pick, no reorder. Claim-time rates count only chars parked at Divinity (or Lab with link);
'if parked' totals are his steady per-char rates summed. Thread 16: per-upgrade if-parked gain per char (his rate functions,
divinityActivity = 1), spiral upgrades shown only when his transmute spiral count covers the cost."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]


def num(x):
    if x is None: return 'n/a'
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if abs(x) >= d: return f'{x / d:.2f}{s}'
    return f'{x:.4g}'


def gain(u):
    """Best per-char if-parked gain (runner Thread 16), points first, then Divinity EXP, then account class EXP factor."""
    ip, parts = u.get('if_parked') or {}, []
    if ip.get('error'): return f', gain n/a ({ip["error"][:60]})'
    bp, be = ip.get('best_points') or {}, ip.get('best_exp') or {}
    if (bp.get('points_gain_hr') or 0) > 0: parts.append(f"+{num(bp['points_gain_hr'])} pts/hr ({bp.get('points_gain_pct')}%) on {bp['name']}")
    if (be.get('exp_gain_hr') or 0) > 0: parts.append(f"+{num(be['exp_gain_hr'])} div EXP/hr ({be.get('exp_gain_pct')}%) on {be['name']}")
    if u.get('class_factor_gain_pct'): parts.append(f"class EXP +{u['class_factor_gain_pct']}% account")
    return ', ' + '; '.join(parts) if parts else ', no rate gain measured'


def best_task(j):
    """Scorer input: best SAFE points upgrade by if-parked points gain (spirals never: they need a transmute)."""
    rows = [u for u in j.get('upgrades') or [] if u.get('unlocked') and u.get('safe') and u['currency'] == 'points']
    key = lambda u: (((u.get('if_parked') or {}).get('best_points') or {}).get('points_gain_pct') or 0,
                     ((u.get('if_parked') or {}).get('best_exp') or {}).get('exp_gain_pct') or 0, u.get('class_factor_gain_pct') or 0)
    return max(rows, key=key, default=None), key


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
    out.append('- Upgrades (corgan cost, effect now -> next; gain = if that char were parked at Divinity, his rate math):')
    for u in j.get('upgrades') or []:
        if not u.get('unlocked'): continue
        spiral = u['currency'] == 'spirals'
        if spiral and not u.get('affordable'): continue      # spirals: only shown when his transmute count covers the cost
        out.append(f"    {u['name']} lv {u['level']}: {num(u['cost'])} {'spirals' if spiral else 'pts'}, "
                   f"{num(u['effect_before'])} -> {num(u['effect_after'])}{gain(u)}"
                   + (' SAFE' if u.get('safe') else '') + (' (needs a transmute: spends all banked points)' if spiral else ''))
    locked = [u['name'] for u in j.get('upgrades') or [] if not u.get('unlocked')]
    if j.get('if_parked_error'): out.append(f"- If-parked gains unavailable: {j['if_parked_error']}")
    if locked: out.append(f"- Still locked: {', '.join(locked)} (total levels {j.get('total_levels')})")
    return '\n'.join(out)


if __name__ == '__main__': print(text())
