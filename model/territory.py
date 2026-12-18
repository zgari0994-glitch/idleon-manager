"""Breeding territories: forage speed (spice/hr driver) per territory, ported 1:1 from Toolbox
parsers/world-4/breeding.ts (getForageSpeed, getCombatMixGeneMulti, territory block). Spec item 10 (c), T205.
Validate: python3 model/territory.py validate  -> ours vs Toolbox forageSpeed per territory, must match exactly.
"""
import gzip, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _g(m): return ((m or {}).get('gene') or {})


def pet_forage(m, team, prev, pos):
    g = _g(m)
    if g.get('abilityType') != 1: return 0
    n, p = g.get('name'), m.get('power') or 0
    if n == 'Forager': return 2 * p
    if n == 'Targeter' and pos < len(prev) and _g(prev[pos]).get('name') == 'Targeter': return 5 * p
    if n == 'Opticular' and all((x.get('power') or 0) <= p for x in team): return 3 * p
    if n == 'Borger' and any(_g(x).get('name') == 'Forager' for x in prev): return 10 * p
    return p


def fight_power(m):
    g = _g(m)
    if g.get('abilityType') != 0: return 0
    return 2 * m['power'] if g.get('name') == 'Mercenary' else m['power']


def mix_multi(team):
    combat = any(x.get('name') != 'none' and _g(x).get('abilityType') == 0 for x in team)
    return 1.5 ** sum(1 for x in team if _g(x).get('name') == ('Fastidious' if combat else 'Flashy'))


def territory_speed(i, teams, vault, sushi, fight_req):
    """Toolbox territory forageSpeed for row i (rows already skip old Arena row 14, like Toolbox's terri)."""
    team = teams[i] if i < len(teams) else []
    prev = teams[i - 1] if i - 1 >= 0 else []   # JS teams[-1] = undefined -> []
    nxt = teams[i + 1] if i + 1 < len(teams) else []
    fs = sum(pet_forage(m, team, prev, k) for k, m in enumerate(team)) * vault
    tp = sum(fight_power(m) for m in team)
    names = lambda T, n: sum(1 for x in T if _g(x).get('name') == n)
    mia = names(team, 'Miasma')
    mia = (4 if len({_g(x).get('name') for x in team}) == len(team) else 1) if mia else 1
    rows3 = team + prev + nxt
    math = fs * 1.3 ** names(team, 'Fleeter') * 1.2 ** names(rows3, 'Badumdum') * mix_multi(team) * mia
    tfp = (tp + fs * i) * 1.5 ** names(rows3, 'Tsar') * (1 + sushi / 100)
    return 0 if tfp < (fight_req or 0) else math


def load(stamp=None):
    stamp = stamp or (ROOT / 'snapshots' / 'LATEST').read_text().strip()
    d = json.load(gzip.open(ROOT / 'snapshots' / stamp / 'tb_parsed.json.gz'))
    return stamp, d['account']


def validate(stamp=None):
    stamp, A = load(stamp)
    T = A['breeding']['territories']; teams = [t['team'] for t in T]
    vault = 1 + ((A.get('upgradeVault') or {}).get('upgrades') or [{}] * 57)[56].get('bonus', 0) / 100
    bad = 0
    for i, t in enumerate(T):
        # sushi only gates the fight check; gate value checked separately (all toolbox fightPower read below)
        ours = territory_speed(i, teams, vault, 0, 0)
        tb = t['forageSpeed']
        ok = abs(ours - tb) <= 1e-9 * max(1, abs(tb))
        bad += not ok
        print(f"{i:2} {t['battleName'][:26]:26} tb={tb:.6g} ours={ours:.6g} {'OK' if ok else 'MISMATCH'} req={t.get('fightPower')}")
    print(f"save {stamp}: vault x{vault}, {len(T)} territories, {bad} mismatches")
    return bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['validate']: sys.exit(1 if validate(*sys.argv[2:3]) else 0)


# ---- swap search (T205): stored pet into one territory slot, displaced pet back to storage, every territory re-scored
# (neighbors count: Borger/Targeter read the row above, Badumdum/Tsar read rows above+below).
# Score = total round rate = sum(forageSpeed / reqProgress) over unlocked territories: one spice per bar fill (my read:
# Toolbox gives speed and bar size, no spice/hr number; Alchemic's 50% double-spice not modeled, Toolbox doesn't either).
GENES = None
# Genes whose value is outside Toolbox's speed formula: never swapped out (my read, conservative; Converter = 50% no reset on claim).
LOCKED = {'Converter', 'Alchemic', 'Monolithic', 'Looter'}


def genes():
    global GENES
    if GENES is None:
        # Vendored from Toolbox data/website-data/shared-data.json petGenes (name + abilityType only), T206
        GENES = json.load(open(ROOT / 'sources' / 'toolbox' / 'pet_genes.json'))
    return GENES


def stored_pets(stamp):
    r = json.load(gzip.open(ROOT / 'snapshots' / stamp / 'raw.json.gz'))['data']
    ps = r['PetsStored']; ps = json.loads(ps) if isinstance(ps, str) else ps
    G = genes(); out = []
    for k, (name, x1, power, x3) in enumerate(ps):
        if name == 'none': continue
        g = G[int(x1)]
        out.append({'slot': k, 'name': name, 'power': power, 'x1': str(x1), 'gene': {'name': g['name'], 'abilityType': g['abilityType']}})
    return out


def total(teams, T, vault):
    s = 0
    for i, t in enumerate(T):
        if t['battleName'].startswith('Filler') or not t.get('reqProgress'): continue
        s += territory_speed(i, teams, vault, 0, 0) / t['reqProgress']
    return s


def search(stamp=None, max_moves=8):
    stamp, A = load(stamp)
    T = A['breeding']['territories']; teams = [list(t['team']) for t in T]
    vault = 1 + A['upgradeVault']['upgrades'][56].get('bonus', 0) / 100
    pool = stored_pets(stamp); base = total(teams, T, vault); cur = base; moves = []
    for _ in range(max_moves):
        best = None
        for i, t in enumerate(T):
            if t['battleName'].startswith('Filler'): continue
            for k in range(len(teams[i])):
                if _g(teams[i][k]).get('name') in LOCKED: continue
                for j, p in enumerate(pool):
                    old = teams[i][k]; teams[i][k] = p
                    v = total(teams, T, vault); teams[i][k] = old
                    if v > cur * (1 + 1e-9) and (best is None or v > best[0]): best = (v, i, k, j)
        if not best: break
        v, i, k, j = best; p = pool.pop(j); old = teams[i][k]; teams[i][k] = p
        if old.get('name') != 'none': pool.append(old)
        moves.append({'territory': T[i]['battleName'].replace('_', ' '), 'row': i, 'slot': k,
                      'out': (old.get('realName') or old.get('name'), _g(old).get('name'), round(old.get('power') or 0)),
                      'in': (p['name'], p['gene']['name'], round(p['power'])), 'gain_pct': (v / cur - 1) * 100})
        cur = v
    return {'save': stamp, 'base': base, 'after': cur, 'gain_pct': (cur / base - 1) * 100, 'moves': moves, 'stored': len(stored_pets(stamp))}


if __name__ == '__main__' and sys.argv[1:2] == ['search']:
    print(json.dumps(search(*sys.argv[2:3]), indent=1, default=str))
