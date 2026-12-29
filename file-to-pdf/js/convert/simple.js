// Readers for pictures, SVG, plain text, CSV and Markdown.
import { UserError, asset, h, loadScript, breathe } from './util.js';
import { stage, imagesReady } from './stage.js';
import { useOurFonts, loadFont, measure, hasCJK } from './fonts.js';
import { walk } from './walk.js';
import { paperOf, marginOf, flow } from './paginate.js';
import { bitmapOf } from './images.js';
import { planTable } from './wide.js';

/* ---------- pictures ---------- */
function pictureSize(b) {
  const v = new DataView(b.buffer, b.byteOffset, b.byteLength);
  if (b.length < 30) return null;
  if (v.getUint32(0) === 0x89504E47) return [v.getUint32(16), v.getUint32(20)];
  if (b[0] === 0x42 && b[1] === 0x4D) return [Math.abs(v.getInt32(18, true)), Math.abs(v.getInt32(22, true))];
  if (b[0] === 0x47 && b[1] === 0x49) return [v.getUint16(6, true), v.getUint16(8, true)];
  return null;
}
export async function image(file, pdf, set, { notes, progress }) {
  const head = new Uint8Array(await file.arrayBuffer());
  const dims = pictureSize(head);
  if (dims && dims[0] * dims[1] > 1.5e8) throw new UserError('This picture has too many pixels for a web browser. Make it smaller and try again.');
  const tail = head.subarray(Math.max(0, head.length - 4096));
  if (head[0] === 0x89 && head[1] === 0x50 && !new TextDecoder('latin1').decode(tail).includes('IEND'))
    throw new UserError('This picture is damaged: part of the file is missing. Download or export it again.');
  if (head[0] === 0xFF && head[1] === 0xD8) {
    let i = head.length - 1; while (i > 1 && !(head[i] === 0xD9 && head[i - 1] === 0xFF)) i--;
    if (i <= 1) notes.push('The end of this picture file is missing, so part of the picture may be grey.');
  }
  progress(0.2, 'Opening picture');
  const b = await bitmapOf(file), W = b.width, H = b.height;
  if (!W || !H) throw new UserError('This picture is empty.');
  const [w, hh] = paperOf(set, W > H ? 'landscape' : 'portrait'), m = marginOf(set, 28.35);
  // Fill the page, but do not blow a tiny picture up until it is only blocks.
  const k = Math.min((w - 2 * m) / W, (hh - 2 * m) / H, 72 / 50);
  const page = pdf.addPage(w, hh), pw = W * k, ph = H * k;
  const url = asset(file);
  progress(0.5, 'Compressing picture');
  await pdf.draw(page, [{ k: 'i', url, x: 0, y: 0, w: pw, h: ph, a: 1, box: [0, 0, pw, ph] }], { x0: 0, y0: 0, x1: pw, y1: ph }, { x: (w - pw) / 2, y: (hh - ph) / 2 }, 1);
  pdf.closePage(page);
  if (/\.gif$/i.test(file.name) && countFrames(head) > 1) notes.push('This is a moving GIF. The PDF shows its first picture.');
}
function countFrames(b) { let n = 0; for (let i = 0; i < b.length - 8 && n < 2; i++) if (b[i] === 0x21 && b[i + 1] === 0xF9 && b[i + 2] === 4) n++; return n; }

