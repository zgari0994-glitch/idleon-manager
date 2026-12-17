// Buy-order plans for the approved spec (T200 sections 19, 24, 32, 41). Our code on Toolbox's own functions, run inside tb_parse.
// Every list is a walk: score each open upgrade +1, buy the best one, repeat. Baselines are checked against the parsed save; a mismatch throws.
import { getOptimizedGrimoireUpgrades } from '@parsers/class-specific/grimoire';
import { getOptimizedUpgrades as getOptimizedCompass } from '@parsers/class-specific/compass';
import { getOptimizedTesseractUpgrades } from '@parsers/class-specific/tesseract';
import { getSushiStation } from '@parsers/world-7/sushiStation';
import { getSummoning } from '@parsers/world-6/summoning';
import { getBitsMulti } from '@parsers/world-5/gaming';

const safe = (fn) => { try { return fn(); } catch (e) { return { error: String(e?.stack || e).slice(0, 300) }; } };
const same = (a, b, what) => { if (!(Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(b)))) throw new Error(`${what}: baseline ${a} is not the save's ${b}`); };
// consecutive or not, the same upgrade is one row: order = first time the walk picks it
const collapse = (steps) => { const m = new Map();
  for (const s of steps) { const r = m.get(s.name); if (r) { r.to = s.to; r.cost += s.cost; r.gain += s.gain; } else m.set(s.name, { ...s }); }
  return [...m.values()]; };

const treeWalk = (fn, ch, account, cat) => {
  const steps = fn(ch, account, cat, 500, { onlyAffordable: true });
  const gain = (s) => { const c = s.statChanges; const v = Array.isArray(c) ? c.map((x) => x.percentChange ?? x.percent ?? 0) : []; return v.reduce((a, b) => a + (+b || 0), 0); };
  return steps.map((s) => ({ name: s.name, from: s.level - 1, to: s.level, cost: +s.cost || 0, gain: gain(s), res: s.boneType ?? s.x3 ?? 0 }));
};
// damage and the form's own currency share one wallet: merge both walks, always taking the best % gain per share of that colour held (equal weight = my read)
const mergeWalk = (fn, ch, account, cats, held) => {
  const at = new Map(); let total = 0;
  for (const cat of cats) for (const s of treeWalk(fn, ch, account, cat)) { const k = s.name + '|' + s.to, r = at.get(k) ?? { ...s, gain: 0, by: {} }; r.gain += s.gain; r.by[cat] = s.gain; at.set(k, r); }
  const q = {}; [...at.values()].sort((a, b) => a.to - b.to).forEach((s) => (q[s.name] ??= []).push(s));
  const left = [...held], picks = [], sum = {};
  for (;;) { let b = null;
    for (const L of Object.values(q)) { const s = L[0]; if (!s || s.cost > left[s.res]) continue; const e = s.gain / (s.cost / held[s.res]); if (!b || e > b.e) b = { s, e, L }; }
    if (!b) break; b.L.shift(); left[b.s.res] -= b.s.cost; picks.push(b.s); for (const [c, g] of Object.entries(b.s.by)) sum[c] = (sum[c] ?? 0) + Math.log1p(g / 100); }
  return { who: ch.name, steps: picks.length, total_pct: Object.fromEntries(Object.entries(sum).map(([c, v]) => [c, Math.expm1(v) * 100])), rows: collapse(picks.map(({ by, ...s }) => s)) };
};

const sushi = (account, characters, raw) => {
  const J = (k) => (typeof raw[k] === 'string' ? JSON.parse(raw[k]) : structuredClone(raw[k]));
  const data = { ...raw, Sushi: J('Sushi'), Spelunk: J('Spelunk') };
  const at = (S) => getSushiStation({ ...data, Sushi: S }, account);
  const base = at(data.Sushi); same(base.currency.currencyPerHR, account.sushiStation.currency.currencyPerHR, 'sushi bucks/hr');
  const lv = Math.max(...characters.map((c) => c?.skillsInfo?.research?.level ?? 0));
  const bump = (S, i) => { const s = structuredClone(S); s[2][i] = (+s[2][i] || 0) + 1; return s; };
  const open = (st) => st.upgrades.filter((u) => u.lvReq <= lv && u.level < u.maxLevel);
  // payback = hours until the extra bucks repay the price; the walk takes the shortest payback, stops past 48h (my read)
  let S = data.Sushi, st = base, bucks = base.currency.bucks; const steps = [];
  for (let n = 0; n < 400; n++) {
    let best = null; const now = st.currency.currencyPerHR;
    for (const u of open(st)) { const d = at(bump(S, u.upgradeIndex)).currency.currencyPerHR - now; if (d <= 1e-9 * now) continue; const pay = u.cost / d; if (!best || pay < best.pay) best = { u, d, pay }; }
    if (!best || best.pay > 48 || best.u.cost > bucks) { if (best) steps.next = { name: best.u.name, cost: best.u.cost, payback_hours: best.pay }; break; }
    bucks -= best.u.cost; steps.push({ name: best.u.name, from: best.u.level, to: best.u.level + 1, cost: best.u.cost, gain: best.d / now * 100 });
    S = bump(S, best.u.upgradeIndex); st = at(S);
  }
  const not = open(base).filter((u) => !(at(bump(data.Sushi, u.upgradeIndex)).currency.currencyPerHR > base.currency.currencyPerHR * (1 + 1e-9)));
  return { research_level: lv, bucks: base.currency.bucks, per_hour: base.currency.currencyPerHR, after_per_hour: st.currency.currencyPerHR, rows: collapse(steps), capped: steps.length >= 400, next: steps.next ?? null,
    no_direct_gain: not.map((u) => ({ name: u.name, level: u.level, cost: u.cost, affordable: u.cost <= base.currency.bucks })),
    research_locked: base.upgrades.filter((u) => u.lvReq > lv && u.level < u.maxLevel).map((u) => ({ name: u.name, need: u.lvReq, cost: u.cost, text: u.description })) };
};

