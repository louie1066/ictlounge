// Excel reader: turns every visible sheet into a table with its colours, borders and number formats.
import { UserError, h, breathe, loadScript } from './util.js';
import { openOffice, readTheme, fillOf, lineOf, geometry, drawShape, cropOf, missing, kid, kids, dig, at, num, flag, rid, EMU, formatNumber } from './ooxml.js';
import { stage, imagesReady } from './stage.js';
import { useOurFonts, loadFont, measure, familyFor, hasCJK } from './fonts.js';
import { walk } from './walk.js';
import { flow } from './paginate.js';
import { planTable } from './wide.js';
import { drawChart } from './chart.js';
import { fontNote } from './pptx.js';

const INDEXED = '000000 FFFFFF FF0000 00FF00 0000FF FFFF00 FF00FF 00FFFF 000000 FFFFFF FF0000 00FF00 0000FF FFFF00 FF00FF 00FFFF 800000 008000 000080 808000 800080 008080 C0C0C0 808080 9999FF 993366 FFFFCC CCFFFF 660066 FF8080 0066CC CCCCFF 000080 FF00FF FFFF00 00FFFF 800080 800000 008080 0000FF 00CCFF CCFFFF CCFFCC FFFF99 99CCFF FF99CC CC99FF FFCC99 3366FF 33CCCC 99CC00 FFCC00 FF9900 FF6600 666699 969696 003366 339966 003300 333300 993300 993366 333399 333333'.split(' ');
const ORDER = ['lt1', 'dk1', 'lt2', 'dk2', 'accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'accent6', 'hlink', 'folHlink'];
const BW = { hair: [1, 'dotted'], thin: [1, 'solid'], dotted: [1, 'dotted'], dashed: [1, 'dashed'], dashDot: [1, 'dashed'], dashDotDot: [1, 'dashed'], medium: [2, 'solid'], mediumDashed: [2, 'dashed'], mediumDashDot: [2, 'dashed'], mediumDashDotDot: [2, 'dashed'], slantDashDot: [2, 'dashed'], thick: [3, 'solid'], double: [3, 'double'] };
const colNo = r => { let n = 0; for (const c of r) { const k = c.charCodeAt(0); if (k < 65 || k > 90) break; n = n * 26 + k - 64; } return n - 1; };
const refOf = r => [colNo(r), parseInt(r.replace(/^[A-Z]+/, '')) - 1];
const areaOf = r => { const [a, b = a] = r.replace(/\$/g, '').split(':'); return [...refOf(a), ...refOf(b)]; };
const CSS = `table{border-collapse:collapse;table-layout:fixed}td{padding:0;overflow:visible;vertical-align:bottom;position:relative}
.c{padding:1px 3px;white-space:pre;line-height:1.18}.w{white-space:pre-wrap;overflow-wrap:break-word}.nm{font:700 16px PCarlito,Calibri;margin:0 0 8px;color:#222}`;

export async function xlsx(file, pdf, set, { notes, progress, signal }) {
  const o = await openOffice(file, 'xlsx');
  await loadScript('ssf.js'); await loadFont('Carlito', false, false);
  const wb = await o.xml(o.main), rel = await o.rels(o.main);
  const theme = readTheme(await o.xml(o.byType(rel, 'theme')?.target)), env = { theme, map: {} };
  const S = readStyles(await o.xml(o.byType(rel, 'styles')?.target), theme);
  const shared = kids(await o.xml(o.byType(rel, 'sharedStrings')?.target), 'si');
  const d1904 = flag(kid(wb, 'workbookPr'), 'date1904');
  const sheets = kids(kid(wb, 'sheets'), 'sheet').map((e, i) => ({ name: at(e, 'name'), i, hide: at(e, 'state') && at(e, 'state') !== 'visible', ...rel.get(rid(e)) }));
  const show = sheets.filter(q => !q.hide && q.target && o.has(q.target) && /\/(worksheet|chartsheet)$/.test(q.type));
  if (!show.length) throw new UserError('This workbook has no visible sheets.');
  const names = kids(kid(wb, 'definedNames'), 'definedName');
  const X = { o, S, shared, d1904, env, names, notes, swapped: new Set(), noCache: 0, badCharts: 0 };
  const empty = [];
  for (let i = 0; i < show.length; i++) {
    const p = f => progress((i + f) / show.length, show.length > 1 ? `Sheet ${i + 1} of ${show.length}` : 'Writing pages');
    p(0.05); await breathe(signal, true);
    if (!await sheet(X, show[i], show.length > 1, pdf, set, p, signal)) empty.push(show[i].name);
    o.cx.delete(show[i].target);
  }
  if (!pdf.pages) throw new UserError('This workbook is empty, so there is nothing to put in a PDF.');
  const hid = sheets.filter(q => q.hide).length;
  if (hid) notes.push(`${hid} hidden sheet${hid > 1 ? 's were' : ' was'} left out. Unhide ${hid > 1 ? 'them' : 'it'} in Excel to include ${hid > 1 ? 'them' : 'it'}.`);
  if (empty.length) notes.push(`Empty sheets were left out: ${empty.join(', ')}.`);
  if (X.noCache) notes.push('Some formulas have no saved result, so their cells are marked "formula". Open the file in Excel, save it and convert it again.');
  if (X.cond) notes.push('Colours from conditional formatting are not shown.');
  if (X.badCharts) notes.push('Some charts use a type that cannot be redrawn. Their places are marked.');
  if (o.badPics) notes.push('Some pictures use a format that browsers cannot show. Their place is marked.');
  fontNote(X.swapped, notes);
}

function readStyles(x, theme) {
  const col = e => {
    if (!e) return null;
    let v = at(e, 'rgb')?.slice(-6);
    if (at(e, 'theme') !== null) v = theme.colours[ORDER[num(e, 'theme')]];
    else if (!v && at(e, 'indexed') !== null) { const n = num(e, 'indexed'); if (n >= 64) return null; v = INDEXED[n]; }
    if (!v) return null;
    let p = [0, 2, 4].map(i => parseInt(v.slice(i, i + 2), 16)); const t = num(e, 'tint');
    if (t) { // lighten or darken, keeping the same hue
      const M = Math.max(...p) / 255, m = Math.min(...p) / 255, l = (M + m) / 2, l2 = t < 0 ? l * (1 + t) : l * (1 - t) + t;
      p = p.map(c => { c /= 255; return 255 * (l2 <= l ? (l ? c * l2 / l : 0) : 1 - (1 - c) * (1 - l2) / (1 - l || 1)); });
    }
    return `rgb(${p.map(v2 => Math.round(Math.min(255, Math.max(0, v2)))).join(', ')})`;
  };
  const font = f => ({ b: kid(f, 'b') && at(kid(f, 'b'), 'val') !== '0', i: kid(f, 'i') && at(kid(f, 'i'), 'val') !== '0', u: kid(f, 'u') && (at(kid(f, 'u'), 'val') || 'single'), s: kid(f, 'strike') && at(kid(f, 'strike'), 'val') !== '0', z: num(kid(f, 'sz'), 'val', 11) / 0.75, c: col(kid(f, 'color')), n: at(kid(f, 'name') || kid(f, 'rFont'), 'val') || 'Calibri', v: at(kid(f, 'vertAlign'), 'val') });
  const fonts = kids(kid(x, 'fonts'), 'font').map(font), codes = {};
  const fills = kids(kid(x, 'fills'), 'fill').map(f => { const p = kid(f, 'patternFill'), t = at(p, 'patternType'); if (kid(f, 'gradientFill')) return col(dig(f, 'gradientFill', 'stop', 'color')); return !p || !t || t === 'none' ? null : t === 'solid' ? col(kid(p, 'fgColor')) || 'rgb(0, 0, 0)' : t === 'gray125' && !kid(p, 'fgColor') ? null : col(kid(p, 'bgColor')) || 'rgb(230, 230, 230)'; });
  const borders = kids(kid(x, 'borders'), 'border').map(b => { const q = {}; for (const [a, n] of [['left', 'l'], ['right', 'r'], ['top', 't'], ['bottom', 'b'], ['start', 'l'], ['end', 'r']]) { const e = kid(b, a), w = BW[at(e, 'style')]; if (w) q[n] = `${w[0]}px ${w[1]} ${col(kid(e, 'color')) || 'rgb(0, 0, 0)'}`; } return q; });
  for (const n of kids(kid(x, 'numFmts'), 'numFmt')) codes[at(n, 'numFmtId')] = at(n, 'formatCode');
  const xfs = kids(kid(x, 'cellXfs'), 'xf').map(f => { const a = kid(f, 'alignment'), id = num(f, 'numFmtId'); return { f: fonts[num(f, 'fontId')] || fonts[0], fill: fills[num(f, 'fillId')], b: borders[num(f, 'borderId')] || {}, code: codes[id] ?? id, h: at(a, 'horizontal'), v: at(a, 'vertical'), wrap: flag(a, 'wrapText'), rot: num(a, 'textRotation'), ind: num(a, 'indent'), shrink: flag(a, 'shrinkToFit') }; });
  const base = fonts[0] || font(null);
  return { xfs: xfs.length ? xfs : [{ f: base, b: {}, code: 0 }], base, font };
}

async function sheet(X, meta, titled, pdf, set, progress, signal) {
  const { o, S } = X, x = await o.xml(meta.target), rel = await o.rels(meta.target);
  const mdw = Math.max(5, measure('0', S.base.z, 'Carlito') * (familyFor(S.base.n) === 'Carlito' ? 1 : 1.1)); // width of one digit
  const px = w => Math.max(0, Math.trunc((256 * w + Math.trunc(128 / mdw)) / 256 * mdw)) ;
  const fp = kid(x, 'sheetFormatPr'), defW = at(fp, 'defaultColWidth') ? px(num(fp, 'defaultColWidth')) : px(8.43) + 5, defH = num(fp, 'defaultRowHeight', 15) / 0.75;
  if (kid(x, 'conditionalFormatting')) X.cond = true;

  // 1. Read the cells.
  const rows = new Map(); let C = 0, R = 0, cells = 0, letters = 0;
  let ri = -1;
  for (const r of kids(kid(x, 'sheetData'), 'row')) {
    ri = at(r, 'r') ? num(r, 'r') - 1 : ri + 1;
    const row = { ht: at(r, 'ht') ? num(r, 'ht') / 0.75 : 0, fixed: flag(r, 'customHeight'), hide: flag(r, 'hidden'), c: new Map() };
    let ci = -1;
    for (const c of kids(r, 'c')) {
      ci = at(c, 'r') ? colNo(at(c, 'r')) : ci + 1;
      const st = S.xfs[num(c, 's')] || S.xfs[0], cell = value(X, c, st);
      cell.st = st;
      const look = cell.t !== '' || cell.rich || st.fill || Object.keys(st.b).length;
      if (!look) continue;
      row.c.set(ci, cell); C = Math.max(C, ci + 1); R = Math.max(R, ri + 1);
      letters += cell.t.length;
      if (++cells > 500000 || letters > 2e7) throw new UserError(`The sheet "${meta.name}" is too large to turn into a PDF in a browser. Split it into smaller files.`);
    }
    if (row.c.size || row.ht) rows.set(ri, row);
    if (ri % 500 === 0) await breathe(signal);
  }
  const merges = kids(kid(x, 'mergeCells'), 'mergeCell').map(m => areaOf(at(m, 'ref'))), inMerge = new Map();
  // A colour or border far out in an empty sheet should not create hundreds of blank pages.
  let uR = 0, uC = 0; for (const [r, q] of rows) for (const [c, v] of q.c) if (v.t !== '' || v.rich) { uR = Math.max(uR, r + 1); uC = Math.max(uC, c + 1); }
  for (const [a, b, c, d] of merges) if (rows.get(b)?.c.get(a)?.t) { uR = Math.max(uR, d + 1); uC = Math.max(uC, c + 1); }
  R = Math.min(R, uR + 60); C = Math.min(C, uC + 12);

  // 2. Pictures and charts sit on top of the cells.
  const draw = await drawings(X, rel.get(rid(kid(x, 'drawing')))?.target);
  const chartOnly = x.localName === 'chartsheet';
  for (const d of draw) if (d.from) { const e = d.to || d.from; C = Math.max(C, e[0] + 1); R = Math.max(R, e[2] + 1); }
  if (chartOnly && draw[0]) { draw[0].from = [0, 0, 0, 0]; draw[0].to = null; draw[0].w = 900; draw[0].h = 560; C = 1; R = 1; }
  if (!C || !R || (!cells && !draw.length)) return false;
  if (C > 500) throw new UserError(`The sheet "${meta.name}" has more than 500 columns, which is too wide for a PDF.`);

  // 3. Column widths. Numbers must never be cut off, so narrow columns grow for them.
  const W = Array(C).fill(defW), hideC = Array(C).fill(false);
  for (const c of kids(kid(x, 'cols'), 'col')) for (let i = num(c, 'min') - 1; i < Math.min(C, num(c, 'max')); i++) { if (at(c, 'width')) W[i] = px(num(c, 'width')); if (flag(c, 'hidden') || (at(c, 'width') && !num(c, 'width'))) { hideC[i] = true; W[i] = 0; } }
  await fontsFor(S, rows);
  for (const [a, b, c, d] of merges) for (let r = b; r <= Math.min(d, R - 1); r++) for (let q = a; q <= Math.min(c, C - 1); q++) inMerge.set(r * 16384 + q, [a, b, c, d]);
  const wide = c => measure(c.t, c.st.f.z, familyFor(c.st.f.n), c.st.f.b) * (hasCJK(c.t) ? 1.1 : 1) + 7 + c.st.ind * 9 || 7;
  for (const [r, q] of rows) for (const [c, v] of q.c) if (v.n && !hideC[c] && c < C && !inMerge.has(r * 16384 + c) && !v.st.rot) { const w = wide(v); if (w > W[c]) W[c] = Math.min(w, 300); }
  const edge = [0]; W.forEach(w => edge.push(edge.at(-1) + w));
  if (edge.at(-1) < 1) return false;

  // 4. Rows that repeat at the top of every page: print titles, or frozen rows.
  let head = 0;
  const pt = X.names.find(n => at(n, 'name') === '_xlnm.Print_Titles' && num(n, 'localSheetId', -1) === meta.i), m = /\$(\d+):\$(\d+)/.exec(pt?.textContent || '');
  if (m) { if (+m[1] <= 3) head = +m[2]; } else { const pane = dig(x, 'sheetViews', 'sheetView', 'pane'); if (pane && /^frozen/.test(at(pane, 'state') || '')) head = num(pane, 'ySplit'); }
  if (head > 12 || head >= R || merges.some(q => q[1] < head && q[3] >= head)) head = 0;

  // 5. Page size, then the table itself in chunks.
  let right = edge.at(-1);
  for (const q of draw) if (q.from) right = Math.max(right, edge[Math.min(q.from[0], C - 1)] + q.from[1] + (q.to ? 0 : q.w || 0));
  if (right > edge.at(-1) + 1) edge.push(right);
  const plan = planTable(edge.filter((e, i) => !i || e > edge[i - 1]), set, Math.min(3, num(dig(x, 'sheetViews', 'sheetView', 'pane'), 'xSplit') || 1));
  if (plan.strips.length > 1) X.notes.push(`"${meta.name}" is wide, so its columns are split over ${plan.strips.length} pages side by side.`);
  if (plan.tiny) X.notes.push(`"${meta.name}" is very wide, so its text is small. Choose "Split across pages" for larger text.`);
  const make = r => {
    const q = rows.get(r), tr = h('tr', { style: { height: (q?.ht || defH) + 'px' } });
    if (q?.hide) return null;
    for (let c = 0; c < C; c++) {
      if (hideC[c]) continue;
      const mg = inMerge.get(r * 16384 + c);
      let v = q?.c.get(c), cs = 1, rs = 1;
      if (mg) {
        let c0 = mg[0]; while (hideC[c0]) c0++; let r0 = mg[1]; while (rows.get(r0)?.hide) r0++;
        if (c !== c0 || r !== r0) continue;
        cs = 0; for (let i = mg[0]; i <= Math.min(mg[2], C - 1); i++) if (!hideC[i]) cs++;
        rs = 0; for (let i = mg[1]; i <= Math.min(mg[3], R - 1); i++) if (!rows.get(i)?.hide) rs++;
        const far = rows.get(mg[3])?.c.get(mg[2])?.st.b; v = rows.get(mg[1])?.c.get(mg[0]) || v;
        if (v && far && (far.r || far.b)) v = { ...v, st: { ...v.st, b: { ...v.st.b, r: v.st.b.r || far.r, b: v.st.b.b || far.b } } };
      }
      const td = h('td', { colspan: cs > 1 ? cs : null, rowspan: rs > 1 ? rs : null });
      tr.append(td);
      if (!v) continue;
      const { st } = v, B = st.b;
      Object.assign(td.style, { backgroundColor: st.fill, borderLeft: B.l, borderRight: B.r, borderTop: B.t, borderBottom: B.b, verticalAlign: { top: 'top', center: 'middle', justify: 'top', distributed: 'middle' }[st.v] || 'bottom' });
      if (v.t === '' && !v.rich) continue;
      const al = st.h === 'center' || st.h === 'right' || st.h === 'left' || st.h === 'justify' ? st.h : st.h === 'centerContinuous' ? 'center' : v.n ? 'right' : v.b ? 'center' : 'left';
      const wrap = st.wrap || st.h === 'justify' || /\n/.test(v.t), box = h('div', { class: 'c' + (wrap ? ' w' : '') });
      box.style.textAlign = al; if (st.ind) box.style[al === 'right' ? 'paddingRight' : 'paddingLeft'] = 3 + st.ind * 9 + 'px';
      if (v.rich) for (const [t, f] of v.rich) box.append(style(h('span', null, t), f || st.f)); else box.append(v.t);
      style(box, st.f); if (v.c) box.style.color = v.c;
      const own = mg ? edge[Math.min(mg[2] + 1, C)] - edge[mg[0]] : W[c];
      if (st.rot) {
        const deg = st.rot === 255 ? 90 : st.rot > 90 ? st.rot - 90 : -st.rot, w = wide(v), z = st.f.z * 1.3, a = Math.abs(deg) * Math.PI / 180, H = w * Math.sin(a) + z * Math.cos(a);
        Object.assign(box.style, { position: 'absolute', width: w + 'px', height: z + 'px', left: '50%', bottom: (st.v === 'top' ? 'auto' : (H - z) / 2 + 'px'), marginLeft: -w / 2 + 'px', textAlign: 'center' });
        box.dataset.rot = deg; td.append(h('div', { style: { height: H + 'px', position: 'relative' } }, box));
      } else {
        if (!wrap) {
          const w = wide(v);
          if (w > own && !mg) {
            // Text may run over empty cells beside it, as in Excel. If there is no room it wraps, so nothing is lost.
            let l = c, rr = c; const free = i => i >= 0 && i < C && !(q.c.get(i)?.t || q.c.get(i)?.rich) && !inMerge.has(r * 16384 + i);
            if (al !== 'right') while (free(rr + 1) && edge[rr + 1] - edge[c] < w) rr++;
            if (al !== 'left') while (free(l - 1) && edge[c + 1] - edge[l] < w) l--;
            const room = edge[rr + 1] - edge[l];
            if (room >= w - 1 || (rr === C - 1 && al === 'left' && w < 900)) { box.style.width = Math.max(room, w) + 'px'; if (al === 'right') box.style.marginLeft = W[c] - Math.max(room, w) + 'px'; else if (al === 'center') box.style.marginLeft = (W[c] - w) / 2 + 'px', box.style.width = w + 'px'; box.style.position = 'relative'; }
            else { box.classList.add('w'); if (room > W[c] && al === 'left') box.style.width = room + 'px'; }
          } else if (w > own && mg) box.classList.add('w');
        }
        td.append(box);
      }
    }
    return tr;
  };
  const over = Math.max(edge.at(-1), 1), order = []; for (let r = head; r < R; r++) if (!rows.get(r)?.hide) order.push(r);
  const step = draw.length ? Infinity : Math.max(60, Math.floor(12000 / C));
  for (let i = 0; i === 0 || i < order.length;) {
    const part = order.slice(i, i + step), lastPart = i + part.length >= order.length;
    const box = stage(over, CSS);
    if (titled && !i) box.append(h('p', { class: 'nm', 'data-kn': '' }, meta.name));
    const wrap = h('div', { style: { position: 'relative' } }); box.append(wrap);
    const trs = new Map(), tb = h('tbody'), th = h('thead');
    for (let r = 0; r < head; r++) { const t = make(r); if (t) { th.append(t); trs.set(r, t); } }
    for (const r of part) { const t = make(r); if (t) { tb.append(t); trs.set(r, t); } }
    const vis = W.filter((_, c) => !hideC[c]);
    wrap.append(h('table', { style: { width: vis.reduce((a, b) => a + b, 0) + 'px' } }, h('colgroup', null, vis.map(w => h('col', { style: { width: w + 'px' } }))), th.childElementCount ? th : null, tb));
    for (const f of await useOurFonts(box)) X.swapped.add(f);
    const top0 = wrap.getBoundingClientRect().top;
    if (draw.length) {
      const y = r => { const t = trs.get(r); if (t) return t.getBoundingClientRect().top - top0; let a = 0; for (let k = r; k >= 0; k--) if (trs.get(k)) { a = trs.get(k).getBoundingClientRect().bottom - top0; break; } return a; };
      for (const d of draw) {
        const L = d.from ? edge[Math.min(d.from[0], C)] + Math.min(d.from[1], W[d.from[0]] || d.from[1]) : d.x, T = d.from ? y(d.from[2]) + d.from[3] : d.y;
        const w = d.to ? edge[Math.min(d.to[0], C)] + d.to[1] - L : d.w, hh = d.to ? y(d.to[2]) + d.to[3] - T : d.h;
        if (w > 1 && hh > 1) wrap.append(await d.make(w, hh, L, T));
      }
      await useOurFonts(box); await imagesReady(box);
    }
    const list = await walk(box, { signal });
    const topB = box.getBoundingClientRect().top, tops = part.map(r => trs.get(r).getBoundingClientRect().top - topB);
    const next = await flow(pdf, list, plan.frame, plan.scale, { strips: plan.strips, lead: plan.lead, last: lastPart, progress: f => progress((i + part.length * f) / Math.max(1, order.length)) });
    if (!order.length) break;
    if (next == null) i += part.length; else { const k = tops.findIndex(t => t >= next - 1); i += k > 0 ? k : part.length; }
  }
  return true;
}
function style(e, f) { Object.assign(e.style, { fontFamily: `"${f.n}"`, fontSize: (f.v && f.v !== 'baseline' ? f.z * .7 : f.z) + 'px', fontWeight: f.b ? 700 : 400, fontStyle: f.i ? 'italic' : 'normal', color: f.c, verticalAlign: f.v === 'superscript' ? 'super' : f.v === 'subscript' ? 'sub' : null, textDecorationLine: [f.u && 'underline', f.s && 'line-through'].filter(Boolean).join(' ') || 'none', textDecorationStyle: /^double/.test(f.u || '') ? 'double' : 'solid' }); return e; }
async function fontsFor(S, rows) {
  const need = new Set(); for (const q of rows.values()) for (const v of q.c.values()) need.add(familyFor(v.st.f.n) + '|' + (v.st.f.b ? 1 : 0));
  await Promise.all([...need].map(k => { const [f, b] = k.split('|'); return loadFont(f, b === '1', false); }));
}
const FC = { Black: '#000000', Red: '#ff0000', Blue: '#0000ff', Green: '#00b050', White: '#ffffff', Yellow: '#ffff00', Cyan: '#00ffff', Magenta: '#ff00ff' };
/** One cell -> {t: text to show, n: is it a number, rich: styled parts, c: colour from the number format} */
function value(X, c, st) {
  const t = at(c, 't') || 'n', v = kid(c, 'v')?.textContent;
  const rich = e => { const r = kids(e, 'r'); return r.length ? { t: r.map(q => kid(q, 't')?.textContent || '').join(''), rich: r.map(q => [kid(q, 't')?.textContent || '', kid(q, 'rPr') ? X.S.font(kid(q, 'rPr')) : null]) } : { t: kid(e, 't')?.textContent || '' }; };
  if (t === 's') { const e = X.shared[+v]; return e ? (e._v ||= rich(e)) && { ...e._v } : { t: '' }; }
  if (t === 'inlineStr') return rich(kid(c, 'is'));
  if (v === undefined || v === '') { if (kid(c, 'f') && v === undefined) { X.noCache++; return { t: 'formula' }; } return { t: '' }; }
  if (t === 'str') return { t: v };
  if (t === 'b') return { t: v === '1' ? 'TRUE' : 'FALSE', b: true };
  if (t === 'e') return { t: v, b: true };
  let n = parseFloat(v);
  if (t === 'd') { n = (Date.parse(v) - Date.UTC(1899, 11, 30)) / 864e5; }
  if (n !== n) return { t: v };
  const s = formatNumber(st.code, n, { date1904: X.d1904 });
  let col;
  if (typeof st.code === 'string') {
    const sec = st.code.split(';'), m = /\[(Black|Red|Blue|Green|White|Yellow|Cyan|Magenta)\]/i.exec(n < 0 && sec[1] !== undefined ? sec[1] : n === 0 && sec[2] !== undefined ? sec[2] : sec[0]);
    if (m) col = FC[m[1][0].toUpperCase() + m[1].slice(1).toLowerCase()];
  }
  return { t: s.trim() === '' ? '' : s.replace(/^ +| +$/g, ' ').trimStart(), n: true, c: col };
}

async function drawings(X, path) {
  if (!path) return [];
  const { o, env } = X, x = await o.xml(path), rel = await o.rels(path), out = [];
  const p = e => e ? [+kid(e, 'col').textContent, +kid(e, 'colOff').textContent / EMU, +kid(e, 'row').textContent, +kid(e, 'rowOff').textContent / EMU] : null;
  for (let a of x ? x.children : []) {
    if (a.localName === 'AlternateContent') a = kid(a, 'Choice')?.firstElementChild || a;
    if (!/Anchor$/.test(a.localName)) continue;
    const ext = kid(a, 'ext'), ps = kid(a, 'pos'), d = { from: p(kid(a, 'from')), to: p(kid(a, 'to')), x: num(ps, 'x') / EMU, y: num(ps, 'y') / EMU, w: num(ext, 'cx') / EMU, h: num(ext, 'cy') / EMU };
    const wrap = (w, hh, l, t, ...k) => h('div', { 'data-keep': '', style: { position: 'absolute', left: l + 'px', top: t + 'px', width: w + 'px', height: hh + 'px' } }, ...k);
    let e = [...a.children].find(q => /^(pic|graphicFrame|sp|cxnSp|grpSp|AlternateContent)$/.test(q.localName));
    if (e?.localName === 'AlternateContent') { const f = kid(e, 'Fallback')?.firstElementChild; e = /cx\d/.test(at(kid(e, 'Choice'), 'Requires') || '') ? { localName: 'bad' } : f || kid(e, 'Choice')?.firstElementChild; }
    if (!e) continue;
    if (e.localName === 'pic') {
      const u = await o.picture(rel.get(rid(dig(e, 'blipFill', 'blip')))?.target);
      d.make = async (w, hh, l, t) => wrap(w, hh, l, t, u ? h('img', { src: u, 'data-crop': cropOf(kid(e, 'blipFill')), style: { width: w + 'px', height: hh + 'px', display: 'block' } }) : missing(w, hh, 'Picture in a format browsers cannot show'));
    } else if (e.localName === 'graphicFrame') {
      const c = await o.xml(rel.get(rid(dig(e, 'graphic', 'graphicData', 'chart')))?.target);
      d.make = async (w, hh, l, t) => { let g = c && drawChart(c, w, hh, env); if (g) { if (!fillOf(kid(c, 'spPr'), env)) g = h('div', { style: { background: '#fff', outline: 'none', border: '1px solid #d9d9d9', width: w + 'px', height: hh + 'px' } }, g); } else { X.badCharts++; g = missing(w, hh, 'Chart: this type cannot be redrawn'); } return wrap(w, hh, l, t, g); };
    } else if (e.localName === 'sp' || e.localName === 'cxnSp') {
      d.make = async (w, hh, l, t) => {
        const sp = kid(e, 'spPr'), geo = geometry(sp, w, hh), el = wrap(w, hh, l, t);
        el.append(drawShape(geo, w, hh, fillOf(sp, env) ?? (kid(e, 'style') ? { css: `#${env.theme.colours.accent1}` } : null), lineOf(kid(sp, 'ln'), env)));
        const [a0, b0, c0, d0] = geo.rect || [0, 0, w, hh], tb = h('div', { style: { position: 'absolute', left: a0 + 'px', top: b0 + 'px', width: c0 - a0 + 'px', height: d0 - b0 + 'px', padding: '5px 9px', font: '14.67px PCarlito,Calibri' } });
        for (const q of kids(kid(e, 'txBody'), 'p')) { const r0 = kid(kid(q, 'r'), 'rPr'); tb.append(h('p', { style: { margin: 0, minHeight: '1.2em', textAlign: { ctr: 'center', r: 'right' }[at(kid(q, 'pPr'), 'algn')], fontSize: num(r0, 'sz', 1100) / 75 + 'px', fontWeight: at(r0, 'b') === '1' ? 700 : 400, color: fillOf(r0, env)?.css || (kid(e, 'style') ? '#fff' : '#000') } }, kids(q, 'r').map(r => kid(r, 't')?.textContent || '').join(''))); }
        el.append(tb); return el;
      };
    } else if (e.localName === 'bad') d.make = async (w, hh, l, t) => { X.badCharts++; return wrap(w, hh, l, t, missing(w, hh, 'Chart: this type cannot be redrawn')); };
    else continue;
    out.push(d);
  }
  return out;
}
