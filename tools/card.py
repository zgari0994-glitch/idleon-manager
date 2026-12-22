"""One character's card from plans/brain.json, the same source and text as cards.html (queue 92, A: Zack T229).
Usage: python3 tools/card.py <nick>   (Zemo, Cat, ... or full name)   |   global   |   goal   |   all"""
import sys, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'model'))
import cards_new as C
NICK = {'zemo': 'Zemo', 'cat': 'Cat', 'ticles': 'Ticles', 'tastic': 'Tastic', 'bish': 'Bish', 'tacular': 'Tacular',
        'totle': 'Totle', 'matic': 'Matic', 'naut': 'Naut', 'topher': 'Topher', 'tachio': 'Tachio'}
FULL = {'autiszemo': 'zemo', 'autistocat': 'cat', 'autisticles': 'ticles', 'autistastic': 'tastic', 'autistabish': 'bish',
        'autistacular': 'tacular', 'autistotle': 'totle', 'autistomatic': 'matic', 'autistronaut': 'naut',
        'autistopher': 'topher', 'autistachio': 'tachio'}
f = R / 'plans' / 'brain.json'
if not f.exists(): sys.exit('MISSING plans/brain.json: the last pull did not build the new cards. Tell Zack to re-run the pull.')
b = json.loads(f.read_text())
latest = (R / 'snapshots' / 'LATEST').read_text().strip() if (R / 'snapshots' / 'LATEST').exists() else '?'
q = (sys.argv[1] if len(sys.argv) > 1 else 'goal').strip().lower()
q = FULL.get(q, q)
mg = b.get('main_goal') or {}
print(f"save {b.get('snapshot')} (latest save {latest}{', CARDS OLDER THAN LATEST SAVE' if latest != b.get('snapshot') else ''})")
print(f"Main goal: {mg.get('section', 'none')} ({'reviewed' if mg.get('reviewed') else 'score ' + str(mg.get('score', '?'))}). {mg.get('why', '')}")
if b.get('failed'): print(f"Optimizers failed on save {b['failed']['save']}: {', '.join(b['failed']['systems'])}")
if b.get('adapter_errors'): print('Not on the cards (read error): ' + '; '.join(b['adapter_errors']))
import se_latest; print(se_latest.line())  # queue 103 (T254)
print()
if q in ('global', 'g'): print(C.global_text(b))
elif q == 'all': print('\n\n'.join([C.card_text(b, n) for n in C.ORDER] + [C.global_text(b)]))
elif q in NICK: print(C.card_text(b, NICK[q]))
elif q != 'goal': sys.exit(f'unknown name {q}; use a nickname: ' + ', '.join(NICK.values()))
