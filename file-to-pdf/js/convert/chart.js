// Redraws Office charts from the numbers saved inside the file.
import { s } from './util.js';
import { kid, kids, dig, at, num, colour, fillOf, lineOf, formatNumber } from './ooxml.js';
import { measure } from './fonts.js';

const KIND = { barChart: 'bar', bar3DChart: 'bar', lineChart: 'line', line3DChart: 'line', areaChart: 'area', area3DChart: 'area', pieChart: 'pie', pie3DChart: 'pie', ofPieChart: 'pie', doughnutChart: 'pie', scatterChart: 'xy', bubbleChart: 'xy' };
export const fmt = (code, v) => {
  if (typeof v !== 'number' || v !== v) return String(v ?? '');
  return formatNumber(code || 'General', v);
};
const paras = t => kids(kid(t, 'rich') || t, 'p').map(p => kids(p, 'r').concat(kids(p, 'fld')).map(r => kid(r, 't')?.textContent || '').join('')).filter(Boolean).join(' ');
/** Read a list of points: numbers, or words when `text` is set. */
function points(e, text) {
  const c = e && (dig(e, 'numRef', 'numCache') || kid(e, 'numLit') || dig(e, 'strRef', 'strCache') || kid(e, 'strLit') || dig(e, 'multiLvlStrRef', 'multiLvlStrCache', 'lvl'));
  if (!c) return null;
  const isNum = /^num/.test(c.localName), code = kid(c, 'formatCode')?.textContent;
  let n = num(kid(c, 'ptCount') || kid(c.parentElement, 'ptCount'), 'val');
  const out = [];
  for (const p of kids(c, 'pt')) { const i = num(p, 'idx'), v = kid(p, 'v')?.textContent ?? ''; out[i] = text ? (isNum ? fmt(at(p, 'formatCode') || code, +v) : v) : parseFloat(v); n = Math.max(n, i + 1); }
  out.length = Math.min(n, 5000); out.code = code;
  return out;
}

