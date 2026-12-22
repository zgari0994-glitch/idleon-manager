"""Ore Munchers: rank-ups waiting, next rank, who parks where (T272, Claude's review). Toolbox parser on the save.
EXP rule read in the game code 2026-12-21: claiming AFK on a muncher map pays EXP_perHR x hours away, any character, efficiency ignored.
Portal rule: Mining level needed to open the next map = KillsLeft2Advance on the map before it (100, 200, 350, 500, 750, 1000)."""
import json
from pathlib import Path
from data import load
ROOT = Path(__file__).resolve().parent.parent
NICK = {'Autiszemo': 'Zemo', 'Autistocat': 'Cat', 'Autisticles': 'Ticles', 'Autistastic': 'Tastic', 'Autistabish': 'Bish', 'Autistacular': 'Tacular', 'Autistotle': 'Totle', 'Autistomatic': 'Matic', 'Autistronaut': 'Naut', 'Autistopher': 'Topher', 'Autistachio': 'Tachio'}
LV = [0, 100, 200, 350, 500, 750, 1000]
req = lambda r: r ** 2 + 5 * 1.12 ** r + 3 * r


def build():
    D = load(); o = D.get('account.oreMunchers'); M = o['munchers']; rate = o['expPerHour']
    chars = D.d.get('characters') or D.d.get('charactersData') if hasattr(D, 'd') else None
    if chars is None:
        import gzip; j = json.load(gzip.open(ROOT / 'snapshots' / D.stamp / 'tb_parsed.json.gz')); chars = j.get('characters') or j['charactersData']
    lv = {NICK[c['name']]: c['skillsInfo']['mining']['level'] for c in chars}
    r, e, ups = M[0]['rank'], M[0]['exp'], 0
    while e >= req(r): e -= req(r); r += 1; ups += 1
    luna = M[1]; lr, le = luna['rank'], luna['exp']
    while le >= req(lr): le -= req(lr); lr += 1
    goal = next((x for x in (5, 15, 25) if lr < x), None)
    # Level is not a wall (Zack 2026-12-22: about a minute of active mining gets anyone near 200). 5 on the muncher, 6 on monuments is a choice:
    # hours count the same on anyone, so keep whoever already sits on a muncher map, then the highest levels. Leveling people up must not empty the monuments.
    here = {NICK[c['name']] for c in chars if c.get('afkTarget') in ('Sparkie', 'Flintil', 'Lunarite', 'Celestium')}
    pick = sorted((n for n in lv if lv[n] >= LV[1]), key=lambda n: (n not in here, -lv[n]))[:5]
    team = [n for n in lv if n in pick]; rest = [n for n in lv if n not in team]
    need = sum(req(k) for k in range(lr, goal)) - le if goal else 0
    a = M[0]['upgrades'][2]; own = a['owned']; left = own - 1.1e5; n, spent = 0, 0      # keep 110K Sparkie for the class fund buy
    cr = lambda rk: 1 / (1 + rk * o['costReductionPerRank'] / 100) / (1 + M[0]['rank'] * 0)
    c0 = a['cost'] * cr(r) / cr(M[0]['rank']); lvl = a['level']
    while spent + c0 * a['costGrowth'] ** n <= left: spent += c0 * a['costGrowth'] ** n; n += 1
    what = {5: 'Spelunking power', 15: 'Research EXP', 25: 'bones, dust and tachyons'}
    maps = {n: ('W1 Astronomer Passageway' if n in team else 'W1 Firespark Gulch') for n in lv}
    fund = [u for t in D.get('account.resourceFund')['tabs'] if not t['locked'] for u in t['upgrades'] if not u['bought'] and u['affordable']]
    return {'snapshot': D.stamp, 'save_utc': None, 'ups': ups, 'rank_after': r, 'artifact_open': r >= 5 or None, 'art_levels': n, 'art_x': 1 + a['bonus'] * (lvl + n) / 100, 'rank_now': M[0]['rank'],
            'luna_rank': lr, 'luna_goal': goal, 'luna_what': what.get(goal), 'luna_h': need / rate / max(1, len(team)), 'team': team, 'rest': rest, 'maps': maps, 'levels': lv,
            'exp_h': rate, 'fund_n': len(fund) or None, 'fund_names': ', '.join(u['name'].replace('_', ' ') for u in fund), 'claimable': ups or None,
            'parked_now': sum(1 for c in chars if c.get('afkTarget') in ('Sparkie', 'Flintil', 'Lunarite', 'Celestium'))}


if __name__ == '__main__':
    x = build(); (ROOT / 'model/muncher_review.json').write_text(json.dumps(x, indent=1)); print(x)