const summoning = (account, characters, raw) => {
  const R = typeof raw.Summon === 'string' ? JSON.parse(raw.Summon) : structuredClone(raw.Summon);
  const at = (S) => getSummoning({ ...raw, Summon: JSON.stringify(S) }, account, raw.__chars ?? [], characters);
  const base = at(R); same(base.armyDamage, account.summoning.armyDamage, 'army damage'); same(base.armyHealth, account.summoning.armyHealth, 'army health');
  const flat = (s) => Object.values(s.upgrades).flat(), bump = (S, i) => { const s = structuredClone(S); s[0][i] = (+s[0][i] || 0) + 1; return s; };
  const lvlOf = (s) => Object.fromEntries(flat(s).map((u) => [u.originalIndex, u.level]));
  const score = (s, b) => (Math.log(s.armyDamage / b.armyDamage) + Math.log(s.armyHealth / b.armyHealth));
  const ess = [...R[2]].map(Number); let S = R, cur = base; const steps = [];
  // only upgrades that can move army damage or health at all
  const movers = flat(base).filter((u) => u.level < u.maxLvl && score(at(bump(R, u.originalIndex)), base) > 1e-12).map((u) => u.originalIndex);
  for (let n = 0; n < 400; n++) {
    let best = null; const L = lvlOf(cur);
    for (const u of flat(cur)) { if (!movers.includes(u.originalIndex) || u.level >= u.maxLvl || u.totalCost > ess[u.colour]) continue;
      if (u.idReq != null && u.idReq >= 0 && u.idReq !== u.originalIndex && !(L[u.idReq] > 0)) continue;
      const g = score(at(bump(S, u.originalIndex)), cur); if (g <= 0) continue; const e = g / (u.totalCost / ess[u.colour]); if (!best || e > best.e) best = { u, g, e }; }
    if (!best) break;
    ess[best.u.colour] -= best.u.totalCost; S = bump(S, best.u.originalIndex); cur = at(S);
    steps.push({ name: best.u.name, colour: best.u.colour, from: best.u.level, to: best.u.level + 1, cost: best.u.totalCost, gain: best.g * 100 });
  }
  return { damage: base.armyDamage, health: base.armyHealth, damage_after: cur.armyDamage, health_after: cur.armyHealth, steps: steps.length, capped: steps.length >= 400, rows: collapse(steps), movers: movers.length };
};

const gaming = (account, characters) => {
  const b = getBitsMulti(account, characters), g = account.gaming, base = typeof b === 'object' ? b.value : b;
  const sb = (g.superbitsUpgrades || []).filter((u) => !u.unlocked).map((u) => ({ name: u.name, cost: u.cost ?? u.x1 ?? null, description: u.description })).sort((x, y) => (x.cost ?? 1e300) - (y.cost ?? 1e300));
  return { bits_multi: base, breakdown: b?.breakdown ?? null, superbits_left: sb, bits: Number(g.bits) };
};

export const buildPlans = (account, characters, raw) => {
  const who = (re) => characters.find((c) => re.test(String(c?.class)));
  const zemo = who(/Death.?bringer/i), tac = who(/Wind.?walker/i), cat = who(/Arcane/i);
  const t = {}; const time = (k, f) => { const s = performance.now(); const r = safe(f); t[k] = Math.round(performance.now() - s) / 1000; return r; };
  const out = {
    grimoire: time('grimoire', () => mergeWalk(getOptimizedGrimoireUpgrades, zemo, account, ['damage', 'extraBones'], account.grimoire.bones)),
    compass: time('compass', () => mergeWalk(getOptimizedCompass, tac, account, ['damage', 'dust'], account.compass.dusts.map((d) => d.value))),
    tesseract: time('tesseract', () => mergeWalk(getOptimizedTesseractUpgrades, cat, account, ['damage', 'tachyons'], account.tesseract.tachyons.map((d) => d.value))),
    sushi: time('sushi', () => sushi(account, characters, raw)), summoning: time('summoning', () => summoning(account, characters, raw)), gaming: time('gaming', () => gaming(account, characters)) };
  return { ...out, seconds: t };
};
