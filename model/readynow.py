"""Queue 98 (A: Zack T237 "make it include any timer thing as well"): site 'Ready now' page, part of the 96 build.
Everything full, capped, claimable or unused in the latest save, plus every timer, from the parsed save only
(Toolbox alerts block + account fields, read through model/data.py's load). Each line: what, how long full or time
left, which character, link to its system page. Order: wasted now (longest full first, then counts), then timers
soonest first. Save age at top. A source that can't be read gives a DataMissing line, never a silent gap.
Ignore list (PLAN 7.6): guild, companions, owl feathers, construction costs -> never shown.
Run: python3 model/readynow.py -> plans/readynow.json + plans/readynow.html"""
import json, html, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from tbhelp import ROOT

NICK = {'Autiszemo': 'Zemo', 'Autistocat': 'Cat', 'Autisticles': 'Ticles', 'Autistastic': 'Tastic', 'Autistabish': 'Bish',
        'Autistacular': 'Tacular', 'Autistotle': 'Totle', 'Autistomatic': 'Matic', 'Autistronaut': 'Naut',
        'Autistopher': 'Topher', 'Autistachio': 'Tachio'}
DAY = 86400


def dur(sec):
    sec = max(0, int(sec))
    d, h, m = sec // DAY, sec % DAY // 3600, sec % 3600 // 60
    return f'{d}d {h}h' if d else (f'{h}h {m}m' if h else f'{m}m')


def nm(s): return str(s).replace('_', ' ')


class R:
    def __init__(self, clock):
        self.clock, self.now, self.timers, self.missing = clock, [], [], []

    def full(self, what, who, page, since=None, detail=''):
        """Wasted now. since = epoch sec it became full (None = unknown, sorts after timed ones)."""
        self.now.append({'what': what, 'who': who, 'page': page, 'full_for': (self.clock - since) if since else None, 'detail': detail})

    def timer(self, what, who, page, at):
        if at is None: return
        if at <= self.clock: self.full(what + ' (ready)', who, page, at)
        else: self.timers.append({'what': what, 'who': who, 'page': page, 'left': at - self.clock})

    def guard(self, label, fn):
        try: fn()
        except Exception as e:  # no quiet failures: show it on the page
            self.missing.append(f'{label}: DataMissing ({type(e).__name__}: {e})')


