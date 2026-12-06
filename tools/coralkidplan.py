"""Coral Kid card block (Thread 15): corgan Coral Divinity advisor results (private runner), raw, only when they match the current save, else pending.
Shows his numbers as-is: banked points, rank-up odds, each upgrade's cost, effect before -> after, and his 'safe' flag
(affordable without dropping spirals). No pick, no reorder. Claim-time rates count only chars parked at Divinity (or Lab with link);
'if parked' totals are his steady per-char rates summed. Thread 16: per-upgrade if-parked gain per char (his rate functions,
divinityActivity = 1), spiral upgrades shown only when his transmute spiral count covers the cost."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
import sys; sys.path.insert(0, str(R / 'tools'))


# Thread 19: runner label map (private) had wrong names for #0, #6, #10, #11. Label by index, but only when the
# save's own description has the keyword; otherwise show the save description itself. Never trust the runner name.
LABELS = {0: ('Volcano Link', 'volcano'), 1: ('Blessing Cap', 'Blessing'), 2: ('Class EXP', 'Class_EXP'),
          3: ('Minor Links', 'Minor_Link'), 4: ('Divinity Points', 'Divinity_PTS_gain'), 5: ('Daily Reef Coral', 'Daily_Coral'),
          6: ('Spiral: Transmute Unlock', 'Transmute_Divinity_PTS_into'), 7: ('Spiral: Transmute Value', 'base_value_of_the_Transmute'),
          8: ('Spiral: Div EXP', 'Divinity_EXP_gain_for_all_characters'), 9: ('Spiral: Off-Divinity Claim', 'Time_Elapsed_when_claiming_any'),
          10: ('Spiral: Lumi', 'Lumi'), 11: ('Spiral: God Rank DMG', 'God_Rank')}
_NAMES = None


def save_names():
    """index -> name, checked against the save's coralKidUpgrades descriptions (model/data.py). {} if the save can't be read."""
    global _NAMES
    if _NAMES is None:
        try:
            import sys; sys.path.insert(0, str(R / 'model')); import data
            _NAMES = {}
            for u in data.load().get('account.coralReef.coralKidUpgrades', True) or []:
                d = str(u.get('description') or ''); lb = LABELS.get(u['index'])
                _NAMES[u['index']] = lb[0] if lb and lb[1].lower() in d.lower() else d.replace('_', ' ').split('!')[0][:50]
        except Exception: _NAMES = {}
    return _NAMES


def relabel(j):
    """Rename corgan upgrades from the save (in place, idempotent). Returns j."""
    nm = save_names()
    for u in j.get('upgrades') or []:
        if u.get('index') in nm: u['name'] = nm[u['index']]
    return j


def buy_line(u):
    """The one Coral Kid buy string: Naut's altar finish and Bish's card both use it."""
    return f"corgan SAFE: buy {u['name']} lv {u['level']} -> {u['level'] + 1} ({num(u['cost'])} pts)"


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
    relabel(j)
    rows = [u for u in j.get('upgrades') or [] if u.get('unlocked') and u.get('safe') and u['currency'] == 'points']
    key = lambda u: (((u.get('if_parked') or {}).get('best_points') or {}).get('points_gain_pct') or 0,
                     ((u.get('if_parked') or {}).get('best_exp') or {}).get('exp_gain_pct') or 0, u.get('class_factor_gain_pct') or 0)
    return max(rows, key=key, default=None), key


def _text(root=R):
    save = (root / 'snapshots' / 'LATEST').read_text().strip()
    f = root / 'results' / 'corgan' / 'coralkid.json'
    j = json.loads(f.read_text()) if f.exists() else {}
    if not j.get('snapshot'):
        return 'Coral Kid plan: pending (no results yet)'
    if j.get('error'):
        return f"Coral Kid plan: corgan error on this save ({j['error']})"
    if j.get('unlocked') is False:
        return 'Coral Kid: not unlocked'
    relabel(j)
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


def text(root=R):
    import resultage
    return resultage.wrap(_text(root), root, 'coralkid.json')

if __name__ == '__main__': print(text())
