"""The Hole: layers ready, monument runs near their cap, who parks at which monument (T273, Claude's review). Toolbox parser on the save.
Ready test for layers = Toolbox's own alert (utility/dashboard/account.js). Hours per character = Toolbox monumentAfkReq."""
import json
from pathlib import Path
from data import load
import muncher_review
ROOT = Path(__file__).resolve().parent.parent


def build():
    D = load(); C = D.get('account.hole.caverns'); M = muncher_review.build()
    left = C['motherlode'].get('layerBreaksLeft') or 0
    ready = [n for n, k, r in (('Motherlode', 'motherlode', 'ores'), ('The Hive', 'theHive', 'bugs'), ('Evertree', 'evertree', 'logs')) if C[k][r]['maxed']]
    mon = {n: C[n.lower()] for n in ('Bravery', 'Justice', 'Wisdom')}
    full = [n for n, m in mon.items() if m['rewardMulti'] >= .85 * m['maxLinearMulti']]
    rest = sorted(M['rest'], key=lambda n: M['levels'][n]) if M['luna_goal'] == 5 else sorted(M['levels'], key=M['levels'].get)[:6]
    def nxt(m): return float(m['nextHourBreakpoint']['hours']) if m.get('nextHourBreakpoint') else None
    def need(m, k):
        t = m['monumentAfkReq']['tree'][0]['children']; return float(t[k - 1]['value'])
    order = sorted((n for n in mon if nxt(mon[n])), key=lambda n: need(mon[n], 1))
    maps, until, why = {}, {}, {}
    for i, who in enumerate(rest):
        if not order: break
        n = order[i % len(order)]; k = sum(1 for j in range(len(rest)) if j % len(order) == i % len(order)); m = mon[n]
        reward = m['nextHourBreakpoint']['reward'].replace('_', ' ')
        maps[who] = f'W5 The Hole, {n} monument'
        until[who] = f"until {n} hits {nxt(m):,.0f} hours (~{need(m, k):.0f}h with {k} here)"
        why[who] = f"{n} is at {m['hours']:,.0f} hours and creators want 24,000. Next bonus at {nxt(m):,.0f}: {reward}. Any character counts the same here"
    return {'snapshot': D.stamp, 'save_utc': None, 'open': True, 'layers': f"Motherlode {C['motherlode']['layer']}, Hive {C['theHive']['layer']}, Evertree {C['evertree']['layer']}",
            'ready': ' and '.join(ready), 'can_break': bool(ready and left) or None, 'left': left, 'full': ' and '.join(full), 'has_full': bool(full) or None,
            'full_pct': ', '.join(f"{n} {100 * mon[n]['rewardMulti'] / mon[n]['maxLinearMulti']:.0f}%" for n in full), 'gambit': C['gambit'].get('attemptReady') or None,
            'hours': ', '.join(f"{n} {m['hours']:,.0f}" for n, m in mon.items()), 'team': rest, 'maps': maps, 'park_until': until, 'park_why': why}


if __name__ == '__main__':
    x = build(); (ROOT / 'model/hole_review.json').write_text(json.dumps(x, indent=1)); print(json.dumps(x, indent=1))
