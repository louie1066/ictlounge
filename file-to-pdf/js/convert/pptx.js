// PowerPoint reader: rebuilds each slide with positioned text, shapes, tables, pictures and charts.
import { UserError, h, s, breathe, loadScript } from './util.js';
import { openOffice, readTheme, colour, fillOf, lineOf, gradient, geometry, drawShape, cropOf, missing, unsym, symbol, kid, kids, dig, at, num, flag, rid, EMU } from './ooxml.js';
import { stage, imagesReady } from './stage.js';
import { useOurFonts, loadFont } from './fonts.js';
import { walk } from './walk.js';
import { paperOf, marginOf } from './paginate.js';
import { drawChart } from './chart.js';

const CSS = `.page{overflow:hidden}.sh{position:absolute}.tb{position:absolute;display:flex;flex-direction:column}.tb p{margin:0;white-space:pre-wrap;overflow-wrap:break-word}.nw p{white-space:pre}.bu{display:inline-block;text-indent:0;white-space:pre}
table{border-collapse:collapse;table-layout:fixed;position:absolute;left:0;top:0}td{padding:0;overflow-wrap:break-word}td p{margin:0;white-space:pre-wrap}`;
const NS_CHART = /\/chart$/;
const AUTO = { arabicPeriod: n => n + '.', arabicParenR: n => n + ')', arabicParenBoth: n => `(${n})`, arabicPlain: n => n + '', alphaLcPeriod: n => abc(n) + '.', alphaLcParenR: n => abc(n) + ')', alphaLcParenBoth: n => `(${abc(n)})`, alphaUcPeriod: n => abc(n).toUpperCase() + '.', alphaUcParenR: n => abc(n).toUpperCase() + ')', romanLcPeriod: n => roman(n) + '.', romanUcPeriod: n => roman(n).toUpperCase() + '.', romanLcParenR: n => roman(n) + ')', romanUcParenR: n => roman(n).toUpperCase() + ')' };
export const abc = n => { let t = ''; for (; n > 0; n = Math.floor((n - 1) / 26)) t = String.fromCharCode(97 + (n - 1) % 26) + t; return t; };
export const roman = n => { let t = ''; for (const [v, r] of [[1000, 'm'], [900, 'cm'], [500, 'd'], [400, 'cd'], [100, 'c'], [90, 'xc'], [50, 'l'], [40, 'xl'], [10, 'x'], [9, 'ix'], [5, 'v'], [4, 'iv'], [1, 'i']]) while (n >= v) { t += r; n -= v; } return t; };

export async function pptx(file, pdf, set, { notes, progress, signal }) {
  const o = await openOffice(file, 'pptx');
  await loadScript('ssf.js'); await loadFont('Carlito', false, false);
  const pres = await o.xml(o.main), prel = await o.rels(o.main);
  const sz = kid(pres, 'sldSz'), W = num(sz, 'cx', 9144000) / EMU, H = num(sz, 'cy', 6858000) / EMU;
  const ids = kids(kid(pres, 'sldIdLst'), 'sldId').map(e => prel.get(rid(e))?.target).filter(p => p && o.has(p));
  if (!ids.length) throw new UserError('This presentation has no slides.');
  const [w, hh] = paperOf(set, W >= H ? 'landscape' : 'portrait'), m = marginOf(set, 0);
  const k = Math.min((w - 2 * m) / W, (hh - 2 * m) / H);
  const R = new Slides(o, pres, W, H);
  R.tables = await o.xml(o.byType(prel, 'tableStyles')?.target);
  let hidden = 0, done = 0;
  const swapped = new Set();
  for (const path of ids) {
    const x = await o.xml(path);
    if (at(x, 'show') === '0') { hidden++; done++; continue; }
    const box = stage(W, CSS);
    box.style.height = H + 'px';
    const bg = await R.slide(path, x, box);
    for (const f of await useOurFonts(box)) swapped.add(f);
    await imagesReady(box);
    fitText(box);
    const list = await walk(box, { signal });
    const page = pdf.addPage(w, hh), at0 = { x: (w - W * k) / 2, y: (hh - H * k) / 2 };
    if (bg && m === 0) await pdf.draw(page, [{ k: 'r', x: 0, y: 0, w, h: hh, color: bg, a: bg.a, box: [0, 0, w, hh] }], { x0: 0, y0: 0, x1: w, y1: hh }, { x: 0, y: 0 }, 1);
    await pdf.draw(page, list.items, { x0: 0, y0: 0, x1: W, y1: H }, at0, k, { clip: true });
    pdf.closePage(page);
    progress(++done / ids.length, `Slide ${done} of ${ids.length}`);
    await breathe(signal, true);
    o.cx.delete(path);
  }
  if (hidden) notes.push(`${hidden} hidden slide${hidden > 1 ? 's were' : ' was'} left out.`);
  if (R.motion) notes.push('Animations, video and sound cannot be shown in a PDF, so slides appear in their final state.');
  if (o.badPics) notes.push('Some pictures use a format that browsers cannot show (EMF, WMF or TIFF). Their place is marked.');
  if (R.badCharts) notes.push(`${R.badCharts} chart${R.badCharts > 1 ? 's use types' : ' uses a type'} that cannot be redrawn. ${R.badCharts > 1 ? 'Their places are' : 'Its place is'} marked.`);
  fontNote(swapped, notes);
}
export function fontNote(sw, notes) { if (sw.size) notes.push(`These fonts were replaced with similar free ones: ${[...sw].slice(0, 6).join(', ')}${sw.size > 6 ? ' and others' : ''}. Text may look a little different.`); }

