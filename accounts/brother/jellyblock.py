"""Thread 9: jelly block (Thread 11: + research block, same rules, tools/researchplan.text) on brother's dashboard, always shown. Same rules as Zack's card (tools/jellyplan.text):
matches accounts/brother/snapshots/LATEST or says pending; 'Jelly: not unlocked' while locked. Re-injected on every brother build,
including when only the runner's results changed (brother.yml path trigger), so it never waits for a new save."""
import html, pathlib, re, sys
B = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(B.parents[1] / 'tools'))
from jellyplan import text
from researchplan import text as rtext
f = B / 'dashboard' / 'index.html'
h = re.sub(r'<section id=(jelly|research)>.*?</section>', '', f.read_text(), flags=re.S)
blk = f'<section id=research><h2>Research</h2><pre style="white-space:pre-wrap">{html.escape(rtext(B))}</pre></section>' + f'<section id=jelly><h2>Jelly</h2><pre style="white-space:pre-wrap">{html.escape(text(B))}</pre></section>'
h = h.replace('</h1>', '</h1>' + blk, 1) if '</h1>' in h else h.replace('<body>', '<body>' + blk, 1)
f.write_text(h); print('jelly block:', text(B).splitlines()[0]); print('research block:', rtext(B).splitlines()[0])
