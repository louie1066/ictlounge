// Word reader: styles, lists, tables, headers, footnotes, columns, pictures, text boxes and charts.
import { UserError, h, breathe, loadScript } from './util.js';
import { openOffice, readTheme, fillOf, lineOf, colour, geometry, drawShape, cropOf, missing, unsym, symbol, kid, kids, dig, at, num, rid, EMU } from './ooxml.js';
import { stage, newBox, imagesReady } from './stage.js';
import { useOurFonts, loadFont, metrics } from './fonts.js';
import { walk } from './walk.js';
import { cutPages, sortByPage, paperOf, marginOf, PAPER } from './paginate.js';
import { drawChart } from './chart.js';
import { fontNote, abc, roman } from './pptx.js';

const ALL = { x0: -9999, y0: -9999, x1: 9999, y1: 9999 }; // a view with no edges
const TW = 15; // twentieths of a point per layout pixel
const CSS = `p{margin:0;white-space:pre-wrap;overflow-wrap:break-word;position:relative}a{color:inherit;text-decoration:none}table{table-layout:fixed;border-collapse:collapse}td{vertical-align:top;overflow-wrap:break-word}
.lb{display:inline-block;text-indent:0;white-space:pre}.tab{display:inline-block;white-space:pre;text-indent:0;text-align:left;overflow:hidden;vertical-align:baseline;height:1em}.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;text-indent:0}.fr>:first-child{border-bottom:1px solid #000;padding:0 3px}.fr>:last-child{padding:0 3px}`;
const HL = { yellow: '#ffff00', green: '#00ff00', cyan: '#00ffff', magenta: '#ff00ff', blue: '#0000ff', red: '#ff0000', darkBlue: '#00008b', darkCyan: '#008b8b', darkGreen: '#006400', darkMagenta: '#800080', darkRed: '#8b0000', darkYellow: '#808000', darkGray: '#a9a9a9', lightGray: '#d3d3d3', black: '#000000', white: '#ffffff' };
const on = e => { if (!e) return undefined; const v = at(e, 'val'); return !(v === '0' || v === 'false' || v === 'off'); };

export async function docx(file, pdf, set, { notes, progress, signal }) {
  const o = await openOffice(file, 'docx');
  await loadScript('ssf.js'); await loadFont('Carlito', false, false);
  const root = await o.xml(o.main), rel = await o.rels(o.main), get = async n => o.xml(o.byType(rel, n)?.target);
  const D = new Doc(o, rel, readTheme(await get('theme')));
  D.readStyles(await get('styles')); D.readLists(await get('numbering'));
  const settings = await get('settings'); D.tabEvery = num(kid(settings, 'defaultTabStop'), 'val', 720) / TW;
  D.evenOdd = !!on(kid(settings, 'evenAndOddHeaders'));
  for (const [k, n] of [['foot', 'footnotes'], ['end', 'endnotes']]) { const r = o.byType(rel, n); D[k] = { x: await o.xml(r?.target), part: r?.target, ids: [] }; }
  const body = kid(root, 'body'); if (!body) throw new UserError(o.damaged);
  // Track changes: show the document as if every change were accepted.
  const secs = sections(body), swapped = new Set();
  const flows = groupSections(secs);
  progress(0.05, 'Laying out');
  stage(100, CSS);

  // First pass: lay out every part and find its page breaks. Second pass: draw, now that the page total is known.
  let total = 0;
  for (let i = 0; i < flows.length; i++) {
    const f = flows[i], P = pageSetup(f.pr, set);
    f.P = P;
    // A tall header or footer, or a small margin, must not run into the text.
    let hh = 0, fh = 0;
    for (const k of new Set(['default', ...(f.pr.title ? ['first'] : []), ...(D.evenOdd ? ['even'] : [])])) {
      hh = Math.max(hh, (await D.band(f.pr.heads[k], P, 1, 1, f, null, signal))?.h || 0); fh = Math.max(fh, (await D.band(f.pr.feet[k], P, 1, 1, f, null, signal))?.h || 0);
    }
    if (hh) P.top = Math.max(P.top, Math.min(P.h * 0.4, P.headY + hh * 0.75 + 4)); if (fh) P.bottom = Math.max(P.bottom, Math.min(P.h * 0.4, P.footY + fh * 0.75 + 4));
    P.ch = Math.max(120, (P.h - P.top - P.bottom) / 0.75);
    D.width = P.cw; D.maxH = P.ch;
    f.box = newBox(P.cw); f.notes = []; D.sink = f; D.part = o.main; D.rel = rel;
    for (const s of f.secs) {
      const cols = s.cols;
      let into = f.box;
      if (cols > 1) {
        D.width = (P.cw - s.gap * (cols - 1)) / cols;
        into = h('div', { 'data-cols': '', style: { columnCount: cols, columnGap: s.gap + 'px', columnFill: 'balance', columnRule: s.sep ? '1px solid #000' : null } });
        f.box.append(into);
      }
      await D.blocks(s.els, into, signal);
      D.width = P.cw;
    }
    if (i === flows.length - 1 && D.end.ids.length) {
      f.box.append(h('p', { style: { marginTop: '18px', borderTop: '1px solid #888', width: '33%' } }));
      for (const [id, n] of D.end.ids) await D.note(D.end, id, n, f.box, roman);
    }
    for (const x of f.notes) { x.box = newBox(P.cw); await D.note(D.foot, x.id, x.n, x.box, String); }
    for (const b of [f.box, ...f.notes.map(x => x.box)]) { for (const q of await useOurFonts(b)) swapped.add(q); await imagesReady(b); D.lines(b); D.tabs(b); }
    fitColumns(f.box, P.ch); await useOurFonts(f.box);
    await breathe(signal, true);
    f.list = await walk(f.box, { signal });
    for (const x of f.notes) { x.list = await walk(x.box, { signal }); x.h = x.box.getBoundingClientRect().height; }
    for (const a of f.list.anchors) await D.anchor(a, f, P, signal);
    const room = (a, b) => { let s = 0; for (const x of f.notes) if (x.y >= a - 1 && x.y < b) s += x.h; return s ? s + 14 : 0; };
    const top = f.box.getBoundingClientRect();
    for (const x of f.notes) x.y = x.y0 ?? x.mark.getBoundingClientRect().top - top.top;
    f.pages = cutPages(f.list, P.ch, f.notes.length ? room : null);
    if (!f.pages.length) f.pages = [{ y0: 0, y1: 1, head: null }];
    total += f.pages.length;
    progress(0.05 + 0.45 * (i + 1) / flows.length, 'Laying out');
  }

  let n = 0, shown = 0;
  for (const f of flows) {
    const { P, pr } = f, per = sortByPage(f.list.items, f.pages), k = 0.75;
    if (pr.start !== null) shown = pr.start - 1;
    for (let i = 0; i < f.pages.length; i++) {
      n++; shown++;
      const p = f.pages[i], page = pdf.addPage(P.w, P.h);
      const kind = pr.title && i === 0 ? 'first' : D.evenOdd && shown % 2 === 0 ? 'even' : 'default';
      const under = f.anchors?.filter(a => a.y >= p.y0 - 1 && a.y < p.y1) || [], put = a => pdf.draw(page, a.list.items, ALL, { x: (a.page ? 0 : P.ml) + (a.x - 9999) * k, y: (a.page ? a.py * k : P.top + (a.y - p.y0 + a.dy) * k) - 9999 * k }, k);
      for (const a of under) if (a.behind) await put(a);
      const hd = await D.band(pr.heads[kind], P, shown, total, f, pr.fmt, signal), ft = await D.band(pr.feet[kind], P, shown, total, f, pr.fmt, signal);
      if (hd) await pdf.draw(page, hd.items, ALL, { x: P.ml - 9999 * k, y: P.headY - 9999 * k }, k);
      if (ft) await pdf.draw(page, ft.items, ALL, { x: P.ml - 9999 * k, y: P.h - P.footY - (ft.h + 9999) * k }, k);
      let y = P.top;
      if (p.head) { await pdf.draw(page, f.list.items.filter(t => t.box[1] >= p.head.h0 - 1 && t.box[3] <= p.head.h1 + 1), { x0: -99, x1: 9999, y0: p.head.h0, y1: p.head.h1 }, { x: P.ml - 99 * k, y }, k); y += (p.head.h1 - p.head.h0) * k; }
      await pdf.draw(page, per[i], { x0: -99, x1: P.cw + 400, y0: p.y0, y1: p.y1 }, { x: P.ml - 99 * k, y }, k);
      const fn = f.notes.filter(x => x.y >= p.y0 - 1 && x.y < p.y1);
      if (fn.length) {
        let fy = P.h - P.bottom - fn.reduce((a, x) => a + x.h, 0) * k;
        const g = { r: .4, g: .4, b: .4, a: 1 };
        await pdf.draw(page, [{ k: 'l', x1: 0, y1: 0, x2: 190, y2: 0, w: 1, color: g, a: 1, box: [0, 0, 190, 0] }], { x0: 0, y0: -1, x1: 999, y1: 5 }, { x: P.ml, y: fy - 5 }, k);
        for (const x of fn) { await pdf.draw(page, x.list.items, { x0: -99, y0: 0, x1: 9999, y1: 99999 }, { x: P.ml - 99 * k, y: fy }, k); fy += x.h * k; }
      }
      for (const a of under) if (!a.behind) await put(a);
      pdf.closePage(page);
      progress(0.5 + 0.5 * n / total, `Page ${n} of ${total}`);
      await breathe(signal);
    }
  }
  if (D.badCharts) notes.push('Some charts use a type that cannot be redrawn. Their places are marked.');
  if (o.badPics) notes.push('Some pictures use a format that browsers cannot show (EMF, WMF or TIFF). Their place is marked.');
  if (D.math) notes.push('Equations are shown in a simple form. Check that they are correct.');
  if (D.floats) notes.push('This document has floating pictures or text boxes. They may sit in a slightly different place.');
  fontNote(swapped, notes);
}

