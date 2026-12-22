#!/usr/bin/env python3
"""One-time Google login for the live pull (Phase 2). Runs inside the idleon-login Action, never locally.

Flow copied from Idleon Toolbox (services/auth/google.js + firebase/index.js):
  Google device code (Toolbox's public OAuth client) -> Google id_token
  -> Firebase signInWithIdp on project "idlemmo" -> Firebase refresh token + uid.
Then a read-only test of _data/{uid}, _vars/_vars, _uid/{uid}. Prints sizes and update time only:
the repo is public, so no save data and no tokens ever reach the log.
Writes the refresh token + uid to $GITHUB_ENV-free temp files for the next step (gh secret set).
"""
import json, os, subprocess, sys, time, urllib.parse, urllib.request, urllib.error

API_KEY = 'AIzaSyAU62kOE6xhSrFqoXQPv6_WHxYilmoUxDk'          # Toolbox firebase/config.js (public web key)
CLIENT_ID = '267901585099-u6fjd75v6k9gefq7bcokcndv99riir5j'   # Toolbox services/auth/google.js
CLIENT_SECRET = 'HzoZF-UKUNfFwBuz4vafwsaR'                    # same file (device-flow clients ship it publicly)
FS = 'https://firestore.googleapis.com/v1/projects/idlemmo/databases/(default)/documents'
RTDB = 'https://idlemmo.firebaseio.com'


def post(url, data, form=True):
    body = urllib.parse.urlencode(data).encode() if form else json.dumps(data).encode()
    ct = 'application/x-www-form-urlencoded' if form else 'application/json'
    req = urllib.request.Request(url, body, {'Content-Type': ct})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b'{}') | {'_http': e.code}


def get(url, token=None):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {token}'} if token else {})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def mask(v):
    print(f'::add-mask::{v}', flush=True)


def main():
    dc = post('https://oauth2.googleapis.com/device/code', {'client_id': CLIENT_ID, 'scope': 'email profile'})
    if 'user_code' not in dc:
        sys.exit(f'device code request failed: {dc}')
    url = dc.get('verification_url') or dc.get('verification_uri')
    msg = f'ON YOUR PHONE: open {url} and enter code {dc["user_code"]} (expires in {dc["expires_in"]//60} min)'
    print(f'::notice title=Google login::{msg}', flush=True)
    with open(os.environ.get('GITHUB_STEP_SUMMARY', '/dev/null'), 'a') as f:
        f.write(f'## {msg}\n')

    # T277: phones don't show the live log, so also post the code as a commit status that Claude can read and pass on in chat
    if os.environ.get('GH_TOKEN'):
        subprocess.run(['gh', 'api', f"repos/{os.environ['GITHUB_REPOSITORY']}/statuses/{os.environ['GITHUB_SHA']}", '-f', 'state=pending',
                        '-f', 'context=idleon-login', '-f', f'description={dc["user_code"]} at {url}'], stdout=subprocess.DEVNULL)

    interval, deadline = dc.get('interval', 5), time.time() + dc['expires_in']
    while time.time() < deadline:
        time.sleep(interval)
        t = post('https://oauth2.googleapis.com/token', {
            'client_id': CLIENT_ID, 'client_secret': CLIENT_SECRET, 'device_code': dc['device_code'],
            'grant_type': 'urn:ietf:params:oauth:grant-type:device_code'})
        if 'id_token' in t:
            break
        if t.get('error') == 'slow_down':
            interval += 5
        elif t.get('error') != 'authorization_pending':
            sys.exit(f'google token error: {t.get("error")} {t.get("error_description", "")}')
    else:
        sys.exit('timed out waiting for the code to be entered')
    print('google: signed in', flush=True)

    # Firebase accepts the Google id_token? (TEST 1)
    fb = post(f'https://identitytoolkit.googleapis.com/v1/accounts:signInWithIdp?key={API_KEY}', {
        'postBody': urllib.parse.urlencode({'id_token': t['id_token'], 'providerId': 'google.com'}),
        'requestUri': 'http://localhost', 'returnSecureToken': True, 'returnIdpCredential': True}, form=False)
    if 'refreshToken' not in fb:
        sys.exit(f'FIREBASE REJECTED: {fb.get("error", fb)}')
    for v in (fb['refreshToken'], fb['idToken'], fb['localId']):
        mask(v)
    uid, idt = fb['localId'], fb['idToken']
    print('firebase: accepted. new account?', fb.get('isNewUser', False), flush=True)
    if fb.get('isNewUser'):
        print('::warning::Firebase says NEW user: this Google account has no IdleOn save. Wrong Google account?')

    # read-only test (TEST 2)
    ok = True
    s, b = get(f'{FS}/_data/{uid}', idt)
    if s == 200:
        d = json.loads(b)
        print(f'_data: OK, {len(d.get("fields", {}))} fields, {len(b)} bytes, updateTime {d.get("updateTime")}')
    else:
        ok = False; print(f'::error::_data read failed HTTP {s}')
    s, b = get(f'{FS}/_vars/_vars', idt)
    if s == 200:
        print(f'_vars: OK, {len(json.loads(b).get("fields", {}))} fields')
    else:
        ok = False; print(f'::error::_vars read failed HTTP {s}')
    s, b = get(f'{RTDB}/_uid/{uid}.json?auth={idt}')
    if s == 200:
        n = json.loads(b)
        print(f'_uid: OK, {len(n) if isinstance(n, (list, dict)) else 0} names')
    else:
        ok = False; print(f'::error::_uid read failed HTTP {s}')

    open('/tmp/rt', 'w').write(fb['refreshToken'])
    open('/tmp/uid', 'w').write(uid)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