/** Boxes set to "shrink text" are shrunk again if our fonts are a little wider. */
function fitText(box) {
  for (const t of box.querySelectorAll('.fit')) {
    const max = parseFloat(t.dataset.h);
    let z = 1;
    while (t.scrollHeight > max + 2 && z > 0.5) { z -= 0.05; for (const e of t.querySelectorAll('[data-z]')) e.style.fontSize = e.dataset.z * z + 'px'; }
  }
}

class Slides {
  constructor(o, pres, W, H) { this.o = o; this.pres = pres; this.W = W; this.H = H; this.badCharts = 0; this.layouts = new Map(); }
  async parts(path) {
    const rel = await this.o.rels(path), lay = this.o.byType(rel, 'slideLayout')?.target, lrel = lay ? await this.o.rels(lay) : new Map();
    const mas = this.o.byType(lrel, 'slideMaster')?.target, mrel = mas ? await this.o.rels(mas) : new Map(), th = this.o.byType(mrel, 'theme')?.target;
    return { rel, lay, lrel, mas, mrel, lx: await this.o.xml(lay), mx: await this.o.xml(mas), theme: readTheme(await this.o.xml(th)), trel: th ? await this.o.rels(th) : new Map() };
  }
  async slide(path, x, box) {
    const p = await this.parts(path);
    const map = {}; for (const a of kid(p.mx, 'clrMap')?.attributes || []) map[a.localName] = a.value;
    for (const l of [p.lx, x]) for (const a of dig(l, 'clrMapOvr', 'overrideClrMapping')?.attributes || []) map[a.localName] = a.value;
    const env = this.env = { theme: p.theme, map };
    this.p = p; this.num = [...(await this.o.rels(this.o.main)).values()].filter(r => /\/slide$/.test(r.type)).length;
    this.index = kids(kid(this.pres, 'sldIdLst'), 'sldId').findIndex(e => this.o.cr.get(this.o.main).get(rid(e))?.target === path) + num(this.pres, 'firstSlideNum', 1);
    if (kid(x, 'timing') || kid(x, 'transition')) this.motion = true;
    let page = null;
    for (const [root, rel] of [[x, p.rel], [p.lx, p.lrel], [p.mx, p.mrel]]) {
      const b = dig(root, 'cSld', 'bg'); if (!b) continue;
      let f = fillOf(kid(b, 'bgPr'), env), r = rel;
      const ref = kid(b, 'bgRef');
      if (ref) { const i = num(ref, 'idx'), e = { ...env, ph: colour(ref, env) }, n = i > 1000 ? p.theme.bgFills[i - 1001] : p.theme.fills[i - 1]; f = n ? fillOf({ children: [n] }, e) : { css: e.ph }; r = p.trel; }
      if (f) page = await this.background(f, r, box);
      break;
    }
    const seen = at(x, 'showMasterSp') !== '0', lseen = at(p.lx, 'showMasterSp') !== '0';
    if (seen && lseen && p.mx) await this.tree(dig(p.mx, 'cSld', 'spTree'), box, { rel: p.mrel, bare: true });
    if (seen && p.lx) await this.tree(dig(p.lx, 'cSld', 'spTree'), box, { rel: p.lrel, bare: true });
    await this.tree(dig(x, 'cSld', 'spTree'), box, { rel: p.rel });
    return page;
  }
  async background(f, rel, box) {
    if (f.picture) {
      const u = await this.o.picture(rel.get(rid(kid(f.picture, 'blip')))?.target);
      if (u) {
        // Fill the slide: cut off what sticks out, never stretch.
        const i = h('img', { src: u, style: { position: 'absolute', left: 0, top: 0, width: this.W + 'px', height: this.H + 'px' } });
        try { await i.decode(); const a = i.naturalWidth / i.naturalHeight, b = this.W / this.H, c = a > b ? (1 - b / a) / 2 : 0, d = a > b ? 0 : (1 - a / b) / 2; if (!kid(f.picture, 'stretch') || c || d) i.dataset.crop = [c, d, c, d].join(); } catch { return null; }
        box.append(i);
      }
      return null;
    }
    box.append(drawShape({ paths: [{ d: `M0 0H${this.W}V${this.H}H0Z`, fill: true }] }, this.W, this.H, f, null));
    if (f.defs) return null;
    const m = /rgba?\((\d+), ?(\d+), ?(\d+)/.exec(f.css);
    return m ? { r: m[1] / 255, g: m[2] / 255, b: m[3] / 255, a: 1 } : null;
  }

  /** Draw a list of objects. `c.g` maps group units to slide pixels. */
  async tree(t, box, c) {
    for (let e of t ? t.children : []) {
      if (e.localName === 'AlternateContent') { const ch = kid(e, 'Choice'), fb = kid(e, 'Fallback'); const pick = ch?.firstElementChild && /^(sp|pic|graphicFrame|grpSp|cxnSp)$/.test(ch.firstElementChild.localName) && !/^(p14|am3d|cx\d*|aink|iact|we)/.test(at(ch, 'Requires') || '') ? ch : fb || ch; await this.tree(pick, box, c); continue; }
      if (flag(e.firstElementChild && kid(e.firstElementChild, 'cNvPr'), 'hidden')) continue;
      if (e.localName === 'grpSp') {
        const x = dig(e, 'grpSpPr', 'xfrm'), r = this.rect(x, c.g), ce = kid(x, 'chExt'), co = kid(x, 'chOff');
        const g = r && ce ? { x: r.x, y: r.y, kx: num(ce, 'cx') ? r.w / num(ce, 'cx') : 1 / EMU, ky: num(ce, 'cy') ? r.h / num(ce, 'cy') : 1 / EMU, ox: num(co, 'x'), oy: num(co, 'y') } : c.g;
        let into = box, gg = g;
        if (r && (r.rot || r.flip)) { into = h('div', { class: 'sh', 'data-rot': r.rot || null, 'data-flip': r.flip || null, style: pos(r) }); box.append(into); gg = { ...g, x: 0, y: 0 }; }
        await this.tree(e, into, { ...c, g: gg, fill: fillOf(kid(e, 'grpSpPr'), this.env) || c.fill });
      } else if (e.localName === 'sp' || e.localName === 'cxnSp') await this.shape(e, box, c);
      else if (e.localName === 'pic') await this.pic(e, box, c);
      else if (e.localName === 'graphicFrame') await this.frame(e, box, c);
    }
  }
  rect(x, g) {
    const o = kid(x, 'off'), e = kid(x, 'ext'); if (!o || !e) return null;
    const q = g || { x: 0, y: 0, kx: 1 / EMU, ky: 1 / EMU, ox: 0, oy: 0 };
    return { x: q.x + (num(o, 'x') - q.ox) * q.kx, y: q.y + (num(o, 'y') - q.oy) * q.ky, w: num(e, 'cx') * q.kx, h: num(e, 'cy') * q.ky, rot: num(x, 'rot') / 60000 % 360, flip: (flag(x, 'flipH') ? 'h' : '') + (flag(x, 'flipV') ? 'v' : '') };
  }
  /** The matching placeholders on the layout and master, nearest first. */
  parents(ph) {
    if (!ph) return [];
    const type = at(ph, 'type') || 'body', idx = at(ph, 'idx'), out = [];
    const find = (root, f) => { for (const e of dig(root, 'cSld', 'spTree')?.children || []) { const q = dig(e.firstElementChild, 'nvPr', 'ph'); if (q && f(q)) return e; } };
    const same = { ctrTitle: 'title', subTitle: 'body', obj: 'body' }, norm = t => same[t || 'body'] || t || 'body';
    const l = (idx !== null && find(this.p.lx, q => at(q, 'idx') === idx)) || find(this.p.lx, q => norm(at(q, 'type')) === norm(type) && (idx === null || at(q, 'idx') === null || type !== 'body'));
    if (l) out.push(l);
    const lt = l ? at(dig(l.firstElementChild, 'nvPr', 'ph'), 'type') || type : type;
    const mm = find(this.p.mx, q => norm(at(q, 'type')) === norm(lt)); if (mm) out.push(mm);
    return out;
  }
  async shape(e, box, c) {
    const env = { ...this.env, group: c.fill }, ph = dig(e.firstElementChild, 'nvPr', 'ph'), sp = kid(e, 'spPr');
    if (ph && c.bare) return; // empty prompts on layouts are never shown
    const up = this.parents(ph), chain = [e, ...up];
    let r = null; for (const q of chain) if ((r = this.rect(kid(kid(q, 'spPr'), 'xfrm'), q === e ? c.g : null))) break;
    if (!r) return;
    const st = kid(e, 'style'), first = f => { for (const q of chain) { const v = f(kid(q, 'spPr')); if (v !== undefined) return v; } };
    const ref = n => { const q = kid(st, n), i = num(q, 'idx'); return { i, env: { ...env, ph: colour(q, env) } }; };
    let fill = first(q => fillOf(q, env)), line = first(q => lineOf(kid(q, 'ln'), env));
    if (fill === undefined && st) { const q = ref('fillRef'); if (q.i) fill = this.env.theme.fills[q.i - 1] ? fillOf({ children: [this.env.theme.fills[q.i - 1]] }, q.env) : { css: q.env.ph }; }
    if (line !== null && st) { const q = ref('lnRef'); if (q.i || line) { const b = lineOf(this.env.theme.lines[q.i - 1], q.env) || {}; line = { ...b, ...Object.fromEntries(Object.entries(line || {}).filter(([, v]) => v !== undefined)) }; line.css ||= q.env.ph; } }
    if (line && !line.css) line = line.w ? { ...line, css: colour({ localName: 'x', children: [] }, env) || 'rgb(0, 0, 0)' } : null;
    const el = h('div', { class: 'sh', 'data-rot': r.rot || null, 'data-flip': r.flip || null, style: pos(r) });
    const gsp = chain.map(q => kid(q, 'spPr')).find(q => kid(q, 'prstGeom') || kid(q, 'custGeom')) || sp, geo = geometry(gsp, r.w, r.h);
    if (fill?.picture) { await this.picture(fill.picture, r, el, c.rel, geo); fill = null; }
    if (fill || line) el.append(drawShape(geo, r.w, r.h, fill, line));
    box.append(el);
    const tx = kid(e, 'txBody') || (e.localName === 'sp' ? kid(e, 'txbx') : null);
    if (tx && /\S/.test(tx.textContent) || tx?.getElementsByTagNameNS('*', 'fld').length) {
      const type = ph ? at(ph, 'type') || 'body' : 'other';
      const col = st ? colour(kid(st, 'fontRef'), env) : null, major = at(kid(st, 'fontRef'), 'idx') === 'major';
      const t = this.text(tx, up.map(q => kid(q, 'txBody')).filter(Boolean), type, r, geo.rect, { col, major });
      // Text on a mirrored shape is not mirrored itself.
      if (r.flip) { t.dataset.flip = r.flip; if (r.flip.includes('v')) t.dataset.rot = 0; }
      el.append(t);
    }
  }
  styles(type) {
    const ts = kid(this.p.mx, 'txStyles');
    return /^(title|ctrTitle)$/.test(type) ? kid(ts, 'titleStyle') : /^(body|obj|subTitle|tbl|chart|pic|dgm|media|clipArt)$/.test(type) ? kid(ts, 'bodyStyle') : /^(other|dt|ftr|sldNum)$/.test(type) ? (type === 'other' ? kid(this.pres, 'defaultTextStyle') : kid(ts, 'otherStyle')) : null;
  }
  text(tx, ups, type, r, rect, o = {}) {
    const bp = [tx, ...ups].map(t => kid(t, 'bodyPr')), get = (n, d) => { for (const b of bp) { const v = at(b, n); if (v !== null) return v; } return d; };
    const ins = ['lIns', 'tIns', 'rIns', 'bIns'].map((n, i) => +get(n, i % 2 ? 45720 : 91440) / EMU);
    const [a, b, c, d] = rect || [0, 0, r.w, r.h], vert = get('vert', 'horz'), wrap = get('wrap', 'square') !== 'none';
    let fit = null; for (const q of bp) if (kid(q, 'normAutofit') || kid(q, 'noAutofit') || kid(q, 'spAutoFit')) { fit = kid(q, 'normAutofit'); break; }
    const scale = num(fit, 'fontScale', 100000) / 1e5, less = num(fit, 'lnSpcReduction', 0) / 1e5;
    let W = Math.max(1, c - a), H = Math.max(1, d - b), x = a, y = b, turn = 0;
    if (/^(vert|vert270|eaVert|mongolianVert|wordArtVert)/.test(vert)) { turn = vert === 'vert270' ? 270 : 90; x = a + (W - H) / 2; y = b + (H - W) / 2; [W, H] = [H, W]; }
    turn += num(bp[0], 'rot') / 60000;
    const el = h('div', { class: 'tb' + (wrap ? '' : ' nw') + (fit ? ' fit' : ''), 'data-rot': turn || null, 'data-h': fit ? H : null, style: { left: x + 'px', top: y + 'px', width: W + 'px', height: H + 'px', padding: ins.map((_, i) => ins[[1, 2, 3, 0][i]] + 'px').join(' '), justifyContent: { ctr: 'center', b: 'flex-end' }[get('anchor', 't')] || 'flex-start' } });
    const cols = +get('numCol', 1);
    let into = el;
    if (cols > 1) { into = h('div', { style: { columnCount: cols, columnGap: +get('spcCol', 0) / EMU + 'px', height: '100%', columnFill: 'auto' } }); el.append(into); }
    if (!wrap) el.style.alignItems = 'stretch';
    this.paras(tx, ups, this.styles(type), into, { ...o, scale, less });
    if (!wrap) for (const p of into.children) { const al = p.style.textAlign; p.style.alignSelf = al === 'center' ? 'center' : al === 'right' ? 'flex-end' : 'flex-start'; }
    return el;
  }
  paras(tx, ups, master, into, o) {
    const env = this.env, counts = {};
    for (const p of kids(tx, 'p')) {
      const pp = kid(p, 'pPr'), lvl = num(pp, 'lvl'), key = `lvl${lvl + 1}pPr`;
      const chain = [pp, kid(kid(tx, 'lstStyle'), key), ...ups.map(u => kid(kid(u, 'lstStyle'), key)), kid(master, key), kid(kid(this.pres, 'defaultTextStyle'), key)].filter(Boolean);
      const A = (n, d) => { for (const q of chain) { const v = at(q, n); if (v !== null) return v; } return d; }, K = re => { for (const q of chain) for (const e of q.children) if (re.test(e.localName)) return e; return null; };
      const rp = chain.map(q => kid(q, 'defRPr')).filter(Boolean);
      const run = pr => {
        const L = pr ? [pr, ...rp] : rp, a = (n, d) => { for (const q of L) { const v = at(q, n); if (v !== null) return v; } return d; };
        const el = n => { for (const q of L) { const v = kid(q, n); if (v) return v; } return null; };
        let col = null; for (const q of L) { if (q !== pr && o.col && rp.indexOf(q) >= 0) { col = o.col; break; } const f = fillOf(q, env); if (f) { col = f.css; break; } }
        const face = at(el('latin'), 'typeface') || (o.major ? '+mj-lt' : '+mn-lt'), ff = face === '+mj-lt' ? env.theme.major : face === '+mn-lt' ? env.theme.minor : face;
        const bl = +a('baseline', 0) / 1e5, z = +a('sz', 1800) / 75 * (o.scale ?? 1), sp = +a('spc', 0) / 75, u = a('u', 'none'), st = a('strike', 'noStrike'), cap = a('cap', 'none');
        const hl = kid(pr, 'highlight');
        return { z, css: { fontFamily: `"${ff}"`, fontSize: (bl ? z * .66 : z) + 'px', fontWeight: a('b') === '1' || a('b') === 'true' ? 700 : 400, fontStyle: a('i') === '1' || a('i') === 'true' ? 'italic' : 'normal', color: col || o.col || colour({ localName: 'solidFill', children: [scheme('tx1')] }, env), textDecorationLine: [u !== 'none' && 'underline', st !== 'noStrike' && 'line-through'].filter(Boolean).join(' ') || 'none', textDecorationStyle: u === 'dbl' || st === 'dblStrike' ? 'double' : /dot/i.test(u) ? 'dotted' : /dash/i.test(u) ? 'dashed' : 'solid', letterSpacing: sp ? sp + 'px' : null, textTransform: cap !== 'none' ? 'uppercase' : null, position: bl ? 'relative' : null, top: bl ? -bl * z + 'px' : null, backgroundColor: hl ? colour(hl, env) : null }, sym: at(kid(pr, 'sym'), 'typeface') };
      };
      const f0 = run(kid(kids(p, 'r')[0], 'rPr')), ls = K(/^lnSpc$/), pct = num(kid(ls, 'spcPct'), 'val', 1e5) / 1e5, gap = n => { const q = K(n); return kid(q, 'spcPts') ? num(kid(q, 'spcPts'), 'val') / 75 : num(kid(q, 'spcPct'), 'val') / 1e5 * f0.z * 1.2; };
      const mar = +A('marL', 0) / EMU, ind = +A('indent', 0) / EMU;
      const el = h('p', { style: { textAlign: { ctr: 'center', r: 'right', just: 'justify', dist: 'justify' }[A('algn', 'l')] || 'left', paddingLeft: mar + 'px', textIndent: ind + 'px', lineHeight: kid(ls, 'spcPts') ? num(kid(ls, 'spcPts'), 'val') / 75 + 'px' : 1.2 * pct * (1 - (o.less || 0)), marginTop: (into.childElementCount ? gap(/^spcBef$/) : 0) + 'px', marginBottom: gap(/^spcAft$/) + 'px', direction: A('rtl') === '1' ? 'rtl' : null } });
      el.style.fontSize = f0.z + 'px'; el.dataset.z = f0.z;
      const has = kids(p, 'r').length || kids(p, 'fld').length, bu = K(/^bu(None|Char|AutoNum|Blip)$/);
      for (const l in counts) if (+l > lvl) delete counts[l];
      if (has && bu && bu.localName !== 'buNone') {
        let t = '\u2022';
        const bf = at(K(/^buFont$/), 'typeface');
        if (bu.localName === 'buChar') t = unsym(at(bu, 'char') || '\u2022', bf);
        else if (bu.localName === 'buAutoNum') { const ty = at(bu, 'type'); const q = counts[lvl]; counts[lvl] = q && q.t === ty ? { t: ty, n: q.n + 1 } : { t: ty, n: num(bu, 'startAt', 1) }; t = (AUTO[ty] || AUTO.arabicPeriod)(counts[lvl].n); }
        if (bu.localName !== 'buAutoNum') delete counts[lvl];
        const bz = K(/^buSz(Pct|Pts)$/), z = bz?.localName === 'buSzPct' ? f0.z * num(bz, 'val', 1e5) / 1e5 : bz ? num(bz, 'val') / 75 : f0.z;
        const b = h('span', { class: 'bu', 'data-z': z }, t);
        Object.assign(b.style, { minWidth: Math.max(0, -ind) + 'px', fontSize: z + 'px', color: colour(K(/^buClr$/), env) || f0.css.color, fontFamily: bu.localName === 'buAutoNum' ? f0.css.fontFamily : 'Arial', fontWeight: bu.localName === 'buAutoNum' ? f0.css.fontWeight : 400 });
        el.append(b);
      } else if (has) delete counts[lvl];
      for (const e of p.children) {
        if (e.localName === 'br') { el.append(h('br')); continue; }
        if (e.localName === 'AlternateContent' || e.localName === 'm') { const t = (kid(e, 'Choice') || e).textContent; if (t) el.append(t); continue; }
        if (e.localName !== 'r' && e.localName !== 'fld') continue;
        const pr = kid(e, 'rPr'), q = run(pr);
        let t = kid(e, 't')?.textContent ?? '';
        if (e.localName === 'fld' && at(e, 'type') === 'slidenum') t = String(this.index);
        if (!t) continue;
        const lk = kid(pr, 'hlinkClick'), url = lk && this.p.rel.get(rid(lk)), ok = url?.external && /^(https?|mailto):/i.test(url.target);
        const sp = h(ok ? 'a' : 'span', { href: ok ? url.target : null, 'data-z': parseFloat(q.css.fontSize) }, unsym(t.replace(/[\v\u000B]/g, '\n').replace(/[\uF020-\uF0FF]/g, c => q.sym ? symbol(c, q.sym) : c), (/^"?(wingdings|symbol|webdings)/i.test(q.css.fontFamily) ? q.css.fontFamily : '')));
        Object.assign(sp.style, q.css);
        if (lk) { sp.style.textDecorationLine = 'underline'; if (!kid(pr, 'solidFill')) sp.style.color = colour({ localName: 'solidFill', children: [scheme('hlink')] }, env); }
        el.append(sp);
      }
      if (!has && !el.childNodes.length) { const q = run(kid(p, 'endParaRPr')); el.style.fontSize = q.z + 'px'; el.dataset.z = q.z; el.style.minHeight = (parseFloat(el.style.lineHeight) < 5 ? parseFloat(el.style.lineHeight) : 1.2) + 'em'; }
      into.append(el);
    }
  }
  async picture(bf, r, el, rel, geo) {
    const t = rel.get(rid(kid(bf, 'blip'))), u = t && !t.external ? await this.o.picture(t.target) : null;
    if (!u) { el.append(missing(r.w, r.h, t?.external ? 'Linked picture (not in this file)' : 'Picture in a format browsers cannot show')); return; }
    const i = h('img', { src: u, 'data-crop': cropOf(bf), style: { position: 'absolute', left: 0, top: 0, width: r.w + 'px', height: r.h + 'px' } });
    const al = kid(kid(bf, 'blip'), 'alphaModFix'); if (al) i.style.opacity = num(al, 'amt', 1e5) / 1e5;
    el.append(i);
    return i;
  }
  async pic(e, box, c) {
    const nv = dig(e.firstElementChild, 'nvPr'), ph = kid(nv, 'ph');
    if (kid(nv, 'videoFile') || kid(nv, 'audioFile')) this.motion = true;
    let r = this.rect(dig(e, 'spPr', 'xfrm'), c.g); if (!r) for (const q of this.parents(ph)) if ((r = this.rect(dig(q, 'spPr', 'xfrm')))) break;
    if (!r) return;
    const el = h('div', { class: 'sh', 'data-rot': r.rot || null, 'data-flip': r.flip || null, style: pos(r) });
    const f = fillOf(kid(e, 'spPr'), this.env), l = lineOf(dig(e, 'spPr', 'ln'), this.env), geo = geometry(kid(e, 'spPr'), r.w, r.h);
    if (f && !f.picture) el.append(drawShape(geo, r.w, r.h, f, null));
    await this.picture(kid(e, 'blipFill'), r, el, c.rel, geo);
    if (l?.css) el.append(drawShape(geo, r.w, r.h, null, l));
    box.append(el);
  }
  async frame(e, box, c) {
    let r = this.rect(kid(e, 'xfrm'), c.g); if (!r) for (const q of this.parents(dig(e.firstElementChild, 'nvPr', 'ph'))) if ((r = this.rect(dig(q, 'spPr', 'xfrm')))) break;
    const d = dig(e, 'graphic', 'graphicData'); if (!r || !d) return;
    const el = h('div', { class: 'sh', style: pos(r) }), uri = at(d, 'uri') || '';
    box.append(el);
    if (kid(d, 'tbl')) return this.table(kid(d, 'tbl'), el, r);
    if (NS_CHART.test(uri)) {
      const x = await this.o.xml(c.rel.get(rid(kid(d, 'chart')))?.target), g = x && drawChart(x, r.w, r.h, this.env);
      if (g) el.append(g); else { this.badCharts++; el.append(missing(r.w, r.h, 'Chart: this type cannot be redrawn')); }
      return;
    }
    if (/diagram$/.test(uri)) {
      // SmartArt: PowerPoint keeps a ready-made drawing of it, which we use.
      const id = d.firstElementChild && [...d.firstElementChild.attributes].find(a => a.localName === 'dm')?.value, dm = await this.o.xml(c.rel.get(id)?.target);
      const dsp = dm && [...dm.getElementsByTagNameNS('*', 'dataModelExt')].map(q => c.rel.get(at(q, 'relId'))?.target)[0] || [...c.rel.values()].find(q => /diagramDrawing$/.test(q.type))?.target, x = await this.o.xml(dsp);
      if (x) return this.tree(kid(x, 'spTree'), el, { rel: await this.o.rels(dsp), g: { x: 0, y: 0, kx: 1 / EMU, ky: 1 / EMU, ox: 0, oy: 0 } });
    }
    const pic = d.getElementsByTagNameNS('*', 'pic')[0];
    if (pic && kid(pic, 'blipFill')) return void await this.picture(kid(pic, 'blipFill'), r, el, c.rel);
    if (/chartex/.test(uri)) this.badCharts++;
    el.append(missing(r.w, r.h, 'This object cannot be shown'));
  }
  table(t, el, r) {
    const env = this.env, pr = kid(t, 'tblPr'), cols = kids(kid(t, 'tblGrid'), 'gridCol').map(g => num(g, 'w') / EMU), rows = kids(t, 'tr');
    const sum = cols.reduce((a, b) => a + b, 0) || 1, kx = r.w && Math.abs(sum - r.w) > 2 && sum > r.w ? r.w / sum : 1;
    const id = kid(pr, 'tableStyleId')?.textContent, style = this.tableStyle(id);
    const T = h('table', { style: { width: sum * kx + 'px' } }, h('colgroup', null, cols.map(w => h('col', { style: { width: w * kx + 'px' } }))));
    const F = n => flag(pr, n), last = rows.length - 1, lc = cols.length - 1;
    rows.forEach((tr, ri) => {
      const R = h('tr', { style: { height: num(tr, 'h') / EMU + 'px' } });
      kids(tr, 'tc').forEach((tc, ci) => {
        if (flag(tc, 'hMerge') || flag(tc, 'vMerge')) return;
        const p = kid(tc, 'tcPr'), parts = [];
        if (style) {
          parts.push(style.wholeTbl);
          const br = ri - (F('firstRow') ? 1 : 0), bc = ci - (F('firstCol') ? 1 : 0);
          if (F('bandRow') && br >= 0) parts.push(br % 2 ? style.band2H : style.band1H);
          if (F('bandCol') && bc >= 0) parts.push(bc % 2 ? style.band2V : style.band1V);
          if (F('lastCol') && ci === lc) parts.push(style.lastCol); if (F('firstCol') && ci === 0) parts.push(style.firstCol);
          if (F('lastRow') && ri === last) parts.push(style.lastRow); if (F('firstRow') && ri === 0) parts.push(style.firstRow);
        }
        const S = Object.assign({}, ...parts.filter(Boolean)), f = fillOf(p, env), css = { backgroundColor: f === null ? null : f?.css || S.fill };
        const edge = (n, ln, i) => { const l = lineOf(kid(p, ln), env), q = l === undefined ? S[i] : l; css['border' + n] = q?.css ? `${q.w || 1}px ${q.dash ? 'dashed' : 'solid'} ${q.css}` : null; };
        const cs = num(tc, 'gridSpan', 1), rs = num(tc, 'rowSpan', 1);
        edge('Left', 'lnL', ci === 0 ? 'left' : 'inV'); edge('Right', 'lnR', ci + cs - 1 === lc ? 'right' : 'inV'); edge('Top', 'lnT', ri === 0 ? 'top' : ri === 1 && F('firstRow') && style?.firstRow?.bottom ? null : 'inH'); edge('Bottom', 'lnB', S === undefined ? null : ri + rs - 1 === last ? 'bottom' : parts.includes(style?.firstRow) && style?.firstRow?.bottom ? 'bottom' : 'inH');
        const M = (n, d) => num(p, n, d) / EMU + 'px';
        const td = h('td', { colspan: cs > 1 ? cs : null, rowspan: rs > 1 ? rs : null });
        Object.assign(td.style, css, { padding: `${M('marT', 45720)} ${M('marR', 91440)} ${M('marB', 45720)} ${M('marL', 91440)}`, verticalAlign: { ctr: 'middle', b: 'bottom' }[at(p, 'anchor')] || 'top' });
        const box = h('div'), v = at(p, 'vert'); if (v === 'vert') box.style.writingMode = 'vertical-rl';
        this.paras(kid(tc, 'txBody'), [], null, box, { col: S.color, bold: S.bold });
        if (S.bold) for (const e of box.querySelectorAll('[data-z]')) if (!e.matches('.bu,p')) e.style.fontWeight = 700;
        td.append(box); R.append(td);
      });
      T.append(R);
    });
    el.append(T);
  }
  tableStyle(id) {
    if (!id) return null;
    const env = this.env, x = kids(this.tables, 'tblStyle').find(q => at(q, 'styleId') === id);
    const c = (n, ...m) => colour({ localName: 'solidFill', children: [scheme(n, ...m)] }, env);
    if (x) {
      const out = {};
      for (const p of x.children) {
        const tx = kid(p, 'tcTxStyle'), ts = kid(p, 'tcStyle'), b = kid(ts, 'tcBdr'), q = {};
        const f = fillOf(kid(ts, 'fill'), env); if (f) q.fill = f.css; else if (kid(ts, 'fillRef')) q.fill = colour(kid(ts, 'fillRef'), env);
        const col = colour(tx, env); if (col) q.color = col; if (at(tx, 'b') === 'on') q.bold = true;
        for (const [k, n] of [['left', 'left'], ['right', 'right'], ['top', 'top'], ['bottom', 'bottom'], ['insideH', 'inH'], ['insideV', 'inV']]) { const e = kid(b, k); if (e) q[n] = lineOf(kid(e, 'ln'), env) || (kid(e, 'lnRef') ? { css: colour(kid(e, 'lnRef'), env), w: 1 } : null); }
        out[p.localName] = q;
      }
      return out;
    }
    const n = { '5C22544A-7EE6-4342-B048-85BDC9FD1C3A': 'accent1', '21E4AEA4-8DFA-4A89-87EB-49C32662AFE0': 'accent2', 'F5AB1C69-6EDB-4FF4-983F-18BD219EF322': 'accent3', '00A15C55-8517-42AA-B614-E9B94910E393': 'accent4', '7DF18680-E054-41AD-8BC1-D1AEF772440D': 'accent5', '93296810-A885-4BE3-A3E7-6D5BEEA58F35': 'accent6', '073A0DAA-6AF3-43AB-8588-CEC1D06C72B9': 'dk1' }[id.replace(/[{}]/g, '')];
    const tx = c('dk1');
    if (n) { const w = { css: c('lt1'), w: 1.33 }, hd = { fill: c(n), color: c('lt1'), bold: true }; return { wholeTbl: { fill: c(n, ['tint', 20000]), color: tx, left: w, right: w, top: w, bottom: w, inH: w, inV: w }, band1H: { fill: c(n, ['tint', 40000]) }, band1V: { fill: c(n, ['tint', 40000]) }, firstRow: { ...hd, bottom: { css: c('lt1'), w: 4 } }, lastRow: hd, firstCol: hd, lastCol: hd }; }
    if (/2D5ABB26/.test(id)) return { wholeTbl: { color: tx } };
    const l = { css: c('tx1'), w: 1.33 };
    return { wholeTbl: { color: tx, left: l, right: l, top: l, bottom: l, inH: l, inV: l }, firstRow: { bold: true } };
  }
}
/** A colour node made by hand, so built-in styles can use the theme colours too. */
const scheme = (v, ...mods) => {
  const a = (n, val) => ({ localName: n, attributes: [], children: [], getAttribute: k => k === 'val' ? String(val) : null });
  return { ...a('schemeClr', v), children: mods.map(m => a(...m)) };
};
const pos = r => ({ left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px' });