/* ---------- pages and sections ---------- */
function sections(body) {
  const out = []; let els = [];
  for (const e of body.children) {
    if (e.localName === 'sectPr') { out.push({ els, x: e }); els = null; break; }
    els.push(e);
    const s = e.localName === 'p' && dig(e, 'pPr', 'sectPr');
    if (s) { out.push({ els, x: s }); els = []; }
  }
  if (els?.length || !out.length) out.push({ els: els || [], x: null });
  let heads = {}, feet = {};
  for (const s of out) {
    const x = s.x, sz = kid(x, 'pgSz'), m = kid(x, 'pgMar'), c = kid(x, 'cols');
    heads = { ...heads }; feet = { ...feet };
    for (const e of kids(x, 'headerReference')) heads[at(e, 'type') || 'default'] = rid(e);
    for (const e of kids(x, 'footerReference')) feet[at(e, 'type') || 'default'] = rid(e);
    s.pr = { w: num(sz, 'w', 11906) / 20, h: num(sz, 'h', 16838) / 20, m: ['top', 'right', 'bottom', 'left'].map((k, i) => Math.abs(num(m, k, 1440)) / 20), hd: num(m, 'header', 708) / 20, ft: num(m, 'footer', 708) / 20, heads, feet, title: !!on(kid(x, 'titlePg')), start: at(kid(x, 'pgNumType'), 'start') !== null ? num(kid(x, 'pgNumType'), 'start') : null, fmt: at(kid(x, 'pgNumType'), 'fmt') };
    s.type = at(kid(x, 'type'), 'val') || 'nextPage';
    s.cols = Math.max(1, num(c, 'num', kids(c, 'col').length || 1)); s.gap = num(c, 'space', 720) / TW; s.sep = c && on(c) && at(c, 'sep') === '1';
  }
  return out;
}
function groupSections(secs) {
  const out = [];
  for (const s of secs) {
    const p = out.at(-1), q = p?.secs.at(-1).pr;
    if (p && s.type === 'continuous' && Math.abs(q.w - s.pr.w) < 2 && Math.abs(q.h - s.pr.h) < 2) p.secs.push(s); else out.push({ secs: [s], pr: s.pr });
  }
  return out;
}
function pageSetup(pr, set) {
  const natural = pr.w > pr.h ? 'landscape' : 'portrait', [w, hh] = paperOf(set, natural), auto = set.margin === 'auto', m = marginOf(set, 0);
  // Keep the document's own margins, scaled down if its page was much bigger (posters) or smaller.
  const s = Math.min(1, PAPER[set.paper][0] / Math.min(pr.w, pr.h) + 0.03);
  const [t, r, b, l] = auto ? pr.m.map(v => v * s) : [m, m, m, m];
  return { w, h: hh, ml: l, top: t, bottom: b, cw: Math.max(120, (w - l - r) / 0.75), ch: Math.max(120, (hh - t - b) / 0.75), headY: auto ? pr.hd * s : Math.min(pr.hd, Math.max(6, m * 0.35)), footY: auto ? pr.ft * s : Math.min(pr.ft, Math.max(6, m * 0.35)) };
}
/** Columns: fill the rest of the page, then carry on with a new set of columns on the next page. */
function fitColumns(box, H) {
  const y = e => e.getBoundingClientRect().top - box.getBoundingClientRect().top;
  for (let c of box.querySelectorAll('[data-cols]')) {
    let start = 0; for (const b of box.querySelectorAll('[data-pb]')) if (y(b) <= y(c) + 1) start = Math.max(start, y(b));
    let used = (y(c) - start) % H;
    for (let i = 0; i < 1000; i++) {
      const R = c.getBoundingClientRect(), free = H - used;
      if (R.height <= free + 1) break;
      const brk = () => h('div', { 'data-pb': '', style: { height: 0 } });
      if (free < 110) { c.before(brk()); used = 0; continue; }
      c.style.height = free + 'px'; c.style.columnFill = 'auto';
      const at0 = beyond(c, R.right + 2); if (!at0) break;
      const g = document.createRange(); g.setStart(...at0); g.setEnd(c, c.childNodes.length);
      const inside = at0[0] !== c, rest = c.cloneNode(false); rest.append(g.extractContents());
      if (!rest.textContent && !rest.querySelector('img,svg')) break;
      rest.style.height = ''; rest.style.columnFill = 'balance';
      if (inside && rest.firstElementChild?.localName === 'p') { // a paragraph cut in two
        const p = rest.firstElementChild, q = c.lastElementChild; p.style.textIndent = 0; p.style.marginTop = 0;
        if (q.style.textAlign === 'justify') q.style.textAlignLast = 'justify';
      }
      c.after(brk(), rest); c.dataset.keep = ''; c = rest; used = 0;
    }
    c.dataset.keep = '';
  }
}
/** The first place in `e` that was pushed past the last column. */
function beyond(e, x) {
  const g = document.createRange();
  for (let i = 0; i < e.childNodes.length; i++) {
    const n = e.childNodes[i];
    if (n.nodeType === 3) {
      const out = k => { g.setStart(n, k); g.setEnd(n, Math.min(n.length, k + 1)); const r = g.getClientRects()[0]; return r && r.left >= x; };
      if (!n.length || !(out(n.length - 1) || out(Math.max(0, n.length - 2)))) continue;
      let a = 0, b = n.length - 1; while (a < b) { const m = (a + b) >> 1; if (out(m)) b = m; else a = m + 1; }
      return [n, a];
    }
    if (n.nodeType !== 1) continue;
    const r = [...n.getClientRects()]; if (!r.length || !r.some(q => q.left >= x)) continue;
    if (r[0].left >= x) return [e, i];
    return beyond(n, x) || [e, i];
  }
  return null;
}

class Doc {
  constructor(o, rel, theme) { this.o = o; this.rel = rel; this.env = { theme, map: {} }; this.st = new Map(); this.memo = new Map(); this.count = {}; this.bands = new Map(); this.badCharts = 0; this.fnNo = 0; this.enNo = 0; this.depth = 0; }

