// Cloudflare Pages Function: POST /live-zack (Live pull button on /zack.html, Phase 2)
// Checks the passcode, then commits inbox/zack/live-request.txt with message "zack live request".
// That push triggers zack-pull, which reads the cloud save directly (tools/fetch_live.py) instead of the pasted one.
// Same UPLOAD_GH_TOKEN (Contents write) as the upload pages, so no new token permissions.
const REPO = 'zgari0994-glitch/idleon-manager';
const PATH = 'inbox/zack/live-request.txt';
const PASS_SHA256 = 'ca4f5a70956bf03d02efdbb39026bf73690403de471d04ab47888fb19b612412';

async function sha256(s) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('');
}

export async function onRequestPost({ request, env }) {
  let body;
  try { body = await request.json(); } catch { return new Response('bad request', { status: 400 }); }
  if (typeof body.passcode !== 'string' || (await sha256(body.passcode)) !== PASS_SHA256) return new Response('wrong passcode', { status: 403 });
  // T97 queue 57: zack.html tick-boxes -> systems= line; zack-pull forwards it to the runner (due.py forces those)
  const sys = typeof body.systems === 'string' ? body.systems.toLowerCase().replace(/[^a-z,]/g, '').slice(0, 400) : '';
  const api = `https://api.github.com/repos/${REPO}/contents/${PATH}`;
  const h = { authorization: `Bearer ${env.UPLOAD_GH_TOKEN}`, accept: 'application/vnd.github+json', 'user-agent': 'idleon-zack-live' };
  const cur = await fetch(api, { headers: h });
  const sha = cur.ok ? (await cur.json()).sha : undefined;
  const put = await fetch(api, { method: 'PUT', headers: { ...h, 'content-type': 'application/json' },
    body: JSON.stringify({ message: 'zack live request', content: btoa(new Date().toISOString() + '\n' + (sys ? 'systems=' + sys + '\n' : '')), ...(sha ? { sha } : {}) }) });
  if (!put.ok) return new Response('GitHub said ' + put.status, { status: 502 });
  return new Response('ok');
}