/** Returns an SVG, or null when the chart type is not one we can draw. */
export function drawChart(root, W, H, env) {
  const chart = kid(root, 'chart'), plot = kid(chart, 'plotArea');
  const groups = plot ? [...plot.children].filter(c => /Chart$/.test(c.localName)) : [];
  if (!groups.length || groups.some(g => !KIND[g.localName])) return null;
  const acc = i => { const b = `rgb(0,0,0)`; const hex = env.theme.colours['accent' + (i % 6 + 1)] || '4472C4'; const k = Math.floor(i / 6) % 3, p = [0, 2, 4].map(j => parseInt(hex.slice(j, j + 2), 16)); const q = k === 1 ? p.map(v => v * .6) : k === 2 ? p.map(v => v + (255 - v) * .45) : p; return hex ? `rgb(${q.map(Math.round).join(', ')})` : b; };
  const defs = s('defs'), svg = s('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}`, 'font-family': 'Calibri' }, defs);
  const base = num(dig(root, 'txPr', 'p', 'pPr', 'defRPr'), 'sz', 1000) / 75;
  const ink = colour(kid(dig(root, 'txPr', 'p', 'pPr', 'defRPr'), 'solidFill'), env) || 'rgb(64, 64, 64)';
  const fam = 'Carlito', wide = (t, z, b) => measure(t, z, fam, b);
  const txt = (t, x, y, z, a = 'start', o = {}) => svg.append(s('text', { x, y, 'font-size': z, 'text-anchor': a, fill: o.fill || ink, 'font-weight': o.b ? 700 : 400, transform: o.rot ? `rotate(${o.rot} ${x} ${y})` : null }, t));
  const paint = f => { if (!f) return null; if (f.defs) { defs.append(f.defs); return f.ref; } return f.css; };
  const bg = fillOf(kid(root, 'spPr'), env); if (bg) svg.append(s('rect', { x: 0, y: 0, width: W, height: H, fill: paint(bg) }));
  const bl = lineOf(dig(root, 'spPr', 'ln'), env); if (bl?.css) svg.append(s('rect', { x: .5, y: .5, width: W - 1, height: H - 1, fill: 'none', stroke: bl.css, 'stroke-width': bl.w || 1 }));

  // Collect every series first.
  let idx = 0;
  const G = groups.map(g => {
    const kind = KIND[g.localName], many = num(kid(g, 'varyColors'), 'val', 0);
    const gl = kid(g, 'dLbls'), show = (e, k) => { const q = kid(e, k); return q && at(q, 'val') !== '0'; };
    return {
      kind, tag: g.localName, dir: at(kid(g, 'barDir'), 'val') || 'col', grouping: at(kid(g, 'grouping'), 'val') || (kind === 'bar' ? 'clustered' : 'standard'),
      gap: num(kid(g, 'gapWidth'), 'val', 150) / 100, overlap: num(kid(g, 'overlap'), 'val', 0) / 100, hole: g.localName[0] === 'd' ? num(kid(g, 'holeSize'), 'val', 50) / 100 : 0,
      ax: kids(g, 'axId').map(a => at(a, 'val')), style: at(kid(g, 'scatterStyle'), 'val'),
      series: kids(g, 'ser').map(e => {
        const i = num(kid(e, 'idx'), 'val', idx++), sp = kid(e, 'spPr'), f = fillOf(sp, env), l = lineOf(kid(sp, 'ln'), env);
        const dl = kid(e, 'dLbls') || gl, mk = kid(e, 'marker'), ms = at(kid(mk, 'symbol'), 'val');
        const auto = acc(i), line = l === null ? null : { css: l?.css || (kind === 'line' || kind === 'xy' ? auto : null), w: l?.w || (kind === 'bar' || kind === 'pie' ? 1 : 2.6), dash: l?.dash };
        return {
          name: points(kid(e, 'tx'), true)?.join(' ') || kid(kid(e, 'tx'), 'v')?.textContent || 'Series ' + (i + 1),
          cats: points(kid(e, 'cat') || kid(e, 'xVal'), true), x: points(kid(e, 'xVal')), v: points(kid(e, 'val') || kid(e, 'yVal')) || [],
          fill: f === null ? 'none' : paint(f) || auto, flat: f?.css || auto, line, marker: kind === 'line' ? (ms ? ms !== 'none' : groups[0] && show(g, 'marker')) : kind === 'xy' ? ms !== 'none' : false, mfill: fillOf(kid(mk, 'spPr'), env)?.css || (l?.css || auto),
          points: Object.fromEntries(kids(e, 'dPt').map(p => [num(kid(p, 'idx'), 'val'), paint(fillOf(kid(p, 'spPr'), env))])), many, smooth: kid(e, 'smooth') && at(kid(e, 'smooth'), 'val') !== '0',
          lab: dl && { val: show(dl, 'showVal'), pct: show(dl, 'showPercent'), cat: show(dl, 'showCatName'), code: at(kid(dl, 'numFmt'), 'formatCode') },
        };
      }),
    };
  });
  const all = G.flatMap(g => g.series);
  if (!all.length || !all.some(q => q.v.length)) return null;

  let x0 = 10, y0 = 10, x1 = W - 12, y1 = H - 10;
  const te = kid(chart, 'title');
  if (te && at(kid(chart, 'autoTitleDeleted'), 'val') !== '1') {
    let t = paras(kid(te, 'tx')) || points(kid(te, 'tx'), true)?.join(' ');
    if (!t && all.length === 1) t = all[0].name;
    if (t) {
      const r = te.getElementsByTagNameNS('*', 'rPr')[0] || te.getElementsByTagNameNS('*', 'defRPr')[0];
      const z = Math.min(num(r, 'sz', base * 75 * 1.4) / 75, W / Math.max(1, wide(t, 1)) * .95);
      txt(t, W / 2, y0 + z * .9, z, 'middle', { b: r ? at(r, 'b') !== '0' : true, fill: colour(kid(r, 'solidFill'), env) });
      y0 += z * 1.45;
    }
  }
  const pie = G[0].kind === 'pie', lg = kid(chart, 'legend');
  if (lg) {
    const it = pie ? (all[0].cats || all[0].v.map((_, i) => String(i + 1))).map((n, i) => [n, all[0].points[i] || acc(i)]) : all.map(q => [q.name, q.line && G.find(g => g.series.includes(q)).kind !== 'bar' ? q.line.css || q.fill : q.fill]);
    const pos = at(kid(lg, 'legendPos'), 'val') || 'r', z = Math.min(base, H / 14), box = z * .62;
    const row = ([n, c], x, y) => { svg.append(s('rect', { x, y: y - box, width: box, height: box, fill: c })); txt(n, x + box + 5, y, z); };
    if (pos === 't' || pos === 'b') {
      const w = it.map(q => wide(q[0], z) + box + 20), rows = [[]]; let sum = 0;
      it.forEach((q, i) => { if (sum + w[i] > x1 - x0 && rows.at(-1).length) { rows.push([]); sum = 0; } rows.at(-1).push(i); sum += w[i]; });
      const h = rows.length * z * 1.4; let y = pos === 't' ? y0 + z : y1 - h + z;
      for (const r of rows) { let x = (W - r.reduce((a, i) => a + w[i], 0) + 16) / 2; for (const i of r) { row(it[i], x, y); x += w[i]; } y += z * 1.4; }
      if (pos === 't') y0 += h + 4; else y1 -= h + 6;
    } else {
      const max = W * .36, cut = t => { if (wide(t, z) <= max) return t; while (t.length > 3 && wide(t + '...', z) > max) t = t.slice(0, -1); return t + '...'; };
      const its = it.map(q => [cut(q[0] || ''), q[1]]), w = Math.max(...its.map(q => wide(q[0], z))) + box + 10, h = its.length * z * 1.45; let y = Math.max(y0 + z, (y0 + y1 - h) / 2 + z), x = pos === 'l' ? x0 : x1 - w;
      for (const q of its) { if (y > y1) break; row(q, x, y); y += z * 1.45; }
      if (pos === 'l') x0 += w + 8; else x1 -= w + 8;
    }
  }

  if (pie) {
    const g = G[0], cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, R = Math.max(5, Math.min(x1 - x0, y1 - y0) / 2 - 6);
    const n = g.hole ? g.series.length : 1, step = R * (1 - g.hole) / n;
    g.series.slice(0, n).forEach((q, k) => {
      const sum = q.v.reduce((a, v) => a + Math.abs(v || 0), 0) || 1, ro = g.hole ? R - step * (n - 1 - k) : R, ri = g.hole ? ro - step : 0;
      let a = -Math.PI / 2;
      q.v.forEach((v, i) => {
        const f = Math.abs(v || 0) / sum, b = a + f * 2 * Math.PI, P = (t, r) => `${cx + r * Math.cos(t)} ${cy + r * Math.sin(t)}`;
        if (!f) return;
        const e = Math.min(b, a + 2 * Math.PI - 1e-3), big = e - a > Math.PI ? 1 : 0;
        svg.append(s('path', { d: ri ? `M${P(a, ro)}A${ro} ${ro} 0 ${big} 1 ${P(e, ro)}L${P(e, ri)}A${ri} ${ri} 0 ${big} 0 ${P(a, ri)}Z` : `M${cx} ${cy}L${P(a, ro)}A${ro} ${ro} 0 ${big} 1 ${P(e, ro)}Z`, fill: q.points[i] || (q.many || all.length === 1 ? acc(i) : q.fill), stroke: '#fff', 'stroke-width': 1.2 }));
        if (q.lab && (q.lab.val || q.lab.pct || q.lab.cat)) {
          const t = [q.lab.cat && q.cats?.[i], q.lab.val && fmt(q.lab.code || q.v.code, v), q.lab.pct && Math.round(f * 100) + '%'].filter(Boolean).join(', '), m = (a + b) / 2, r = ri ? (ro + ri) / 2 : ro * .68;
          if (f > .025) txt(t, cx + r * Math.cos(m), cy + r * Math.sin(m) + base * .35, Math.min(base, ro / 5), 'middle', { fill: '#fff', b: true });
        }
        a = b;
      });
    });
    return svg;
  }

  // Axes
  const axes = [...plot.children].filter(c => /Ax$/.test(c.localName)), byId = id => axes.find(a => at(kid(a, 'axId'), 'val') === id);
  const isXY = G[0].kind === 'xy', flip = G.every(g => g.kind === 'bar' && g.dir === 'bar');
  for (const g of G) { const a = g.ax.map(byId); g.val = isXY ? a[1] : a.find(q => q?.localName === 'valAx'); g.cat = isXY ? a[0] : a.find(q => q && q.localName !== 'valAx'); g.second = g.val !== G[0].val && !!g.val; }
  const cats = all.find(q => q.cats?.length)?.cats || [], N = Math.max(cats.length, ...all.map(q => q.v.length));
  const range = (set, ax, stackable) => {
    let lo = Infinity, hi = -Infinity;
    for (const g of set) {
      const full = g.grouping === 'percentStacked', st = g.grouping === 'stacked' || full;
      if (st && stackable) for (let i = 0; i < N; i++) { let p = 0, m = 0; for (const q of g.series) { const v = q.v[i] || 0; v < 0 ? m += v : p += v; } if (full) { const t = p - m || 1; p /= t; m /= t; } hi = Math.max(hi, p); lo = Math.min(lo, m); }
      else for (const q of g.series) for (const v of stackable ? q.v : q.x || q.v.map((_, i) => i + 1)) if (v === v && v != null) { lo = Math.min(lo, v); hi = Math.max(hi, v); }
    }
    if (lo > hi) { lo = 0; hi = 1; }
    if (lo > 0 && (set[0].kind === 'bar' || set[0].kind === 'area' || lo < hi * .83)) lo = 0;
    if (hi < 0) hi = 0; if (lo === hi) hi = lo + 1;
    const sc = kid(ax, 'scaling'), mn = kid(sc, 'min'), mx = kid(sc, 'max'), raw = (hi - lo) / 6, p10 = 10 ** Math.floor(Math.log10(raw));
    let step = num(kid(ax, 'majorUnit'), 'val') || [1, 2, 5, 10].map(k => k * p10).find(k => k >= raw * .999);
    const L = mn ? num(mn, 'val') : Math.floor(lo / step + 1e-9) * step; let U = mx ? num(mx, 'val') : Math.ceil(hi / step - 1e-9) * step;
    if (!mx && hi > U - step * .05 && set[0].grouping !== 'percentStacked') U += step;
    if ((U - L) / step > 40) step = (U - L) / 8;
    const ticks = []; for (let v = L; v <= U + step * 1e-6; v += step) ticks.push(+v.toPrecision(12));
    return { lo: L, hi: U, ticks, code: set[0].grouping === 'percentStacked' ? '0%' : (at(kid(ax, 'numFmt'), 'sourceLinked') === '1' ? all.find(q => q.v.code)?.v.code : at(kid(ax, 'numFmt'), 'formatCode')) };
  };
  const hidden = a => !a || (kid(a, 'delete') && at(kid(a, 'delete'), 'val') !== '0') || at(kid(a, 'tickLblPos'), 'val') === 'none';
  const V = range(G.filter(g => !g.second), G[0].val, true), V2 = G.some(g => g.second) ? range(G.filter(g => g.second), G.find(g => g.second).val, true) : null, X = isXY ? range(G, G[0].cat, false) : null;
  let z = Math.min(base, H / 13);
  const label = (ax, side) => {
    const t = ax && (paras(dig(ax, 'title', 'tx')) || ''); if (!t) return;
    const c = side === 'b' ? (x0 + x1) / 2 : (y0 + y1) / 2;
    if (side === 'b') { txt(t, c, y1 - 2, z, 'middle', { b: true }); y1 -= z * 1.5; }
    else if (side === 'l') { txt(t, x0 + z * .8, c, z, 'middle', { rot: -90, b: true }); x0 += z * 1.5; }
    else { txt(t, x1 - z * .2, c, z, 'middle', { rot: -90, b: true }); x1 -= z * 1.5; }
  };
  label(flip ? G[0].val : G[0].cat, 'b'); label(flip ? G[0].cat : G[0].val, 'l'); if (V2) label(G.find(g => g.second).val, 'r');
  const vt = V.ticks.map(v => fmt(V.code, v)), hv = hidden(G[0].val), hc = hidden(G[0].cat);
  const names = Array.from({ length: N }, (_, i) => String(cats[i] ?? i + 1));
  let turn = false, every = 1;
  if (flip) {
    if (!hc) { const m = Math.min(W * .35, Math.max(...names.map(t => wide(t, z)))); x0 += m + 8; }
    if (!hv) y1 -= z * 1.5; x1 -= wide(vt.at(-1), z) / 2;
  } else {
    if (!hv) x0 += Math.max(...vt.map(t => wide(t, z))) + 8;
    if (V2) x1 -= Math.max(...V2.ticks.map(v => wide(fmt(V2.code, v), z))) + 8;
    if (!hc && !isXY) {
      const slot = (x1 - x0) / N, m = Math.max(...names.map(t => wide(t, z)));
      if (m > slot * .96) { turn = true; every = Math.max(1, Math.ceil(z * 1.15 / slot)); }
      y1 -= turn ? Math.min(H * .3, m * .72 + z) : z * 1.6;
    } else if (isXY && !hc) y1 -= z * 1.6;
  }
  if (x1 - x0 < 20 || y1 - y0 < 20) return null;
  const vy = (v, R = V) => flip ? x0 + (v - R.lo) / (R.hi - R.lo) * (x1 - x0) : y1 - (v - R.lo) / (R.hi - R.lo) * (y1 - y0);
  const grid = kid(G[0].val, 'majorGridlines'), gl = 'rgb(217, 217, 217)';
  V.ticks.forEach((v, i) => {
    const p = vy(v);
    if (grid) svg.append(s('line', flip ? { x1: p, x2: p, y1: y0, y2: y1, stroke: gl, 'stroke-width': 1 } : { x1: x0, x2: x1, y1: p, y2: p, stroke: gl, 'stroke-width': 1 }));
    if (!hv) flip ? txt(vt[i], p, y1 + z * 1.2, z, 'middle') : txt(vt[i], x0 - 6, p + z * .33, z, 'end');
  });
  if (V2) V2.ticks.forEach(v => txt(fmt(V2.code, v), x1 + 6, vy(v, V2) + z * .33, z));
  const rev = flip ? (at(dig(G[0].cat, 'scaling', 'orientation'), 'val') !== 'maxMin') : (at(dig(G[0].cat, 'scaling', 'orientation'), 'val') === 'maxMin');
  const span = flip ? y1 - y0 : x1 - x0, slot = span / N, start = i => (flip ? y0 : x0) + slot * (rev ? N - 1 - i : i), cx = i => start(i) + slot / 2;
  const xx = v => x0 + (v - X.lo) / (X.hi - X.lo) * (x1 - x0);
  if (isXY && !hc) X.ticks.forEach(v => { if (kid(G[0].cat, 'majorGridlines')) svg.append(s('line', { x1: xx(v), x2: xx(v), y1: y0, y2: y1, stroke: gl })); txt(fmt(X.code, v), xx(v), y1 + z * 1.2, z, 'middle'); });

  const val = (q, v, x, y, a) => { if (q.lab?.val && v != null && v === v) txt(fmt(q.lab.code || q.v.code, v), x, y, z * .9, a); };
  const bars = G.filter(g => g.kind === 'bar'), rest = G.filter(g => g.kind !== 'bar').sort((a, b) => (a.kind === 'area' ? 0 : 1) - (b.kind === 'area' ? 0 : 1));
  for (const g of [...rest.filter(g => g.kind === 'area'), ...bars, ...rest.filter(g => g.kind !== 'area')]) {
    const R = g.second ? V2 : V, full = g.grouping === 'percentStacked', st = g.grouping === 'stacked' || full;
    const tot = full ? Array.from({ length: N }, (_, i) => g.series.reduce((a, q) => a + Math.abs(q.v[i] || 0), 0) || 1) : null;
    const up = Array(N).fill(0), dn = Array(N).fill(0), zero = Math.min(Math.max(0, R.lo), R.hi);
    if (g.kind === 'bar') {
      const k = st ? 1 : g.series.length, ov = st ? 1 : g.overlap, bw = slot / (k - (k - 1) * ov + g.gap);
      g.series.forEach((q, j) => { for (let i = 0; i < N; i++) {
        let v = q.v[i]; if (v == null || v !== v) continue; const raw = v; if (full) v /= tot[i];
        let a = zero, b = v; if (st) { const h = v < 0 ? dn : up; a = h[i]; b = a + v; h[i] = b; }
        const o = start(i) + bw * g.gap / 2 + (st ? 0 : (flip && rev ? k - 1 - j : j) * bw * (1 - ov)), p = vy(a, R), r = vy(Math.min(Math.max(b, R.lo), R.hi), R);
        const box = flip ? { x: Math.min(p, r), y: o, width: Math.abs(r - p), height: bw } : { x: o, y: Math.min(p, r), width: bw, height: Math.abs(r - p) };
        svg.append(s('rect', { ...box, fill: q.points[i] || (q.many && all.length === 1 ? acc(i) : q.fill), stroke: q.line?.css, 'stroke-width': q.line?.css ? q.line.w : null }));
        if (st) val(q, raw, box.x + box.width / 2, box.y + box.height / 2 + z * .3, 'middle'); else flip ? val(q, raw, r + 4, o + bw / 2 + z * .3, 'start') : val(q, raw, o + bw / 2, r + (raw < 0 ? z : -4), 'middle');
      } });
    } else for (const q of g.series) {
      const P = [], under = [];
      for (let i = 0; i < Math.max(N, q.v.length); i++) {
        let v = q.v[i]; const raw = v; if (v == null || v !== v) { if (!st) { P.push(null); continue; } v = 0; }
        if (full) v /= tot[i]; if (st) { under.push([cx(i), vy(up[i], R)]); v = up[i] += v; }
        P.push([g.kind === 'xy' ? xx(q.x?.[i] ?? i + 1) : cx(i), vy(v, R), raw]);
      }
      const runs = [[]]; for (const p of P) p ? runs.at(-1).push(p) : runs.push([]);
      for (const r of runs) {
        if (!r.length) continue;
        let d = 'M' + r[0].slice(0, 2).join(' ');
        for (let i = 1; i < r.length; i++) {
          if (q.smooth && r.length > 2) { const a = r[i - 2] || r[i - 1], b = r[i - 1], c = r[i], e = r[i + 1] || c; d += `C${b[0] + (c[0] - a[0]) / 6} ${b[1] + (c[1] - a[1]) / 6} ${c[0] - (e[0] - b[0]) / 6} ${c[1] - (e[1] - b[1]) / 6} ${c[0]} ${c[1]}`; }
          else d += `L${r[i][0]} ${r[i][1]}`;
        }
        if (g.kind === 'area') { const u = st ? [...under].reverse() : [[r.at(-1)[0], vy(zero, R)], [r[0][0], vy(zero, R)]]; svg.append(s('path', { d: d + u.map(p => `L${p[0]} ${p[1]}`).join('') + 'Z', fill: q.fill, 'fill-opacity': st ? 1 : .85 })); }
        else if (q.line?.css && !(g.kind === 'xy' && g.style === 'lineMarker' && !q.line)) svg.append(s('path', { d, fill: 'none', stroke: q.line.css, 'stroke-width': q.line.w, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', 'stroke-dasharray': q.line.dash?.map(v => v * q.line.w).join(' ') }));
        if (q.marker) for (const p of r) svg.append(s('circle', { cx: p[0], cy: p[1], r: 3.6, fill: q.mfill }));
        for (const p of r) val(q, p[2], p[0], p[1] - 7, 'middle');
      }
    }
  }
  const axl = { stroke: 'rgb(166, 166, 166)', 'stroke-width': 1 }, z0 = vy(Math.min(Math.max(0, V.lo), V.hi));
  svg.append(s('line', flip ? { x1: z0, x2: z0, y1: y0, y2: y1, ...axl } : { x1: x0, x2: x1, y1: z0, y2: z0, ...axl }));
  if (isXY) svg.append(s('line', { x1: x0, x2: x0, y1: y0, y2: y1, ...axl }));
  if (!hc && !isXY) names.forEach((t, i) => {
    if (i % every) return;
    if (flip) { while (t.length > 4 && wide(t, z) > W * .35) t = t.slice(0, -4) + '...'; txt(t, x0 - 6, cx(i) + z * .33, z, 'end'); }
    else if (turn) { while (t.length > 4 && wide(t, z) * .72 > H * .3) t = t.slice(0, -4) + '...'; txt(t, cx(i) + z * .3, y1 + z * .95, z, 'end', { rot: -45 }); }
    else txt(t, cx(i), y1 + z * 1.2, z, 'middle');
  });
  return svg;
}