/** Clean an SVG so it can be shown safely, and make <use> copies real. */
export function openSvg(text, notes) {
  const doc = new DOMParser().parseFromString(text, 'image/svg+xml');
  const src = doc.documentElement;
  if (doc.querySelector('parsererror') || src.localName !== 'svg') throw new UserError('This SVG file is damaged or is not a drawing.');
  for (let round = 0; round < 4; round++) {
    const uses = [...src.querySelectorAll('use')];
    if (!uses.length) break;
    if (uses.length > 3000) throw new UserError('This drawing is too complex for this tool.');
    for (const u of uses) {
      const id = (u.getAttribute('href') || u.getAttribute('xlink:href') || '').replace(/^#/, '');
      const t = id && src.querySelector('#' + CSS.escape(id));
      if (!t || t.contains(u)) { u.remove(); continue; }
      const g = doc.createElementNS('http://www.w3.org/2000/svg', 'g');
      for (const a of [...u.attributes]) if (!/^(x|y|width|height|href|xlink:href)$/.test(a.name)) g.setAttribute(a.name, a.value);
      const c = t.cloneNode(true);
      c.removeAttribute('id');
      const x = parseFloat(u.getAttribute('x')) || 0, y = parseFloat(u.getAttribute('y')) || 0;
      g.setAttribute('transform', `${u.getAttribute('transform') || ''} translate(${x} ${y})`);
      if (t.localName === 'symbol') {
        const n = doc.createElementNS('http://www.w3.org/2000/svg', 'svg');
        for (const a of c.attributes) n.setAttribute(a.name, a.value);
        for (const k of ['width', 'height']) if (u.hasAttribute(k)) n.setAttribute(k, u.getAttribute(k));
        n.append(...c.childNodes); g.append(n);
      } else g.append(c);
      u.replaceWith(g);
    }
  }
  if ([...src.querySelectorAll('image')].some(i => !/^data:/i.test(i.getAttribute('href') || i.getAttribute('xlink:href') || ''))) notes.push('This drawing links to pictures kept somewhere else. They were left out.');
  for (const i of src.querySelectorAll('image')) if (!/^data:/i.test(i.getAttribute('href') || i.getAttribute('xlink:href') || '')) i.remove();
  const clean = window.DOMPurify.sanitize(new XMLSerializer().serializeToString(src), { USE_PROFILES: { svg: true, svgFilters: true }, RETURN_DOM_FRAGMENT: true });
  const el = clean.querySelector('svg');
  if (!el) throw new UserError('This SVG file is damaged or is not a drawing.');
  return el;
}
const unit = v => { const m = /^\s*([\d.]+)\s*(px|pt|mm|cm|in|pc)?\s*$/.exec(v || ''); return m ? m[1] * ({ pt: 4 / 3, mm: 96 / 25.4, cm: 96 / 2.54, in: 96, pc: 16 }[m[2]] || 1) : 0; };
export async function svg(file, pdf, set, { notes, progress, signal }) {
  await loadScript('purify.min.js');
  const el = openSvg(decode(await file.arrayBuffer()), notes);
  let W = unit(el.getAttribute('width')), H = unit(el.getAttribute('height'));
  const vb = (el.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number);
  const ok = vb.length === 4 && vb[2] > 0 && vb[3] > 0;
  if (!W && !H) { W = ok ? vb[2] : 300; H = ok ? vb[3] : 150; } else if (!W) W = ok ? H * vb[2] / vb[3] : H; else if (!H) H = ok ? W * vb[3] / vb[2] : W;
  if (!ok) el.setAttribute('viewBox', `0 0 ${W} ${H}`);
  const k0 = 800 / Math.max(W, H); W *= k0; H *= k0;
  el.setAttribute('width', W); el.setAttribute('height', H); el.style.width = W + 'px'; el.style.height = H + 'px';
  const box = stage(W);
  box.append(h('div', { style: { width: W + 'px', height: H + 'px', overflow: 'hidden' } }, el));
  await useOurFonts(box);
  progress(0.4, 'Drawing');
  const list = await walk(box, { signal });
  if (list.items.some(i => i.k === 's')) notes.push('This drawing uses special effects, so it was saved as a picture. Its words can still be selected.');
  const [w, hh] = paperOf(set, W > H ? 'landscape' : 'portrait'), m = marginOf(set, 28.35);
  const k = Math.min((w - 2 * m) / W, (hh - 2 * m) / H), page = pdf.addPage(w, hh);
  await pdf.draw(page, list.items, { x0: 0, y0: 0, x1: W, y1: H }, { x: (w - W * k) / 2, y: (hh - H * k) / 2 }, k, { clip: true });
  pdf.closePage(page);
}

/* ---------- text ---------- */
/** Bytes to text: Unicode first, then the older Western and Chinese encodings. */
export function decode(buf) {
  const b = new Uint8Array(buf);
  if (b[0] === 0xFF && b[1] === 0xFE) return new TextDecoder('utf-16le').decode(b);
  if (b[0] === 0xFE && b[1] === 0xFF) return new TextDecoder('utf-16be').decode(b);
  const probe = b.subarray(0, 4096);
  let zero = 0, high = 0;
  for (const v of probe) { if (!v) zero++; if (v > 127) high++; }
  if (zero > probe.length * 0.3 && b[1] === 0) return new TextDecoder('utf-16le').decode(b);
  if (zero) throw new UserError('This file is not plain text. It may be a different kind of file with the wrong ending.');
  try { return new TextDecoder('utf-8', { fatal: true }).decode(b); } catch { /* older encoding */ }
  if (high > probe.length * 0.25) for (const e of ['big5', 'gb18030']) try { return new TextDecoder(e, { fatal: true }).decode(b); } catch { /* next */ }
  return new TextDecoder('windows-1252').decode(b);
}
const tidy = t => t.replace(/\r\n?/g, '\n').replace(/\u00AD/g, '').replace(/[\u0000-\u0008\u000B\u000E-\u001F]/g, '');

export async function text(file, pdf, set, { progress, signal }) {
  const src = tidy(decode(await file.arrayBuffer()));
  if (!src.trim()) throw new UserError('This file has no text in it.');
  const lines = [];
  for (const l of src.split('\n')) {
    if (l.length <= 2000) lines.push(l);
    else for (let i = 0; i < l.length; i += 2000) lines.push(l.slice(i, i + 2000));
  }
  const [w, hh] = paperOf(set), m = marginOf(set, 56.7);
  const frame = { w, h: hh, left: m, top: m, width: w - 2 * m, height: hh - 2 * m };
  for (let at = 0; at < lines.length;) {
    const part = lines.slice(at, at + 1500), last = at + part.length >= lines.length;
    const box = stage(frame.width / 0.75, '.page{font-family:PLiberationMono,"Courier New",monospace;font-size:13.33px;line-height:1.35;white-space:pre-wrap;tab-size:4}');
    const rows = part.map(l => {
      const d = h('div', { 'data-keep': '' }, l.replace(/\f/g, '') || '\n');
      if (l.includes('\f')) d.dataset.pb = '';
      return d;
    });
    box.append(...rows);
    await useOurFonts(box);
    const list = await walk(box, { signal });
    const top = box.getBoundingClientRect().top, tops = rows.map(r => r.getBoundingClientRect().top - top);
    const next = await flow(pdf, list, frame, 0.75, { last, progress: f => progress((at + part.length * f) / lines.length, 'Writing pages') });
    if (next == null) at += part.length;
    else { const i = tops.findIndex(t => t >= next - 1); at += i > 0 ? i : part.length; }
  }
}

/* ---------- CSV ---------- */
export async function csv(file, pdf, set, { notes, progress, signal }) {
  await loadScript('papaparse.min.js');
  const src = tidy(decode(await file.arrayBuffer()));
  const r = window.Papa.parse(src, { skipEmptyLines: 'greedy' });
  const rows = r.data;
  if (!rows.length) throw new UserError('This file has no data in it.');
  let cols = 0, cells = 0;
  for (const x of rows) { cols = Math.max(cols, x.length); cells += x.length; }
  if (cells > 600000) throw new UserError(`This table is too large to turn into a PDF in a browser (${rows.length.toLocaleString()} rows). Split it into smaller files.`);
  if (cols > 500) throw new UserError('This table has more than 500 columns, which is too wide for a PDF.');
  await Promise.all([loadFont('LiberationSans', false, false), loadFont('LiberationSans', true, false)]);
  const FS = 12, width = Array(cols).fill(28), num = Array(cols).fill(0), filled = Array(cols).fill(0);
  const step = Math.max(1, Math.floor(rows.length / 3000));
  rows.forEach((row, i) => {
    if (i && i % step) return;
    row.forEach((v, c) => {
      for (const l of v.split('\n')) width[c] = Math.max(width[c], Math.min(260, measure(l.slice(0, 80), FS, 'LiberationSans', !i) * (hasCJK(l) ? 1.1 : 1) + 14));
      if (i && v.trim()) { filled[c]++; if (/^[-+(]?[£$€¥]?[\d,. ]+%?\)?$/.test(v.trim())) num[c]++; }
    });
  });
  const edges = [0]; width.forEach(x => edges.push(edges.at(-1) + Math.ceil(x)));
  const plan = planTable(edges, set);
  if (plan.strips.length > 1) notes.push(`This table is wide, so its columns are split over ${plan.strips.length} pages side by side.`);
  if (plan.tiny) notes.push('This table is very wide, so its text is small. Choose "Split across pages" for larger text.');
  const isNum = c => filled[c] && num[c] / filled[c] > 0.8;
  const css = 'table{table-layout:fixed;border-collapse:collapse;font-size:12px;line-height:1.3}td,th{border:1px solid #b9c0c8;padding:3px 6px;vertical-align:top;white-space:pre-wrap;text-align:left}th{background:#e9edf1;font-weight:700}.n{text-align:right}';
  const cell = (tag, v, c) => h(tag, { class: isNum(c) ? 'n' : null }, v);
  const full = row => Array.from({ length: cols }, (_, c) => row[c] ?? '');
  const body = rows.slice(1);
  for (let at = 0; at === 0 || at < body.length;) {
    const part = body.slice(at, at + 400), last = at + part.length >= body.length;
    const box = stage(edges.at(-1), css);
    const trs = part.map(row => h('tr', null, full(row).map((v, c) => cell('td', v, c))));
    box.append(h('table', { style: { width: edges.at(-1) + 'px' } },
      h('colgroup', null, width.map(x => h('col', { style: { width: Math.ceil(x) + 'px' } }))),
      h('thead', null, h('tr', null, full(rows[0]).map((v, c) => cell('th', v, c)))), h('tbody', null, trs)));
    await useOurFonts(box);
    const list = await walk(box, { signal });
    const top = box.getBoundingClientRect().top, tops = trs.map(t => t.getBoundingClientRect().top - top);
    const next = await flow(pdf, list, plan.frame, plan.scale, { strips: plan.strips, lead: plan.lead, last, progress: f => progress((at + part.length * f) / body.length, 'Writing pages') });
    if (!body.length) break;
    if (next == null) at += part.length; else { const i = tops.findIndex(t => t >= next - 1); at += i > 0 ? i : part.length; }
  }
}

/* ---------- Markdown ---------- */
const MD = `
.page{font:14.67px/1.5 PCarlito,Calibri,sans-serif}
h1,h2,h3,h4,h5,h6{line-height:1.25;margin:1.1em 0 .45em;font-weight:700}h1{font-size:28px;margin-top:0;border-bottom:2px solid #d5dae0;padding-bottom:5px}h2{font-size:21.5px;border-bottom:1px solid #d5dae0;padding-bottom:3px}h3{font-size:18px}h4{font-size:16px}h5,h6{font-size:14.67px}
p,ul,ol,pre,blockquote,table,dl{margin:0 0 .75em}ul,ol{padding:0 0 0 26px;list-style:none}li{position:relative;margin:.15em 0}li>p{margin:0 0 .4em}li>ul,li>ol{margin:.15em 0}
.mk{position:absolute;right:100%;margin-right:7px;white-space:pre}
code,kbd,samp{font-family:PLiberationMono,monospace;font-size:.88em;background:#eef1f4;border-radius:3px;padding:.05em .25em}
pre{background:#f3f5f7;border:1px solid #dde2e7;border-radius:4px;padding:9px 11px;white-space:pre-wrap;font-family:PLiberationMono,monospace;font-size:12.7px;line-height:1.4;tab-size:4}pre code{background:none;padding:0;font-size:inherit}
blockquote{border-left:4px solid #c3cad2;padding:1px 0 1px 13px;color:#47505a}blockquote>:last-child{margin-bottom:0}
table{border-collapse:collapse}th,td{border:1px solid #b9c0c8;padding:4px 9px;text-align:left;vertical-align:top}th{background:#e9edf1;font-weight:700}[align=center]{text-align:center}[align=right]{text-align:right}
hr{border:0;border-top:1px solid #aeb6bf;margin:1.3em 0;height:0}img{max-width:100%;height:auto}a{color:#0b57a4;text-decoration:underline}del,s{text-decoration:line-through}strong,b{font-weight:700}em,i{font-style:italic}sub{vertical-align:sub;font-size:.75em}sup{vertical-align:super;font-size:.75em}mark{background:#fff3a3}.miss{border:1px dashed #98a1ab;color:#47505a;padding:2px 7px}`;
export async function markdown(file, pdf, set, { notes, progress, signal }) {
  await Promise.all([loadScript('marked.umd.js'), loadScript('purify.min.js')]);
  let src = tidy(decode(await file.arrayBuffer()));
  if (!src.trim()) throw new UserError('This file has no text in it.');
  src = src.replace(/^---\n[\s\S]*?\n---\n/, ''); // hidden settings some editors put at the top
  const frag = window.DOMPurify.sanitize(window.marked.parse(src, { gfm: true, async: false }), { RETURN_DOM_FRAGMENT: true, FORBID_TAGS: ['style', 'form', 'button', 'video', 'audio', 'iframe'] });
  const [w, hh] = paperOf(set), m = marginOf(set, 56.7);
  const frame = { w, h: hh, left: m, top: m, width: w - 2 * m, height: hh - 2 * m };
  const box = stage(frame.width / 0.75, MD);
  let missing = 0;
  for (const i of frag.querySelectorAll('img')) if (!/^data:image\//i.test(i.getAttribute('src') || '')) { missing++; i.replaceWith(h('span', { class: 'miss' }, 'Picture: ' + (i.alt || 'no description'))); }
  if (missing) notes.push(`${missing} linked picture${missing > 1 ? 's are' : ' is'} not inside this file, so only the description is shown.`);
  for (const c of frag.querySelectorAll('input')) c.type === 'checkbox' ? c.replaceWith(c.hasAttribute('checked') ? '\u2611' : '\u2610') : c.remove();
  for (const d of frag.querySelectorAll('details')) d.setAttribute('open', '');
  box.append(frag);
  for (const l of box.querySelectorAll('ul, ol')) {
    let n = l.localName === 'ol' ? (parseInt(l.getAttribute('start')) || 1) : 0, depth = 0;
    for (let p = l.parentElement.closest('ul'); p; p = p.parentElement.closest('ul')) depth++;
    for (const li of l.children) if (li.localName === 'li') {
      const task = /^[\u2610\u2611]/.test(li.textContent.trimStart());
      if (!task) li.prepend(h('span', { class: 'mk' }, l.localName === 'ol' ? n++ + '.' : ['\u2022', '\u25E6', '\u25AA'][depth % 3]));
    }
  }
  for (const e of box.querySelectorAll('h1,h2,h3,h4,h5,h6')) e.dataset.kn = '';
  await useOurFonts(box);
  const maxH = frame.height / 0.75;
  await imagesReady(box);
  for (const i of box.querySelectorAll('img')) { const r = i.getBoundingClientRect(); if (r.height > maxH) { i.style.width = r.width * maxH / r.height + 'px'; } if (/^data:image\/svg/i.test(i.src)) i.style.maxWidth = '100%'; }
  await breathe(signal, true);
  const list = await walk(box, { signal });
  const over = Math.max(...list.items.map(i => i.box[2]), 0);
  // A table that is too wide shrinks the page a little instead of being cut off.
  const k = Math.max(0.5, Math.min(1, list.width ? frame.width / 0.75 / Math.max(over, frame.width / 0.75) : 1));
  await flow(pdf, { ...list, width: over + 4 }, frame, 0.75 * k, { progress: f => progress(0.3 + 0.7 * f, 'Writing pages') });
}
