"""Dr Defecaus + Baba Yaga timers, ported from Idleon Toolbox (utility/dashboard/bossRespawns.js,
hooks/useBossRespawns.js, utility/helpers.js getNextResetAt), Toolbox master 2026-12-02.
The game keeps these respawn timers on the device only (MonsterRespawnTime never reaches the cloud save), so Toolbox
infers them by comparing Death Note miniboss kills between loads. Toolbox keeps that in browser storage; we keep it in
state/boss_respawns.json, updated each pull. Kills only count with the Revenge_of_the_Pickle jade bonus (else untracked).
- Defecaus: up once per daily reset; "killed" if his kill count rose since the reset started.
- Baba Yaga: back 80400s after a kill. Deviation (my read): kill time = save time of the first save that shows the new
  kill (Toolbox uses page-load time, which is later). Either way the real kill was at or before that, so "up" can come
  earlier than shown, never later.
First pull with no state = baseline only (both shown up), same as Toolbox's first load.
Writes plans/boss_timers.json and puts a Timers block at the top of plans/checklist.html.
"""
import json, re, sys, time, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).parent))
from data import load

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / 'state' / 'boss_respawns.json'
DAY, BABA, DRIFT = 86400, 80400, 3600
ET = ZoneInfo('America/New_York')


def next_reset(acct, clock):
    ta = acct.get('timeAway') or {}
    g, sr = ta.get('GlobalTime'), ta.get('ShopRestock')
    if g is None or sr is None:
        return None
    r = g + sr
    return r if r > clock else r + (int((clock - r) // DAY) + 1) * DAY


def sync_defecaus(st, nr, kills):
    if nr is None: return st
    prev = (st or {}).get('nextReset')
    if prev is None or nr - prev > DRIFT: return {'nextReset': nr, 'baseline': kills}
    if abs(nr - prev) < DRIFT: return st
    return {'nextReset': nr, 'baseline': st['baseline']}   # watch pulled the reset earlier: keep kill state


def sync_baba(st, kills, tracked, kill_time):
    if not tracked: return st
    st = dict(st or {})
    if st.get('baseline') is None: st['baseline'] = kills
    elif kills > st['baseline']: st.update(baseline=kills, killedAt=kill_time)
    return st


def et(ts):
    return dt.datetime.fromtimestamp(ts, ET).strftime('%a %-I:%M %p')


def main():
    D = load()
    acct, now = D.account, time.time()
    mobs = {m['rawName']: m.get('kills') or 0 for m in (acct.get('deathNote', {}).get('miniBosses', {}).get('mobs') or [])}
    jade = acct.get('sneaking', {}).get('jadeEmporium') or []
    tracked = any(j.get('name') == 'Revenge_of_the_Pickle' and j.get('unlocked') for j in jade)
    st = json.loads(STATE.read_text()) if STATE.exists() else {}
    first = not st
    nr = next_reset(acct, now)
    st['defecaus'] = sync_defecaus(st.get('defecaus'), nr, mobs.get('poopBig', 0))
    st['baba'] = sync_baba(st.get('baba'), mobs.get('babayaga', 0), tracked, D.save_time or now)
    st['save'] = D.stamp
    STATE.parent.mkdir(exist_ok=True); STATE.write_text(json.dumps(st, indent=1))

    dk = tracked and st['defecaus'] and mobs.get('poopBig', 0) > st['defecaus']['baseline']
    ba = (st.get('baba') or {}).get('killedAt')
    back = ba + BABA if ba else None
    out = {'tracked': tracked, 'first_pull': first, 'next_reset': nr,
           'defecaus': 'killed' if dk else 'up', 'baba_up': not back or back <= now, 'baba_back': back}
    (ROOT / 'plans' / 'boss_timers.json').write_text(json.dumps(out, indent=1))

    if not tracked:
        lines = ['Boss timers off: needs the Revenge of the Pickle jade bonus.']
    else:
        lines = [f"Dr Defecaus: {'killed, back' if dk else 'UP, resets'} {et(nr)}" if nr else 'Dr Defecaus: no reset time in save',
                 'Baba Yaga: UP' if out['baba_up'] else f'Baba Yaga: back {et(back)}']
        if first: lines.append('First tracked pull: assumes both up. Real from the next pull on.')
    print(' | '.join(lines))
    page = ROOT / 'plans' / 'checklist.html'
    if page.exists():
        h = re.sub(r'<section id="timers".*?</section>', '', page.read_text(), flags=re.S)
        block = ('<section id="timers" style="margin:8px 0;padding:8px 10px;border:1px solid #c9a227;border-radius:8px">'
                 '<b>Timers</b> (Toolbox method, from kill counts between pulls)<br>' + '<br>'.join(lines) + '</section>')
        h, n = re.subn(r'(<body[^>]*>)', r'\1' + block.replace('\\', r'\\'), h, count=1)
        page.write_text(h) if n else print('::warning::no <body> in checklist.html, timers not shown')


if __name__ == '__main__':
    main()
