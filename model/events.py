"""Random world events (queue 30 c, T222).

Port of Toolbox parsers/misc.ts getRandomEvents + utility/lavaRand.js (game's Rand).
The schedule is the server's, not the save's: seed = clock hour + serverVars.RandEvntHr,
so it predicts events for the next 100 hours from any save. Each event holds its map
for its whole clock hour. accountOptions[137] = random event done today (Toolbox).
Data: sources/toolbox/random_events.json (Toolbox randomList 68-70 maps, 82-86 drops).
"""
import json, sys, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = json.load(open(ROOT / 'sources' / 'toolbox' / 'random_events.json'))
NAMES = {0: 'Meteorite', 1: 'Mega Grumblo', 2: 'Glacial Guild', 3: 'Snake Swarm', 4: 'Angry Frogs'}


def i32(x):
    x = int(x) & 0xFFFFFFFF
    return x - 0x100000000 if x & 0x80000000 else x


def imul(a, b):
    return i32((i32(a) * i32(b)) & 0xFFFFFFFF)


def ushr(x, n):
    return (int(x) & 0xFFFFFFFF) >> n


def lhash(e, t=5381):
    e = imul(e, -862048943)
    e = imul(i32(e << 15) | ushr(e, 17), 461845907)
    t = i32(t ^ e)
    t = i32(imul(i32(t << 13) | ushr(t, 19), 5) + -430675100)
    t = imul(t ^ (t >> 16), -2048144789)
    t = imul(t ^ (t >> 13), -1028477387)
    return i32(t ^ (t >> 16))


class LavaRand:
    def __init__(self, e):
        self.seed = e
        self.seed2 = lhash(e)
        if self.seed == 0: self.seed = 1
        if self.seed2 == 0: self.seed2 = 1

    def rand(self):
        # JS: seed stays a double; & and >> apply ToInt32 first
        self.seed = 36969 * (i32(self.seed) & 65535) + (i32(self.seed) >> 16)
        self.seed2 = 18000 * (i32(self.seed2) & 65535) + (i32(self.seed2) >> 16)
        v = i32(i32(i32(self.seed) << 16) + self.seed2)
        return ((1073741823 & v) % 10007) / 10007


def _mapname(idx):
    m = EV['mapNames']
    n = m[idx] if isinstance(m, list) else m.get(str(idx), m.get(idx, ''))
    return str(n).replace('_', ' ')


def etype(r):
    return 0 if r < .045 else 1 if r < .087 else 2 if r < .129 else 3 if r < .171 else 4 if r < .213 else -1


def maps_for(t):
    w1, w2, w3 = EV['eventMaps']
    m = []
    if t in (0, 1, 3, 4): m += w1
    if t in (0, 1, 3): m += w2
    if t in (0, 2): m += w3
    return m


def schedule(rand_hr, now_ms=None, hours=100):
    now_ms = now_ms if now_ms is not None else time.time() * 1000
    seed = int(now_ms // 3600000)
    out = []
    for i in range(hours):
        s = seed + i + rand_hr
        t = etype(LavaRand(s).rand())
        mp = maps_for(t)
        if not mp: continue
        raw = mp[min(int(LavaRand(s + 1).rand() * len(mp)), len(mp) - 1)]
        if raw not in EV['rawMapNames']: continue
        idx = EV['rawMapNames'].index(raw)
        out.append({'type': t, 'event': NAMES[t], 'raw': raw,
                    'map': _mapname(idx), 'world': idx // 50 + 1,
                    'start_ms': (seed + i) * 3600000, 'live': i == 0})
    return out


def lines(D, now_ms=None):
    rh = (D.get('account.serverVars') or {}).get('RandEvntHr')
    if not isinstance(rh, (int, float)):
        return {'error': 'serverVars.RandEvntHr missing'}
    ev = schedule(int(rh), now_ms)
    ET = timezone(timedelta(hours=-5))  # EST; Dec, no DST
    fmt = lambda ms: datetime.fromtimestamp(ms / 1000, ET).strftime('%a %-I%p ET').replace('AM', 'am').replace('PM', 'pm')
    glacial = [e for e in ev if e['type'] == 2]
    opts = D.get('account.accountOptions') or []
    done = bool(opts[137]) if len(opts) > 137 else None
    return {'done_today': done, 'next': ev[:5], 'glacial': glacial,
            'text': [f"{e['event']}: W{e['world']} {e['map']}, {fmt(e['start_ms'])}" for e in ev[:5]],
            'glacial_text': [f"Glacial Guild (Knight obol for the Slab): W{e['world']} {e['map']}, {fmt(e['start_ms'])}" for e in glacial]}


if __name__ == '__main__':
    sys.path.insert(0, str(ROOT / 'model'))
    import data
    r = lines(data.load())
    print('done today:', r.get('done_today'))
    print('\n'.join(r.get('text', [])))
    print('--')
    print('\n'.join(r.get('glacial_text', [])) or 'No Glacial Guild in the next 100h')
