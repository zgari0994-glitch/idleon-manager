"""Golden food planner (step B, Zack 2026-11-29): per character, live from the save.
Golden food is never eaten and works all the time; the bonus grows with the stack size (idleon.wiki Golden Food).
Reads characters[i].food (equipped: rawName, Effect, amount), afkType (what they're doing), account.storage.list (stacks not on anyone).
Which effect fits which activity = my read (no creator list), labeled on the line.
Run: python3 model/goldfood.py [nickname]"""
import gzip, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAVE = (ROOT / 'snapshots' / 'LATEST').read_text().strip()
FIGHT = re.compile(r'dmg|damage|drop|allstat|(?<!s)kill|crit|acc|classexp|^(str|agi|wis|luk)', re.I)
SKILL = re.compile(r'skill|eff|exp|mining|chop|fish|catch|trap|worship|allstat', re.I)


def short(n):
    n = float(n or 0)
    for d, s in ((1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if n >= d: return f"{n / d:.3g}{s}"
    return f"{n:,.0f}"


def nm(x): return re.sub(r'^Golden ', '', (x.get('displayName') or x.get('name') or x.get('rawName') or '?').replace('_', ' '))
def is_gold(x): return isinstance(x, dict) and (x.get('Type') == 'GOLDEN_FOOD' or 'Golden' in str(x.get('displayName')))


_P = None
def P():
    global _P
    if _P is None: _P = json.load(gzip.open(ROOT / 'snapshots' / SAVE / 'tb_parsed.json.gz'))
    return _P


def line(name):
    """-> dict(text, why, subs, src) or None when nothing to change."""
    p = P(); c = next((x for x in p['characters'] if x.get('name') == name), None)
    if not c: return None
    food = [x for x in c.get('food') or [] if isinstance(x, dict) and x.get('rawName') not in (None, 'Blank')]
    gold = [x for x in food if is_gold(x)]
    plain = [x for x in food if not is_gold(x)]
    act = str(c.get('afkType') or '').upper()
    fits = FIGHT if act in ('FIGHTING', '') else SKILL
    gmin = min((x.get('amount') or 0 for x in gold), default=0)
    store = [x for x in (p['account'].get('storage') or {}).get('list') or [] if is_gold(x)]
    have = {x.get('rawName') for x in gold}
    pick = sorted([x for x in store if x.get('rawName') not in have and (x.get('amount') or 0) > gmin and fits.search(str(x.get('Effect') or x.get('desc_line1') or ''))],
                  key=lambda x: -(x.get('amount') or 0))[:max(1, len(plain))]
    if not pick and gold: return None
    held = ', '.join(f"{nm(x)} {short(x.get('amount'))}" for x in gold) or 'none'
    subs = [f"take Golden {nm(x)} from storage ({short(x.get('amount'))}, {str(x.get('Effect') or '').replace('z', '')}) " for x in pick]
    if plain: subs.append('swap out to make room: ' + ', '.join(nm(x) for x in plain) + ' (keep a health food only if he dies there)')
    return {'text': f"Golden food: {len(gold)} golden on ({held}). Equip more golden food for {act.lower() or 'what he is doing'}",
            'why': 'golden food is never eaten and works all the time; the bigger stack, the bigger the bonus (which effect fits = my read)',
            'subs': subs, 'src': 'goldfood.py: characters.food + account.storage.list'}


if __name__ == '__main__':
    sys.path.insert(0, str(ROOT / 'model'))
    import score as S
    want = {v: k for k, v in S.NICK.items()}
    for n in ([want[a] for a in sys.argv[1:]] or list(S.NICK)):
        print(S.NICK[n], line(n))