  /* ----- properties ----- */
  pPr(e) {
    const p = {}; if (!e) return p;
    for (const c of e.children) switch (c.localName) {
      case 'pStyle': p.style = at(c, 'val'); break;
      case 'jc': p.jc = at(c, 'val'); break;
      case 'ind': { const g = (...n) => { for (const k of n) { const v = at(c, k); if (v !== null) return parseFloat(v) / TW; } }; const l = g('left', 'start'), r = g('right', 'end'), f = g('firstLine'), hg = g('hanging'); if (l !== undefined) p.l = l; if (r !== undefined) p.r = r; if (hg !== undefined) p.f = -hg; else if (f !== undefined) p.f = f; break; }
      case 'spacing': for (const [k, n] of [['before', 'bf'], ['after', 'af'], ['line', 'line']]) if (at(c, k) !== null) p[n] = num(c, k) / (k === 'line' ? 1 : TW); if (at(c, 'line') !== null) p.rule = at(c, 'lineRule') || 'auto'; if (at(c, 'beforeAutospacing') === '1') p.bf = 18; if (at(c, 'afterAutospacing') === '1') p.af = 18; break;
      case 'keepNext': p.kn = on(c); break; case 'keepLines': p.kl = on(c); break; case 'pageBreakBefore': p.pb = on(c); break;
      case 'contextualSpacing': p.ctx = on(c); break; case 'bidi': p.rtl = on(c); break;
      case 'shd': p.shd = this.shade(c); break;
      case 'pBdr': p.bd = {}; for (const b of c.children) p.bd[b.localName] = this.border(b); break;
      case 'numPr': if (kid(c, 'numId')) p.num = at(kid(c, 'numId'), 'val'); if (kid(c, 'ilvl')) p.lvl = num(kid(c, 'ilvl'), 'val'); break;
      case 'tabs': p.tabs = kids(c, 'tab').map(t => ({ x: num(t, 'pos') / TW, a: at(t, 'val'), lead: at(t, 'leader') })); break;
    }
    return p;
  }
  rPr(e) {
    const r = {}; if (!e) return r;
    for (const c of e.children) switch (c.localName) {
      case 'rStyle': r.style = at(c, 'val'); break;
      case 'b': r.b = on(c); break; case 'i': r.i = on(c); break; case 'caps': r.caps = on(c); break; case 'smallCaps': r.sc = on(c); break;
      case 'strike': case 'dstrike': r.s = on(c); break; case 'vanish': r.hide = on(c); break;
      case 'u': r.u = at(c, 'val') || 'single'; break;
      case 'sz': r.z = num(c, 'val', 20) / 1.5; break;
      case 'color': { const v = at(c, 'val'), t = at(c, 'themeColor'); r.c = t ? this.themed(c, 'themeColor', 'themeTint', 'themeShade') : v && v !== 'auto' ? '#' + v : 'auto'; break; }
      case 'highlight': r.hl = HL[at(c, 'val')] || null; break; case 'shd': r.shd = this.shade(c); break;
      case 'vertAlign': r.v = at(c, 'val'); break; case 'position': r.up = num(c, 'val') / 1.5; break; case 'spacing': r.ls = num(c, 'val') / TW; break;
      case 'rFonts': { const t = at(c, 'asciiTheme') || at(c, 'hAnsiTheme'); r.n = t ? (/^major/.test(t) ? this.env.theme.major : this.env.theme.minor) : at(c, 'ascii') || at(c, 'hAnsi') || r.n; break; }
    }
    return r;
  }
  themed(e, n, t, s) {
    let v = at(e, n); v = { text1: 'dk1', dark1: 'dk1', background1: 'lt1', light1: 'lt1', text2: 'dk2', dark2: 'dk2', background2: 'lt2', light2: 'lt2', hyperlink: 'hlink', followedHyperlink: 'folHlink' }[v] || v;
    const hex = this.env.theme.colours[v]; if (!hex) return at(e, 'val') && at(e, 'val') !== 'auto' ? '#' + at(e, 'val') : 'auto';
    const tint = at(e, t), sh = at(e, s); let p = [0, 2, 4].map(i => parseInt(hex.slice(i, i + 2), 16));
    if (tint) { const k = parseInt(tint, 16) / 255; p = p.map(c => c * k + 255 * (1 - k)); } if (sh) { const k = parseInt(sh, 16) / 255; p = p.map(c => c * k); }
    return `rgb(${p.map(Math.round).join(', ')})`;
  }
  shade(e) {
    if (at(e, 'themeFill')) { const c = this.themed(e, 'themeFill', 'themeFillTint', 'themeFillShade'); if (c !== 'auto') return c; }
    const f = at(e, 'fill'), v = at(e, 'val'), m = /^pct(\d+)/.exec(v || '');
    if (m) { const k = m[1] / 100, a = f && f !== 'auto' ? f : 'FFFFFF', b = at(e, 'color') && at(e, 'color') !== 'auto' ? at(e, 'color') : '000000'; return `rgb(${[0, 2, 4].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k)).join(', ')})`; }
    return v === 'solid' && at(e, 'color') !== 'auto' ? '#' + at(e, 'color') : f && f !== 'auto' ? '#' + f : null;
  }
  border(e) {
    const v = at(e, 'val'); if (!e) return undefined; if (!v || v === 'nil' || v === 'none') return null;
    const c = at(e, 'themeColor') ? this.themed(e, 'themeColor', 'themeTint', 'themeShade') : at(e, 'color'), w = Math.max(0.67, num(e, 'sz', 4) / 6);
    return { css: `${v === 'double' ? Math.max(3, w * 3) : w}px ${v === 'double' ? 'double' : /dot/i.test(v) && !/dash/i.test(v) ? 'dotted' : /dash/i.test(v) ? 'dashed' : 'solid'} ${!c || c === 'auto' ? '#000' : c[0] === 'r' || c[0] === '#' ? c : '#' + c}`, gap: num(e, 'space') / 0.75 };
  }
  readStyles(x) {
    this.base = { p: this.pPr(dig(x, 'docDefaults', 'pPrDefault', 'pPr')), r: { n: 'Times New Roman', z: 13.33, ...this.rPr(dig(x, 'docDefaults', 'rPrDefault', 'rPr')) } };
    for (const s of kids(x, 'style')) {
      const id = at(s, 'styleId'), type = at(s, 'type');
      this.st.set(id, { id, type, up: at(kid(s, 'basedOn'), 'val'), p: this.pPr(kid(s, 'pPr')), r: this.rPr(kid(s, 'rPr')), name: at(kid(s, 'name'), 'val') || '', t: type === 'table' ? { pr: kid(s, 'tblPr'), tc: kid(s, 'tcPr'), when: kids(s, 'tblStylePr') } : null });
      if (at(s, 'default') === '1') this['def_' + type] = id;
    }
  }
  chain(id) { const out = []; for (let s = this.st.get(id), i = 0; s && i < 20; s = this.st.get(s.up), i++) out.unshift(s); return out; }
  style(id) { const k = id || ''; if (!this.memo.has(k)) { const c = this.chain(id), p = {}, r = {}; for (const s of c) { const t = p.tabs; Object.assign(p, s.p); if (t && s.p.tabs) p.tabs = [...t, ...s.p.tabs]; Object.assign(r, s.r); } this.memo.set(k, { p, r }); } return this.memo.get(k); }
  readLists(x) {
    this.abs = new Map(); this.nums = new Map();
    const lvl = l => ({ start: num(kid(l, 'start'), 'val', 1), fmt: at(kid(l, 'numFmt'), 'val') || 'decimal', text: at(kid(l, 'lvlText'), 'val') ?? '', p: this.pPr(kid(l, 'pPr')), r: this.rPr(kid(l, 'rPr')), suff: at(kid(l, 'suff'), 'val') || 'tab', jc: at(kid(l, 'lvlJc'), 'val'), style: at(kid(l, 'pStyle'), 'val'), legal: on(kid(l, 'isLgl')) });
    for (const a of kids(x, 'abstractNum')) { const L = []; for (const l of kids(a, 'lvl')) L[num(l, 'ilvl')] = lvl(l); this.abs.set(at(a, 'abstractNumId'), { L, link: at(kid(a, 'numStyleLink'), 'val') }); }
    for (const n of kids(x, 'num')) { const a = at(kid(n, 'abstractNumId'), 'val'), over = {}; for (const q of kids(n, 'lvlOverride')) over[num(q, 'ilvl')] = { start: kid(q, 'startOverride') ? num(kid(q, 'startOverride'), 'val') : null, lvl: kid(q, 'lvl') ? lvl(kid(q, 'lvl')) : null }; this.nums.set(at(n, 'numId'), { a, over }); }
  }
  /** The list label for a paragraph, and the indent that comes with it. */
  label(p) {
    if (!p.num || p.num === '0') return null;
    const n = this.nums.get(p.num); if (!n) return null;
    let ab = this.abs.get(n.a);
    if (ab?.link && !ab.L.length) { const q = this.style(ab.link).p.num; ab = this.abs.get(this.nums.get(q)?.a) || ab; }
    const i = p.lvl || 0, L = n.over[i]?.lvl || ab?.L[i]; if (!L) return null;
    const c = this.count[n.a] ||= [], seen = this.seen ||= new Set();
    if (n.over[i]?.start != null && !seen.has(p.num + '/' + i)) { seen.add(p.num + '/' + i); c[i] = n.over[i].start - 1; }
    c[i] = c[i] === undefined ? L.start : c[i] + 1; c.length = i + 1;
    if (L.fmt === 'none') return { L, t: L.text.replace(/%\d/g, '') };
    const F = (v, f) => f === 'lowerLetter' ? abc(v) : f === 'upperLetter' ? abc(v).toUpperCase() : f === 'lowerRoman' ? roman(v) : f === 'upperRoman' ? roman(v).toUpperCase() : f === 'decimalZero' ? String(v).padStart(2, '0') : f === 'ordinal' ? v + (['th', 'st', 'nd', 'rd'][v % 100 > 10 && v % 100 < 14 ? 0 : v % 10] || 'th') : /chinese|ideograph|japanese|taiwanese/i.test(f) ? cjkNumber(v) : String(v);
    if (L.fmt === 'bullet') return { L, t: unsym(L.text || '\u2022', L.r.n || (/[\uF000-\uF0FF]/.test(L.text) ? 'Symbol' : '')), bullet: true };
    return { L, t: L.text.replace(/%(\d)/g, (_, d) => { const q = ab.L[d - 1]; if (c[d - 1] === undefined) c[d - 1] = q?.start ?? 1; return F(c[d - 1], L.legal ? 'decimal' : (n.over[d - 1]?.lvl || q)?.fmt); }) };
  }

