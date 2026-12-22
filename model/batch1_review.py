"""Alchemy, Stamps, Statues, Glimbo (T273 batch 1, Claude's review). Toolbox parser on the save, no guesses."""
from data import load
nice = lambda s: s.replace('_', ' ').replace("'", '').title().replace(' Stamp', '')


def alchemy():
    D = load(); rows = [z for y in D.get('account.alchemy.bubbles').values() for z in y if 'decay' in str(z.get('func')).lower() and z['bubbleName'] != 'BUBBLE']
    under = [(z, -(-7 * z['x2'] // 3)) for z in rows if (z.get('level') or 0) / ((z.get('level') or 0) + z['x2']) < .7]   # level for 70% = x2 * .7/.3
    near = sorted(((int(t - z['level']), z, int(t)) for z, t in under if t - z['level'] <= 30), key=lambda r: r[0])
    return {'open': bool(under), 'under': len(under), 'total': len(rows), 'near_n': len(near) or None, 'near_levels': sum(n for n, _, _ in near),
            'near': ', '.join(f"{nice(z['bubbleName'])} to {t}" for _, z, t in near) or None}


def stamps():
    """Toolbox's materialCost already assumes a Gilded Stamp (updateStamps gildedStamp=true, x0.05), so the normal cost is 20x it."""
    D = load(); S = [i for c in D.get('account.stamps').values() for i in c]; total = sum(i.get('level') or 0 for i in S)
    own = [i for i in S if i.get('level')]; mx = [i for i in own if i['level'] >= i['maxLevel'] and i.get('hasMoney') and i.get('materialCost') and i.get('ownedMats')]
    fits = lambda i, x: i['ownedMats'] >= x and (i.get('bestCharacter') or {}).get('maxCapacity', 0) >= x
    can = [i for i in mx if fits(i, 20 * i['materialCost'])]; gilded_only = [i for i in mx if i not in can and fits(i, i['materialCost'])]
    g = int(D.raw['account'].get('_zack', {}).get('alerts', {}).get('account', {}).get('World 1', {}).get('stamps', {}).get('gildedStamps') or 0)
    first = ['Mason_Jar_Stamp', 'Multitool_Stamp', 'Crystallin', 'Card_Stamp']        # Pulse / Griffy picks, then cheapest share of what he owns
    rank = lambda i: (first.index(i['displayName']) if i['displayName'] in first else 9, i['materialCost'] / i['ownedMats'])
    can.sort(key=rank); gilded_only.sort(key=rank)
    return {'open': total < 20000, 'total': total, 'owned': len(own), 'at_max': sum(1 for i in own if i['level'] >= i['maxLevel']), 'raise_n': len(can) or None,
            'raise_first': ', '.join(nice(i['displayName']) for i in can[:8]), 'gilded': g, 'gilded_only': len(gilded_only),
            'gild': ', '.join(nice(i['displayName']) for i in gilded_only[:g]) if g and gilded_only else None}


def statues():
    D = load(); L = {s['name']: s['level'] for s in D.get('account.statues')}; f, d = L['FEASTY'], L['DRAGON']
    return {'open': f < 700 or d < 400, 'feisty': f, 'dragon': d, 'feisty_open': f < 700 or None}


def glimbo():
    """Trades each material covers with 5% of what is in storage. Trade costs from corgan's glimbo calc rows; stock from this save."""
    import json
    from pathlib import Path
    D = load(); n = D.get('account.minehead.glimboTotalTrades'); own = {x.get('rawName'): x.get('amount') or 0 for x in D.get('account.storage.list')}
    keep = {'Coral4', 'Timecandy5', 'Quest110', 'Ladle'}      # saved for Dancing Coral, candy, Zenith Market, cooking
    done = {t['rawItemName']: t['trades'] for t in D.get('account.minehead.glimbo')}
    G = json.load(open(Path(__file__).resolve().parent.parent / 'results' / 'corgan' / 'glimbo.json')); out = []
    for t in G['trades']:
        k = t['material']
        if k in keep or not own.get(k): continue
        spent = c = 0
        for r in t['rows']:
            if r['trades'] < done.get(k, 0): continue
            if spent + r['cost'] > .05 * own[k]: break
            spent += r['cost']; c += 1
        if c: out.append((c, t['material_name'].replace("'", ''), spent))
    out.sort(key=lambda x: -x[0]); tot = sum(c for c, _, _ in out)
    return {'open': n < 1200, 'trades': n, 'add': tot or None, 'after': n + tot, 'cheap': ', '.join(f"{m} x{c}" for c, m, _ in out[:10])}


if __name__ == '__main__':
    for f in (alchemy, stamps, statues, glimbo): print(f.__name__, f())
