#!/usr/bin/env python3
"""Live pull (Phase 2): read Zack's cloud save straight from the game's Firebase. Read-only, same reads as Idleon Toolbox.
refresh token -> ID token (securetoken) -> Firestore _data/{uid} + _vars/_vars, RTDB _uid/{uid}.
Thread 11 (tourney shop flag): also RTDB _comp/{uid} (Pet Crystals) + _tournament/{uid}, Firestore _TOURNAMENT/_TOURNAMENT
(today's Pet Mart stock) + _T_RES_UID/{uid}, same reads as Toolbox's login. Optional: a failed read warns, the pull goes on.
Writes gzip JSON {data, charNames, serverVars, companion, tournament} to argv[1]: the shape zack-pull's "Read the uploaded save" step expects.
Env: IDLEON_REFRESH_TOKEN, IDLEON_UID (repo secrets from idleon-login).
The repo is public: prints sizes and times only, never save data or tokens.
"""
import gzip, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from live_login import API_KEY, FS, RTDB, get, mask, post


def val(v):
    """Firestore REST typed value -> plain JSON, same result as the JS SDK + JSON.stringify (NaN/Infinity -> null)."""
    if 'stringValue' in v: return v['stringValue']
    if 'integerValue' in v: return int(v['integerValue'])
    if 'doubleValue' in v:
        f = float(v['doubleValue'])
        return f if math.isfinite(f) else None
    if 'booleanValue' in v: return v['booleanValue']
    if 'nullValue' in v: return None
    if 'mapValue' in v: return {k: val(x) for k, x in v['mapValue'].get('fields', {}).items()}
    if 'arrayValue' in v: return [val(x) for x in v['arrayValue'].get('values', [])]
    if 'timestampValue' in v: return v['timestampValue']
    raise ValueError(f'unhandled Firestore type {list(v)}')


def doc(raw):
    d = json.loads(raw)
    return {k: val(x) for k, x in d.get('fields', {}).items()}, d.get('updateTime')


def main(out):
    rt, uid = os.environ['IDLEON_REFRESH_TOKEN'].strip(), os.environ['IDLEON_UID'].strip()
    mask(rt); mask(uid)
    t = post(f'https://securetoken.googleapis.com/v1/token?key={API_KEY}', {'grant_type': 'refresh_token', 'refresh_token': rt})
    if 'id_token' not in t:
        sys.exit(f'::error::token refresh failed: {t.get("error", t)}. Re-run idleon-login.')
    idt = t['id_token']; mask(idt)
    if t.get('refresh_token') and t['refresh_token'] != rt:
        mask(t['refresh_token']); print('::warning::Firebase rotated the refresh token (old one may still work). Re-run idleon-login if the next live pull fails.')

    s, b = get(f'{FS}/_data/{uid}', idt)
    if s != 200: sys.exit(f'::error::_data read failed HTTP {s}')
    data, upd = doc(b)
    s, b = get(f'{FS}/_vars/_vars', idt)
    if s != 200: sys.exit(f'::error::_vars read failed HTTP {s}')
    server_vars, _ = doc(b)
    s, b = get(f'{RTDB}/_uid/{uid}.json?auth={idt}')
    if s != 200: sys.exit(f'::error::_uid read failed HTTP {s}')
    n = json.loads(b)
    names = [n[k] for k in sorted(n, key=int)] if isinstance(n, dict) else [x for x in n if x]

    def opt(url, tok=None, fs=False):
        try:
            st, bb = get(url, tok) if tok else get(url)
        except Exception as e:
            print(f'::warning::optional read failed ({type(e).__name__})'); return None
        if st != 200:
            print(f'::warning::optional read HTTP {st}'); return None
        return doc(bb)[0] if fs else json.loads(bb)
    companion = opt(f'{RTDB}/_comp/{uid}.json?auth={idt}')
    tournament = {'user': opt(f'{RTDB}/_tournament/{uid}.json?auth={idt}'), 'match': opt(f'{FS}/_T_RES_UID/{uid}', idt, fs=True),
                  'global': opt(f'{FS}/_TOURNAMENT/_TOURNAMENT', idt, fs=True)}

    json.dump({'data': data, 'charNames': names, 'serverVars': server_vars, 'companion': companion, 'tournament': tournament}, gzip.open(out, 'wt'))
    print(f'live: _data {len(data)} fields, cloud save written {upd} (Firestore updateTime), _vars {len(server_vars)} fields, {len(names)} names, companion {"yes" if companion else "no"}, tourney shop {"yes" if tournament["global"] else "no"}')
    with open(os.environ.get('GITHUB_STEP_SUMMARY', '/dev/null'), 'a') as f:
        f.write(f'Live read: cloud save written {upd}\n\n')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/tmp/live.json.gz')