  /* ----- blocks ----- */
  async blocks(els, into, signal, tbl) {
    let prev = null;
    for (const e of els) {
      const n = e.localName;
      if (n === 'p') prev = await this.para(e, into, tbl, prev);
      else if (n === 'tbl') { await this.table(e, into, signal, prev); prev = null; }
      else if (n === 'sdt') { await this.blocks([...(kid(e, 'sdtContent')?.children || [])], into, signal, tbl); prev = null; }
      else if (n === 'customXml' || n === 'ins' || n === 'moveTo') await this.blocks([...e.children], into, signal, tbl);
      else if (n === 'AlternateContent') await this.blocks([...(kid(e, 'Choice') || kid(e, 'Fallback')).children], into, signal, tbl);
      else if (n === 'altChunk') into.append(h('p', null, '[Part of this document is stored in another format and cannot be shown.]'));
      await breathe(signal);
    }
    // Space after the last paragraph.
    if (prev && into.lastElementChild) into.lastElementChild.style.marginBottom = (prev.af || 0) + 'px';
  }
  async para(e, into, tbl, prev) {
    const pp = kid(e, 'pPr'), own = this.pPr(pp), id = own.style || this.def_paragraph, st = this.style(id);
    const p = { ...this.base.p, ...tbl?.p, ...st.p, ...own };
    // Direct list settings bring their own indents, which rank below the paragraph's own.
    const lb = this.label(p);
    if (lb) { const u = own.num !== undefined ? { ...st.p, ...lb.L.p } : { ...lb.L.p, ...st.p }; for (const k of ['l', 'f', 'r']) p[k] = own[k] ?? u[k] ?? p[k]; }
    p.tabs = [...(st.p.tabs || []), ...(lb?.L.p.tabs || []), ...(own.tabs || [])];
    const r = { ...this.base.r, ...tbl?.r, ...st.r }, mark = { ...r, ...this.runStyle(kid(pp, 'rPr')) };
    const el = h('p'), S = el.style, same = prev && prev.id === id;
    p.id = id;
    const l = p.l || 0, f = p.f || 0;
    S.marginLeft = l + 'px'; S.marginRight = (p.r || 0) + 'px'; S.textIndent = f + 'px';
    S.textAlign = { center: 'center', right: p.rtl ? 'left' : 'right', end: p.rtl ? 'left' : 'right', both: 'justify', distribute: 'justify', left: p.rtl ? 'right' : 'left', start: p.rtl ? 'right' : 'left' }[p.jc] || (p.rtl ? 'right' : 'left');
    if (p.rtl) S.direction = 'rtl';
    // Between two paragraphs Word uses the larger of the two spaces.
    S.marginTop = Math.max(prev ? (prev.ctx && same ? 0 : prev.af || 0) : 0, p.ctx && same ? 0 : p.bf || 0) + 'px';
    if (p.shd) S.backgroundColor = p.shd;
    if (p.bd) for (const [k, n] of [['top', 'Top'], ['bottom', 'Bottom'], ['left', 'Left'], ['right', 'Right']]) { const b = p.bd[k]; if (b) { if (k === 'top' && prev && JSON.stringify(prev.bd) === JSON.stringify(p.bd)) continue; S['border' + n] = b.css; S['padding' + n] = b.gap + 'px'; if (k === 'left') S.marginLeft = l - b.gap + 'px'; if (k === 'right') S.marginRight = (p.r || 0) - b.gap + 'px'; } }
    this.css(el, r); el._ln = [p.line, p.rule]; el._tabs = p.tabs; el._l = l;
    if (p.kn) el.dataset.kn = ''; if (p.kl) el.dataset.keep = '';
    if (p.pb && into.childElementCount) into.append(h('div', { 'data-pb': '' }));
    if (lb && (lb.t || lb.L.suff === 'tab')) {
      const s = h('span', { class: 'lb' }, lb.t || ''), q = { ...mark, u: undefined, s: undefined, ...lb.L.r, style: undefined };
      if (lb.bullet) q.n = 'Arial'; this.css(s, q);
      if (lb.L.suff === 'tab') { if (f < 0) { s.style.minWidth = -f + 'px'; if (lb.L.jc === 'right') s.style.textAlign = 'right', s.style.paddingRight = '6px'; else s.style.paddingRight = '2px'; el.append(s); } else el.append(s, this.tab()); } else el.append(s, lb.L.suff === 'space' ? ' ' : '');
    }
    const F = { stack: [], p: el, into };
    await this.runs(e, el, r, F);
    // The invisible paragraph that only carries a section break takes no space.
    if (kid(pp, 'sectPr') && !el.textContent.trim() && !el.childElementCount) return prev;
    if (!/\S/.test(el.textContent) && !el.querySelector('img,svg,table,[data-anchor],[data-pb]')) { this.css(el, mark); el.append('\u200B'); el._blank = true; }
    into.append(el);
    return p;
  }
  runStyle(e) { const r = this.rPr(e); return r.style ? { ...this.style(r.style).r, ...r } : r; }
  css(el, r) {
    const S = el.style;
    if (r.n) S.fontFamily = `"${r.n}"`; const small = r.v === 'superscript' || r.v === 'subscript', z = (r.z || 13.33) * (r.sc ? .8 : 1);
    S.fontSize = (small ? z * .65 : z) + 'px'; S.fontWeight = r.b ? 700 : 400; S.fontStyle = r.i ? 'italic' : 'normal';
    if (r.c) S.color = r.c === 'auto' ? '' : r.c;
    if (small || r.up) { S.position = 'relative'; S.top = -((r.up || 0) + (r.v === 'superscript' ? z * .34 : small ? -z * .14 : 0)) + 'px'; if (small) S.lineHeight = 0; }
    const d = [r.u && r.u !== 'none' && 'underline', r.s && 'line-through'].filter(Boolean).join(' '); if (d) { S.textDecorationLine = d; S.textDecorationStyle = r.u === 'double' ? 'double' : /dot/i.test(r.u || '') ? 'dotted' : /dash/i.test(r.u || '') ? 'dashed' : 'solid'; }
    if (r.caps || r.sc) S.textTransform = 'uppercase'; if (r.ls) S.letterSpacing = r.ls + 'px';
    if (r.hl || r.shd) S.backgroundColor = r.hl || r.shd;
  }
  tab() { return h('span', { class: 'tab' }, '\u200B'); }