def build():
    from data import load
    D = load(); raw = D.raw; A = raw['account']
    clock = (A.get('timeAway') or {}).get('GlobalTime')
    if not clock: raise SystemExit('readynow: no save clock (timeAway.GlobalTime)')
    al = A['_zack']['alerts']['account']; W = lambda w: al.get(w) or {}
    r = R(clock)

    def equinox():
        e = A['equinox']
        if e['currentCharge'] >= e['chargeRequired']:
            r.full('Equinox bar full, spend it', 'anyone', 'equinox', e['timeToFull'] / 1000)
        else: r.timer('Equinox bar full', 'anyone', 'equinox', e['timeToFull'] / 1000)

    def traps():
        soon = {}
        for i, ch in enumerate(A['traps']):
            for t in ch or []:
                tl = t.get('timeLeft')
                if tl and tl > 0: soon[i] = min(soon.get(i, tl), tl)
        names = raw['_meta']['chars'] if '_meta' in raw and 'chars' in raw['_meta'] else list(NICK)
        grp = {}
        for i, tl in soon.items():
            grp.setdefault(int(tl // 60000), []).append(NICK.get(names[i], names[i]) if i < len(names) else f'char {i}')
        for k, ws in grp.items():
            r.timer('Traps done: ' + ', '.join(ws) + ' (your W3 automation collects)', 'Tacular sets', 'traps', k * 60)

    def afk():
        for c in raw['characters']:
            t = c.get('afkTime')
            if not t: continue
            h = (clock - t) / 3600 if t > 1e9 else None
            if h and h >= 20: r.full(f'{NICK.get(c["name"], c["name"])} AFK {int(h)}h, claim before the cap', NICK.get(c['name'], c['name']), 'afk', t + 20 * 3600)

    def refinery():
        own = {s['rawName']: s for s in A['refinery']['salts']}
        for b in A['_zack']['web']['refinery']['balance']:
            if not b.get('unlocked') or not b.get('active'): continue
            if b.get('isDeficit') and b.get('balancePerHour', 0) < 0:
                have = (own.get(b['rawName']) or {}).get('refined', 0)
                r.timer(f'{nm(b["saltName"])} runs dry (using more than it makes)', 'anyone', 'refinery', clock + have / -b['balancePerHour'] * 3600)

    def sailing():
        s = A['sailing']; ch = s['chests']; n = len(ch) if isinstance(ch, list) else int(ch or 0)
        if n >= s['maxChests']: r.full(f'Sailing chests full {n}/{s["maxChests"]}', 'Ticles', 'sailing')
        elif s.get('timeToFullChests'): r.timer(f'Sailing chests full ({n}/{s["maxChests"]})', 'Ticles', 'sailing', clock + s['timeToFullChests'])

    def gaming():
        g = A['gaming']
        if g.get('bogLogReady'): r.full('Gaming: Bog log ready', 'anyone', 'gaming')
        elif g.get('bogLogTimer'): r.timer('Gaming: Bog log ready', 'anyone', 'gaming', clock + g['bogLogTimer'])
        if float(g['availableSprouts']) >= float(g['sproutsCapacity']): r.full(f'Gaming sprouts full {g["availableSprouts"]}/{g["sproutsCapacity"]}', 'anyone', 'gaming')

    def resets():
        from bossrespawns import next_reset
        nr = next_reset(A, clock)
        r.timer('Daily reset (dailies, Boron uses, shop restock)', 'all', '', nr)
        po = (A.get('timeAway') or {}).get('PostOfficeRefresh')
        if po: r.timer('Post Office orders refresh', 'all', 'post_office', clock + po)

    def builds():
        for b in A['_zack']['web']['buildings']['list']:
            if b.get('inProgress') and b.get('hoursLeft', 0) > 0:
                r.timer(f'Build done: {nm(b["name"])} to level {b["level"] + 1}', 'anyone', 'construction', clock + b['hoursLeft'] * 3600)

    def bosses():
        import cards96
        for l in cards96.boss_lines():
            t = l['text']
            if l['system'] == 'weekly_boss' and 'DataMissing' not in t:
                r.full('Weekly boss attempt unused today: ' + t.split(':', 1)[-1].split('(')[0].strip(), 'Tastic', l['system'])
            elif 'RUN NOW' in t: r.full(t, 'Tastic', l['system'])
            elif 'DataMissing' in t: r.missing.append(t)
        for m in (W('General').get('etc') or {}).get('miniBosses') or []:
            if m.get('unlocked') and not m.get('maxed') and m.get('daysTillNext') is not None:
                r.timer(f'{nm(m["name"])} gets another stored fight', 'Tastic', 'world_bosses', clock + m['daysTillNext'] * DAY)
        bt = json.load(open(ROOT / 'plans' / 'boss_timers.json'))
        if not bt.get('baba_up') and bt.get('baba_back'): r.timer('Baba respawns', 'anyone', 'world_bosses', bt['baba_back'])
        elif bt.get('baba_up'): r.full('Baba is up', 'anyone', 'world_bosses')
        if bt.get('defecaus') == 'up': r.full('Defecaus is up', 'anyone', 'world_bosses')

    def counts():
        """Unused freebies and claimables from the Toolbox alerts block (count > 0 only)."""
        g, e = W('General'), (W('General').get('etc') or {})
        w1, w2, w3, w4, w5, w6, w7 = (W(f'World {i}') for i in range(1, 8))
        dg = A.get('dungeons') or {}
        L = [
            (dg.get('boostedRuns'), 'boosted dungeon runs unused', 'anyone', 'dungeons'),
            ((w2.get('alchemy') or {}).get('alternateParticles'), 'daily cauldron particle upgrades left', 'Cat', 'alchemy'),
            ((w1.get('stamps') or {}).get('gildedStamps'), 'Gilded Stamps to use', 'anyone', 'stamps'),
            (e.get('unopenedGifts'), 'unopened gifts', 'anyone', ''),
            ((w2.get('islands') or {}).get('unclaimedDays'), 'unclaimed Trash Island days', 'anyone', 'islands'),
            (len((w7.get('menagerie') or {}).get('claimableMissions') or []), 'Menagerie missions to claim', 'anyone', 'menagerie'),
            (sum(x.get('left', 0) for x in (w7.get('menagerie') or {}).get('unusedDoublers') or []), 'Menagerie doublers unused', 'anyone', 'menagerie'),
            (((w7.get('jellyOperator') or {}).get('operationsLeft') or {}).get('left'), 'Jelly operations left today', 'anyone', 'jelly'),
            (((w7.get('minehead') or {}).get('dailyTries') or {}).get('left'), 'Minehead tries left today', 'Ticles', 'minehead'),
            ((((w7.get('research') or {}).get('observationRollsLeft')) or {}).get('left'), 'research observation rolls left', 'Totle', 'research'),
            ((((w7.get('spelunking') or {}).get('fullStaminaCharacters')) or {}).get('count'), 'characters at full spelunking stamina', 'Tastic', 'spelunking'),
            ((((w7.get('spelunking') or {}).get('pageReads')) or {}).get('available'), 'spelunking page reads left', 'Tastic', 'spelunking'),
            (sum(x.get('uses', 0) for x in (w7.get('sushiStation') or {}).get('shakerUses') or []), 'sushi shaker uses left', 'anyone', 'sushi'),
            ((w6.get('summoning') or {}).get('battleAttempts'), 'summoning battle attempts left', 'anyone', 'summoning'),
            (((w6.get('sneaking') or {}).get('remainingPristineRolls') or {}).get('remaining'), 'sneaking pristine rolls left', 'Tacular', 'sneaking'),
            (((w6.get('sneaking') or {}).get('remainingSymbolRolls') or {}).get('remaining'), 'sneaking symbol rolls left', 'Tacular', 'sneaking'),
            (((w7.get('construction') or {}).get('jeweledCogs') or {}).get('available'), 'jeweled cogs to make', 'anyone', 'cogs'),
            ((w7.get('legendTalents') or {}).get('legendPointsLeftToSpend'), 'legend talent points unspent', 'anyone', 'legend_talents'),
            (len((w7.get('royalGuardian') or {}).get('claimableMaps') or []), 'Royal Guardian maps to claim', 'Tastic', 'royal_guardian'),
            (len((w1.get('statues') or {}).get('readyToUpgrade') or []), 'statues ready to upgrade', 'Ticles', 'statues'),
            ((w4.get('tome') or {}).get('nametagClaim'), 'Tome nametags to claim', 'anyone', 'tome'),
            (sum(x.get('readyUses', 0) for x in (w5.get('hole') or {}).get('bells') or []), 'Hole bell uses ready', 'anyone', 'hole'),
            ((w1.get('forge') or {}).get('emptySlots'), 'empty forge slots', 'anyone', 'forge'),
        ]
        for n, what, who, page in L:
            if n: r.full(f'{n:,} {what}', who, page)
        if (w2.get('killRoy') or {}).get('general'): r.full('Killroy run available', 'Tastic, Tacular, Cat', 'killroy')
        if (w4.get('breeding') or {}).get('eggs'): r.full('Breeding eggs at capacity', 'Tacular', 'breeding')
        sf = (w7.get('sushiStation') or {}).get('fuelFull') or {}
        if sf and sf.get('current', 0) >= sf.get('cap', 1): r.full('Sushi fuel full', 'anyone', 'sushi')

    def per_char():
        names = raw['_meta']['chars'] if '_meta' in raw and 'chars' in raw['_meta'] else list(NICK)
        kinds = {}
        for i, c in enumerate(A['_zack']['alerts']['characters']):
            who = NICK.get(names[i], names[i]) if i < len(names) else f'char {i}'
            a = c.get('alerts') or {}
            ap = (a.get('anvil') or {}).get('unspentPoints')
            if ap and ap > 0: kinds.setdefault(('Anvil points unspent', 'anvil'), []).append(f'{who} {ap}')
            st = (a.get('talents') or {}).get('superTalentLeftToSpend')
            if st: kinds.setdefault(('Super talent points unspent', 'talents'), []).append(f'{who} {st}')
            if (a.get('postOffice') or {}).get('unspentPoints'): kinds.setdefault(('Post Office box points unspent', 'post_office'), []).append(who)
            if (a.get('quests') or {}).get('picnicDaily'): kinds.setdefault(('Picnic daily quest open', ''), []).append(who)
        for (what, page), ws in kinds.items():
            r.full(f'{what}: ' + ', '.join(ws), f'{len(ws)} characters', page)

    for label, fn in [('Equinox', equinox), ('Traps', traps), ('AFK', afk), ('Refinery', refinery), ('Sailing', sailing),
                      ('Gaming', gaming), ('Resets', resets), ('Builds', builds), ('Bosses', bosses), ('Claimables', counts),
                      ('Per character', per_char)]:
        r.guard(label, fn)
    r.missing.append('Exotic market (buys before weekly reset): DataMissing, not in the save alerts; check in game')
    r.missing.append('Weekly reset time: DataMissing, no weekly clock in the save; daily reset shown')
    r.now.sort(key=lambda x: (x['full_for'] is None, -(x['full_for'] or 0)))
    r.timers.sort(key=lambda x: x['left'])
    for l in r.now + r.timers:  # link guard: plain text if no system page
        l['page'] = f"systems/{l['page']}.html" if l['page'] and (ROOT / 'plans' / 'systems' / f"{l['page']}.html").exists() else ''
    snap = json.load(open(ROOT / 'plans' / 'layers.json')).get('snapshot', '')
    o = {'snapshot': snap, 'save_clock': clock, 'now': r.now, 'timers': r.timers, 'missing': r.missing}
    json.dump(o, open(ROOT / 'plans' / 'readynow.json', 'w'), indent=1)
    write_html(o)
    return o


def E(x): return html.escape(str(x or ''))


def write_html(o):
    def li(l, extra):
        t = f'<a href="{E(l["page"])}">{E(l["what"])}</a>' if l['page'] else E(l['what'])
        return f'<li>{t}<div class="w">{E(l["who"])} · {E(extra)}</div></li>'
    now = ''.join(li(l, f'full {dur(l["full_for"])}' if l['full_for'] is not None else 'ready now') for l in o['now'])
    tim = ''.join(li(l, f'in {dur(l["left"])}') for l in o['timers'])
    mis = ''.join(f'<li>{E(m)}</li>' for m in o['missing'])
    css = ('body{font:15px system-ui;max-width:760px;margin:auto;padding:12px;background:#111;color:#eee}a{color:#8cf;text-decoration:none}'
           'section{margin:14px 0;padding:10px;background:#1a1a1a;border-radius:10px}li{margin:6px 0}.w{color:#999;font-size:13px}')
    save = time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(o['save_clock']))
    (ROOT / 'plans' / 'readynow.html').write_text(
        f'<!doctype html><meta name=viewport content="width=device-width"><title>Ready now</title><style>{css}</style><body>'
        f'<p>Save {E(o["snapshot"])} ({E(save)}). Times are as of the save, not now. · <a href="cards96.html">Cards</a> · <a href="systems/index.html">All systems</a></p>'
        f'<section><h2>Wasted right now ({len(o["now"])})</h2><ol>{now or "<li>Nothing full or unused.</li>"}</ol></section>'
        f'<section><h2>Coming up ({len(o["timers"])})</h2><ol>{tim}</ol></section>'
        + (f'<section><h2>Not readable</h2><ul>{mis}</ul></section>' if mis else ''))


if __name__ == '__main__':
    o = build()
    print('now', len(o['now']), 'timers', len(o['timers']), 'missing', len(o['missing']))
    for l in o['now'][:40]: print(' NOW', l['what'], '|', l['who'], '|', dur(l['full_for']) if l['full_for'] is not None else '-', '|', l['page'])
    for l in o['timers'][:30]: print(' T ', l['what'], '|', dur(l['left']))
    for m in o['missing']: print(' MISS', m)
