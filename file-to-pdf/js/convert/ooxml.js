// Shared tools for Word, Excel and PowerPoint files: open the zip, read XML, colours, shapes.
import { UserError, loadScript, asset, s, h } from './util.js';

const MB = 1048576;
export async function openOffice(file, kind) {
  const app = { docx: 'Word', xlsx: 'Excel', pptx: 'PowerPoint' }[kind];
  const damaged = `This file is damaged or is not a real ${app} file. Open it in ${app}, save a new copy and try again.`;
  const head = new Uint8Array(await file.slice(0, 8).arrayBuffer());
  if (head[0] === 0xD0 && head[1] === 0xCF) {
    // An old-style container: either a locked modern file or a pre-2007 file with a new name.
    const b = new Uint8Array(await file.arrayBuffer()), key = [...'EncryptedPackage'].flatMap(c => [c.charCodeAt(0), 0]);
    outer: for (let i = 0; i < b.length - key.length; i++) { for (let k = 0; k < key.length; k++) if (b[i + k] !== key[k]) continue outer; throw new UserError(`This file is protected with a password. Open it in ${app}, remove the password, save it and try again.`); }
    throw new UserError(`This is an old ${app} file with a new name. Open it in ${app} and save it as .${kind}.`);
  }
  if (head[0] !== 0x50 || head[1] !== 0x4B) throw new UserError(damaged);
  await loadScript('jszip.min.js');
  let zip;
  try { zip = await window.JSZip.loadAsync(file); } catch { throw new UserError(damaged); }
  let total = 0;
  zip.forEach((_, f) => { total += f._data?.uncompressedSize || 0; });
  if (total > 800 * MB) throw new UserError('This file is too large once it is unpacked. Make its pictures smaller and try again.');
  const o = new Office(zip, damaged);
  if (!o.has('[Content_Types].xml')) throw new UserError(damaged);
  const rels = await o.rels('');
  const main = [...rels.values()].find(r => /\/officeDocument$/.test(r.type));
  const want = { docx: 'word/', xlsx: 'xl/', pptx: 'ppt/' }[kind];
  if (!main || !o.has(main.target)) throw new UserError(damaged);
  if (!main.target.startsWith(want) && /^(word|xl|ppt)\//.test(main.target)) throw new UserError(`This file has the wrong ending. It is not a ${app} file.`);
  o.main = main.target;
  return o;
}
export class Office {
  constructor(zip, damaged) { this.zip = zip; this.damaged = damaged; this.cx = new Map(); this.cr = new Map(); this.urls = new Map(); this.badPics = 0; }
  /** Some apps mix capital and small letters in the names inside the file. */
  file(p) {
    if (!p) return null;
    const f = this.zip.file(p); if (f) return f;
    if (!this.low) { this.low = new Map(); this.zip.forEach((n, q) => this.low.set(n.toLowerCase(), q)); }
    return this.low.get(p.toLowerCase()) || null;
  }
  has(p) { return !!this.file(p); }
  async xml(p) {
    if (!p) return null;
    if (!this.cx.has(p)) {
      const f = this.file(p);
      if (!f) { this.cx.set(p, null); return null; }
      if (f._data?.uncompressedSize > 150 * MB) throw new UserError('This file has too much data for a web browser. Split it into smaller files and try again.');
      let t;
      try { t = await f.async('uint8array'); } catch { throw new UserError(this.damaged); }
      const txt = t[0] === 0xFF || t[0] === 0xFE ? new TextDecoder(t[0] === 0xFF ? 'utf-16le' : 'utf-16be').decode(t) : new TextDecoder().decode(t);
      const d = new DOMParser().parseFromString(txt, 'application/xml');
      if (d.getElementsByTagName('parsererror').length) throw new UserError(this.damaged);
      this.cx.set(p, d.documentElement);
    }
    return this.cx.get(p);
  }
  async rels(part) {
    if (!this.cr.has(part)) {
      const i = part.lastIndexOf('/'), dir = part.slice(0, i + 1), m = new Map();
      const x = await this.xml(`${dir}_rels/${part.slice(i + 1)}.rels`);
      for (const r of x ? x.children : []) {
        const t = r.getAttribute('Target') || '', ext = r.getAttribute('TargetMode') === 'External';
        m.set(r.getAttribute('Id'), { type: r.getAttribute('Type') || '', external: ext, target: ext ? t : resolve(dir, t) });
      }
      this.cr.set(part, m);
    }
    return this.cr.get(part);
  }
  byType(rels, end) { return [...rels.values()].find(r => r.type.endsWith('/' + end)); }
  /** A picture inside the file, as a link the browser can show. null when it cannot. */
  async picture(path) {
    if (!this.urls.has(path)) this.urls.set(path, (async () => {
      const f = this.file(path), e = (/\.(\w+)$/.exec(path)?.[1] || '').toLowerCase();
      if (!f || /^(emf|wmf|tiff?|wdp|emz|wmz|pict)$/.test(e)) { this.badPics++; return null; }
      const type = { jpg: 'image/jpeg', jpeg: 'image/jpeg', jfif: 'image/jpeg', svg: 'image/svg+xml' }[e] || 'image/' + e;
      return asset(new Blob([await f.async('uint8array')], { type }));
    })());
    return this.urls.get(path);
  }
}
function resolve(dir, t) {
  if (t[0] === '/') return t.slice(1);
  const p = dir.split('/').filter(Boolean);
  for (const x of t.split('/')) if (x === '..') p.pop(); else if (x && x !== '.') p.push(x);
  return p.join('/');
}

/* ----- XML helpers. They ignore prefixes, because apps choose different ones. ----- */
export const kid = (e, n) => { if (e) for (const c of e.children) if (c.localName === n) return c; return null; };
export const kids = (e, n) => e ? [...e.children].filter(c => c.localName === n) : [];
export const dig = (e, ...names) => { for (const n of names) { e = kid(e, n); if (!e) return null; } return e; };
export const at = (e, n) => {
  if (!e) return null;
  const v = e.getAttribute(n);
  if (v !== null) return v;
  for (const a of e.attributes) if (a.localName === n && a.prefix !== 'xmlns') return a.value;
  return null;
};
export const rid = e => { if (e) for (const a of e.attributes) if (a.prefix && /relationships$/.test(a.namespaceURI || '')) return a.value; return null; };
export const num = (e, n, d = 0) => { const v = parseFloat(at(e, n)); return v === v ? v : d; };
export const flag = (e, n) => { const v = at(e, n); return v === '1' || v === 'true' || v === 'on'; };
export const EMU = 9525; // units per layout pixel

/* ----- theme and colours ----- */
export function readTheme(x) {
  const c = {}, sch = dig(x, 'themeElements', 'clrScheme');
  for (const e of sch ? sch.children : []) { const v = e.firstElementChild; c[e.localName] = at(v, 'lastClr') || at(v, 'val') || '000000'; }
  const f = dig(x, 'themeElements', 'fontScheme'), face = n => at(dig(f, n, 'latin'), 'typeface') || 'Calibri';
  return { colours: { dk1: '000000', lt1: 'FFFFFF', dk2: '44546A', lt2: 'E7E6E6', accent1: '4472C4', accent2: 'ED7D31', accent3: 'A5A5A5', accent4: 'FFC000', accent5: '5B9BD5', accent6: '70AD47', hlink: '0563C1', folHlink: '954F72', ...c }, major: face('majorFont'), minor: face('minorFont'), fills: dig(x, 'themeElements', 'fmtScheme', 'fillStyleLst')?.children || [], bgFills: dig(x, 'themeElements', 'fmtScheme', 'bgFillStyleLst')?.children || [], lines: dig(x, 'themeElements', 'fmtScheme', 'lnStyleLst')?.children || [] };
}
const PRESET = { black: '000000', white: 'FFFFFF', red: 'FF0000', green: '008000', blue: '0000FF', yellow: 'FFFF00', gray: '808080', grey: '808080', orange: 'FFA500', purple: '800080', cyan: '00FFFF', magenta: 'FF00FF', ltGray: 'D3D3D3', dkGray: 'A9A9A9', navy: '000080', lime: '00FF00', teal: '008080', maroon: '800000', silver: 'C0C0C0' };
const toRgb = x => [parseInt(x.slice(0, 2), 16), parseInt(x.slice(2, 4), 16), parseInt(x.slice(4, 6), 16)];
const toHsl = ([r, g, b]) => { r /= 255; g /= 255; b /= 255; const M = Math.max(r, g, b), m = Math.min(r, g, b), l = (M + m) / 2, d = M - m; if (!d) return [0, 0, l]; const S = l > .5 ? d / (2 - M - m) : d / (M + m); return [(M === r ? (g - b) / d + (g < b ? 6 : 0) : M === g ? (b - r) / d + 2 : (r - g) / d + 4) / 6, S, l]; };
const fromHsl = ([H, S, l]) => { const q = l < .5 ? l * (1 + S) : l + S - l * S, p = 2 * l - q, f = t => { t = (t + 1) % 1; return 255 * (t < 1 / 6 ? p + (q - p) * 6 * t : t < .5 ? q : t < 2 / 3 ? p + (q - p) * (2 / 3 - t) * 6 : p); }; return S ? [f(H + 1 / 3), f(H), f(H - 1 / 3)] : [l * 255, l * 255, l * 255]; };
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, gam = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055);
/** env: {theme, map (colour swaps), ph (placeholder colour)}. Returns a CSS colour. */
export function colour(node, env) {
  const c = node && (/(Clr)$/.test(node.localName) ? node : [...node.children].find(k => /Clr$/.test(k.localName)));
  if (!c) return null;
  let v = at(c, 'val'), hex, a = 1;
  if (c.localName === 'srgbClr') hex = v;
  else if (c.localName === 'sysClr') hex = at(c, 'lastClr') || (v === 'window' ? 'FFFFFF' : '000000');
  else if (c.localName === 'prstClr') hex = PRESET[v] || '808080';
  else if (c.localName === 'scrgbClr') hex = ['r', 'g', 'b'].map(k => Math.round(gam(num(c, k) / 1e5)).toString(16).padStart(2, '0')).join('');
  else if (c.localName === 'schemeClr') {
    if (v === 'phClr') { if (!env.ph) return null; const m = /rgba?\((\d+), ?(\d+), ?(\d+)(?:, ?([\d.]+))?/.exec(env.ph); hex = m ? [m[1], m[2], m[3]].map(q => (+q).toString(16).padStart(2, '0')).join('') : '000000'; if (m?.[4]) a = +m[4]; }
    else { v = env.map?.[v] || { tx1: 'dk1', bg1: 'lt1', tx2: 'dk2', bg2: 'lt2' }[v] || v; hex = env.theme.colours[v] || '000000'; }
  }
  let rgb = toRgb((hex || '000000').padStart(6, '0'));
  for (const m of c.children) {
    const k = num(m, 'val', 100000) / 1e5;
    if (m.localName === 'alpha') a = k;
    else if (m.localName === 'lumMod' || m.localName === 'lumOff' || m.localName === 'satMod') { const q = toHsl(rgb); if (m.localName === 'lumMod') q[2] = clamp(q[2] * k); else if (m.localName === 'lumOff') q[2] = clamp(q[2] + k); else q[1] = clamp(q[1] * k); rgb = fromHsl(q); }
    else if (m.localName === 'shade') rgb = rgb.map(x => gam(lin(x) * k));
    else if (m.localName === 'tint') rgb = rgb.map(x => gam(lin(x) * k + 1 - k));
    else if (m.localName === 'gray') { const g = rgb[0] * .3 + rgb[1] * .59 + rgb[2] * .11; rgb = [g, g, g]; }
    else if (m.localName === 'inv') rgb = rgb.map(x => 255 - x);
  }
  return `rgb${a < 1 ? 'a' : ''}(${rgb.map(x => Math.round(clamp(x, 0, 255))).join(', ')}${a < 1 ? ', ' + a : ''})`;
}

/* ----- fills and outlines ----- */
let gid = 0;
/** Returns {css} | {defs, ref, css} | {picture} | null (no fill) | undefined (not said). */
export function fillOf(pr, env) {
  for (const f of pr ? pr.children : []) switch (f.localName) {
    case 'noFill': return null;
    case 'solidFill': return { css: colour(f, env) || 'rgb(0, 0, 0)' };
    case 'pattFill': return { css: colour(kid(f, 'bgClr'), env) || 'rgb(230, 230, 230)' };
    case 'grpFill': return env.group;
    case 'blipFill': return { picture: f };
    case 'gradFill': return gradient(f, env);
  }
  return undefined;
}
export function gradient(f, env) {
  const st = kids(kid(f, 'gsLst'), 'gs').map(g => ({ o: num(g, 'pos') / 1e5, c: colour(g, env) || 'rgb(0, 0, 0)' })).sort((a, b) => a.o - b.o);
  if (!st.length) return undefined;
  const id = 'pg' + ++gid, stops = st.map(q => s('stop', { offset: q.o, 'stop-color': q.c }));
  let g;
  if (kid(f, 'path')) g = s('radialGradient', { id, cx: .5, cy: .5, r: .7 }, st.map(q => s('stop', { offset: q.o, 'stop-color': q.c })));
  else { const a = num(kid(f, 'lin'), 'ang', 5400000) / 60000 * Math.PI / 180, x = Math.cos(a) / 2, y = Math.sin(a) / 2, k = 1 / Math.max(Math.abs(Math.cos(a)), Math.abs(Math.sin(a))); g = s('linearGradient', { id, x1: .5 - x * k, y1: .5 - y * k, x2: .5 + x * k, y2: .5 + y * k }, stops); }
  return { defs: g, ref: `url(#${id})`, css: st[st.length >> 1].c };
}
const DASH = { dash: [4, 3], sysDash: [3, 1], dot: [1, 3], sysDot: [1, 1], lgDash: [8, 3], dashDot: [4, 3, 1, 3], lgDashDot: [8, 3, 1, 3], sysDashDot: [3, 1, 1, 1], lgDashDotDot: [8, 3, 1, 3, 1, 3] };
/** ln element -> {css, w, dash, head, tail}; null = no line; undefined = not said. */
export function lineOf(ln, env) {
  if (!ln) return undefined;
  const f = fillOf(ln, env);
  if (f === null) return null;
  const w = at(ln, 'w');
  return { css: f?.css, w: w === null ? undefined : Math.max(0.6, w / EMU), dash: DASH[at(kid(ln, 'prstDash'), 'val')], head: at(kid(ln, 'headEnd'), 'type'), tail: at(kid(ln, 'tailEnd'), 'type'), cap: { rnd: 'round', sq: 'square' }[at(ln, 'cap')] };
}

/* ----- shape outlines ----- */
export function geometry(spPr, w, hh) {
  const c = kid(spPr, 'custGeom');
  if (c) return { paths: customPaths(c, w, hh) };
  const g = kid(spPr, 'prstGeom'), name = at(g, 'prst') || 'rect', adj = {};
  for (const q of kids(kid(g, 'avLst'), 'gd')) adj[at(q, 'name')] = parseFloat((at(q, 'fmla') || '').split(' ')[1]);
  return preset(name, w, hh, adj);
}
function customPaths(c, w, hh) {
  // Guide formulas: small sums that some custom shapes use for their points.
  const G = { w, h: hh, l: 0, t: 0, r: w, b: hh, hc: w / 2, vc: hh / 2, wd2: w / 2, hd2: hh / 2, ss: Math.min(w, hh), ls: Math.max(w, hh), cd2: 108e5, cd4: 54e5, cd8: 27e5, '3cd4': 162e5 };
  const val = v => v in G ? G[v] : parseFloat(v) || 0, R = Math.PI / 108e5;
  // Formulas count in the file's own units; this scale only matters for shapes that mix both.
  for (const k of ['w', 'h', 'r', 'b', 'hc', 'vc', 'wd2', 'hd2', 'ss', 'ls']) G[k] *= EMU;
  for (const l of ['avLst', 'gdLst']) for (const q of kids(kid(c, l), 'gd')) {
    const [op, ...a] = (at(q, 'fmla') || '').split(/\s+/), [x, y, z] = a.map(val);
    G[at(q, 'name')] = op === '*/' ? x * y / (z || 1) : op === '+-' ? x + y - z : op === '+/' ? (x + y) / (z || 1) : op === 'val' ? x : op === 'abs' ? Math.abs(x) : op === 'max' ? Math.max(x, y) : op === 'min' ? Math.min(x, y) : op === '?:' ? (x > 0 ? y : z) : op === 'pin' ? Math.max(x, Math.min(y, z)) : op === 'sqrt' ? Math.sqrt(x) : op === 'sin' ? x * Math.sin(y * R) : op === 'cos' ? x * Math.cos(y * R) : op === 'tan' ? x * Math.tan(y * R) : op === 'at2' ? Math.atan2(y, x) / R : op === 'mod' ? Math.hypot(x, y, z) : op === 'cat2' ? x * Math.cos(Math.atan2(z, y)) : op === 'sat2' ? x * Math.sin(Math.atan2(z, y)) : 0;
  }
  return kids(kid(c, 'pathLst'), 'path').map(p => {
    const pw = num(p, 'w'), ph = num(p, 'h'), kx = pw ? w / pw : 1 / EMU, ky = ph ? hh / ph : 1 / EMU;
    let d = '', x = 0, y = 0;
    const P = e => { x = val(at(e, 'x')) * kx; y = val(at(e, 'y')) * ky; return `${x} ${y}`; };
    for (const e of p.children) {
      const q = kids(e, 'pt');
      if (e.localName === 'moveTo') d += 'M' + P(q[0]); else if (e.localName === 'lnTo') d += 'L' + P(q[0]);
      else if (e.localName === 'cubicBezTo') d += 'C' + q.map(P).join(' '); else if (e.localName === 'quadBezTo') d += 'Q' + q.map(P).join(' ');
      else if (e.localName === 'close') d += 'Z';
      else if (e.localName === 'arcTo') {
        const rx = val(at(e, 'wR')) * kx, ry = val(at(e, 'hR')) * ky, a0 = val(at(e, 'stAng')) * R, sw = val(at(e, 'swAng')) * R, n = Math.max(1, Math.ceil(Math.abs(sw) / 1.6));
        const cx = x - rx * Math.cos(a0), cy = y - ry * Math.sin(a0);
        for (let i = 1; i <= n; i++) { const a = a0 + sw * i / n; x = cx + rx * Math.cos(a); y = cy + ry * Math.sin(a); d += `A${rx} ${ry} 0 0 ${sw > 0 ? 1 : 0} ${x} ${y}`; }
      }
    }
    return { d, fill: at(p, 'fill') !== 'none', stroke: at(p, 'stroke') !== '0' && at(p, 'stroke') !== 'false' };
  });
}
const poly = (...p) => 'M' + p.map(q => q.join(' ')).join('L') + 'Z';
function preset(n, w, h, A) {
  const S = Math.min(w, h), a = (k, d) => (A[k] ?? A.adj ?? d) / 1e5, one = (d, rect) => ({ paths: [{ d, fill: true, stroke: true }], rect });
  const rr = (x, y, W, H, r) => `M${x + r} ${y}H${x + W - r}A${r} ${r} 0 0 1 ${x + W} ${y + r}V${y + H - r}A${r} ${r} 0 0 1 ${x + W - r} ${y + H}H${x + r}A${r} ${r} 0 0 1 ${x} ${y + H - r}V${y + r}A${r} ${r} 0 0 1 ${x + r} ${y}Z`;
  const ell = (cx, cy, x, y) => `M${cx - x} ${cy}A${x} ${y} 0 0 1 ${cx + x} ${cy}A${x} ${y} 0 0 1 ${cx - x} ${cy}Z`;
  const reg = (k, rot = -90) => poly(...Array.from({ length: k }, (_, i) => { const t = (rot + 360 / k * i) * Math.PI / 180; return [w / 2 + w / 2 * Math.cos(t), h / 2 + h / 2 * Math.sin(t)]; }));
  const star = (k, inner) => poly(...Array.from({ length: k * 2 }, (_, i) => { const t = (-90 + 180 / k * i) * Math.PI / 180, r = i % 2 ? inner : 1; return [w / 2 + w / 2 * r * Math.cos(t), h / 2 + h / 2 * r * Math.sin(t)]; }));
  const mid = [w * .146, h * .146, w * .854, h * .854];
  switch (n) {
    case 'roundRect': case 'flowChartAlternateProcess': { const r = S * Math.min(.5, a('adj', 16667)); return one(rr(0, 0, w, h, r), [r * .29, r * .29, w - r * .29, h - r * .29]); }
    case 'ellipse': case 'flowChartConnector': return one(ell(w / 2, h / 2, w / 2, h / 2), mid);
    case 'triangle': case 'flowChartExtract': { const x = w * a('adj', 50000); return one(poly([x, 0], [w, h], [0, h]), [x / 2, h / 2, (x + w) / 2, h]); }
    case 'flowChartMerge': return one(poly([0, 0], [w, 0], [w / 2, h]), [w / 4, 0, w * .75, h / 2]);
    case 'rtTriangle': return one(poly([0, 0], [w, h], [0, h]), [w * .08, h * .5, w * .58, h * .95]);
    case 'diamond': case 'flowChartDecision': return one(poly([w / 2, 0], [w, h / 2], [w / 2, h], [0, h / 2]), [w / 4, h / 4, w * .75, h * .75]);
    case 'parallelogram': case 'flowChartInputOutput': { const x = n[0] === 'p' ? S * a('adj', 25000) : w * .2; return one(poly([x, 0], [w, 0], [w - x, h], [0, h]), [x * .8, 0, w - x * .8, h]); }
    case 'trapezoid': case 'flowChartManualOperation': { const x = n[0] === 't' ? S * a('adj', 25000) : w * .2; return one(n[0] === 't' ? poly([x, 0], [w - x, 0], [w, h], [0, h]) : poly([0, 0], [w, 0], [w - x, h], [x, h]), [x * .7, h * .1, w - x * .7, h * .9]); }
    case 'pentagon': return one(poly([w / 2, 0], [w, h * .382], [w * .809, h], [w * .191, h], [0, h * .382]), [w * .19, h * .25, w * .81, h]);
    case 'hexagon': case 'flowChartPreparation': { const x = n[0] === 'h' ? S * a('adj', 25000) : w * .2; return one(poly([x, 0], [w - x, 0], [w, h / 2], [w - x, h], [x, h], [0, h / 2]), [x * .7, h * .1, w - x * .7, h * .9]); }
    case 'heptagon': return one(reg(7), mid); case 'octagon': { const x = S * a('adj', 29289); return one(poly([x, 0], [w - x, 0], [w, x], [w, h - x], [w - x, h], [x, h], [0, h - x], [0, x]), [x / 2, x / 2, w - x / 2, h - x / 2]); }
    case 'decagon': return one(reg(10, 0), mid); case 'dodecagon': return one(reg(12, -75), mid);
    case 'star4': return one(star(4, .38), mid); case 'star5': { const k = .382; const p = Array.from({ length: 10 }, (_, i) => { const t = (-90 + 36 * i) * Math.PI / 180, r = i % 2 ? k : 1; return [r * Math.cos(t), r * Math.sin(t)]; }); return one(poly(...p.map(([x, y]) => [w / 2 + x * w / 2 / .951, (y + 1) * h / 1.809])), [w * .31, h * .38, w * .69, h * .76]); }
    case 'star6': return one(star(6, .577), mid); case 'star7': return one(star(7, .69), mid); case 'star8': return one(star(8, .765), mid);
    case 'star10': return one(star(10, .85), mid); case 'star12': return one(star(12, .765), mid); case 'star16': return one(star(16, .77), mid); case 'star24': return one(star(24, .77), mid); case 'star32': return one(star(32, .77), mid);
    case 'irregularSeal1': return one(star(12, .6), mid); case 'irregularSeal2': return one(star(14, .62), mid);
    case 'rightArrow': case 'notchedRightArrow': case 'stripedRightArrow': { const y = h * (1 - a('adj1', 50000)) / 2, x = w - S * a('adj2', 50000); return one(poly([0, y], [x, y], [x, 0], [w, h / 2], [x, h], [x, h - y], [0, h - y], ...(n[0] === 'n' ? [[S * .2, h / 2]] : [])), [0, y, x + (w - x) / 2, h - y]); }
    case 'leftArrow': { const y = h * (1 - a('adj1', 50000)) / 2, x = S * a('adj2', 50000); return one(poly([w, y], [x, y], [x, 0], [0, h / 2], [x, h], [x, h - y], [w, h - y]), [x / 2, y, w, h - y]); }
    case 'upArrow': { const x = w * (1 - a('adj1', 50000)) / 2, y = S * a('adj2', 50000); return one(poly([x, h], [x, y], [0, y], [w / 2, 0], [w, y], [w - x, y], [w - x, h]), [x, y / 2, w - x, h]); }
    case 'downArrow': { const x = w * (1 - a('adj1', 50000)) / 2, y = h - S * a('adj2', 50000); return one(poly([x, 0], [x, y], [0, y], [w / 2, h], [w, y], [w - x, y], [w - x, 0]), [x, 0, w - x, (h + y) / 2]); }
    case 'leftRightArrow': { const y = h * (1 - a('adj1', 50000)) / 2, x = S * a('adj2', 50000); return one(poly([0, h / 2], [x, 0], [x, y], [w - x, y], [w - x, 0], [w, h / 2], [w - x, h], [w - x, h - y], [x, h - y], [x, h]), [x / 2, y, w - x / 2, h - y]); }
    case 'upDownArrow': { const x = w * (1 - a('adj1', 50000)) / 2, y = S * a('adj2', 50000); return one(poly([w / 2, 0], [w, y], [w - x, y], [w - x, h - y], [w, h - y], [w / 2, h], [0, h - y], [x, h - y], [x, y], [0, y]), [x, y / 2, w - x, h - y / 2]); }
    case 'homePlate': case 'flowChartOffpageConnector': { if (n[0] === 'f') return one(poly([0, 0], [w, 0], [w, h * .8], [w / 2, h], [0, h * .8]), [0, 0, w, h * .8]); const x = w - S * a('adj', 50000); return one(poly([0, 0], [x, 0], [w, h / 2], [x, h], [0, h]), [0, 0, (x + w) / 2, h]); }
    case 'chevron': { const x = S * a('adj', 50000); return one(poly([0, 0], [w - x, 0], [w, h / 2], [w - x, h], [0, h], [x, h / 2]), [x, 0, w - x, h]); }
    case 'plus': case 'mathPlus': { const x = n === 'plus' ? S * a('adj', 25000) : S * .38; return one(poly([x, 0], [w - x, 0], [w - x, x], [w, x], [w, h - x], [w - x, h - x], [w - x, h], [x, h], [x, h - x], [0, h - x], [0, x], [x, x]), [x / 2, x, w - x / 2, h - x]); }
    case 'mathMinus': return one(poly([w * .13, h * .38], [w * .87, h * .38], [w * .87, h * .62], [w * .13, h * .62]));
    case 'donut': case 'noSmoking': { const r = S * a('adj', n[0] === 'd' ? 25000 : 18750); return one(ell(w / 2, h / 2, w / 2, h / 2) + `M${r} ${h / 2}A${w / 2 - r} ${h / 2 - r} 0 0 0 ${w - r} ${h / 2}A${w / 2 - r} ${h / 2 - r} 0 0 0 ${r} ${h / 2}Z`, mid); }
    case 'frame': { const r = S * a('adj1', 12500); return one(poly([0, 0], [w, 0], [w, h], [0, h]) + poly([r, r], [r, h - r], [w - r, h - r], [w - r, r]), [r, r, w - r, h - r]); }
    case 'can': case 'flowChartMagneticDisk': { const y = S * a('adj', 25000) / 2; return { paths: [{ d: `M0 ${y}A${w / 2} ${y} 0 0 1 ${w} ${y}V${h - y}A${w / 2} ${y} 0 0 1 0 ${h - y}Z`, fill: true, stroke: true }, { d: `M0 ${y}A${w / 2} ${y} 0 0 0 ${w} ${y}`, fill: false, stroke: true }], rect: [0, 2 * y, w, h - y] }; }
    case 'cube': { const y = S * a('adj', 25000); return { paths: [{ d: poly([0, y], [y, 0], [w, 0], [w, h - y], [w - y, h], [0, h]), fill: true, stroke: true }, { d: `M0 ${y}H${w - y}L${w} 0M${w - y} ${y}V${h}`, fill: false, stroke: true }], rect: [0, y, w - y, h] }; }
    case 'flowChartTerminator': return one(rr(0, 0, w, h, S / 2), [h * .15, 0, w - h * .15, h]);
    case 'flowChartDocument': return one(`M0 0H${w}V${h * .84}C${w / 2} ${h * .84} ${w / 2} ${h * 1.12} 0 ${h * .94}Z`, [0, 0, w, h * .82]);
    case 'flowChartPredefinedProcess': return { paths: [{ d: poly([0, 0], [w, 0], [w, h], [0, h]), fill: true, stroke: true }, { d: `M${w / 8} 0V${h}M${w * 7 / 8} 0V${h}`, fill: false, stroke: true }], rect: [w / 8, 0, w * 7 / 8, h] };
    case 'flowChartDelay': return one(`M0 0H${w / 2}A${w / 2} ${h / 2} 0 0 1 ${w / 2} ${h}H0Z`, [0, 0, w * .85, h]);
    case 'flowChartManualInput': return one(poly([0, h * .2], [w, 0], [w, h], [0, h]), [0, h * .2, w, h]);
    case 'round2SameRect': { const r = S * a('adj1', 16667); return one(`M${r} 0H${w - r}A${r} ${r} 0 0 1 ${w} ${r}V${h}H0V${r}A${r} ${r} 0 0 1 ${r} 0Z`, [0, 0, w, h]); }
    case 'round1Rect': { const r = S * a('adj', 16667); return one(`M0 0H${w - r}A${r} ${r} 0 0 1 ${w} ${r}V${h}H0Z`, [0, 0, w, h]); }
    case 'round2DiagRect': { const r = S * a('adj1', 16667); return one(`M${r} 0H${w}V${h - r}A${r} ${r} 0 0 1 ${w - r} ${h}H0V${r}A${r} ${r} 0 0 1 ${r} 0Z`, [0, 0, w, h]); }
    case 'snip1Rect': case 'foldedCorner': { const r = S * a('adj', 16667); return n[0] === 's' ? one(poly([0, 0], [w - r, 0], [w, r], [w, h], [0, h])) : one(poly([0, 0], [w, 0], [w, h - r], [w - r, h], [0, h]), [0, 0, w, h - r]); }
    case 'snip2SameRect': { const r = S * a('adj1', 16667); return one(poly([r, 0], [w - r, 0], [w, r], [w, h], [0, h], [0, r])); }
    case 'snip2DiagRect': { const r = S * a('adj2', 16667); return one(poly([0, 0], [w - r, 0], [w, r], [w, h], [r, h], [0, h - r])); }
    case 'heart': return one(`M${w / 2} ${h * .25}C${w * .6} ${-h * .1} ${w * 1.1} ${h * .05} ${w * .98} ${h * .38}C${w * .9} ${h * .62} ${w * .6} ${h * .82} ${w / 2} ${h}C${w * .4} ${h * .82} ${w * .1} ${h * .62} ${w * .02} ${h * .38}C${-w * .1} ${h * .05} ${w * .4} ${-h * .1} ${w / 2} ${h * .25}Z`, [w * .17, h * .25, w * .83, h * .67]);
    case 'lightningBolt': return one(poly([w * .39, 0], [w * .59, h * .28], [w * .51, h * .32], [w * .77, h * .56], [w * .68, h * .59], [w, h], [w * .46, h * .69], [w * .57, h * .65], [w * .23, h * .45], [w * .35, h * .39], [0, h * .18]), mid);
    case 'sun': return one(star(8, .62), mid);
    case 'moon': return one(`M${w} 0A${w} ${h / 2} 0 0 0 ${w} ${h}A${w * .55} ${h * .52} 0 0 1 ${w} 0Z`, [w * .15, h * .2, w * .5, h * .8]);
    case 'cloud': case 'cloudCallout': return one(`M${w * .12} ${h * .62}A${w * .12} ${h * .17} 0 0 1 ${w * .1} ${h * .32}A${w * .17} ${h * .21} 0 0 1 ${w * .33} ${h * .12}A${w * .16} ${h * .16} 0 0 1 ${w * .6} ${h * .08}A${w * .16} ${h * .16} 0 0 1 ${w * .88} ${h * .2}A${w * .14} ${h * .2} 0 0 1 ${w * .94} ${h * .55}A${w * .15} ${h * .19} 0 0 1 ${w * .78} ${h * .84}A${w * .17} ${h * .14} 0 0 1 ${w * .48} ${h * .92}A${w * .2} ${h * .15} 0 0 1 ${w * .16} ${h * .84}A${w * .1} ${h * .12} 0 0 1 ${w * .12} ${h * .62}Z`, [w * .15, h * .2, w * .82, h * .8]);
    case 'wedgeRectCallout': case 'wedgeRoundRectCallout': case 'wedgeEllipseCallout': {
      const x = w * (.5 + (A.adj1 ?? -20833) / 1e5), y = h * (.5 + (A.adj2 ?? 62500) / 1e5);
      const body = n === 'wedgeEllipseCallout' ? ell(w / 2, h / 2, w / 2, h / 2) : rr(0, 0, w, h, n === 'wedgeRectCallout' ? 0.01 : S * .1667);
      const side = Math.abs(y - h / 2) / h >= Math.abs(x - w / 2) / w, lo = side ? (x < w / 2 ? .17 : .58) : (y < h / 2 ? .17 : .58), e = n === 'wedgeEllipseCallout' ? .12 : 0;
      const p = side ? [[w * lo, y > h / 2 ? h * (1 - e) : h * e], [x, y], [w * (lo + .25), y > h / 2 ? h * (1 - e) : h * e]] : [[x > w / 2 ? w * (1 - e) : w * e, h * lo], [x, y], [x > w / 2 ? w * (1 - e) : w * e, h * (lo + .25)]];
      return { paths: [{ d: poly(...p), fill: true, stroke: true }, { d: body, fill: true, stroke: true }, { d: poly(...p), fill: true, stroke: false }], rect: n === 'wedgeEllipseCallout' ? mid : [0, 0, w, h] };
    }
    case 'arc': case 'pie': case 'chord': case 'blockArc': {
      const p = d => d * Math.PI / 180 / 60000, d1 = n === 'arc' ? 162e5 : n === 'pie' ? 0 : n === 'chord' ? 27e5 : 108e5, d2 = n === 'arc' ? 0 : n === 'pie' ? 162e5 : n === 'chord' ? 162e5 : 0;
      const s0 = p(A.adj1 ?? d1), e0 = p(A.adj2 ?? d2), pt = (t, r = 1) => `${w / 2 + w / 2 * r * Math.cos(t)} ${h / 2 + h / 2 * r * Math.sin(t)}`, big = ((e0 - s0) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) > Math.PI ? 1 : 0;
      const d = `M${pt(s0)}A${w / 2} ${h / 2} 0 ${big} 1 ${pt(e0)}`;
      if (n === 'arc') return { paths: [{ d, fill: false, stroke: true }] };
      if (n === 'blockArc') { const r = 1 - (A.adj3 ?? 25000) / 1e5 * 2 * S / Math.max(w, h); return one(`${d}L${pt(e0, r)}A${w / 2 * r} ${h / 2 * r} 0 ${big} 0 ${pt(s0, r)}Z`); }
      return one(d + (n === 'pie' ? `L${w / 2} ${h / 2}Z` : 'Z'));
    }
    case 'line': case 'straightConnector1': return { paths: [{ d: `M0 0L${w} ${h}`, fill: false, stroke: true }], line: [[0, 0], [w, h]] };
    case 'bentConnector2': return { paths: [{ d: `M0 0H${w}V${h}`, fill: false, stroke: true }], line: [[w, 0], [w, h]], from: [[w, 0], [0, 0]] };
    case 'bentConnector3': case 'bentConnector4': case 'bentConnector5': { const x = w * a('adj1', 50000); return { paths: [{ d: `M0 0H${x}V${h}H${w}`, fill: false, stroke: true }], line: [[x, h], [w, h]], from: [[x, 0], [0, 0]] }; }
    case 'curvedConnector2': return { paths: [{ d: `M0 0C${w / 2} 0 ${w} ${h / 2} ${w} ${h}`, fill: false, stroke: true }], line: [[w, h * .6], [w, h]], from: [[w * .4, 0], [0, 0]] };
    case 'curvedConnector3': case 'curvedConnector4': case 'curvedConnector5': return { paths: [{ d: `M0 0C${w / 2} 0 ${w / 2} ${h} ${w} ${h}`, fill: false, stroke: true }], line: [[w * .7, h], [w, h]], from: [[w * .3, 0], [0, 0]] };
    case 'leftBrace': return { paths: [{ d: `M${w} 0C${w * .3} 0 ${w} ${h / 2} 0 ${h / 2}C${w} ${h / 2} ${w * .3} ${h} ${w} ${h}`, fill: false, stroke: true }] };
    case 'rightBrace': return { paths: [{ d: `M0 0C${w * .7} 0 0 ${h / 2} ${w} ${h / 2}C0 ${h / 2} ${w * .7} ${h} 0 ${h}`, fill: false, stroke: true }] };
    case 'leftBracket': return { paths: [{ d: `M${w} 0Q0 0 0 ${h * .08}V${h * .92}Q0 ${h} ${w} ${h}`, fill: false, stroke: true }] };
    case 'rightBracket': return { paths: [{ d: `M0 0Q${w} 0 ${w} ${h * .08}V${h * .92}Q${w} ${h} 0 ${h}`, fill: false, stroke: true }] };
    case 'rect': case 'flowChartProcess': case 'textRect': return one(poly([0, 0], [w, 0], [w, h], [0, h]), [0, 0, w, h]);
  }
  return { ...one(poly([0, 0], [w, 0], [w, h], [0, h]), [0, 0, w, h]), unknown: n };
}

/** Build the SVG for one shape. */
export function drawShape(geo, w, hh, fill, line) {
  const g = s('svg', { width: Math.max(w, 1), height: Math.max(hh, 1), style: 'position:absolute;left:0;top:0;overflow:visible' });
  if (fill?.defs) g.append(s('defs', null, fill.defs.cloneNode(true)));
  for (const p of geo.paths) g.append(s('path', {
    d: p.d, fill: p.fill && fill ? fill.ref || fill.css : 'none', 'fill-rule': 'evenodd',
    stroke: p.stroke && line?.css ? line.css : 'none', 'stroke-width': line?.w ?? 1,
    'stroke-dasharray': line?.dash ? line.dash.map(v => v * (line.w ?? 1)).join(' ') : null, 'stroke-linejoin': 'round', 'stroke-linecap': line?.cap,
  }));
  const tip = (type, [x0, y0], [x, y]) => {
    if (!type || type === 'none' || !line?.css) return;
    const t = Math.atan2(y - y0, x - x0), L = Math.max(6, (line.w ?? 1) * 3.4), W = L * .5, q = (u, v) => `${x + u * Math.cos(t) - v * Math.sin(t)} ${y + u * Math.sin(t) + v * Math.cos(t)}`;
    if (type === 'oval') g.append(s('circle', { cx: x, cy: y, r: W, fill: line.css }));
    else if (type === 'diamond') g.append(s('path', { d: `M${q(W, 0)}L${q(0, W)}L${q(-W, 0)}L${q(0, -W)}Z`, fill: line.css }));
    else if (type === 'arrow') g.append(s('path', { d: `M${q(-L, W)}L${q(0, 0)}L${q(-L, -W)}`, fill: 'none', stroke: line.css, 'stroke-width': line.w ?? 1 }));
    else g.append(s('path', { d: `M${q(line.w * .3 || 0, 0)}L${q(-L, W)}L${q(-L, -W)}Z`, fill: line.css }));
  };
  if (geo.line) { tip(line?.tail, geo.line[0], geo.line[1]); tip(line?.head, ...(geo.from || [geo.line[1], geo.line[0]])); }
  return g;
}

/* ----- bullets written with symbol fonts ----- */
const WING = { 'l': '\u25CF', 'n': '\u25A0', 'q': '\u2751', 'o': '\u25A1', 'v': '\u2756', 'u': '\u25C6', 'w': '\u2B25', 'à': '\u2192', 'Ø': '\u27A2', 'ü': '\u2713', '§': '\u25AA', 'ð': '\u21E8', 'è': '\u2794', 'û': '\u2717', 'J': '\u263A', 'L': '\u2639', '¨': '\u25FB', 'þ': '\u2611', 'ý': '\u2612', '«': '\u2605', '\u009F': '\u2022', '•': '\u2022', '®': '\u2192', 'ß': '\u2190', 'á': '\u2191', 'â': '\u2193', 'Ÿ': '\u2022', '´': '\u2756', 'F': '\u261E', '(': '\u260E', '!': '\u270F' };
const SYM = { '·': '\u2022', '®': '\u2192', '¬': '\u2190', '\u00AD': '\u2191', '¯': '\u2193', '«': '\u2194', '£': '\u2264', '³': '\u2265', '¹': '\u2260', '»': '\u2248', '´': '\u00D7', '¸': '\u00F7', '°': '\u00B0', '±': '\u00B1', '¥': '\u221E', 'Ö': '\u221A', 'S': '\u03A3', 'D': '\u0394', 'a': '\u03B1', 'b': '\u03B2', 'g': '\u03B3', 'd': '\u03B4', 'p': '\u03C0', 'q': '\u03B8', 'l': '\u03BB', 'm': '\u03BC', 's': '\u03C3', 'w': '\u03C9', 'W': '\u03A9', 'Þ': '\u21D2', '\\': '\u2234', 'Î': '\u2208', '"': '\u2200', '$': '\u2203' };
export function symbol(ch, font) {
  const c = ch.codePointAt(0), base = c >= 0xF000 && c <= 0xF0FF ? String.fromCharCode(c - 0xF000) : ch;
  if (/wingdings|webdings/i.test(font || '')) return WING[base] || '\u2022';
  if (/symbol/i.test(font || '')) return SYM[base] || base;
  return base === ch ? ch : SYM[base] || WING[base] || '\u2022';
}
export const unsym = (t, font) => /wingdings|webdings|symbol/i.test(font || '') || /[\uF020-\uF0FF]/.test(t) ? [...t].map(c => c === ' ' ? c : symbol(c, font)).join('') : t;

/** Pictures: apply the crop stored in the file. */
export function cropOf(blipFill) {
  const r = kid(blipFill, 'srcRect');
  if (!r) return null;
  const v = ['l', 't', 'r', 'b'].map(k => num(r, k) / 1e5);
  return v.some(x => x > 0.0005) && v[0] + v[2] < 1 && v[1] + v[3] < 1 ? v.map(x => Math.max(0, x)).join() : null;
}
export const missing = (w, hh, text) => h('div', { style: { width: w + 'px', height: hh + 'px', border: '1px dashed #888', color: '#555', fontSize: '11px', padding: '4px', overflow: 'hidden', display: 'inline-block', textAlign: 'center' } }, text);

/** Excel number format -> text. Signs such as £ and € are quoted first, because the library expects that. */
const codes = new Map();
export function formatNumber(code, v, opts) {
  if (typeof code === 'string') {
    if (!codes.has(code)) codes.set(code, code.replace(/"[^"]*"|\[[^\]]*\]|\\.|[^\x00-\x7F]+/g, m => m.charCodeAt(0) > 127 ? `"${m}"` : m));
    code = codes.get(code);
  }
  try { return window.SSF.format(code, v, opts); } catch { return String(+v.toPrecision(10)); }
}