  async runs(e, into, base, F) {
    for (const c of e.children) switch (c.localName) {
      case 'r': await this.run(c, into, base, F); break;
      case 'hyperlink': {
        const t = this.rel.get(rid(c)), ok = t?.external && /^(https?|mailto):/i.test(t.target), a = h('a', { href: ok ? t.target : null });
        into.append(a); await this.runs(c, a, base, F); break;
      }
      case 'ins': case 'moveTo': case 'smartTag': case 'customXml': case 'dir': case 'bdo': await this.runs(c, into, base, F); break;
      case 'sdt': if (kid(c, 'sdtContent')) await this.runs(kid(c, 'sdtContent'), into, base, F); break;
      case 'fldSimple': { const t = field(at(c, 'instr')); if (t && this.live) into.append(this.fieldEl(t, base)); else await this.runs(c, into, base, F); break; }
      case 'oMath': case 'oMathPara': this.math = true; { const s = h('span'); this.css(s, { ...base, n: 'Cambria', i: false }); maths(c, s); into.append(s); if (c.localName === 'oMathPara') into.style.textAlign = 'center'; } break;
      case 'AlternateContent': await this.runs(kid(c, 'Choice') || kid(c, 'Fallback'), into, base, F); break;
    }
  }
  fieldEl(t, r) { const s = h('span', { 'data-field': t }, t === 'PAGE' ? '1' : '10'); this.css(s, r); return s; }
  async run(e, into, base, F) {
    const r = { ...base, ...this.runStyle(kid(e, 'rPr')) };
    let s = null; const add = t => { if (!t) return; if (!s) { s = h('span'); this.css(s, r); into.append(s); } s.append(t); };
    const top = F.stack.at(-1);
    for (const c of e.children) {
      const n = c.localName;
      if (n === 'fldChar') {
        const t = at(c, 'fldCharType');
        if (t === 'begin') F.stack.push({ code: '', show: false });
        else if (t === 'separate') { const f = F.stack.at(-1); if (f) { f.show = true; f.live = this.live && field(f.code); if (f.live) into.append(this.fieldEl(f.live, r)); } }
        else if (t === 'end') { const f = F.stack.pop(); if (f && !f.show && this.live && field(f.code)) into.append(this.fieldEl(field(f.code), r)); }
        s = null; continue;
      }
      if (n === 'instrText') { const f = F.stack.at(-1); if (f && !f.show) f.code += c.textContent; continue; }
      if (F.stack.some(f => !f.show || f.live)) continue;
      if (r.hide) continue;
      if (n === 't') add(unsym(c.textContent, /^(wingdings|symbol|webdings)/i.test(r.n || '') ? r.n : '').replace(/\u00AD/g, ''));
      else if (n === 'tab' || n === 'ptab') { const t = this.tab(); if (n === 'ptab') t.dataset.al = at(c, 'alignment'); this.css(t, { ...r, v: null, up: 0, hl: null }); into.append(t); s = null; }
      else if (n === 'br' || n === 'cr') {
        const t = at(c, 'type');
        if (t === 'page') { into.append(h('span', { 'data-pb': '', style: { display: 'block', height: 0 } })); s = null; }
        else if (t === 'column') { const b = h('span', { style: { display: 'block', breakAfter: 'column', height: 0 } }); into.append(b); s = null; }
        else add(h('br'));
      }
      else if (n === 'noBreakHyphen') add('\u2011'); else if (n === 'sym') add(symbol(String.fromCharCode(parseInt(at(c, 'char') || '2022', 16)), at(c, 'font') || 'Symbol'));
      else if (n === 'footnoteReference' || n === 'endnoteReference') {
        const foot = n[0] === 'f', no = foot ? ++this.fnNo : ++this.enNo, m = h('span', null, foot ? String(no) : roman(no)); this.css(m, { ...r, v: 'superscript' }); into.append(m); s = null;
        if (foot) this.sink?.notes.push({ id: at(c, 'id'), n: no, mark: m }); else this.end.ids.push([at(c, 'id'), no]);
      }
      else if (n === 'footnoteRef' || n === 'endnoteRef') { const m = h('span', null, this.noteNo || ''); this.css(m, { ...r, v: 'superscript' }); into.append(m); s = null; }
      else if (n === 'drawing') { await this.drawing(c, into, F); s = null; }
      else if (n === 'AlternateContent') { const ch = kid(c, 'Choice'), d = kid(ch, 'drawing'); if (d) await this.drawing(d, into, F, kid(c, 'Fallback')); else { const p = kid(kid(c, 'Fallback'), 'pict'); if (p) await this.vml(p, into); } s = null; }
      else if (n === 'pict' || n === 'object') { await this.vml(c, into); s = null; }
      else if (n === 'ruby') add(kid(c, 'rubyBase')?.textContent || '');
    }
    void top;
  }

