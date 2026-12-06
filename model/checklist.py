"""Checklist cards (step B, Zack 2026-11-29): one full daily pass per character, in-game order, every line read live.
Replaces cards2/cards3 as the card output (wired into the Action in step C). Inputs, all live each pull:
  plans/cards.json (plan.py steps), syscheck.lines, goals.card_lines, brain/cant_miss.yaml, goals.anvil_line,
  goldfood.line, afk.pick. Filters: brain/ignore.yaml, status / nothing-needed lines, dated or hand-written status.
Every line = {id (Cat.07), sec, text, why, subs, src}. Active play is never on a card ("I have an hour" -> score.py --top).
Output: plans/checklist.json + plans/checklist_<save>.md. `python3 model/checklist.py Cat` = that card only (sample).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'model'))
SAVE = (ROOT / 'snapshots' / 'LATEST').read_text().strip()
import ignore as IG
import score as S
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools")); import coralkidplan as _CK   # Thread 19: Coral Kid names from the save

NICK = S.NICK
C = json.load(open(ROOT / 'plans' / 'cards.json'))

# ---- what never reaches a card ----
STATUS = re.compile(r"nothing needed|nothing to buy|nothing open|: worship level \d+, charge full|printing: .*samples held|lab is fine|"
                    r"no samples and no prints|tome is at|charges much faster|If he ever becomes|: daily check$|^Killroy: \d+ skulls|^Triggers: 0 fired", re.I)
DATED = re.compile(r'\bsave 20\d\d-\d\d-\d\d|\(approved \d+/\d+\)')                     # hand-written status with a frozen date
DROP = re.compile(r"leave Royal Sampler on|Lab jewels: missing ones unlock from Royal Armory|Confirm current W7 map in game|"
                  r"Gem Shop.*paid only|^Not due today", re.I)                            # audit 2026-11-29 section 5: drop
NOT_LIVE = re.compile(r'now not in save(?: \(last written: [^)]*\))?')
ACTIVE = re.compile(r'\bactive[- ]first\b|\bactive overnight\b|\bactive session\b', re.I)
JARGON = [(re.compile(r'\s*\((?:[^()]*\b(?:Toolbox|AutoReview|parser|ledger)\b[^()]*)\)'), ''),
          (re.compile(r'\s*\[(?:[^\]]*\b(?:Toolbox|AutoReview|parser costs|model/)[^\]]*)\]'), ''),
          (re.compile(r'\s{2,}'), ' ')]

# ---- in-game order: (rank, section label, regex on system key + text) ----
ORDER = [
    (0, 'First', r"can't miss|unblocks other|baba yaga|weekly boss|boops"),
    (1, 'Claim ready stuff', r'toolbox_alerts|alerts'),
    (2, 'Gear + food', r'golden food|missing bag|inventory|equip'),
    (3, 'W1', r'anvil|stamp|statue|post office|owl'),
    (4, 'W2 Alchemy', r'alchemy|bubble|vial|liquid|cauldron|sigil|p2w|killroy|kilroy|arcade|materials'),
    (5, 'W3', r'worship|printer|print|refinery|salt|construction|cog|atom|prayer|trap|equinox'),
    (6, 'W4 Lab + Breeding + Cooking', r'\blab\b|lab_|breeding|pet|cooking|meal|rift'),
    (7, 'W5', r'divinity|coral|sailing|boat|captain|gaming|hole|islands|fractal'),
    (8, 'W6', r'summoning|familiar|farming|crop|sneaking|ninja|jade|beanstalk|emperor'),
    (9, 'W7', r'spelunk|minehead|glimbo|w7|meritocracy|rotation'),
    (10, 'Masterclass', r'tesseract|compass|grimoire|death note|arcanist|tempest|wraith'),
    (11, 'Points to spend', r'talent|library|checkout|super|points?\b|legend'),
]
WHY = {   # short default "why" per section when the planner gave none (plain English, not status)
    'First': 'time-limited or someone else is waiting on it', 'Claim ready stuff': 'ready now, sitting idle until claimed',
    'Gear + food': 'always-on bonuses', 'W1': 'daily W1 upkeep', 'W2 Alchemy': 'bubbles and vials are account-wide',
    'W3': 'keeps W3 production moving', 'W4 Lab + Breeding + Cooking': 'lab bonuses only count while connected',
    'W5': 'daily W5 upkeep', 'W6': 'daily W6 upkeep', 'W7': 'W7 progress', 'Masterclass': 'only this class can push it',
    'Points to spend': 'unspent points do nothing',
}


def section(key, text):
    for t in (str(key).lower(), str(text).lower()):   # the system key decides first, text only as fallback
        for rank, lbl, rx in ORDER:
            if re.search(rx, t): return rank, lbl
    return 12, 'Other checks'


def clean(s):
    s = str(s or '')
    for rx, rep in JARGON: s = rx.sub(rep, s)
    return s.strip().rstrip(':').strip()


def keep(text):
    return not (STATUS.search(text) or DATED.search(text) or DROP.search(text) or ACTIVE.search(text) or IG.hit(text))


def subs_ok(subs):
    return [clean(x) for x in subs or [] if keep(x) and not NOT_LIVE.search(x)]


_PIN = None


def _pinned():
    """score.dynamic() tasks marked pin (once per run). Owner is set inside dynamic()."""
    global _PIN
    if _PIN is None:
        try: _PIN = [t for t in S.dynamic() if t.get('pin')]
        except Exception as e: print('pinned tasks failed:', e, file=sys.stderr); _PIN = []
    return _PIN


def lines_for(name):
    L, have_sys = [], set()

    def add(key, text, why, subs, src, live=True):
        text = clean(text)
        if not text or not keep(text): return
        rank, lbl = section(key, text)
        L.append({'sec': lbl, 'rank': rank, 'text': text, 'why': clean(why) or WHY.get(lbl, ''), 'subs': subs_ok(subs), 'src': src, 'live': live})
        have_sys.add(lbl)

    # can't miss (cant_miss.yaml, counts read live; done-state not readable -> "check in game")
    import cantmiss as CM
    for t in CM.cant_miss(name):
        txt, _, why = t.partition('. Why: ')
        add("can't miss", txt, why, [], 'brain/cant_miss.yaml')
    ch = next(c for c in C['chars'] if c['name'] == name)
    # plan.py steps (live text from this save)
    for blk in ('daily', 'house'):
        for st in ch.get(blk) or []:
            do = st.get('do') or ''
            if re.match(r'Unlock: ', do): continue                                    # locked targets live in the GOAL lines
            m = re.match(r'Missing bag: (.+)', do)
            if m: do = f"Buy the missing bag {m.group(1)}"
            add(do.split(':')[0], do, st.get('why', ''), st.get('sub'), f'plan.py:{blk}')
    # syscheck (live numbers)
    import syscheck as SC
    for key, l, subs in SC.lines(name):
        if key == 'triggers': subs = [x for x in subs if 'DO NOW' in x]
        if key == 'lab_chars': subs = [x for x in subs if 'not in the lab' in x]
        if key == 'toolbox_alerts': l = re.sub(r'^Toolbox alerts', 'Ready to claim', l)
        add(key, l, '', subs, f'syscheck:{key}')
    # anvil setup (Zack 2026-11-28: show each character's anvil setup)
    import goals as GL
    try: add('anvil', GL.anvil_line(name), 'keep production and points moving', [], 'goals.anvil_line')
    except Exception as e: add('anvil', f'Anvil: check in game (read failed: {e})', '', [], 'goals.anvil_line', live=False)
    # GOAL blocks: live "now" kept; "not in save" -> one check-in-game line, only if that section has no live line
    for g in GL.card_lines(name):
        if g.startswith('Not due today'): continue
        sysname = g.split(' [')[0]
        rank, lbl = section(sysname, g)
        nxt = g.split('Next: ', 1)[1].split(' | ')[0] if 'Next: ' in g else ''
        srcs = re.findall(r'\[([^\]]+)\]', nxt)
        nxt = clean(re.sub(r'\s*\[[^\]]*\]|\s*\(\+\d+ more scored\)|\s*\((?:every character|own)[^)]*\)', '', nxt))
        if any(x['text'].lower().startswith(sysname.split()[0].lower()) for x in L): continue   # that system already has a live line
        if NOT_LIVE.search(g):
            if lbl in have_sys or not nxt: continue
            add(sysname, f"{sysname}: {nxt} (check in game: progress isn't in the save)", '', [], f'goals:{sysname}' + (f" ({'; '.join(srcs)})" if srcs else ''), live=False)
        else:
            now = re.search(r'now ([\d,.]+[KMBT]?) \(live\) -> ([^.|]{1,40}?)(?:\. |$)', g)
            add(sysname, f"{sysname}: {nxt}" + (f" (now {now.group(1)}, goal {now.group(2)})" if now else ''), '', [], f'goals:{sysname}' + (f" ({'; '.join(srcs)})" if srcs else ''))
    # golden food (new planner)
    import goldfood as GF
    gf = GF.line(name)
    if gf: add('golden food', gf['text'], gf['why'], gf['subs'], gf['src'])
    # Thread 19: pinned scored tasks (corgan SAFE Coral Kid buy) always show on the owner's card, whatever the score
    for t in _pinned():
        if t.get('owner') == name: add(t['section'], t['task'], 'verified safe buy, 5 min, spends nothing exclusive', [], t['src'])
    # Lab: one line per card, the separate checks as sub-lines (Zack 2026-11-29: "merge them if it helps")
    lab = [x for x in L if x['src'].startswith('syscheck:lab') or re.match(r'lab\b', x['text'], re.I)]
    if len(lab) > 1:
        subs = []
        for x in lab: subs += [re.sub(r'^lab:?\s*', '', x['text'], flags=re.I).capitalize()] + [f"  {s}" for s in x['subs']]
        L = [x for x in L if x not in lab] + [{**lab[0], 'text': f"Lab: {len(lab)} checks", 'why': WHY['W4 Lab + Breeding + Cooking'],
                                              'subs': subs, 'src': ' + '.join(x['src'] for x in lab)}]
    # dedupe identical text, sort by in-game order (stable inside a section)
    seen, out = set(), []
    for x in sorted(L, key=lambda x: x['rank']):
        k = x['text'].lower()[:80]
        if k in seen: continue
        seen.add(k); out.append(x)
    for i, x in enumerate(out, 1): x['id'] = f"{NICK[name]}.{i:02d}"
    return out


def park(name):
    """AFK park from afk.py candidates: first live, non-active row. Never a standing plan (plans.yaml retired 2026-11-29)."""
    import afk as A
    rows, _, _, _ = A.pick(name)
    rows = [r for r in rows if not ACTIVE.search(f"{r.get('where', '')} {r.get('why', '')}") and r.get('tier') != 'plan']
    if not rows: return {'text': 'Park: no live AFK pick (hole, flag it)', 'why': '', 'src': 'afk.py'}
    r = rows[0]
    loc = r.get('where') or ' / '.join(x for x in (r.get('world'), r.get('map'), r.get('mob')) if x)
    fin = r.get('fin', ('',))[0]
    why = re.sub(r'^main goal (\w+) \(.*?\)\)\. Unlocks: [^.]*\.?\s*', r'main goal is \1. ', clean(r.get('why', '')))
    why = re.sub(r'\d{1,3}(?:,\d{3}){3,}', lambda m: S_short(m.group(0)), why)[:220]
    return {'text': f"Park AFK: {clean(loc)}", 'why': why + (f". Until: {clean(fin)}" if fin and 'GAP' not in fin else ''),
            'src': f"afk.py:{r.get('tier')}"}


def S_short(n):
    n = float(str(n).replace(',', ''))
    for d, u in ((1e15, 'Q'), (1e12, 'T'), (1e9, 'B'), (1e6, 'M')):
        if n >= d: return f"{n / d:.3g}{u}"
    return f"{n:,.0f}"


def card(name):
    goal = [clean(p['do']) + (f" ({clean(p['why'])})" if p.get('why') else '') for p in next(c for c in C['chars'] if c['name'] == name).get('part') or []]
    return {'name': name, 'nick': NICK[name], 'goal': goal, 'lines': lines_for(name), 'park': park(name)}


def md(cd):
    out = [f"## {cd['nick']} ({cd['name']})"] + [f"Goal: {g}" for g in cd['goal']]
    sec = None
    for x in cd['lines']:
        if x['sec'] != sec: sec = x['sec']; out.append(f"\n**{sec}**")
        out.append(f"- [ ] {x['text']}" + (f" _(why: {x['why']})_" if x['why'] else '') + f"  `{x['id']}`")
        out += [f"    - {s}" for s in x['subs'][:14]]
    p = cd['park']; out += (['', f"**{p['text']}**" + (f" _(why: {p['why']})_" if p['why'] else '') + f"  `{cd['nick']}.park`"] if p['text'] else [])
    return out


def save_age():
    import data as D
    return D.load().age_hours


if __name__ == '__main__':
    want = {v.lower(): k for k, v in NICK.items()}
    names = [want[a.lower()] for a in sys.argv[1:]] or list(NICK)
    cards = [card(n) for n in names]
    import scope as SCP   # Phase 3: GLOBAL vs CHARACTER split + Q&A brief (Zack 2026-12-02)
    gcard, cards = SCP.split(cards)
    if not sys.argv[1:]:
        (ROOT / 'plans' / 'brief.md').write_text(SCP.brief(SAVE, save_age(), gcard, cards))
        cards = [gcard] + cards
    head = [f"# Checklist cards, save {SAVE} ({save_age():.1f} h old at build)", '']
    text = '\n'.join(head + sum((md(c) + [''] for c in cards), [])) + '\n'
    if sys.argv[1:]:
        (ROOT / 'plans' / f"checklist_sample_{'_'.join(sys.argv[1:])}.md").write_text(text); print(text)
    else:
        json.dump({'save': SAVE, 'cards': cards}, open(ROOT / 'plans' / 'checklist.json', 'w'), indent=1)
        (ROOT / 'plans' / f'checklist_{SAVE}.md').write_text(text); print('wrote', f'plans/checklist_{SAVE}.md')


# ---- phone page (step C, 2026-11-29): one page, all 11 cards, published by zack-pull to idleon-brother.pages.dev/cards.html ----
COGJS = '<div id="cogs" class="park" data-save="SAVEID" data-bar="BARPCT"><b>Cog plan: checking...</b></div><script>(async()=>{const AG=(s,l)=>{if(s===l)return"";const p=x=>Date.UTC(+x.slice(0,4),+x.slice(4,6)-1,+x.slice(6,8),+x.slice(9,11),+x.slice(11,13)),h=(p(l)-p(s))/36e5;return", save "+s+", "+(h>=48?Math.round(h/24)+"d":Math.round(h)+"h")+" older than latest"};const el=document.getElementById(\'cogs\'),mk=(t,x,c)=>{const n=document.createElement(t);if(x!=null)n.textContent=x;if(c)c.appendChild(n);return n};\ntry{const j=await (await fetch(\'https://raw.githubusercontent.com/zgari0994-glitch/idleon-manager/main/results/corgan/cogs.json?t=\'+Date.now(),{cache:\'no-store\'})).json();\nif(!j.snapshot)throw 0;el.textContent=\'\';mk(\'b\',\'Cog board (corgan \'+j.corgan_commit.slice(0,7)+(j.corgan_fallback?\', fallback\':\'\')+\', worth-it bar \'+el.dataset.bar+\'% per goal)\'+AG(j.snapshot,el.dataset.save),el);const B=+el.dataset.bar;\nfor(const[g,r]of Object.entries(j.goals)){const c=r.change_pct,G=g===\'weighted\'?(r.score-1)*100:(c[g]||0);if(G<B){mk(\'div\',g+\': fine, no changes (best plan +\'+G.toFixed(2)+\'% is under the bar)\',el);continue}const d=mk(\'details\',null,el);mk(\'summary\',g+\': +\'+G.toFixed(2)+\'% | build \'+c.build+\'%, con exp \'+c.conexp+\'%, flaggy \'+c.flaggy+\'%, \'+r.moves.length+\' moves\',d);const u=mk(\'ul\',null,d);[...r.moves,...(r.tiny_moves||[])].forEach(m=>mk(\'li\',m,u))}}\ncatch(e){el.innerHTML=\'<b>Cog plan: pending</b><i>no results yet.</i>\'}})()</script>'
# Research block (Thread 11): corgan research.json raw (24h, insight LA on, obs off, tournament off); only the worth-it guard
RESEARCHJS = r"""<div id="research" class="park" data-save="SAVEID" data-bar="BARPCT"><b>Research plan: checking...</b></div><script>(async()=>{const AG=(s,l)=>{if(s===l)return"";const p=x=>Date.UTC(+x.slice(0,4),+x.slice(4,6)-1,+x.slice(6,8),+x.slice(9,11),+x.slice(11,13)),h=(p(l)-p(s))/36e5;return", save "+s+", "+(h>=48?Math.round(h/24)+"d":Math.round(h)+"h")+" older than latest"};const el=document.getElementById('research'),N=x=>{for(const[d,s]of[[1e12,'T'],[1e9,'B'],[1e6,'M'],[1e3,'K']])if(Math.abs(x)>=d)return(x/d).toFixed(2)+s;return x.toFixed(0)},L=[];
try{const j=await (await fetch('https://raw.githubusercontent.com/zgari0994-glitch/idleon-manager/main/results/corgan/research.json?t='+Date.now(),{cache:'no-store'})).json(),bar=+el.dataset.bar;
if(!j.snapshot)L.push('Research plan: pending (no results yet)');
else if(j.unlocked===false)L.push('Research: not unlocked');else if(j.error)L.push('Research plan: corgan error on this save');
else{const g=j.gain_pct,gs=j.grid_steps||[],lm=j.lens_moves||[],sm=j.shape_moves||[];L.push('Research (corgan '+j.corgan_commit.slice(0,7)+', 24h, tournament off'+AG(j.snapshot,el.dataset.save)+'): lv '+j.research_level+', '+N(j.exp_hr_now)+'/hr now');
if(g==null)L.push('no result from corgan');else if(g<bar&&!gs.length)L.push('Research: fine, no changes (best '+(g>=0?'+':'')+g+'% EXP/hr, under the '+bar+'% bar)');
else{L.push('corgan '+N(j.exp_hr_opt)+'/hr ('+(g>=0?'+':'')+g+'%), lv '+j.final_level_24h+' after 24h');gs.forEach(s=>L.push('grid: '+(typeof s==='string'?s:JSON.stringify(s))));
lm.forEach(m=>L.push(m.lens+': obs '+m.from_obs+' -> obs '+m.to_obs));sm.forEach(m=>L.push('shape '+m.shape+': '+(m.from?'('+Math.round(m.from.x)+','+Math.round(m.from.y)+') -> ':'place at ')+'('+Math.round(m.to.x)+','+Math.round(m.to.y)+') rot '+(m.to.rot||0)))}}}
catch(e){L.push('Research plan: pending (no results yet)')}el.textContent='';L.forEach((t,i)=>{const n=document.createElement(i?'div':'b');n.textContent=t;el.appendChild(n)})})()</script>"""

# Coral Kid block (Thread 16): corgan coralkid.json raw (private runner), save-matched else pending. Same text as tools/coralkidplan.py
CORALJS = r"""<div id="coral" class="park" data-save="SAVEID"><b>Coral Kid plan: checking...</b></div><script>(async()=>{const AG=(s,l)=>{if(s===l)return"";const p=x=>Date.UTC(+x.slice(0,4),+x.slice(4,6)-1,+x.slice(6,8),+x.slice(9,11),+x.slice(11,13)),h=(p(l)-p(s))/36e5;return", save "+s+", "+(h>=48?Math.round(h/24)+"d":Math.round(h)+"h")+" older than latest"};const el=document.getElementById('coral'),N=x=>{if(x==null)return'n/a';for(const[d,s]of[[1e12,'T'],[1e9,'B'],[1e6,'M'],[1e3,'K']])if(Math.abs(x)>=d)return(x/d).toFixed(2)+s;return+x.toPrecision(4)+''},L=[];
const NM=NAMESJSON;const G=u=>{const ip=u.if_parked||{},p=[];if(ip.error)return', gain n/a';const bp=ip.best_points||{},be=ip.best_exp||{};if(bp.points_gain_hr>0)p.push('+'+N(bp.points_gain_hr)+' pts/hr ('+bp.points_gain_pct+'%) on '+bp.name);if(be.exp_gain_hr>0)p.push('+'+N(be.exp_gain_hr)+' div EXP/hr ('+be.exp_gain_pct+'%) on '+be.name);if(u.class_factor_gain_pct)p.push('class EXP +'+u.class_factor_gain_pct+'% account');return p.length?', '+p.join('; '):', no rate gain measured'};
try{const j=await (await fetch('https://raw.githubusercontent.com/zgari0994-glitch/idleon-manager/main/results/corgan/coralkid.json?t='+Date.now(),{cache:'no-store'})).json();
if(!j.snapshot)L.push('Coral Kid plan: pending (no results yet)');else if(j.error)L.push('Coral Kid plan: corgan error on this save ('+j.error+')');else if(j.unlocked===false)L.push('Coral Kid: not unlocked');
else{const pr=j.parked_rates||[],tot=pr.reduce((a,c)=>a+(c.points_hr||0),0),b=pr.reduce((a,c)=>(c.points_hr||0)>(a?a.points_hr||0:-1)?c:a,null);
L.push('Coral Kid (corgan '+j.corgan_commit.slice(0,7)+(j.corgan_fallback?', fallback':'')+AG(j.snapshot,el.dataset.save)+'): '+N(j.points)+' div points banked, '+j.spirals_now+' spirals, God Rank '+j.rank);
L.push('Divinity points now (claim-time): '+N(j.claim_point_rate_hr)+'/hr'+(b?'; if parked: '+N(tot)+'/hr total, best '+b.name+' '+N(b.points_hr)+'/hr':''));
const ru=j.rank_up,re=(j.offering_plan||{}).rankEstimate||{};if(ru)L.push('Rank '+j.rank+' -> '+(j.rank+1)+': expected spend '+N(re.expectedSpend)+' (~'+(re.expectedAttempts||0).toFixed(1)+' tries)'+(ru.safe?', safe now':', not affordable now'));
L.push('Upgrades (cost, effect now -> next; gain = if that char were parked at Divinity):');
(j.upgrades||[]).forEach(u=>{if(!u.unlocked)return;const sp=u.currency==='spirals';if(sp&&!u.affordable)return;L.push('- '+(NM[u.index]||u.name)+' lv '+u.level+': '+N(u.cost)+(sp?' spirals':' pts')+', '+N(u.effect_before)+' -> '+N(u.effect_after)+G(u)+(u.safe?' SAFE':'')+(sp?' (needs a transmute: spends all banked points)':''))});
if(j.if_parked_error)L.push('If-parked gains unavailable: '+j.if_parked_error)}}
catch(e){L.push('Coral Kid plan: pending (no results yet)')}el.textContent='';L.forEach((t,i)=>{const n=document.createElement(i?'div':'b');n.textContent=t;el.appendChild(n)})})()</script>"""

# Jelly block (Thread 8): corgan jelly.json raw, objectives as he ships them (plan clear, layout dps); only the layout worth-it guard
JELLYJS = r"""<div id="jelly" class="park" data-save="SAVEID" data-bar="BARPCT"><b>Jelly plan: checking...</b></div><script>(async()=>{const AG=(s,l)=>{if(s===l)return"";const p=x=>Date.UTC(+x.slice(0,4),+x.slice(4,6)-1,+x.slice(6,8),+x.slice(9,11),+x.slice(11,13)),h=(p(l)-p(s))/36e5;return", save "+s+", "+(h>=48?Math.round(h/24)+"d":Math.round(h)+"h")+" older than latest"};const el=document.getElementById('jelly'),mk=(t,x,c)=>{const n=document.createElement(t);if(x!=null)n.textContent=x;if(c)c.appendChild(n);return n},N=x=>{for(const[d,s]of[[1e12,'T'],[1e9,'B'],[1e6,'M'],[1e3,'K']])if(Math.abs(x)>=d)return(x/d).toFixed(2)+s;return x.toFixed(0)};
try{const j=await (await fetch('https://raw.githubusercontent.com/zgari0994-glitch/idleon-manager/main/results/corgan/jelly.json?t='+Date.now(),{cache:'no-store'})).json();
if(!j.snapshot)throw 0;el.textContent='';if(j.unlocked===false){mk('b','Jelly: not unlocked',el);return}
const p=j.plan,L=j.layout_plan,B=+el.dataset.bar,g=L.gain_pct;
mk('b','Jelly Operator (corgan '+j.corgan_commit.slice(0,7)+(j.corgan_fallback?', fallback':'')+AG(j.snapshot,el.dataset.save)+')',el);
mk('div','Boss '+j.boss+': corgan projected clear '+(p.projectedClearDays==null?'n/a':p.projectedClearDays.toFixed(1)+' days')+(p.locked?' (locked since save '+p.made_for_snapshot+')':''),el);
if(g==null)mk('div','Jelly layout: no layout result from corgan',el);else if(g<B)mk('div','Jelly layout: fine, no changes',el);else{const d=mk('details',null,el);mk('summary','Jelly layout: +'+g+'% dps, '+L.moves.length+' moves',d);const u=mk('ul',null,d);L.moves.forEach(m=>mk('li',typeof m==='string'?m:JSON.stringify(m),u))}
mk('div',"Today's next steps (corgan's order; bloodcells now "+N(j.progress.bloodcells)+'):',el);const u=mk('ul',null,el);const st=j.next_steps||[];if(!st.length)mk('li','(none from corgan; stopReason '+p.stopReason+')',u);st.forEach(s=>mk('li',s.step+'. '+s.name+': '+N(s.cost),u))}
catch(e){el.innerHTML='<b>Jelly plan: pending</b><i>no results yet.</i>'}})()</script>"""

def html(cards):
    import html as H, datetime as dt
    e = lambda s: H.escape(str(s or ''))
    meta = json.load(open(ROOT / 'snapshots' / SAVE / 'meta.json'))
    saved = meta['game_save_utc']
    built = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    body = []
    for cd in cards:
        rows, sec = [], None
        for x in cd['lines']:
            if x['sec'] != sec:
                sec = x['sec']; rows.append(f'<h3>{e(sec)}</h3>')
            subs = ''.join(f'<li>{e(s)}</li>' for s in x['subs'][:14])
            rows.append(f'<label class="ln" data-id="{e(x["id"])}"><input type="checkbox"><span><b>{e(x["text"])}</b>'
                        + (f'<i>why: {e(x["why"])}</i>' if x['why'] else '') + (f'<ul>{subs}</ul>' if subs else '')
                        + f'<small>{e(x["id"])}</small></span></label>')
        p = cd['park']
        rows.append(f'<div class="park"><b>{e(p["text"])}</b>' + (f'<i>why: {e(p["why"])}</i>' if p['why'] else '')
                    + f'<small>{e(cd["nick"])}.park</small></div>')
        goal = ''.join(f'<p class="goal">Goal: {e(g)}</p>' for g in cd['goal'])
        body.append(f'<details id="{e(cd["nick"])}"><summary>{e(cd["nick"])} <span class="cnt" data-n="{len(cd["lines"])}">'
                    f'{len(cd["lines"])}</span></summary>{goal}{"".join(rows)}</details>')
    from cogbar import WORTH_IT_PCT as _cogbar
    cogdiv = COGJS.replace('SAVEID', e(SAVE)).replace('BARPCT', str(_cogbar)) + JELLYJS.replace('SAVEID', e(SAVE)).replace('BARPCT', str(_cogbar)) + RESEARCHJS.replace('SAVEID', e(SAVE)).replace('BARPCT', str(_cogbar)) + CORALJS.replace('SAVEID', e(SAVE)).replace('NAMESJSON', json.dumps({str(k): v for k, v in _CK.save_names().items()}))   # corgan cog board, every goal raw (no pick), filled client-side only when it matches this save
    nav = ''.join(f'<a href="#{e(c["nick"])}">{e(c["nick"])}</a>' for c in cards)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>IdleOn cards</title><link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="IdleOn"><meta name="theme-color" content="#141018"><style>
:root{{color-scheme:light dark;--bg:#fff;--fg:#1b1b1b;--mut:#6b6b6b;--line:#e3e3e3;--acc:#2f6fdb;--warn:#b5361b}}
@media(prefers-color-scheme:dark){{:root{{--bg:#141414;--fg:#ececec;--mut:#9a9a9a;--line:#2c2c2c;--acc:#7aa7ff;--warn:#ff8a6b}}}}
body{{margin:0;font:16px/1.4 system-ui,sans-serif;background:var(--bg);color:var(--fg)}}
header{{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 12px;z-index:2}}
#age{{font-weight:600}} #age.old{{color:var(--warn)}} nav{{display:flex;gap:6px;overflow-x:auto;margin-top:6px}}
nav a{{color:var(--acc);text-decoration:none;font-size:14px;padding:2px 6px;border:1px solid var(--line);border-radius:6px;white-space:nowrap}}
main{{padding:0 12px 40px}} details{{border-bottom:1px solid var(--line)}} summary{{font-size:20px;font-weight:700;padding:12px 0;cursor:pointer}}
.cnt{{font-size:13px;color:var(--mut);font-weight:400}} h3{{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);margin:14px 0 4px}}
.ln{{display:flex;gap:10px;padding:7px 0;align-items:flex-start}} .ln input{{width:20px;height:20px;margin-top:2px;flex:none}}
.ln span,.park{{display:flex;flex-direction:column}} i{{color:var(--mut);font-size:14px}} small{{color:var(--mut);font-size:11px}}
ul{{margin:4px 0 0;padding-left:18px;font-size:14px}} .ln.done{{display:none}} .goal{{margin:4px 0;font-size:14px}}
.park{{margin:12px 0 16px;padding:10px;border:1px solid var(--line);border-radius:8px}} button{{font:inherit;font-size:13px;margin-left:8px}}
.tabs{{position:fixed;left:0;right:0;bottom:0;display:flex;background:#141018;border-top:1px solid #3a3242;padding-bottom:env(safe-area-inset-bottom);z-index:9}}
.tabs a{{flex:1;text-align:center;padding:12px 0;color:#bbb;text-decoration:none;font:600 15px system-ui,sans-serif}}.tabs a.on{{color:#c9a227}}
body{{padding-bottom:70px}}
#bld{{display:none;margin-top:6px;padding:8px;border-radius:8px;background:#c9a22722;color:var(--fg);font-size:14px}}
</style></head><body><header><div><span id="age">Save {e(saved[:16].replace("T", " "))} UTC</span>
<button id="reset">Unhide ticked</button></div><div id="bld"></div><nav>{nav}</nav></header><main>{cogdiv}{"".join(body)}</main><nav class="tabs"><a href="/zack.html">Upload</a><a href="/cards.html" class=on>Cards</a></nav>
<script>
const SAVE="{e(SAVE)}", SAVED=new Date("{e(saved)}"), BUILT="{built}";
function age(){{const h=(Date.now()-SAVED)/36e5,el=document.getElementById('age');
 el.textContent='Save is '+(h<1?Math.round(h*60)+' min':h.toFixed(1)+' h')+' old ('+SAVED.toLocaleString([], {{weekday:'short',hour:'numeric',minute:'2-digit'}})+')';
 el.className=h>12?'old':''}}
age(); setInterval(age,60000);
let done={{}}; try{{done=JSON.parse(localStorage.getItem('ck_'+SAVE)||'{{}}')}}catch(e){{}}
function save(){{try{{localStorage.setItem('ck_'+SAVE,JSON.stringify(done))}}catch(e){{}}}}
function counts(){{document.querySelectorAll('details').forEach(d=>{{const c=d.querySelector('.cnt');
 const left=d.querySelectorAll('.ln:not(.done)').length; c.textContent=left?left+' left':'all done'}})}}
document.querySelectorAll('.ln').forEach(l=>{{const id=l.dataset.id,b=l.querySelector('input');
 if(done[id]){{l.classList.add('done');b.checked=true}}
 b.addEventListener('change',()=>{{done[id]=b.checked;if(b.checked)setTimeout(()=>{{l.classList.add('done');counts()}},350);save();counts()}})}});
document.getElementById('reset').onclick=()=>{{done={{}};save();document.querySelectorAll('.ln').forEach(l=>{{l.classList.remove('done');l.querySelector('input').checked=false}});counts()}};
counts();
// live build status after an upload (upload page stores the upload time in 'zup')
let up=null; try{{up=localStorage.getItem('zup')}}catch(e){{}}
if(up && new Date(up)>new Date(BUILT)){{const b=document.getElementById('bld'),t0=new Date(up);b.style.display='block';
 const tick=async()=>{{const m=Math.floor((Date.now()-t0)/6e4),s=Math.floor((Date.now()-t0)/1e3)%60;
  if(m>=12){{b.innerHTML='Still not built after 12 min. <a href="https://github.com/zgari0994-glitch/idleon-manager/actions/workflows/zack-pull.yml">Check the run</a>';return}}
  b.textContent='Building your new cards... '+m+':'+String(s).padStart(2,'0')+' (usually about 3 min). These are the old ones.';
  try{{const r=await fetch('/cards.html?t='+Date.now(),{{cache:'no-store'}}),x=(await r.text()).match(/BUILT="([^"]+)"/);
   if(x&&new Date(x[1])>t0){{location.replace('/cards.html?t='+Date.now());return}}}}catch(e){{}}
  setTimeout(tick,10000)}};tick()}}
</script><!-- built {built} --></body></html>
'''


if __name__ == '__main__' and not sys.argv[1:]:
    (ROOT / 'plans' / 'checklist.html').write_text(html(json.load(open(ROOT / 'plans' / 'checklist.json'))['cards']))
    print('wrote plans/checklist.html')