  /* ----- tables ----- */
  async table(t, into, signal, prev) {
    const pr = kid(t, 'tblPr'), grid = kids(kid(t, 'tblGrid'), 'gridCol').map(g => num(g, 'w') / TW), rows = [];
    const collect = e => { for (const c of e.children) if (c.localName === 'tr') rows.push(c); else if (/^(sdt|sdtContent|ins|customXml)$/.test(c.localName)) collect(c); }; collect(t);
    const sid = at(kid(pr, 'tblStyle'), 'val') || this.def_table, ch = this.chain(sid), look = kid(pr, 'tblLook'), lv = parseInt(at(look, 'val') || '04A0', 16), L = (n, bit) => at(look, n) !== null ? at(look, n) === '1' : !!(lv & bit);
    const on2 = { firstRow: L('firstRow', 0x20), lastRow: L('lastRow', 0x40), firstCol: L('firstColumn', 0x80), lastCol: L('lastColumn', 0x100), h: !L('noHBand', 0x200), v: !L('noVBand', 0x400) };
    const bd = {}, mar = { top: 0, left: 108 / TW, bottom: 0, right: 108 / TW }, side = { start: 'left', end: 'right' };
    const eat = p => { for (const b of kid(p, 'tblBorders')?.children || []) bd[side[b.localName] || b.localName] = this.border(b); for (const m of kid(p, 'tblCellMar')?.children || []) mar[side[m.localName] || m.localName] = num(m, 'w') / TW; };
    ch.forEach(s => eat(s.t?.pr)); eat(pr);
    const base = { p: {}, r: {} }; ch.forEach(s => { Object.assign(base.p, s.p); Object.assign(base.r, s.r); });
    const when = {}; ch.forEach(s => s.t?.when.forEach(w => { const k = at(w, 'type'), q = when[k] ||= { p: {}, r: {}, b: {} }; Object.assign(q.p, this.pPr(kid(w, 'pPr'))); Object.assign(q.r, this.rPr(kid(w, 'rPr'))); const tc = kid(w, 'tcPr'); if (kid(tc, 'shd')) q.shd = this.shade(kid(tc, 'shd')); for (const b of kid(tc, 'tcBorders')?.children || []) q.b[side[b.localName] || b.localName] = this.border(b); }));
    const spans = tr => kids(tr, 'tc').concat(kids(tr, 'sdt').flatMap(q => kids(kid(q, 'sdtContent'), 'tc')));
    const colsN = Math.max(grid.length, ...rows.map(r => num(kid(kid(r, 'trPr'), 'gridBefore'), 'val') + spans(r).reduce((a, c) => a + num(dig(c, 'tcPr', 'gridSpan'), 'val', 1), 0)));
    if (!grid.length || grid.every(g => !g)) { grid.length = 0; for (let i = 0; i < colsN; i++) grid.push(this.width / colsN); }
    while (grid.length < colsN) grid.push(40);
    let sum = grid.reduce((a, b) => a + b, 0); const tw = kid(pr, 'tblW'), want = at(tw, 'type') === 'pct' ? this.width * parseFloat(at(tw, 'w')) / (/%/.test(at(tw, 'w')) ? 100 : 5000) : at(tw, 'type') === 'dxa' ? num(tw, 'w') / TW : 0;
    let k = want && at(tw, 'type') === 'pct' ? want / sum : 1; if (sum * k > this.width * 1.04) k = this.width / sum;
    const G = grid.map(g => g * k); sum = G.reduce((a, b) => a + b, 0);
    const jc = at(kid(pr, 'jc'), 'val'), ind = kid(pr, 'tblInd') ? num(kid(pr, 'tblInd'), 'w') / TW : 0, T = h('table', { style: { width: sum + 'px', marginTop: (prev?.af || 0) + 'px', marginLeft: jc === 'center' ? (this.width - sum) / 2 + 'px' : jc === 'right' || jc === 'end' ? this.width - sum + 'px' : Math.min(ind - (kid(pr, 'tblInd') ? 0 : mar.left), Math.max(0, this.width - sum)) + 'px' } }, h('colgroup', null, G.map(g => h('col', { style: { width: g + 'px' } }))));
    const fl = kid(pr, 'tblpPr'); if (fl && sum < this.width * .75) { const right = at(fl, 'tblpXSpec') === 'right' || num(fl, 'tblpX') / TW > this.width / 2; T.style.cssFloat = right ? 'right' : 'left'; T.style.margin = `0 ${right ? 0 : 12}px 6px ${right ? 12 : 0}px`; }
    const thead = h('thead'), tbody = h('tbody'); let inHead = true; const open = [], keepW = this.width;
    for (let ri = 0; ri < rows.length; ri++) {
      const tr = rows[ri], tp = kid(tr, 'trPr'); if (kid(tp, 'del')) continue;
      const R = h('tr'), ht = kid(tp, 'trHeight'); if (ht) R.style.height = num(ht, 'val') / TW + 'px';
      inHead = inHead && !!on(kid(tp, 'tblHeader')) && ri < rows.length - 1;
      let ci = num(kid(tp, 'gridBefore'), 'val'); if (ci) R.append(h('td', { colspan: ci }));
      for (const tc of spans(tr)) {
        const cp = kid(tc, 'tcPr'), cs = num(kid(cp, 'gridSpan'), 'val', 1), vm = kid(cp, 'vMerge');
        if (vm && at(vm, 'val') !== 'restart' && open[ci]) { open[ci].rowSpan++; const b = this.border(kid(kid(cp, 'tcBorders'), 'bottom')); if (b) open[ci].style.borderBottom = b.css; else if (ri === rows.length - 1 && bd.bottom) open[ci].style.borderBottom = bd.bottom.css; ci += cs; continue; }
        const td = h('td', { colspan: cs > 1 ? cs : null }); if (vm) open[ci] = td; else for (let i = ci; i < ci + cs; i++) open[i] = null;
        const q = { p: { ...base.p }, r: { ...base.r }, b: {}, shd: null }, use = n => { const w = when[n]; if (w) { Object.assign(q.p, w.p); Object.assign(q.r, w.r); Object.assign(q.b, w.b); if (w.shd !== undefined) q.shd = w.shd; } };
        const br = ri - (on2.firstRow ? 1 : 0), bc = ci - (on2.firstCol ? 1 : 0), last = ri === rows.length - 1, end = ci + cs >= colsN;
        for (const s of ch) if (kid(s.t?.tc, 'shd')) q.shd = this.shade(kid(s.t.tc, 'shd'));
        use('wholeTable'); if (on2.v && bc >= 0) use(bc % 2 ? 'band2Vert' : 'band1Vert'); if (on2.h && br >= 0) use(br % 2 ? 'band2Horz' : 'band1Horz');
        if (on2.lastCol && end) use('lastCol'); if (on2.firstCol && ci === 0) use('firstCol'); if (on2.lastRow && last) use('lastRow'); if (on2.firstRow && ri === 0) use('firstRow');
        const cb = {}; for (const b of kid(cp, 'tcBorders')?.children || []) cb[side[b.localName] || b.localName] = this.border(b);
        const B = (n, inner, edge) => { const v = cb[n] !== undefined ? cb[n] : q.b[n] !== undefined ? q.b[n] : !edge && q.b[inner] !== undefined ? q.b[inner] : edge ? bd[n] : bd[inner]; return v?.css || null; };
        const m = { ...mar }; for (const e of kid(cp, 'tcMar')?.children || []) m[side[e.localName] || e.localName] = num(e, 'w') / TW;
        const sh = kid(cp, 'shd') ? this.shade(kid(cp, 'shd')) : q.shd, dir = at(kid(cp, 'textDirection'), 'val');
        Object.assign(td.style, { borderTop: B('top', 'insideH', ri === 0), borderBottom: B('bottom', 'insideH', last), borderLeft: B('left', 'insideV', ci === 0), borderRight: B('right', 'insideV', end), padding: `${m.top}px ${m.right}px ${m.bottom}px ${m.left}px`, backgroundColor: sh, verticalAlign: { center: 'middle', bottom: 'bottom' }[at(kid(cp, 'vAlign'), 'val')] || 'top' });
        let w = 0; for (let i = ci; i < ci + cs; i++) w += G[i] || 0; this.width = Math.max(10, w - m.left - m.right);
        let box = td; if (dir === 'btLr' || dir === 'tbRl') { box = h('div', { style: { writingMode: dir === 'tbRl' ? 'vertical-rl' : 'sideways-lr', maxHeight: '100%' } }); if (dir === 'btLr' && !CSS2('writing-mode', 'sideways-lr')) box.style.writingMode = 'vertical-rl'; td.append(box); }
        await this.blocks([...tc.children].filter(e => e.localName !== 'tcPr'), box, signal, q);
        R.append(td); ci += cs; this.width = keepW;
      }
      (inHead ? thead : tbody).append(R);
    }
    if (thead.childElementCount) T.append(thead); T.append(tbody); into.append(T);
    if (into.closest?.('td')) T.style.marginLeft = '0';
  }

  /* ----- pictures, shapes, charts ----- */
  async drawing(d, into, F, fb) {
    const a = d.firstElementChild; if (!a || at(kid(a, 'docPr'), 'hidden') === '1') return;
    const inline = a.localName === 'inline', ex = kid(a, 'extent'); let w = num(ex, 'cx') / EMU, hh = num(ex, 'cy') / EMU;
    if (!w || !hh) return;
    const none = !!kid(a, 'wrapNone'), k = !none && (w > this.width || hh > this.maxH) ? Math.min(this.width / w, this.maxH / hh) : 1; w *= k; hh *= k;
    const g = dig(a, 'graphic', 'graphicData'), el = await this.graphic(g, w, hh, fb);
    if (!el) return;
    Object.assign(el.style, { width: w + 'px', height: hh + 'px' });
    if (inline) { el.style.display = 'inline-block'; el.style.verticalAlign = 'baseline'; el.style.textIndent = 0; into.append(el); return; }
    this.floats = true;
    const H = kid(a, 'positionH'), V = kid(a, 'positionV'), P = (e, d2) => ({ rel: at(e, 'relativeFrom') || d2, al: kid(e, 'align')?.textContent, off: +(kid(e, 'posOffset')?.textContent || 0) / EMU }), ph = P(H, 'column'), pv = P(V, 'paragraph');
    const gap = n => num(a, n) / EMU + 'px';
    if (kid(a, 'wrapTopAndBottom')) { Object.assign(el.style, { display: 'block', textIndent: 0, margin: `${gap('distT')} auto ${gap('distB')} ${ph.al === 'center' ? 'auto' : ph.al === 'right' ? this.width - w + 'px' : Math.max(0, Math.min(this.width - w, ph.off)) + 'px'}` }); F.p.prepend(el); return; }
    if (!none && w < this.width * .8) { const x = ph.al ? (ph.al === 'right' || ph.al === 'outside' ? 1e4 : 0) : ph.off + (ph.rel === 'page' ? -60 : 0), right = x + w / 2 > this.width / 2; Object.assign(el.style, { cssFloat: right ? 'right' : 'left', textIndent: 0, margin: `${pv.rel === 'paragraph' || pv.rel === 'line' ? Math.max(0, Math.min(200, pv.off)) : 0}px ${right ? 0 : 12}px 6px ${right ? 12 : 0}px` }); F.p.prepend(el); return; }
    if (!none) { Object.assign(el.style, { display: 'block', textIndent: 0, margin: '0 auto' }); F.p.prepend(el); return; }
    // In front of or behind the text: remember where it belongs and draw it when the page is known.
    const m = h('span', { 'data-anchor': '', style: { position: 'absolute', left: 0, top: 0, width: 0, height: 0 } }); m._a = { el, w, h: hh, ph, pv, behind: at(a, 'behindDoc') === '1' }; F.p.prepend(m);
  }
  async anchor(a, f, P, signal) {
    const q = a.el._a, b = newBox(q.w); b.append(q.el); q.el.style.position = 'relative';
    await useOurFonts(b); await imagesReady(b); this.lines(b); this.tabs(b);
    const list = await walk(b, { signal }), page = { page: 1, margin: 1, topMargin: 1, bottomMargin: 1 }[q.pv.rel];
    const W = P.w / .75, H = P.h / .75, ml = P.ml / .75, top = P.top / .75;
    // Everything is measured from the page's left edge when "page" is set, or from the text otherwise.
    let x = q.ph.al ? { left: 0, center: ((q.ph.rel === 'page' ? W : P.cw) - q.w) / 2, right: (q.ph.rel === 'page' ? W : P.cw) - q.w }[q.ph.al] ?? 0 : q.ph.off; if (q.ph.rel === 'page') x -= ml;
    const py = page ? (q.pv.al ? { top: 0, center: ((q.pv.rel === 'page' ? H : P.ch) - q.h) / 2, bottom: (q.pv.rel === 'page' ? H : P.ch) - q.h }[q.pv.al] ?? 0 : q.pv.off) + (q.pv.rel === 'page' ? 0 : top) : 0;
    (f.anchors ||= []).push({ list, y: a.y, x: page ? x + ml : x, page: !!page, py, dy: q.pv.off || 0, behind: q.behind });
  }
  async graphic(g, w, hh, fb) {
    const uri = at(g, 'uri') || '', el = h('span', { style: { display: 'block', position: 'relative' } });
    if (/\/picture$/.test(uri)) { const p = kid(g, 'pic'), i = await this.pic(kid(p, 'blipFill'), w, hh), x = dig(p, 'spPr', 'xfrm'), rot = num(x, 'rot') / 60000, l = lineOf(dig(p, 'spPr', 'ln'), this.env); if (i.localName === 'img' && !l?.css && !rot && !at(x, 'flipH')) return i; el.append(i); if (rot) el.dataset.rot = rot; if (at(x, 'flipH') === '1') el.dataset.flip = 'h'; if (l?.css) el.append(drawShape(geometry(kid(p, 'spPr'), w, hh), w, hh, null, l)); return el; }
    if (/\/chart$/.test(uri)) { const x = await this.o.xml(this.rel.get(rid(kid(g, 'chart')))?.target), c = x && drawChart(x, w, hh, this.env); if (c) { el.append(c); return el; } this.badCharts++; return missing(w, hh, 'Chart: this type cannot be redrawn'); }
    if (/wordprocessingShape$/.test(uri)) { await this.shape(kid(g, 'wsp'), el, w, hh); return el; }
    if (/wordprocessing(Group|Canvas)$/.test(uri)) { const z = g.firstElementChild; await this.group(z, el, w, hh, dig(z, 'grpSpPr', 'xfrm')); return el; }
    if (/diagram$/.test(uri)) return missing(w, hh, 'SmartArt drawing (not supported in Word files)');
    if (fb) { const p = kid(fb, 'pict'), s = h('span'); if (p) { await this.vml(p, s); return s.firstElementChild; } }
    return missing(w, hh, 'This object cannot be shown');
  }
  async group(z, el, w, hh, x) {
    const ce = kid(x, 'chExt'), co = kid(x, 'chOff'), kx = num(ce, 'cx') ? w / num(ce, 'cx') : 1 / EMU, ky = num(ce, 'cy') ? hh / num(ce, 'cy') : 1 / EMU;
    for (const e of z.children) {
      const sp = kid(e, 'spPr') || kid(e, 'grpSpPr'), f = kid(sp, 'xfrm'); if (!f || !/^(wsp|pic|grpSp|wgp)$/.test(e.localName)) continue;
      const W = num(kid(f, 'ext'), 'cx') * kx, H = num(kid(f, 'ext'), 'cy') * ky, b = h('span', { style: { position: 'absolute', display: 'block', left: (num(kid(f, 'off'), 'x') - num(co, 'x')) * kx + 'px', top: (num(kid(f, 'off'), 'y') - num(co, 'y')) * ky + 'px', width: W + 'px', height: H + 'px' } });
      el.append(b);
      if (e.localName === 'wsp') await this.shape(e, b, W, H); else if (e.localName === 'pic') b.append(await this.pic(kid(e, 'blipFill'), W, H)); else await this.group(e, b, W, H, f);
    }
  }
  async shape(e, el, w, hh) {
    const sp = kid(e, 'spPr'), st = kid(e, 'style'), geo = geometry(sp, w, hh), rf = kid(st, 'fillRef'), rl = kid(st, 'lnRef');
    let f = fillOf(sp, this.env), l = lineOf(kid(sp, 'ln'), this.env);
    if (f === undefined && num(rf, 'idx')) f = { css: colour(rf, this.env) }; if (l !== null && num(rl, 'idx')) l = { w: 1.3, css: colour(rl, this.env), ...Object.fromEntries(Object.entries(l || {}).filter(q => q[1] !== undefined)) }; if (l && !l.css) l.css = 'rgb(0, 0, 0)';
    if (f?.picture) { el.append(await this.pic(f.picture, w, hh)); f = null; }
    const x = kid(sp, 'xfrm'), rot = num(x, 'rot') / 60000; if (rot) el.dataset.rot = rot;
    if (f || l) { const d = drawShape(geo, w, hh, f, l), fl = (at(x, 'flipH') === '1' ? 'h' : '') + (at(x, 'flipV') === '1' ? 'v' : ''); if (fl) el.append(h('span', { 'data-flip': fl, style: { position: 'absolute', left: 0, top: 0, width: w + 'px', height: hh + 'px' } }, d)); else el.append(d); }
    const tx = dig(e, 'txbx', 'txbxContent'); if (!tx) return;
    const bp = kid(e, 'bodyPr'), I = (n, d) => (at(bp, n) !== null ? num(bp, n) : d) / EMU, [a, b, c, d] = geo.rect || [0, 0, w, hh], W = this.width;
    const box = h('div', { style: { position: 'absolute', left: a + 'px', top: b + 'px', width: c - a + 'px', minHeight: d - b + 'px', padding: `${I('tIns', 45720)}px ${I('rIns', 91440)}px ${I('bIns', 45720)}px ${I('lIns', 91440)}px`, display: 'flex', flexDirection: 'column', justifyContent: { ctr: 'center', b: 'flex-end' }[at(bp, 'anchor')] || 'flex-start', textIndent: 0, textAlign: 'left' } }), inner = h('div'); box.append(inner);
    this.width = Math.max(10, c - a - I('lIns', 91440) - I('rIns', 91440));
    const fc = colour(kid(st, 'fontRef'), this.env); if (fc) inner.style.color = fc;
    if (this.depth++ < 4) await this.blocks([...tx.children], inner, null); this.depth--; this.width = W; el.append(box);
  }
  async pic(bf, w, hh) {
    const t = this.rel.get(rid(kid(bf, 'blip'))), u = t && !t.external ? await this.o.picture(t.target) : null;
    return u ? h('img', { src: u, 'data-crop': cropOf(bf), style: { width: w + 'px', height: hh + 'px' } }) : missing(w, hh, t?.external ? 'Linked picture (not in this file)' : 'Picture in a format browsers cannot show');
  }
  /** Drawings in the older format: pictures and plain text boxes only. */
  async vml(p, into) {
    for (const s of p.getElementsByTagNameNS('urn:schemas-microsoft-com:vml', '*')) {
      if (!/^(shape|rect|roundrect|oval)$/.test(s.localName)) continue;
      const css = at(s, 'style') || '', L = n => { const m = new RegExp(`(?:^|;)\\s*${n}\\s*:\\s*([\\d.]+)(pt|in|px|cm|mm)?`).exec(css); return m ? m[1] * ({ pt: 4 / 3, in: 96, cm: 37.8, mm: 3.78 }[m[2]] || 1) : 0; }, im = kid(s, 'imagedata'), tb = dig(s, 'textbox', 'txbxContent');
      let w = L('width'), hh = L('height');
      if (im) { const t = this.rel.get(rid(im)), u = t && await this.o.picture(t.target); const k = Math.min(1, this.width / (w || 1)); w = w * k || 120; hh = hh * k || 80; into.append(u ? h('img', { src: u, style: { width: w + 'px', height: hh + 'px' } }) : missing(w, hh, 'Picture in a format browsers cannot show')); }
      else if (tb) { const b = h('div', { style: { display: 'inline-block', verticalAlign: 'top', textIndent: 0, width: Math.min(w || 200, this.width) + 'px', border: at(s, 'stroked') === 'f' ? null : '1px solid #000', padding: '5px 9px', backgroundColor: /^#[0-9a-f]{6}/i.test(at(s, 'fillcolor') || '') ? at(s, 'fillcolor').slice(0, 7) : null } }), W = this.width; this.width = (w || 200) - 18; await this.blocks([...tb.children], b, null); this.width = W; this.floats = true; into.append(b); }
    }
  }

  /* ----- notes, headers and footers ----- */
  async note(src, id, n, into, fmt) {
    const e = src.x && [...src.x.children].find(c => at(c, 'id') === id); if (!e) return;
    const R = this.rel, S = this.sink; this.rel = await this.o.rels(src.part); this.noteNo = fmt(n); this.sink = null;
    await this.blocks([...e.children], into, null); this.rel = R; this.sink = S;
  }
  async band(id, P, page, total, f, fmt, signal) {
    const t = id && f && this.o.cr.get(this.o.main).get(id)?.target; if (!t) return null;
    const key = t + P.cw + '|' + P.w; let b = this.bands.get(key);
    if (!b) {
      const x = await this.o.xml(t); if (!x) return null;
      const R = this.rel, C = this.count, box = newBox(P.cw), W = this.width; this.rel = await this.o.rels(t); this.live = true; this.count = {}; this.sink = null; this.width = P.cw; this.maxH = P.ch;
      await this.blocks([...x.children], box, signal); this.rel = R; this.live = false; this.count = C; this.width = W;
      await useOurFonts(box); await imagesReady(box);
      b = { box, live: [...box.querySelectorAll('[data-field]')] }; this.bands.set(key, b);
    }
    if (!b.out || b.live.length || (page === 1 && total !== b.total)) {
      b.total = total;
      for (const e of b.live) e.textContent = e.dataset.field === 'PAGE' ? (fmt === 'lowerRoman' ? roman(page) : fmt === 'upperRoman' ? roman(page).toUpperCase() : String(page)) : String(total);
      this.lines(b.box); this.tabs(b.box);
      const list = await walk(b.box, { signal });
      for (const a of list.anchors) { const q = a.el._a, nb = newBox(q.w); nb.append(q.el.cloneNode(true)); await useOurFonts(nb); await imagesReady(nb); const l = await walk(nb, { signal }); for (const it of l.items) { const dx = q.ph.off - (q.ph.rel === 'page' ? P.ml / .75 : 0), pageY = /^(page|margin|topMargin)$/.test(q.pv.rel), dy = pageY ? q.pv.off - P.headY / .75 : a.y + q.pv.off; it.m = [1, 0, 0, 1, dx, dy].map((v, i) => it.m ? [it.m[0], it.m[1], it.m[2], it.m[3], it.m[4] + dx, it.m[5] + dy][i] : v); it.box = [it.box[0] + dx, it.box[1] + dy, it.box[2] + dx, it.box[3] + dy]; list.items.unshift(it); } nb.remove(); }
      b.out = { items: list.items, h: b.box.getBoundingClientRect().height };
    }
    return b.out;
  }

  /* ----- finishing touches once the fonts are known ----- */
  /** Line spacing in Word is a multiple of the font's own line height. */
  lines(box) {
    for (const p of box.querySelectorAll('p')) {
      if (!p._ln || p._done) continue; p._done = true;
      const cs = getComputedStyle(p), t = p.querySelector('span,a') , fam = (t && [...p.querySelectorAll('*')].find(e => e._pf)?._pf) || p._pf || 'LiberationSerif';
      const m = metrics(fam, false, false), nat = m.up + m.down || 1.15, [line, rule] = p._ln, big = Math.max(parseFloat(cs.fontSize), 1);
      if (p._blank) { p.replaceChildren(); p.style.minHeight = (line && rule !== 'auto' ? Math.max(line / TW, rule === 'exact' ? 0 : nat * big) : nat * big * (line || 240) / 240) + 'px'; continue; }
      if (!line || (rule === 'auto' && Math.abs(line - 240) < 2)) continue;
      if (rule === 'auto') p.style.lineHeight = (nat * line / 240).toFixed(4);
      else if (rule === 'exact') p.style.lineHeight = line / TW + 'px';
      else { const z = Math.max(big, ...[...p.querySelectorAll('span')].map(e => parseFloat(e.style.fontSize) || 0)); if (line / TW > z * nat) p.style.lineHeight = line / TW + 'px'; }
    }
  }
  /** Give every tab the width it needs to reach its tab stop. */
  tabs(box) {
    for (const p of box.querySelectorAll('p')) {
      const T = [...p.querySelectorAll('.tab')]; if (!T.length || !p._tabs) continue;
      const w = p.getBoundingClientRect().width + p._l + (parseFloat(p.style.marginRight) || 0), clear = new Set(p._tabs.filter(t => t.a === 'clear').map(t => Math.round(t.x)));
      const stops = p._tabs.filter(t => t.a !== 'clear' && t.a !== 'bar' && !clear.has(Math.round(t.x))).sort((a, b) => a.x - b.x);
      for (const t of T) { t.style.width = '0px'; }
      T.forEach((t, i) => {
        const L = p.getBoundingClientRect().left - p._l, r = t.getBoundingClientRect(), x = r.left - L;
        let s = stops.find(q => q.x > x + 0.5);
        if (t.dataset.al) s = { x: t.dataset.al === 'right' ? w : t.dataset.al === 'center' ? w / 2 : 0, a: t.dataset.al };
        if (!s && p._l > x + 1) s = { x: p._l, a: 'left' };
        if (!s) s = { x: (Math.floor((x + 0.5) / this.tabEvery) + 1) * this.tabEvery, a: 'left' };
        let W = s.x - x, max = w - x - 0.5;
        if (/right|end|center|decimal/.test(s.a || '')) {
          const g = document.createRange(); g.setStartAfter(t); if (T[i + 1]) g.setEndBefore(T[i + 1]); else g.setEnd(p, p.childNodes.length);
          let c = 0; for (const q of g.getClientRects()) if (Math.abs(q.top - r.top) < 30) c = Math.max(c, q.right - r.right);
          W -= s.a === 'center' ? c / 2 : c; max -= c;
        }
        t.style.width = Math.max(1, Math.min(W, max)) + 'px';
        if (s.lead && s.lead !== 'none') t.dataset.leader = /dot/i.test(s.lead) ? 'dot' : 'line';
      });
    }
  }
}
const CSS2 = (a, b) => window.CSS.supports(a, b);
const field = c => { const m = /^\s*(PAGE|NUMPAGES|SECTIONPAGES)\b/i.exec(c || ''); return m ? (m[1].toUpperCase() === 'PAGE' ? 'PAGE' : 'NUMPAGES') : null; };
function cjkNumber(n) { const d = '零一二三四五六七八九'; if (n < 10) return d[n]; if (n < 100) return (n < 20 ? '' : d[Math.floor(n / 10)]) + '十' + (n % 10 ? d[n % 10] : ''); return String(n); }
/** Equations: a readable version using fractions, powers and roots. */
function maths(e, into) {
  const one = (n, el) => { const c = kid(e, n); if (c) maths(c, el); return el; }, sm = up => h('span', { style: { fontSize: '.68em', position: 'relative', top: up ? '-.5em' : '.25em', lineHeight: 0 } });
  switch (e.localName) {
    case 'f': into.append(h('span', { class: 'fr' }, one('num', h('span')), one('den', h('span')))); return;
    case 'sSup': one('e', into); into.append(one('sup', sm(1))); return;
    case 'sSub': one('e', into); into.append(one('sub', sm(0))); return;
    case 'sSubSup': one('e', into); into.append(one('sub', sm(0)), one('sup', sm(1))); return;
    case 'rad': { const d = kid(e, 'deg'); if (d?.textContent.trim()) into.append(one('deg', sm(1))); into.append('\u221A(', one('e', h('span')), ')'); return; }
    case 'nary': into.append(at(dig(e, 'naryPr', 'chr'), 'val') || '\u222B', one('sub', sm(0)), one('sup', sm(1)), ' ', one('e', h('span'))); return;
    case 'd': into.append(at(dig(e, 'dPr', 'begChr'), 'val') ?? '('); kids(e, 'e').forEach((q, i) => { if (i) into.append(', '); maths(q, into); }); into.append(at(dig(e, 'dPr', 'endChr'), 'val') ?? ')'); return;
    case 'm': into.append('['); kids(e, 'mr').forEach((r, i) => { if (i) into.append('; '); kids(r, 'e').forEach((q, j) => { if (j) into.append(', '); maths(q, into); }); }); into.append(']'); return;
    case 't': into.append(/^[-+=<>\u2212\u00D7\u00F7\u00B1\u2264\u2265\u2248\u2260]$/.test(e.textContent) ? ` ${e.textContent} ` : e.textContent); return;
  }
  if (/Pr$/.test(e.localName)) return;
  for (const c of e.children) maths(c, into);
}
