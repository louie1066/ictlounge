/* Text Extractor (OCR): the tool page tools/text-extractor.html. Files are read in the browser and never uploaded. */
(() => {
'use strict';
/* ==================================================================
   1. HELPERS, STATE AND MESSAGES
   ================================================================== */
const $ = id => document.getElementById(id);
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
const plural = (n, one, many = one + 's') => `${n.toLocaleString()} ${n === 1 ? one : many}`;
const nextFrame = () => new Promise(r => setTimeout(r, 0));
const LOW = 70;                       // pages below this confidence are flagged

const S = {                           // everything the page knows
  docs: [], cur: null, page: 0, langs: ['eng'], run: null, ascii: false, saved: true, nextId: 1,
  clean: { rotate: 0, deskew: false, gray: false, contrast: 0, bw: 'off', level: 128, psm: '3' }
};

/* AppErr carries a message that is safe to show. fatal = the whole file fails, not just one page. */
class AppErr extends Error { constructor(msg, code = '', fatal = false) { super(msg); this.code = code; this.fatal = fatal; } }
class Cancelled extends Error {}

/* Tidy text from any source: one kind of line ending, no control characters that would break Word or PDF files. */
const tidy = t => (t || '').replace(/\r\n?|\u2028|\u2029/g, '\n').replace(/\f/g, '\n\n').replace(/[\u0000-\u0008\u000b\u000e-\u001f\u007f\ufeff]/g, '')
  .replace(/[\ud800-\udbff](?![\udc00-\udfff])|(^|[^\ud800-\udbff])[\udc00-\udfff]/g, '$1\ufffd');
const tidyRead = t => tidy(t).replace(/[ \t]+$/gm, '').replace(/\n{3,}/g, '\n\n').trim();

let toastTimer;
function toast(msg) {
  $('toast').textContent = msg; $('toast').hidden = false; $('live').textContent = msg;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => { $('toast').hidden = true; }, 5000);
}

/* One reusable dialog. Resolves with the pressed button's value, or null when closed with Escape. */
function ask({ title, body, buttons, wide, onOpen }) {
  return new Promise(resolve => {
    const d = $('dlg'); let answer = null;
    d.className = wide ? 'wide' : '';
    const form = el('form', { method: 'dialog' });
    form.append(el('h2', { id: 'dlgt', textContent: title }));
    for (const b of [].concat(body)) form.append(typeof b === 'string' ? el('p', { textContent: b }) : b);
    const bar = el('div', { className: 'bar' });
    // The main button is first in the code so that Enter uses it, and shown last.
    for (const b of buttons) bar.append(el('button', { type: b.main ? 'submit' : 'button', className: b.main ? 'main' : '', textContent: b.label, style: b.main ? 'order:1' : '', onclick: e => { e.preventDefault(); answer = b.value; d.close(); } }));
    form.onsubmit = e => e.preventDefault();
    form.append(bar); d.replaceChildren(form);
    d.onclose = () => { d.onclose = null; const a = answer; d.replaceChildren(); resolve(a); };
    d.showModal(); if (onOpen) onOpen(d);
  });
}
const confirmBox = (title, body, yes) => ask({ title, body, buttons: [{ label: yes, value: true, main: true }, { label: 'Go back', value: null }] });

/* ==================================================================
   2. LIBRARIES, loaded only when a file or export needs them.
      Exact versions, with a second host if the first one fails.
   ================================================================== */
const HOSTS = ['https://cdn.jsdelivr.net/npm/', 'https://unpkg.com/'];
const LIBS = {
  tesseract: { name: 'the text reader (Tesseract.js)', files: ['tesseract.js@7.0.0/dist/tesseract.min.js'], get: () => window.Tesseract },
  pdf:       { name: 'the PDF reader (PDF.js)', module: 'pdfjs-dist@6.5.438/legacy/build/pdf.min.mjs' },
  mammoth:   { name: 'the Word reader (Mammoth)', files: ['mammoth@1.13.1/mammoth.browser.min.js'], get: () => window.mammoth },
  docx:      { name: 'the Word writer (docx)', files: ['docx@9.22.0/dist/index.iife.js'], get: () => window.docx },
  pdfkit:    { name: 'the PDF writer (PDFKit)', files: ['pdfkit@0.21.0/js/pdfkit.standalone.js'], get: () => window.PDFDocument },
  bidi:      { name: 'the right-to-left text helper (bidi-js)', files: ['bidi-js@1.1.0/dist/bidi.min.js'], get: () => window.bidi_js },
  zip:       { name: 'the ZIP writer (JSZip)', files: ['jszip@3.10.1/dist/jszip.min.js'], get: () => window.JSZip },
  tiff:      { name: 'the TIFF reader (UTIF)', files: ['pako@2.1.0/dist/pako.min.js', 'utif2@4.1.0/UTIF.js'], get: () => window.UTIF },
  heic:      { name: 'the HEIC reader (heic-to)', module: 'heic-to@1.6.7/dist/csp/heic-to.js' }
};
const libCache = {};
function addScript(src) {
  return new Promise((ok, no) => {
    const s = el('script', { src, async: true, crossOrigin: 'anonymous' });
    s.onload = ok; s.onerror = () => { s.remove(); no(new Error('load ' + src)); };
    document.head.append(s);
  });
}
function lib(key) {
  return libCache[key] ||= (async () => {
    const L = LIBS[key];
    for (const host of HOSTS) {
      try {
        if (L.module) return { api: await import(host + L.module), host };
        for (const f of L.files) await addScript(host + f);
        if (L.get()) return { api: L.get(), host };
      } catch (e) { console.warn(e); }
    }
    throw new AppErr(`Could not download ${L.name}. Check your internet connection, or ask whether your network blocks cdn.jsdelivr.net, then try again.`, 'lib', true);
  })().catch(e => { delete libCache[key]; throw e; });
}
async function fetchBytes(path, name) {
  for (const host of HOSTS) {
    try { const r = await fetch(host + path); if (r.ok) return new Uint8Array(await r.arrayBuffer()); } catch (e) { console.warn(e); }
  }
  throw new AppErr(`Could not download ${name}. Check your internet connection and try again.`, 'lib', true);
}

/* ==================================================================
   3. ADDING FILES: work out what each file really is, and check it opens
   ================================================================== */
const KINDS = { png: 'image', jpg: 'image', jpeg: 'image', jfif: 'image', webp: 'image', bmp: 'image', gif: 'image', tif: 'tiff', tiff: 'tiff', heic: 'heic', heif: 'heic', pdf: 'pdf', docx: 'docx', txt: 'txt' };
const extOf = n => (/\.([a-z0-9]+)$/i.exec(n) || [, ''])[1].toLowerCase();
const CORRUPT = 'This file is damaged or incomplete, so it cannot be opened. Try saving or scanning it again.';

/* Reads the first bytes of the file. The name alone is not trusted. */
function sniff(b) {
  const s = String.fromCharCode(...b.subarray(0, 1024));
  if (s.startsWith('\x89PNG') || s.startsWith('\xff\xd8\xff') || s.startsWith('GIF8') || (s.startsWith('RIFF') && s.slice(8, 12) === 'WEBP') || (s.startsWith('BM') && b[14] >= 12 && b[15] === 0)) return 'image';
  if (s.startsWith('II*\0') || s.startsWith('MM\0*')) return 'tiff';
  if (s.slice(4, 8) === 'ftyp') return /^(heic|heix|heim|heis|hevc|hevx|mif1|msf1)/.test(s.slice(8, 12)) && !/avif/.test(s.slice(8, 40)) ? 'heic' : 'other';
  if (s.includes('%PDF-')) return 'pdf';
  if (s.startsWith('PK\x03\x04')) return 'zip';
  if (s.startsWith('\xd0\xcf\x11\xe0')) return 'ole';
  return '';
}
function decideKind(ext, sig, size) {
  if (!size) throw new AppErr('This file is empty.', 'corrupt');
  const want = KINDS[ext];
  if (ext === 'doc') throw new AppErr('Old Word files (.doc) are not supported. Open it in Word, save it as .docx, then add it again.', 'type');
  if (want === 'docx') {
    if (sig === 'ole') throw new AppErr('This Word file has a password. Open it in Word, remove the password, save it, then add it again.', 'password-docx');
    if (sig !== 'zip') throw new AppErr(CORRUPT, 'corrupt');
    return 'docx';
  }
  if (want === 'txt') { if (['image', 'tiff', 'heic', 'pdf'].includes(sig)) return sig; return 'txt'; }
  if (['image', 'tiff', 'heic', 'pdf'].includes(sig)) return sig;
  if (want) throw new AppErr(CORRUPT, 'corrupt');
  throw new AppErr(`${ext ? '.' + ext + ' files are' : 'This type of file is'} not supported. Use PNG, JPG, WebP, BMP, GIF, TIFF, HEIC, PDF, DOCX or TXT.`, 'type');
}

let checking = Promise.resolve();
function addFiles(list) {
  const files = [...list]; if (!files.length) return;
  for (const file of files) {
    const doc = { id: S.nextId++, file, name: file.name || 'picture.png', kind: '', status: 'checking', msg: 'Checking the file', numPages: 0, range: '', pages: [], undo: [], redo: [], outName: '', edited: false };
    doc.outName = safeName(doc.name.replace(/\.[^.]+$/, ''));
    S.docs.push(doc);
    checking = checking.then(() => inspect(doc));
  }
  S.nameTouched = false; drawFiles();
}
async function inspect(doc) {
  if (!S.docs.includes(doc)) return;
  try {
    const head = new Uint8Array(await doc.file.slice(0, 1024).arrayBuffer());
    doc.kind = decideKind(extOf(doc.name), sniff(head), doc.file.size);
    if (doc.kind === 'pdf') {
      await openPdf(doc); doc.numPages = doc.pdf.numPages;
    } else if (doc.kind === 'tiff') {
      doc.numPages = (await tiffPages(doc)).length;
    } else doc.numPages = 1;
    if (doc.kind === 'txt') {
      const text = await readTxt(doc.file);
      doc.pages = [newPage(1, text, null, 'txt')]; doc.raw = text;
      doc.status = 'done'; doc.msg = text.trim() ? 'Loaded into the editor' : 'No text found. The file is blank.'; doc.empty = !text.trim();
      if (S.docs.includes(doc)) showEditor(doc);
    } else { doc.status = 'ready'; doc.msg = doc.kind === 'pdf' || doc.kind === 'tiff' ? plural(doc.numPages, 'page') + ', ready' : 'Ready'; }
  } catch (e) { fail(doc, e); }
  drawFiles();
}
function fail(doc, e) {
  if (!(e instanceof AppErr)) console.warn(doc.name, e);
  doc.status = 'error'; doc.code = e.code || ''; doc.msg = e instanceof AppErr ? e.message : CORRUPT;
}
const newPage = (n, text, conf, via, extra = {}) => ({ n, text, conf, via, note: '', uni: null, ...extra });

async function readTxt(file) {
  const b = new Uint8Array(await file.arrayBuffer());
  const dec = (enc, fatal) => new TextDecoder(enc, { fatal }).decode(b);
  if (b[0] === 0xff && b[1] === 0xfe) return tidy(dec('utf-16le'));
  if (b[0] === 0xfe && b[1] === 0xff) return tidy(dec('utf-16be'));
  if (b.subarray(0, 4096).includes(0)) throw new AppErr('This does not look like a text file. It may be damaged, or have the wrong file ending.', 'corrupt');
  try { return tidy(dec('utf-8', true)); } catch { return tidy(dec('windows-1252')); }
}

/* "1-3, 5" becomes [1,2,3,5]. An empty box means every page. */
function parseRange(str, max) {
  if (!str.trim()) return Array.from({ length: max }, (_, i) => i + 1);
  const out = new Set();
  for (const part of str.split(/[,;]+/).map(p => p.trim()).filter(Boolean)) {
    const m = /^(\d+)?\s*([-\u2013])?\s*(\d+)?$/.exec(part);
    if (!m || (!m[1] && !m[3])) throw new AppErr(`"${part}" is not a page range. Type something like 1-3, 5.`);
    const a = m[1] ? +m[1] : 1, z = m[2] ? (m[3] ? +m[3] : max) : a;
    if (a < 1 || z > max || a > z) throw new AppErr(`"${part}" does not fit. This file has pages 1 to ${max}.`);
    for (let i = a; i <= z; i++) out.add(i);
  }
  return [...out].sort((a, b) => a - b);
}

function drawFiles() {
  const box = $('files'), act = document.activeElement && document.activeElement.dataset.keep, pos = act && document.activeElement.selectionStart;
  box.replaceChildren(...S.docs.map(doc => {
    const li = el('li');
    const cls = doc.status === 'error' ? 'bad' : doc.empty || doc.status === 'stopped' ? 'warn' : doc.status === 'done' ? 'good' : '';
    const size = doc.file.size < 1e6 ? Math.max(1, Math.round(doc.file.size / 1e3)) + ' KB' : (doc.file.size / 1e6).toFixed(1) + ' MB';
    li.append(el('span', { className: 'kind', textContent: (extOf(doc.name) || 'file').slice(0, 5).toUpperCase() }),
      el('div', {}, el('div', { className: 'fname', textContent: doc.name }), el('div', { className: 'msg ' + cls, textContent: `${doc.msg}${doc.status === 'ready' ? ' (' + size + ')' : ''}` })),
      el('button', { type: 'button', className: 'plain rm', textContent: 'Remove', ariaLabel: 'Remove ' + doc.name, disabled: !!S.run, onclick: () => removeDoc(doc) }));
    const fx = el('div', { className: 'fx' });
    if (doc.kind === 'pdf' && doc.numPages > 1 && (doc.status === 'ready' || doc.status === 'stopped')) {
      const id = 'range' + doc.id;
      const inp = el('input', { type: 'text', id, value: doc.range, placeholder: 'All, or 1-3, 5', disabled: !!S.run, autocomplete: 'off', oninput: () => { doc.range = inp.value; } });
      inp.dataset.keep = id; fx.append(el('label', { htmlFor: id, textContent: 'Pages to read' }), inp);
      if (doc.rangeErr) { inp.setAttribute('aria-invalid', 'true'); inp.setAttribute('aria-describedby', id + 'e'); fx.append(el('span', { id: id + 'e', className: 'msg bad', textContent: doc.rangeErr })); }
    }
    if (doc.status === 'error' && doc.code === 'password') fx.append(el('button', { type: 'button', textContent: 'Enter password', onclick: () => retry(doc) }));
    if (doc.status === 'error' && doc.code === 'lib') fx.append(el('button', { type: 'button', textContent: 'Try again', onclick: () => retry(doc) }));
    if ((doc.status === 'done' || doc.status === 'stopped') && doc.kind !== 'txt') fx.append(el('button', { type: 'button', className: 'plain', style: 'margin-left:-.5rem', textContent: 'Start this file again', disabled: !!S.run, onclick: () => resetDoc(doc) }));
    if (fx.children.length) li.append(fx);
    return li;
  }));
  if (act && $(act)) { $(act).focus(); $(act).setSelectionRange(pos, pos); }
  $('clear').hidden = !S.docs.length; $('clear').disabled = !!S.run;
  const todo = S.docs.filter(d => d.status === 'ready' || d.status === 'stopped').length, wait = S.docs.some(d => d.status === 'checking');
  $('go').disabled = !todo || wait || !!S.run;
  $('go').textContent = todo > 1 ? `Extract text from ${todo} files` : 'Extract text';
  $('gohint').textContent = S.run ? '' : wait ? 'Checking your files.' : todo ? '' : S.docs.some(d => d.status === 'done') ? 'All files are done. Check the text below, or add more files.' : S.docs.length ? 'None of these files can be read. See the message beside each one.' : 'Add a file first.';
  drawOut();
}
function retry(doc) { doc.status = 'checking'; doc.msg = 'Checking the file'; drawFiles(); checking = checking.then(() => inspect(doc)); }
async function resetDoc(doc) {
  if (doc.edited && !await confirmBox('Start this file again?', `Your changes to the text of ${doc.name} will be lost.`, 'Start again')) return;
  Object.assign(doc, { pages: [], undo: [], redo: [], edited: false, empty: false, status: 'ready', msg: 'Ready to read again' });
  if (S.cur === doc) { S.cur = null; S.page = 0; }
  drawFiles(); showEditor(S.cur);
}
async function removeDoc(doc) {
  if (doc.edited && !await confirmBox('Remove this file?', `Your changes to the text of ${doc.name} will be lost.`, 'Remove')) return;
  S.docs = S.docs.filter(d => d !== doc); freeDoc(doc);
  if (S.cur === doc) { S.cur = null; S.page = 0; }
  drawFiles(); showEditor(S.cur);
}
function freeDoc(doc) { if (doc.stopPdf) doc.stopPdf(); doc.pdf = null; for (const [k, v] of previews) if (k.startsWith(doc.id + ':')) { URL.revokeObjectURL(v.url); previews.delete(k); } }

/* ==================================================================
   4. OPENING EACH FILE TYPE as pictures or text
   ================================================================== */
const MAX_AREA = 12e6;                // keeps canvases under the limit on iPhones
function makeCanvas(w, h) {
  const c = el('canvas', { width: Math.max(1, Math.round(w)), height: Math.max(1, Math.round(h)) });
  const g = c.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
  return [c, g];
}
const drop = c => { if (c) c.width = c.height = 0; };   // frees canvas memory straight away on Safari

async function blobToCanvas(blob) {
  const url = URL.createObjectURL(blob), img = new Image();
  try {
    img.src = url;
    try { await img.decode(); } catch { throw new AppErr(CORRUPT, 'corrupt', true); }
    const w = img.naturalWidth, h = img.naturalHeight; if (!w || !h) throw new AppErr(CORRUPT, 'corrupt', true);
    const k = Math.min(1, Math.sqrt(MAX_AREA / (w * h)));
    const [c, g] = makeCanvas(w * k, h * k); g.drawImage(img, 0, 0, c.width, c.height);   // GIFs draw their first frame
    return c;
  } finally { URL.revokeObjectURL(url); }
}
/* Browsers show half-downloaded pictures without complaint, so look for the end marker ourselves. */
async function cutOff(file) {
  const b = new Uint8Array(await file.arrayBuffer());
  if (b[0] === 0x89) return !String.fromCharCode(...b.subarray(-4096)).includes('IEND');
  if (b[0] === 0xff) { for (let i = b.length - 2; i > 0; i--) if (b[i] === 0xff && b[i + 1] === 0xd9) return false; return true; }
  return false;
}
async function heicToCanvas(doc) {
  if (!doc.conv) {
    try { return await blobToCanvas(doc.file); } catch { /* only Safari opens HEIC by itself */ }
    const { api } = await lib('heic');
    try { doc.conv = await api.heicTo({ blob: doc.file, type: 'image/jpeg', quality: 0.95 }); } catch (e) { console.warn(e); throw new AppErr(CORRUPT, 'corrupt', true); }
  }
  return blobToCanvas(doc.conv);
}
async function tiffPages(doc) {
  const { api: UTIF } = await lib('tiff');
  try {
    const buf = await doc.file.arrayBuffer();
    const ifds = UTIF.decode(buf).filter(p => p.t256 && p.t257 && !((p.t254 || [0])[0] & 1));   // skips thumbnails
    if (!ifds.length) throw 0; ifds.buf = buf; return ifds;
  } catch { throw new AppErr(CORRUPT, 'corrupt', true); }
}
async function tiffToCanvas(doc, n) {
  const { api: UTIF } = await lib('tiff'), ifds = await tiffPages(doc), p = ifds[n - 1];
  let rgba; try { UTIF.decodeImage(ifds.buf, p); rgba = UTIF.toRGBA8(p); if (!p.width || rgba.length < p.width * p.height * 4) throw 0; } catch { throw new AppErr('This TIFF page is damaged or stored in a way this tool cannot read. Try saving it as PNG.', 'corrupt'); }
  const raw = el('canvas', { width: p.width, height: p.height });
  raw.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(rgba.buffer, rgba.byteOffset, p.width * p.height * 4), p.width, p.height), 0, 0);
  const k = Math.min(1, Math.sqrt(MAX_AREA / (p.width * p.height))), o = (p.t274 || [1])[0];
  const [flat, g] = makeCanvas(p.width * k, p.height * k); g.drawImage(raw, 0, 0, flat.width, flat.height); drop(raw);
  const turn = { 3: 180, 6: 90, 8: 270 }[o]; if (!turn) return flat;
  const r = turned(flat, turn); drop(flat); return r;
}

let pdfWorkerUrl = '';
async function openPdf(doc) {
  if (doc.pdf) return doc.pdf;
  const { api, host } = await lib('pdf'), root = host + 'pdfjs-dist@6.5.438/';
  // PDF.js works in a background thread. A page opened straight from a folder cannot start its "module" thread,
  // so the code is fetched and turned into an ordinary script (its two module-only words are removed).
  if (!pdfWorkerUrl) {
    const code = new TextDecoder().decode(await fetchBytes('pdfjs-dist@6.5.438/legacy/build/pdf.worker.min.mjs', 'the PDF reader (PDF.js)'));
    pdfWorkerUrl = URL.createObjectURL(new Blob([code.replaceAll('import.meta.url', '""').replace(/export\s*\{[^}]*\};?\s*$/, '')], { type: 'text/javascript' }));
  }
  const thread = new Worker(pdfWorkerUrl); doc.stopPdf = () => thread.terminate();
  const data = new Uint8Array(await doc.file.arrayBuffer());
  const task = api.getDocument({ data, worker: new api.PDFWorker({ port: thread }), wasmUrl: root + 'wasm/', cMapUrl: root + 'cmaps/', cMapPacked: true, standardFontDataUrl: root + 'standard_fonts/', iccUrl: root + 'iccs/', isEvalSupported: false, enableXfa: false });
  let gaveUp = false;
  task.onPassword = async (send, reason) => {
    const pw = await askPassword(doc.name, reason === api.PasswordResponses.INCORRECT_PASSWORD);
    if (pw === null) { gaveUp = true; task.destroy(); } else send(pw);
  };
  try { return doc.pdf = await task.promise; }
  catch (e) {
    thread.terminate();
    if (gaveUp || e.name === 'PasswordException') throw new AppErr('This PDF is locked with a password. Enter the password to open it.', 'password', true);
    console.warn(e); throw new AppErr(CORRUPT, 'corrupt', true);
  }
}
async function askPassword(name, wrong) {
  const inp = el('input', { type: 'password', id: 'pw', autocomplete: 'off', style: 'width:100%' });
  const show = el('input', { type: 'checkbox', onchange: () => { inp.type = show.checked ? 'text' : 'password'; } });
  const body = [`${name} is locked. Type its password to open it here. The password stays on this device.`];
  if (wrong) body.push(el('p', { className: 'msg bad', role: 'alert', textContent: 'That password did not work. Try again.' }));
  body.push(el('div', { className: 'field' }, el('label', { htmlFor: 'pw', textContent: 'Password' }), inp), el('label', { className: 'tick' }, show, ' Show password'));
  const ok = await ask({ title: 'Password needed', body, buttons: [{ label: 'Open file', value: true, main: true }, { label: 'Skip this file', value: null }], onOpen: () => inp.focus() });
  return ok ? inp.value : null;
}
async function pdfToCanvas(doc, n, maxArea = MAX_AREA) {
  const page = await (await openPdf(doc)).getPage(n), v1 = page.getViewport({ scale: 1 });
  const viewport = page.getViewport({ scale: Math.min(300 / 72, Math.sqrt(maxArea / (v1.width * v1.height))) });
  const [c, g] = makeCanvas(viewport.width, viewport.height);
  await page.render({ canvasContext: g, canvas: c, viewport }).promise; page.cleanup();
  return c;
}

/* The picture behind any page. Also used for the preview and for reading one page again. */
function pageCanvas(doc, n, area) {
  if (doc.kind === 'pdf') return pdfToCanvas(doc, n, area);
  if (doc.kind === 'tiff') return tiffToCanvas(doc, n);
  if (doc.kind === 'heic') return heicToCanvas(doc);
  return blobToCanvas(doc.file);
}

/* Text stored inside a PDF page, rebuilt into lines and paragraphs from the position of each piece. */
async function pdfText(doc, n) {
  const pdf = await openPdf(doc), { api } = await lib('pdf'), page = await pdf.getPage(n);
  const { items } = await page.getTextContent(), lines = []; let cur = null;
  const push = () => { if (cur && cur.s.trim()) lines.push(cur); cur = null; };
  for (const it of items) {
    if (!('str' in it)) continue;
    const y = it.transform[5], h = Math.hypot(it.transform[2], it.transform[3]) || it.height || 10;
    if (cur && it.str.trim() && Math.abs(y - cur.y) > .6 * Math.max(h, cur.h)) push();
    if (it.str) { if (!cur) cur = { s: '', y, h }; else if (!cur.s.trim()) { cur.y = y; cur.h = h; } cur.s += it.str; }
    if (it.hasEOL) push();
  }
  push();
  const gaps = lines.slice(1).map((l, i) => lines[i].y - l.y).filter((g, i) => g > 0 && g < 3 * lines[i].h).sort((a, b) => a - b), usual = gaps[Math.floor(gaps.length / 3)] || 0;   // usual line spacing: a low value, as paragraph gaps push the middle up
  let text = '';
  lines.forEach((l, i) => {
    if (i) { const p = lines[i - 1], g = p.y - l.y; text += Math.abs(g) < .3 * l.h ? ' ' : g < 0 || (g > 1.35 * usual && g > 1.2 * l.h) || g > 3 * l.h ? '\n\n' : '\n'; }
    text += l.s;
  });
  text = tidyRead(text);
  // How much of the page is covered by pictures? Decides between embedded text and OCR.
  let cover = 0, hidden = false;
  try {
    const { fnArray, argsArray } = await page.getOperatorList(), O = api.OPS, v = page.getViewport({ scale: 1 }), stack = []; let m = [1, 0, 0, 1, 0, 0];
    const mul = (a, b) => [a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3], 0, 0];
    fnArray.forEach((f, i) => {
      const a = argsArray[i];
      if (f === O.save) stack.push(m); else if (f === O.restore) m = stack.pop() || m;
      else if (f === O.transform) m = mul(m, a);
      else if (f === O.paintFormXObjectBegin) { stack.push(m); if (a && a[0]) m = mul(m, a[0]); } else if (f === O.paintFormXObjectEnd) m = stack.pop() || m;
      else if (f === O.setTextRenderingMode && a[0] === 3) hidden = true;
      else if ([O.paintImageXObject, O.paintInlineImageXObject, O.paintImageMaskXObject].includes(f)) cover += Math.abs(m[0] * m[3] - m[1] * m[2]) / (v.width * v.height);
    });
  } catch (e) { console.warn(e); }
  page.cleanup();
  const solid = text.replace(/\s/g, ''), odd = (solid.match(/[\ufffd\ue000-\uf8ff]/g) || []).length;
  return { text, chars: solid.length, cover, hidden, garbled: solid.length > 0 && odd / solid.length > .2 };
}

/* Word files: Mammoth gives clean HTML. We turn that into text and leave a marker where each picture was. */
async function readDocx(doc) {
  const { api: mammoth } = await lib('mammoth'), pics = []; let html;
  try {
    html = (await mammoth.convertToHtml({ arrayBuffer: await doc.file.arrayBuffer() }, { convertImage: mammoth.images.imgElement(async im => {
      const i = pics.length; pics.push({ type: im.contentType }); const b64 = await im.read('base64');
      pics[i].blob = new Blob([Uint8Array.from(atob(b64), c => c.charCodeAt(0))], { type: im.contentType });
      return { src: `data:${im.contentType};base64,${b64}`, alt: 'pic' + i };
    }) })).value;
  } catch (e) { console.warn(e); throw new AppErr(CORRUPT, 'corrupt', true); }
  const root = new DOMParser().parseFromString(html, 'text/html').body;
  const walk = (node, depth = 0) => {
    let o = '';
    for (const n of node.childNodes) {
      if (n.nodeType === 3) { o += n.data; continue; }
      const t = n.tagName;
      if (t === 'BR') o += '\n';
      else if (t === 'IMG') { const m = /pic(\d+)$/.exec(n.alt); o += m ? `\n\n\u0001${m[1]}\u0001\n\n` : ''; }
      else if (/^(P|H[1-6])$/.test(t)) o += walk(n, depth) + '\n\n';
      else if (t === 'UL' || t === 'OL') {
        [...n.children].forEach((li, i) => {
          const sub = [...li.childNodes].filter(c => /^(UL|OL)$/.test(c.tagName)), own = li.cloneNode(true); own.querySelectorAll(':scope>ul,:scope>ol').forEach(x => x.remove());
          o += '  '.repeat(depth) + (t === 'OL' ? i + 1 + '. ' : '- ') + walk(own, depth + 1).trim() + '\n';
          for (const s of sub) { const w = document.createElement('div'); w.append(s.cloneNode(true)); o += walk(w, depth + 1); }
        });
        if (!depth) o += '\n';
      } else if (t === 'TABLE') {
        for (const tr of n.querySelectorAll('tr')) if (tr.closest('table') === n) o += [...tr.children].map(c => walk(c, 1).trim().replace(/\s*\n\s*/g, ' ')).join('\t') + '\n';
        o += '\n';
      } else o += walk(n, depth);
    }
    return o;
  };
  const text = walk(root);
  root.querySelectorAll('img').forEach(i => { i.alt = 'Picture in the document'; });
  doc.html = '<!DOCTYPE html><meta charset="utf-8"><style>body{font:15px/1.5 Calibri,Arial,sans-serif;margin:1.2em;color:#111;background:#fff;overflow-wrap:anywhere}img{max-width:100%;height:auto}table{border-collapse:collapse}td,th{border:1px solid #888;padding:.2em .5em}</style>' + root.innerHTML;
  return { text, pics };
}

/* ==================================================================
   5. IMAGE CLEAN-UP: rotate, straighten, grayscale, contrast, black and white
   ================================================================== */
function turned(src, deg, scale = 1) {
  const a = deg * Math.PI / 180, cs = Math.abs(Math.cos(a)), sn = Math.abs(Math.sin(a)), w = src.width * scale, h = src.height * scale;
  let W = w * cs + h * sn, H = w * sn + h * cs; const k = Math.min(1, Math.sqrt(MAX_AREA * 1.2 / (W * H)));
  const [c, g] = makeCanvas(W * k, H * k);
  g.imageSmoothingQuality = 'high'; g.translate(c.width / 2, c.height / 2); g.rotate(a); g.scale(scale * k, scale * k); g.drawImage(src, -src.width / 2, -src.height / 2);
  return c;
}
/* Finds the tilt: at the right angle, rows of text and the gaps between them give the strongest stripes. */
function findTilt(src) {
  const k = Math.min(1, 700 / Math.max(src.width, src.height)), [c, g] = makeCanvas(src.width * k, src.height * k);
  g.drawImage(src, 0, 0, c.width, c.height);
  const w = c.width, h = c.height, L = luma(g.getImageData(0, 0, w, h).data), dark = localThreshold(L, w, h), xs = [], ys = [];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (!dark[y * w + x]) { xs.push(x - w / 2); ys.push(y - h / 2); }
  drop(c); if (xs.length < 50) return 0;
  const step = Math.ceil(xs.length / 40000), R = Math.ceil(Math.hypot(w, h) / 2) + 2;
  const score = deg => {
    const a = deg * Math.PI / 180, s = Math.sin(a), co = Math.cos(a), bins = new Float32Array(2 * R + 2);
    for (let i = 0; i < xs.length; i += step) bins[Math.round(ys[i] * co + xs[i] * s) + R]++;
    let t = 0; for (let i = 1; i < bins.length; i++) t += (bins[i] - bins[i - 1]) ** 2; return t;
  };
  let best = 0, top = score(0) * 1.02;
  for (let d = -12; d <= 12; d += .5) { const s = score(d); if (s > top) { top = s; best = d; } }
  if (best) { const mid = best; for (let d = mid - .5; d <= mid + .5; d += .1) { const s = score(d); if (s > top) { top = s; best = d; } } }
  return Math.round(best * 10) / 10;
}
function luma(d) { const L = new Uint8ClampedArray(d.length / 4); for (let i = 0, j = 0; j < L.length; i += 4, j++) L[j] = .299 * d[i] + .587 * d[i + 1] + .114 * d[i + 2]; return L; }
/* Compares each dot with the average around it, so shadows on photos do not turn black. 1 = white, 0 = black. */
function localThreshold(L, w, h) {
  const I = new Float64Array((w + 1) * (h + 1)), out = new Uint8Array(w * h), r = Math.max(8, Math.round(Math.max(w, h) / 50));
  for (let y = 0; y < h; y++) { let row = 0; for (let x = 0; x < w; x++) { row += L[y * w + x]; I[(y + 1) * (w + 1) + x + 1] = I[y * (w + 1) + x + 1] + row; } }
  for (let y = 0; y < h; y++) {
    const y0 = Math.max(0, y - r), y1 = Math.min(h, y + r + 1);
    for (let x = 0; x < w; x++) { const x0 = Math.max(0, x - r), x1 = Math.min(w, x + r + 1), n = (y1 - y0) * (x1 - x0), sum = I[y1 * (w + 1) + x1] - I[y0 * (w + 1) + x1] - I[y1 * (w + 1) + x0] + I[y0 * (w + 1) + x0]; out[y * w + x] = L[y * w + x] * n > sum * .86 ? 1 : 0; }
  }
  return out;
}
/* Applies the settings and returns a new canvas. grow = enlarge small pictures, which OCR reads better. */
function cleanUp(src, s, { grow = false, colour = true } = {}) {
  const long = Math.max(src.width, src.height), scale = grow ? (long < 700 ? 3 : long < 1600 ? 2 : 1) : 1;
  let base = s.rotate ? turned(src, s.rotate) : src; const tilt = s.deskew ? findTilt(base) : 0;
  if (base !== src) drop(base);
  const c = turned(src, s.rotate + tilt, scale); c.tilt = tilt;
  if (!colour || (!s.gray && !s.contrast && s.bw === 'off')) return c;
  const g = c.getContext('2d'), im = g.getImageData(0, 0, c.width, c.height), d = im.data, f = 1 + s.contrast / 40, lut = new Uint8ClampedArray(256);
  for (let i = 0; i < 256; i++) lut[i] = (i - 128) * f + 128;
  if (s.bw === 'off' && !s.gray) for (let i = 0; i < d.length; i += 4) { d[i] = lut[d[i]]; d[i + 1] = lut[d[i + 1]]; d[i + 2] = lut[d[i + 2]]; }
  else {
    const L = luma(d); for (let i = 0; i < L.length; i++) L[i] = lut[L[i]];
    const b = s.bw === 'auto' ? localThreshold(L, c.width, c.height) : null;
    for (let i = 0, j = 0; j < L.length; i += 4, j++) d[i] = d[i + 1] = d[i + 2] = b ? b[j] * 255 : s.bw === 'manual' ? (L[j] >= s.level ? 255 : 0) : L[j];
  }
  g.putImageData(im, 0, 0); return c;
}
/* Builds the clean-up controls with a live preview. Used in step 2 and in "Read this page again". */
function cleanPanel(host, s, key) {
  const id = n => key + n, fig = el('figure'), cv = el('canvas', { width: 1, height: 1 }), cap = el('figcaption', { className: 'small', textContent: 'Add a picture or PDF to see a preview.' });
  cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', 'Preview of the picture after clean-up'); cv.hidden = true; fig.append(cv, cap);
  let small = null, timer;
  const paint = () => { clearTimeout(timer); timer = setTimeout(() => { if (!small) return; const c = cleanUp(small, s); cv.width = c.width; cv.height = c.height; cv.getContext('2d').drawImage(c, 0, 0); cv.hidden = false; cap.textContent = s.deskew ? (c.tilt ? `Preview, straightened by ${Math.abs(c.tilt)}°` : 'Preview, already straight') : 'Preview'; drop(c); }, 60); };
  const tick = (k, text) => { const i = el('input', { type: 'checkbox', checked: s[k], onchange: () => { s[k] = i.checked; paint(); } }); return el('label', { className: 'tick' }, i, el('span', { textContent: text })); };
  const range = (k, text, min, max) => { const o = el('output', { textContent: s[k] }), i = el('input', { type: 'range', id: id(k), min, max, value: s[k], oninput: () => { s[k] = +i.value; o.textContent = i.value; paint(); } }); return el('div', { className: 'field' }, el('label', { htmlFor: id(k) }, text + ' ', o), i); };
  const pick = (k, text, opts, then) => { const i = el('select', { id: id(k), onchange: () => { s[k] = i.value; if (then) then(); paint(); } }); for (const [v, t] of opts) i.append(el('option', { value: v, textContent: t, selected: s[k] === v })); return el('div', { className: 'field' }, el('label', { htmlFor: id(k), textContent: text }), i); };
  const rot = el('span', { role: 'status', textContent: s.rotate + '°' }), spin = d => { s.rotate = (s.rotate + d + 360) % 360; rot.textContent = s.rotate + '°'; paint(); };
  const level = range('level', 'Black and white level', 1, 254); level.hidden = s.bw !== 'manual';
  const ctl = el('div', { className: 'ctl' },
    el('div', { className: 'bar', role: 'group', ariaLabel: 'Rotate' }, el('button', { type: 'button', textContent: 'Turn left', onclick: () => spin(-90) }), el('button', { type: 'button', textContent: 'Turn right', onclick: () => spin(90) }), rot),
    tick('deskew', 'Straighten a crooked page'), tick('gray', 'Grayscale'), range('contrast', 'Extra contrast', 0, 100),
    pick('bw', 'Black and white', [['off', 'Off'], ['auto', 'Automatic (good for shadows)'], ['manual', 'Set the level myself']], () => { level.hidden = s.bw !== 'manual'; }), level,
    pick('psm', 'How the page is laid out', [['3', 'Work it out for me'], ['6', 'One block of text, or a simple table'], ['11', 'Scattered words, such as a sign or a label']]));
  host.replaceChildren(el('div', { className: 'clean' }, ctl, fig));
  return { show(canvas) { const k = Math.min(1, 1000 / Math.max(canvas.width, canvas.height)), [c, g] = makeCanvas(canvas.width * k, canvas.height * k); g.imageSmoothingQuality = 'high'; g.drawImage(canvas, 0, 0, c.width, c.height); drop(small); small = c; paint(); }, say(t) { cap.textContent = t; } };
}
const mainPanel = cleanPanel($('cleanmain'), S.clean, 'm-'); let panelDoc = null;
$('cleanbox').addEventListener('toggle', async () => {
  const d = S.docs.find(x => ['image', 'heic', 'tiff', 'pdf'].includes(x.kind) && ['ready', 'stopped', 'done'].includes(x.status));
  if (!$('cleanbox').open || !d || d === panelDoc) return;
  panelDoc = d; mainPanel.say('Making a preview');
  try { let n = 1; try { n = parseRange(d.range, d.numPages)[0]; } catch {} const c = await pageCanvas(d, n, 2e6); mainPanel.show(c); drop(c); } catch { panelDoc = null; mainPanel.say('A preview is not available for this file.'); }
});

/* ==================================================================
   6. OCR ENGINE AND THE EXTRACTION RUN (progress, cancel, one bad file never stops the rest)
   ================================================================== */
const LANGS = [ // Tesseract code, name, web language code
  ['eng', 'English', 'en'], ['ara', 'Arabic', 'ar'], ['ben', 'Bengali', 'bn'], ['bul', 'Bulgarian', 'bg'], ['chi_sim', 'Chinese (Simplified)', 'zh-Hans'], ['chi_tra', 'Chinese (Traditional)', 'zh-Hant'], ['ces', 'Czech', 'cs'], ['dan', 'Danish', 'da'], ['nld', 'Dutch', 'nl'], ['fil', 'Filipino', 'fil'], ['fin', 'Finnish', 'fi'], ['fra', 'French', 'fr'], ['deu', 'German', 'de'], ['ell', 'Greek', 'el'], ['heb', 'Hebrew', 'he'], ['hin', 'Hindi', 'hi'], ['hun', 'Hungarian', 'hu'], ['ind', 'Indonesian', 'id'], ['ita', 'Italian', 'it'], ['jpn', 'Japanese', 'ja'], ['kor', 'Korean', 'ko'], ['lat', 'Latin', 'la'], ['msa', 'Malay', 'ms'], ['nor', 'Norwegian', 'no'], ['fas', 'Persian', 'fa'], ['pol', 'Polish', 'pl'], ['por', 'Portuguese', 'pt'], ['ron', 'Romanian', 'ro'], ['rus', 'Russian', 'ru'], ['spa', 'Spanish', 'es'], ['swa', 'Swahili', 'sw'], ['swe', 'Swedish', 'sv'], ['tam', 'Tamil', 'ta'], ['tha', 'Thai', 'th'], ['tur', 'Turkish', 'tr'], ['ukr', 'Ukrainian', 'uk'], ['urd', 'Urdu', 'ur'], ['vie', 'Vietnamese', 'vi']];
const langName = c => LANGS.find(l => l[0] === c)[1], langWeb = () => LANGS.find(l => l[0] === S.langs[0])[2];
function drawLangs() {
  $('langs').replaceChildren(...S.langs.map(c => {
    const li = el('li', { className: S.langs.length < 2 ? 'only' : '' }, langName(c));
    if (S.langs.length > 1) li.append(el('button', { type: 'button', textContent: '×', ariaLabel: 'Remove ' + langName(c), onclick: () => { S.langs = S.langs.filter(x => x !== c); drawLangs(); $('addlang').focus(); } }));
    return li;
  }));
  $('addlang').replaceChildren(el('option', { value: '', textContent: 'Choose' }), ...LANGS.filter(l => !S.langs.includes(l[0])).map(l => el('option', { value: l[0], textContent: l[1] })));
}

const ocr = { worker: null, key: '', tick: null, url: '' };
function stopWorker() { if (ocr.worker) ocr.worker.terminate(); ocr.worker = null; ocr.key = ''; }
async function getWorker(run) {
  const key = S.langs.join('+'); if (ocr.worker && ocr.key === key) return ocr.worker;
  stopWorker(); const { api, host } = await lib('tesseract'), names = S.langs.map(langName).join(', ');
  // The reader's own code has the first host written inside it for language files, so point it at whichever host is working.
  if (!ocr.url) {
    const code = new TextDecoder().decode(await fetchBytes('tesseract.js@7.0.0/dist/worker.min.js', LIBS.tesseract.name));
    ocr.url = URL.createObjectURL(new Blob([code.replaceAll(HOSTS[0], host)], { type: 'text/javascript' }));
  }
  if (run && run.off) throw new Cancelled();
  let engineReady = false;
  const w = await new Promise((ok, no) => {
    api.createWorker(S.langs, 1, {
      workerPath: ocr.url, workerBlobURL: false, corePath: host + 'tesseract.js-core@7.0.0',
      logger: m => { if (m.status === 'loaded tesseract core' || /language/.test(m.status)) engineReady = true; if (ocr.tick) ocr.tick(m); },
      errorHandler: no
    }).then(ok, no);
  }).catch(e => { console.warn(e); throw engineReady ? new AppErr(`Could not download the language file for ${names}. Check your internet connection and try again.`, 'lib', true) : new AppErr('Could not start the text reader (Tesseract.js). Check your internet connection and try again.', 'lib', true); });
  if (run && run.off) { w.terminate(); throw new Cancelled(); }
  ocr.worker = w; ocr.key = key; return w;
}
/* Reads one canvas. Returns the text and a confidence score from 0 to 100. */
async function readCanvas(canvas, s, run) {
  if (run && run.off) throw new Cancelled();
  const w = await getWorker(run), pic = cleanUp(canvas, s, { grow: true });
  try {
    await w.setParameters({ tessedit_pageseg_mode: s.psm, user_defined_dpi: '300', preserve_interword_spaces: '0' });
    const { data } = await w.recognize(pic); const text = tidyRead(data.text).replace(/([\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]) +(?=[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef])/g, '$1');   // no spaces between Chinese or Japanese characters
    return { text, conf: text ? Math.round(data.confidence) : null };
  } catch (e) { stopWorker(); if (e instanceof AppErr || e instanceof Cancelled) throw e; console.warn(e); throw new AppErr('The text reader stopped on this page. The picture may be too large for this device.', 'page'); }
  finally { drop(pic); }
}

/* Reads one page of any file type and returns a page record. */
async function readPage(doc, n, run) {
  const clean = { ...S.clean };
  if (doc.kind === 'docx') {
    const { text, pics } = await readDocx(doc); let out = text, sum = 0, got = 0, bad = 0;
    for (let i = 0; i < pics.length; i++) {
      let t = '';
      try {
        const kind = sniff(new Uint8Array(await pics[i].blob.slice(0, 1024).arrayBuffer()));
        const c = kind === 'tiff' ? await tiffToCanvas({ file: pics[i].blob }, 1) : kind === 'image' ? await blobToCanvas(pics[i].blob) : null;
        if (!c) bad++; else if (c.width > 30 && c.height > 12) { const r = await readCanvas(c, clean, run); t = r.text; if (t) { sum += r.conf; got++; } drop(c); }
      } catch (e) { if (e instanceof Cancelled || e.fatal && e.code === 'lib') throw e; bad++; }
      out = out.replace(`\u0001${i}\u0001`, () => t);
      if (run) run.step((i + 1) / pics.length);
    }
    return newPage(1, tidyRead(out), got ? Math.round(sum / got) : null, got ? 'both' : 'text', { note: bad ? `${plural(bad, 'picture')} in this document could not be read.` : '' });
  }
  let layer = null;
  if (doc.kind === 'pdf') {
    layer = await pdfText(doc, n);
    const scan = layer.cover > .5 && layer.chars < 25;
    if (layer.chars && !scan && !layer.garbled) return newPage(n, layer.text, null, 'text', { note: layer.cover > .2 && !layer.hidden ? 'This page has its own text and also a large picture. Any words inside the picture are not included. To get those instead, choose Read this page again.' : '' });
  }
  const c = await pageCanvas(doc, n);
  try {
    const r = await readCanvas(c, clean, run);
    const cut = doc.kind === 'image' && await cutOff(doc.file);
    if (cut && !r.text) throw new AppErr(CORRUPT, 'corrupt', true);
    if (!r.text && layer && layer.text) return newPage(n, layer.text, null, 'text');
    return newPage(n, r.text, r.conf, 'ocr', { clean, note: cut ? 'This picture file is incomplete, so some of the text may be missing.' : '' });
  } finally { drop(c); }
}

async function extractAll() {
  await checking; if (S.run) return;
  const todo = S.docs.filter(d => d.status === 'ready' || d.status === 'stopped'); let stop = false;
  for (const d of todo) { d.rangeErr = ''; try { d.want = d.kind === 'pdf' ? parseRange(d.range, d.numPages) : Array.from({ length: d.numPages }, (_, i) => i + 1); } catch (e) { d.rangeErr = e.message; stop = true; } }
  if (stop) { drawFiles(); const bad = todo.find(d => d.rangeErr); $('range' + bad.id).focus(); return; }
  const run = S.run = { off: false }; const stopped = new Promise((_, no) => { run.cancel = () => { run.off = true; stopWorker(); no(new Cancelled()); }; }); stopped.catch(() => {});
  const total = todo.reduce((t, d) => t + d.want.filter(n => !d.pages.some(p => p.n === n)).length, 0) || 1; let done = 0, where = '';
  const bar = f => { $('progbar').value = Math.min(1, (done + f) / total); };
  run.step = bar;
  ocr.tick = m => { if (m.status === 'recognizing text') { bar(m.progress); $('progsub').textContent = `${Math.round($('progbar').value * 100)}% done`; } else if (/load|init/.test(m.status)) $('progsub').textContent = `Getting ${S.langs.map(langName).join(', ')} ready. The first time takes longer.`; };
  $('prog').hidden = false; $('go').hidden = true; bar(0); $('progsub').textContent = ''; drawFiles(); $('cancel').focus({ preventScroll: true }); $('prog').scrollIntoView({ block: 'nearest' });
  let firstDone = null;
  for (let i = 0; i < todo.length && !run.off; i++) {
    const doc = todo[i]; doc.status = 'working'; doc.msg = 'Reading'; doc.empty = false; drawFiles();
    try {
      for (const n of doc.want) {
        if (doc.pages.some(p => p.n === n)) continue;
        where = `Reading ${doc.name}, page ${n} of ${doc.numPages}` + (todo.length > 1 ? ` (file ${i + 1} of ${todo.length})` : ''); $('progtext').textContent = where; $('live').textContent = where;
        let page;
        try { page = await Promise.race([readPage(doc, n, run), stopped]); }
        catch (e) { if (e instanceof Cancelled || e.fatal) throw e; if (!(e instanceof AppErr)) console.warn(e); page = newPage(n, '', null, 'failed', { note: e instanceof AppErr ? e.message : 'This page is damaged and could not be read.' }); }
        if (run.off) throw new Cancelled();
        doc.pages.push(page); done++; bar(0); await nextFrame();
      }
      doc.pages.sort((a, b) => a.n - b.n);
      if (doc.pages.every(p => p.via === 'failed')) { const msg = doc.pages[0].note; doc.pages = []; throw new AppErr(msg, 'page'); }
      const bad = doc.pages.filter(p => p.via === 'failed').length;
      doc.status = 'done'; doc.empty = doc.pages.every(p => !p.text);
      doc.msg = doc.empty ? 'No text found. If the picture is sideways, faint or blurred, try Read this page again in step 3.' : `Done, ${plural(doc.pages.length, 'page')}` + (bad ? `. ${plural(bad, 'page')} could not be read.` : '');
      firstDone ||= doc;
    } catch (e) {
      if (e instanceof Cancelled) { doc.pages.sort((a, b) => a.n - b.n); doc.status = doc.pages.length ? 'stopped' : 'ready'; doc.msg = doc.pages.length ? `Stopped after ${plural(doc.pages.length, 'page')} of ${doc.want.length}. Extract again to finish.` : 'Stopped. Ready to read again.'; if (doc.pages.length) firstDone ||= doc; break; }
      fail(doc, e); if (doc.pages.length) { doc.status = 'stopped'; doc.pages.sort((a, b) => a.n - b.n); doc.msg += ` ${plural(doc.pages.length, 'page')} read so far.`; firstDone ||= doc; }
      done = Math.min(total, done + doc.want.filter(n => !doc.pages.some(p => p.n === n)).length); bar(0);
    }
  }
  S.run = null; ocr.tick = null; $('prog').hidden = true; $('go').hidden = false; drawFiles();
  const failed = todo.filter(d => d.status === 'error').length;
  toast(run.off ? 'Stopped. Finished pages are kept.' : failed ? `${plural(failed, 'file')} could not be read. See the message in step 1.` : 'Finished. Check the text against the original.');
  if (firstDone) { showEditor(firstDone, 0); $('h-edit').focus({ preventScroll: true }); $('s-edit').scrollIntoView(); if (S.ascii) await makeAscii(S.docs); }
}

/* ==================================================================
   7. EDITOR: page strip, side-by-side view, typing, undo and redo
   ================================================================== */
const ta = $('ta'), previews = new Map(); let zoom = 1;
const cur = () => S.cur && S.cur.pages[S.page];
const doneDocs = () => S.docs.filter(d => d.pages.length);
const isLow = p => p.via === 'failed' || (p.conf !== null && p.conf < LOW);
const pageName = (d, p) => d.numPages > 1 ? `Page ${p.n}` : 'Page 1';

function showEditor(doc, page = 0) {
  const docs = doneDocs(); $('s-edit').hidden = $('s-out').hidden = !docs.length;
  if (!docs.length) { S.cur = null; return; }
  if (!doc || !docs.includes(doc)) { doc = docs.includes(S.cur) ? S.cur : docs[0]; page = doc === S.cur ? S.page : 0; }
  S.cur = doc; S.page = Math.max(0, Math.min(page, doc.pages.length - 1));
  $('docsel').replaceChildren(...docs.map(d => el('option', { value: d.id, textContent: d.name + (d.pages.some(isLow) ? ' (check)' : ''), selected: d === doc })));
  $('docwrap').hidden = docs.length < 2;
  $('scope').querySelector('[value=all]').hidden = docs.length < 2;
  drawStrip(); loadPage(); drawOut(); if (!$('findbar').hidden) refind(false);
}
function drawStrip() {
  const d = S.cur, focus = $('strip').contains(document.activeElement); $('strip').hidden = d.pages.length < 2 && !isLow(d.pages[0]) && d.pages[0].conf === null;
  const kids = d.pages.map((p, i) => {
    const sure = p.via === 'failed' ? 'failed' : p.conf === null ? (p.text ? 'text' : 'no text') : p.conf + '%';
    const b = el('button', { type: 'button', className: isLow(p) ? 'flag' : '', onclick: () => { S.page = i; drawStrip(); loadPage(); } }, el('b', {}, el('span', { className: 'sr', textContent: 'Page ' }), String(p.n)), el('span', { textContent: (isLow(p) ? '⚠ ' : '') + sure }), el('span', { className: 'sr', textContent: p.conf !== null ? ' sure' + (isLow(p) ? ', needs checking' : '') : p.via === 'text' ? ' copied directly' : '' }));
    if (i === S.page) b.setAttribute('aria-current', 'true'); return b;
  });
  $('strip').replaceChildren(...kids); const on = kids[S.page]; if (focus) on.focus();
  $('strip').scrollLeft = on.offsetLeft - $('strip').offsetLeft - $('strip').clientWidth / 2;
  const low = d.pages.filter(isLow); $('flagnote').hidden = !low.length;
  $('flagnote').textContent = low.length ? `Check ${low.length > 1 ? 'these pages' : 'this page'} carefully: ${low.slice(0, 12).map(p => `page ${p.n}${p.conf !== null ? ` (${p.conf}%)` : ''}`).join(', ')}${low.length > 12 ? ` and ${low.length - 12} more` : ''}. The reader was less than ${LOW}% sure of the text. If a page is sideways or faint, choose Read this page again.` : '';
}
function loadPage() {
  const d = S.cur, p = cur(); lastTyping = null;
  ta.value = p.text; ta.lang = langWeb(); ta.scrollTop = 0;
  $('where').textContent = d.pages.length > 1 ? `Page ${p.n} (${S.page + 1} of ${d.pages.length})` : '';
  $('prev').hidden = $('next').hidden = d.pages.length < 2; $('prev').disabled = !S.page; $('next').disabled = S.page === d.pages.length - 1;
  const via = { ocr: p.conf === null ? '' : `read from the picture, ${p.conf}% sure`, text: 'copied directly from the file', both: `copied from the file, pictures read at ${p.conf}% sure`, txt: 'loaded from the file', failed: 'could not be read' }[p.via];
  $('talabel').replaceChildren(el('strong', { textContent: 'Text' }), via ? el('span', { className: 'soft small', textContent: ' (' + via + ')' }) : '', el('span', { className: 'sr', textContent: ` of ${pageName(d, p)}, ${d.name}` }));
  const note = p.note || (!p.text && p.via !== 'txt' ? 'No text found on this page. If the picture is sideways, faint or blurred, choose Read this page again and improve it. You can also type the text yourself.' : '');
  $('pagenote').hidden = !note; $('pagenote').textContent = note;
  $('reread').disabled = ['docx', 'txt'].includes(d.kind); $('reread').title = $('reread').disabled ? 'Only for pictures and PDF pages' : 'Read this page with different clean-up settings';
  drawUndo(); count(); paintMarks();
  if (srcFor !== p || srcClean !== p.clean) { srcFor = p; srcClean = p.clean; drawSource(); }   // leave the picture alone while editing the same page
}
let srcToken = 0, srcFor = null, srcClean = null;
async function drawSource() {
  const d = S.cur, p = cur(), box = $('src'), mine = ++srcToken; box.scrollTop = box.scrollLeft = 0;
  $('zoom').hidden = ['docx', 'txt'].includes(d.kind);
  if (d.kind === 'txt') { box.replaceChildren(el('pre', { textContent: d.raw })); return; }
  if (d.kind === 'docx') { const f = el('iframe', { title: 'Original document: ' + d.name }); f.setAttribute('sandbox', ''); f.srcdoc = d.html; box.replaceChildren(f); return; }
  const turn = p.clean ? { rotate: p.clean.rotate, deskew: p.clean.deskew } : { rotate: 0, deskew: false }, key = `${d.id}:${p.n}:${turn.rotate}:${turn.deskew}`;
  let hit = previews.get(key);
  if (!hit) {
    box.replaceChildren(el('p', { className: 'soft', textContent: 'Opening the page' }));
    try {
      let c = await pageCanvas(d, p.n, 4e6);
      if (turn.rotate || turn.deskew) { const t = cleanUp(c, { ...S.clean, ...turn }, { colour: false }); drop(c); c = t; }
      const k = Math.min(1, 1800 / Math.max(c.width, c.height)), [v, g] = makeCanvas(c.width * k, c.height * k); g.imageSmoothingQuality = 'high'; g.drawImage(c, 0, 0, v.width, v.height); drop(c);
      const blob = await new Promise(r => v.toBlob(r, 'image/jpeg', .88)); drop(v);
      hit = { url: URL.createObjectURL(blob) }; previews.set(key, hit);
      if (previews.size > 12) { const [k0, v0] = previews.entries().next().value; URL.revokeObjectURL(v0.url); previews.delete(k0); }
    } catch (e) { console.warn(e); if (mine === srcToken) box.replaceChildren(el('p', { textContent: 'This page cannot be shown.' })); return; }
  }
  if (mine !== srcToken) return;
  box.replaceChildren(el('img', { src: hit.url, alt: `Original of page ${p.n}, ${d.name}`, style: `width:${zoom * 100}%` }));
}
function setZoom(z) { zoom = Math.max(.5, Math.min(4, z)); const i = $('src').querySelector('img'); if (i) i.style.width = zoom * 100 + '%'; }

/* Undo and redo cover typing and every button (replace, join, ASCII, read again). One history for each file. */
let lastTyping = null;
const snap = p => ({ text: p.text, conf: p.conf, via: p.via, note: p.note, clean: p.clean, uni: p.uni });
function commit(doc, changes) {       // changes: [{ p, a: {fields to change} }]
  changes = changes.filter(c => Object.keys(c.a).some(k => c.p[k] !== c.a[k])); if (!changes.length) return 0;
  const items = changes.map(c => { const b = snap(c.p); Object.assign(c.p, c.a); return { p: c.p, b, a: snap(c.p) }; });
  doc.undo.push(items); if (doc.undo.length > 300) doc.undo.shift(); doc.redo = []; doc.edited = true; S.saved = false; lastTyping = null; return items.length;
}
function refresh() { const top = ta.scrollTop, pos = ta.selectionStart; drawStrip(); loadPage(); ta.scrollTop = top; ta.setSelectionRange(pos, pos); if (!$('findbar').hidden) refind(false); }
function step(from, to, side) {
  const d = S.cur, items = d && d[from].pop(); if (!items) return;
  for (const i of items) Object.assign(i.p, i[side]); d[to].push(items); S.saved = false; lastTyping = null;
  const here = items.find(i => i.p === cur()) || items[0], at = d.pages.indexOf(here.p); if (at !== S.page) S.page = at;
  refresh();
  const x = here.b.text, y = here.a.text; let i = 0, j = 0; while (i < x.length && x[i] === y[i]) i++; const now = here[side].text, other = side === 'a' ? x : y; while (j < Math.min(now.length, other.length) - i && now[now.length - 1 - j] === other[other.length - 1 - j]) j++;
  ta.focus({ preventScroll: true }); ta.setSelectionRange(now.length - j, now.length - j);
}
const undo = () => step('undo', 'redo', 'b'), redo = () => step('redo', 'undo', 'a');
function drawUndo() { $('undo').disabled = !S.cur.undo.length; $('redo').disabled = !S.cur.redo.length; }
ta.addEventListener('input', () => {
  const p = cur(), d = S.cur, now = Date.now(), text = tidy(ta.value), last = d.undo[d.undo.length - 1];
  const joinOn = lastTyping && lastTyping.p === p && now - lastTyping.t < 1000 && last && last.length === 1 && last[0].p === p && !/\s$/.test(text.slice(0, ta.selectionStart));
  if (joinOn) { p.text = text; last[0].a = snap(p); d.redo = []; } else commit(d, [{ p, a: { text } }]);
  lastTyping = { p, t: now }; S.saved = false; drawUndo(); later('count', count, 200); if (!$('findbar').hidden) later('find', () => refind(false), 200);
});
ta.addEventListener('beforeinput', e => { if (e.inputType === 'historyUndo') { e.preventDefault(); undo(); } if (e.inputType === 'historyRedo') { e.preventDefault(); redo(); } });
ta.addEventListener('keydown', e => {
  if (!(e.ctrlKey || e.metaKey) || e.altKey) return; const k = e.key.toLowerCase();
  if (k === 'z') { e.preventDefault(); e.shiftKey ? redo() : undo(); } else if (k === 'y') { e.preventDefault(); redo(); } else if (k === 'f' || k === 'h') { e.preventDefault(); openFind(); }
});
const timers = {}; const later = (k, f, ms) => { clearTimeout(timers[k]); timers[k] = setTimeout(f, ms); };

/* Words are counted as Word does; Chinese, Japanese and Thai have no spaces, so the browser's own splitter is used. */
const segmenter = window.Intl && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: 'word' }) : null, NOSPACE = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Thai}]/u;
function words(t) { let n = 0; for (const w of t.split(/\s+/)) { if (!/[\p{L}\p{N}]/u.test(w)) continue; if (segmenter && NOSPACE.test(w)) { for (const s of segmenter.segment(w)) if (s.isWordLike) n++; } else n++; } return n; }
function sizeOf(p) { if (p.counted !== p.text) { p.counted = p.text; p.w = words(p.text); p.c = [...p.text].length; } return p; }
function count() {
  if (!S.cur) return; const p = sizeOf(cur()), all = S.cur.pages.map(sizeOf), sum = k => all.reduce((t, x) => t + x[k], 0), say = (w, c) => `${plural(w, 'word')}, ${plural(c, 'character')}`;
  $('counts').textContent = all.length > 1 ? `This page: ${say(p.w, p.c)}. Whole file: ${say(sum('w'), sum('c'))}.` : say(p.w, p.c) + '.';
}

/* Which pages do Find, Replace and Join act on? */
function scoped() {
  const s = $('scope').value; if (s === 'page') return [{ d: S.cur, p: cur() }];
  return (s === 'doc' ? [S.cur] : doneDocs()).flatMap(d => d.pages.map(p => ({ d, p })));
}
function applyAll(list, fn) {         // list: [{d,p}], fn(text, doc) gives the new text
  const by = new Map(); for (const { d, p } of list) { const text = fn(p.text, d); if (text !== p.text) by.set(d, [...(by.get(d) || []), { p, a: { text } }]); }
  let n = 0; for (const [d, ch] of by) n += commit(d, ch); if (n) refresh(); return n;
}

/* ---- Find and replace ---- */
const F = { hits: [], at: -1 };
function openFind() { $('findbar').hidden = false; $('findbtn').setAttribute('aria-expanded', 'true'); const sel = ta.value.slice(ta.selectionStart, ta.selectionEnd); if (sel && sel.length < 80 && !sel.includes('\n')) $('fq').value = sel; $('fq').focus(); $('fq').select(); refind(false); }
function closeFind() { $('findbar').hidden = true; $('findbtn').setAttribute('aria-expanded', 'false'); F.hits = []; F.at = -1; paintMarks(); ta.focus({ preventScroll: true }); }
const findRe = () => $('fq').value ? new RegExp($('fq').value.replace(/[.*+?^${}()|[\]\\\/]/g, '\\$&'), $('fcase').checked ? 'gu' : 'giu') : null;
function refind(jump, from = ta.selectionStart) {
  const re = findRe(); F.hits = [];
  if (re) for (const { d, p } of scoped()) for (const m of p.text.matchAll(re)) F.hits.push({ d, p, i: m.index, l: m[0].length });
  F.at = F.hits.findIndex(h => h.p === cur() && h.i >= from); if (F.at < 0) F.at = F.hits.findIndex(h => h.p === cur()); if (F.at < 0 && F.hits.length) F.at = 0;
  if (jump && F.hits.length) goHit(); else { paintMarks(); sayHits(); }
}
function sayHits() { $('fcount').textContent = !$('fq').value ? '' : F.hits.length ? `${F.at + 1} of ${F.hits.length}` : 'Not found'; for (const b of ['fnext', 'fprev', 'frep', 'fall']) $(b).disabled = !F.hits.length; }
function goHit() {
  const h = F.hits[F.at]; if (!h) return;
  if (h.p !== cur()) { if (h.d !== S.cur) { const { hits, at } = F; showEditor(h.d, h.d.pages.indexOf(h.p)); Object.assign(F, { hits, at }); } else { S.page = h.d.pages.indexOf(h.p); drawStrip(); loadPage(); } }
  ta.setSelectionRange(h.i, h.i + h.l); paintMarks(); sayHits();
  const m = $('hl').querySelector('.now'); if (m) { ta.scrollTop = Math.max(0, m.offsetTop - ta.clientHeight / 2); $('hl').scrollTop = ta.scrollTop; }
}
function move(n) { if (!F.hits.length) return; F.at = (F.at + n + F.hits.length) % F.hits.length; goHit(); }
/* Coloured marks sit on a copy of the text behind the see-through text box. */
function paintMarks() {
  const box = $('hl'); if ($('findbar').hidden || !S.cur) { box.replaceChildren(); return; }
  const t = ta.value, out = []; let i = 0;
  F.hits.forEach((h, k) => { if (h.p !== cur()) return; out.push(t.slice(i, h.i), el('mark', { className: k === F.at ? 'now' : '', textContent: t.slice(h.i, h.i + h.l) })); i = h.i + h.l; });
  out.push(t.slice(i) + '\n'); box.dir = getComputedStyle(ta).direction; box.replaceChildren(...out); box.scrollTop = ta.scrollTop;
}
ta.addEventListener('scroll', () => { $('hl').scrollTop = ta.scrollTop; });
function replaceOne() {
  const h = F.hits[F.at]; if (!h) return; if (h.p !== cur()) { goHit(); return; }
  const r = $('fr').value; commit(h.d, [{ p: h.p, a: { text: h.p.text.slice(0, h.i) + r + h.p.text.slice(h.i + h.l) } }]);
  refresh(); const same = h.i + r.length; refind(false, same);
  const nx = F.hits.findIndex(x => x.p === h.p && x.i >= same); if (nx < 0 && F.hits.length) { const order = scoped().map(s => s.p), pos = order.indexOf(h.p), k = F.hits.findIndex(x => order.indexOf(x.p) > pos); F.at = k < 0 ? 0 : k; }
  if (F.hits.length) goHit();
}
function replaceAll() {
  const re = findRe(), r = $('fr').value, n = F.hits.length; if (!re || !n) return;
  applyAll(scoped(), t => t.replace(re, () => r)); toast(`${plural(n, 'match', 'matches')} replaced. Undo puts them back.`);
}

/* ---- Join broken lines ---- */
const KEEP_HYPHEN = new Set('well self non ex anti semi half full high low long short multi co all cross post pre pro old new one two three four five six seven eight nine ten twenty thirty forty fifty sixty seventy eighty ninety mid part double single'.split(' '));
const wide = s => [...s].reduce((n, c) => n + (/[\u1100-\u11ff\u3000-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef]/.test(c) ? 2 : 1), 0);
function joinLines(text, all = text) {
  const known = all.toLowerCase();
  return text.split(/(\n[ \t]*\n\s*)/).map((block, bi) => {
    if (bi % 2) return block;
    const L = block.split('\n').map(l => l.trimEnd()); if (L.length < 2) return block;
    const max = Math.max(...L.map(wide)), long = /[\u3000-\u9fff]/.test(block) ? 24 : 40; let out = L[0], last = L[0];
    for (let i = 1; i < L.length; i++) {
      const next = L[i], n = next.trimStart(), len = wide(last);
      const item = /^([-*•◦▪●‣·]\s|\(?(\d{1,3}|[a-zA-Z]|[ivxIVX]{1,4})[.)]\s)/.test(n), lower = /^[\p{Ll}]/u.test(n), stop = /[.!?:;。！？：；…]["'”’)\]»」』]*$/u.test(last);
      const hy = /(\p{L}+)[-\u2010\u00ad\u00ac]$/u.exec(last);
      if (hy && !item && /^[\p{L}\d]/u.test(n)) {       // mend a word split by a hyphen
        const tail = /^[\p{L}]*/u.exec(n)[0], whole = (hy[1] + tail).toLowerCase(), split = (hy[1] + '-' + tail).toLowerCase();
        const keep = !lower || (!/[\u00ad\u00ac]$/.test(last) && !known.includes(whole) && (known.includes(split) || KEEP_HYPHEN.has(hy[1].toLowerCase())));
        out = (keep ? out : out.slice(0, -1)) + n; last = next; continue;
      }
      const tabs = last.includes('\t') || next.includes('\t'), wordy = last.trim().split(/\s+/).length > 2;
      const join = !item && !tabs && last.trim() && (lower ? !stop && (wordy || max >= 25) || (stop && len >= .8 * max && max >= long) : max >= long && len >= (stop ? .85 : .7) * max);
      if (join) { const cjk = /[\u3000-\u9fff\uff00-\uffef]$/.test(last) && /^[\u3000-\u9fff\uff00-\uffef]/.test(n); out += (cjk ? '' : ' ') + n; } else out += '\n' + next;
      last = next;
    }
    return out;
  }).join('');
}

/* ---- Unicode or ASCII only ---- */
const TO_ASCII = Object.fromEntries(Object.entries({
  "'": '‘’‚‛′‹›ʼʹ`´', '"': '“”„‟″«»', '-': '‐‑‒–−⁃', '--': '—―', '...': '…', '*': '•◦▪●■□○‣∙·⋅✱★☆', ' ': '\u00a0', '': '\u00ad\u200b\u200c\u200d\u200e\u200f\u2060\ufeff\ufe0e\ufe0f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069',
  ss: 'ß', SS: 'ẞ', ae: 'æ', AE: 'Æ', oe: 'œ', OE: 'Œ', o: 'ø', O: 'Ø', d: 'đð', D: 'ĐÐ', l: 'ł', L: 'Ł', h: 'ħ', H: 'Ħ', t: 'ŧ', T: 'Ŧ', th: 'þ', Th: 'Þ', i: 'ı', ng: 'ŋ', NG: 'Ŋ', f: 'ƒ',
  '(c)': '©', '(R)': '®', EUR: '€', GBP: '£', JPY: '¥', c: '¢', ' deg': '°', '+/-': '±', x: '×', '/': '÷⁄∕', '<=': '≤', '>=': '≥', '!=': '≠', '~': '≈∼', '->': '→', '<-': '←', '=>': '⇒', '<->': '↔', '?': '¿', '!': '¡', '|': '¦│', '=': '═', '_': '‗', u: 'µ', S: '§', P: '¶', a: 'ª'
}).flatMap(([k, v]) => [...v].map(c => [c, k === "'" && c === '`' ? '`' : k])));
function toAscii(text) {
  const lost = new Map(); let out = '', sup = false;
  for (const ch of text.normalize('NFC')) {
    const cp = ch.codePointAt(0); let r;
    if (cp < 128) r = ch;
    else if (/[\u2070\u00b9\u00b2\u00b3\u2074-\u207f]/.test(ch)) { r = (sup ? '' : '^') + ch.normalize('NFKD').replace('\u2212', '-'); out += r; sup = true; continue; }   // 10² becomes 10^2, not 102
    else if (ch in TO_ASCII) r = TO_ASCII[ch];
    else if (/[\u0300-\u036f]/.test(ch)) r = '';
    else if (cp >= 0x2460 && cp <= 0x2473) r = `(${cp - 0x245f})`;
    else {
      const parts = [...ch.normalize('NFKD').replace(/[\u0300-\u036f]/g, '')]; r = parts.map(c => c.charCodeAt(0) < 128 ? c : c in TO_ASCII ? TO_ASCII[c] : '\u0001').join('');
      if (r.includes('\u0001')) { lost.set(ch, (lost.get(ch) || 0) + 1); r = ''; } else if (ch.normalize('NFKD').includes('\u2044') && /\d$/.test(out)) r = ' ' + r;   // 1½ becomes 1 1/2
    }
    sup = false; out += r;
  }
  return { out, lost };
}
const notAscii = /[^\x00-\x7f]/;
/* Converts the text in these files. Asks first when some characters would have to be removed. */
async function makeAscii(docs) {
  const todo = [], lost = new Map();
  for (const d of docs) for (const p of d.pages) if (notAscii.test(p.text)) { const r = toAscii(p.text); todo.push({ d, p, r }); for (const [c, n] of r.lost) lost.set(c, (lost.get(c) || 0) + n); }
  if (lost.size) {
    const total = [...lost.values()].reduce((a, b) => a + b, 0), top = [...lost].sort((a, b) => b[1] - a[1]);
    const ok = await ask({ title: 'Some characters would be removed', body: [`${plural(total, 'character')} in your text ${total === 1 ? 'has' : 'have'} no plain keyboard version:`, el('ul', { className: 'lost' }, ...top.slice(0, 40).map(([c, n]) => el('li', { textContent: `${c} (${n})` })), top.length > 40 ? el('li', { textContent: `and ${top.length - 40} more kinds` }) : ''), 'Accented letters, curly quotes and dashes will be changed to their nearest plain version.'], buttons: [{ label: 'Keep Unicode', value: false, main: true }, { label: 'Remove them and convert', value: true }] });
    if (!ok) return false;
  }
  const by = new Map(); for (const { d, p, r } of todo) by.set(d, [...(by.get(d) || []), { p, a: { text: r.out, uni: S.ascii && p.uni ? { from: null } : { from: p.text, to: r.out } } }]);
  for (const [d, ch] of by) commit(d, ch); if (todo.length && S.cur) refresh(); return true;
}
$('enc').onchange = async () => {
  if ($('enc').value === 'ascii') { if (await makeAscii(S.docs)) { S.ascii = true; toast('Text changed to plain ASCII characters.'); } else $('enc').value = 'uni'; return; }
  S.ascii = false; let kept = 0;
  for (const d of S.docs) { const ch = []; for (const p of d.pages) if (p.uni) { if (p.uni.from !== null && p.text === p.uni.to) ch.push({ p, a: { text: p.uni.from, uni: null } }); else kept++; } commit(d, ch); }
  refresh(); toast(kept ? `Unicode is on. ${plural(kept, 'page')} you edited since the change ${kept === 1 ? 'keeps its' : 'keep their'} plain characters. Use Undo to go back further.` : 'Unicode is on. The original characters are back.');
};
/* Text typed after choosing ASCII is checked again before it leaves the page. */
async function asciiReady(docs) { if (!S.ascii) return true; if (await makeAscii(docs)) return true; S.ascii = false; $('enc').value = 'uni'; toast('Switched back to Unicode.'); return true; }

/* ---- Read this page again ---- */
async function rereadBox() {
  const d = S.cur, p = cur(), s = { ...(p.clean || S.clean) }, host = el('div'), msg = el('p', { role: 'status', className: 'small' }), panel = cleanPanel(host, s, 'r-');
  const body = [p.via === 'text' ? 'This page had its own text. Reading it again uses the picture of the page instead.' : 'Change the picture until the words look clear, then read it again.', el('p', { className: 'small soft', textContent: 'Languages: ' + S.langs.map(langName).join(', ') + '. You can change them in step 2.' }), host, msg];
  const load = pageCanvas(d, p.n).then(c => { panel.show(c); return c; }); load.catch(() => { msg.textContent = 'This page cannot be opened.'; });
  const go = await ask({ title: `Read page ${p.n} again`, body, wide: true, buttons: [{ label: 'Read page', value: true, main: true }, { label: 'Go back', value: null }] });
  if (!go) { load.then(drop, () => {}); return; }
  if (S.run) return; const run = S.run = { off: false, step() {} }; drawFiles();
  const stopped = new Promise((_, no) => { run.cancel = () => { run.off = true; stopWorker(); no(new Cancelled()); }; }); stopped.catch(() => {});
  const bar = el('progress', { max: 1, value: 0, ariaLabel: 'Reading the page' }); ocr.tick = m => { if (m.status === 'recognizing text') bar.value = m.progress; };
  const wait = ask({ title: `Reading page ${p.n}`, body: [bar], buttons: [{ label: 'Cancel', value: 'cancel' }] }).then(() => { if (!run.over) run.cancel(); });
  try {
    const c = await Promise.race([load, stopped]), r = await Promise.race([readCanvas(c, s, run), stopped]); drop(c);
    commit(d, [{ p, a: { text: r.text, conf: r.conf, via: 'ocr', note: '', clean: s, uni: null } }]); toast(r.text ? `Page read again, ${r.conf}% sure. Undo brings back the earlier text.` : 'No text found on this page. Undo brings back the earlier text.');
  } catch (e) { if (!(e instanceof Cancelled)) toast(e instanceof AppErr ? e.message : 'This page could not be read.'); }
  run.over = true; S.run = null; ocr.tick = null; $('dlg').close(); await wait; drawFiles();
  d.empty = d.pages.every(x => !x.text); if (!d.empty && d.status === 'done') d.msg = `Done, ${plural(d.pages.length, 'page')}`; drawFiles();
  if (S.cur === d) refresh(); if (S.ascii) await makeAscii([d]);
}

/* ==================================================================
   8. EXPORT: every format is built from the edited text in S.docs
   ================================================================== */
const safeName = n => { n = n.normalize('NFC').replace(/[\\/:*?"<>|\u0000-\u001f]/g, ' ').replace(/\s+/g, ' ').replace(/^[. ]+|[. ]+$/g, '').slice(0, 120); return /^(con|prn|aux|nul|com\d|lpt\d)$/i.test(n) ? n + '_' : n || 'text'; };
const what = () => doneDocs().length < 2 ? 'one' : document.querySelector('[name=what]:checked').value;
const target = () => what() === 'one' ? [S.cur] : doneDocs();
/* sections: [{ title, pages: [text] }]. This is the only thing the format builders see. */
const sections = (docs, heads) => docs.map(d => ({ title: heads ? d.name : '', pages: d.pages.map(p => p.text.replace(/^\n+|\s+$/g, '')).filter(Boolean) }));
const flat = secs => secs.map(s => (s.title ? `=== ${s.title} ===\n\n` : '') + s.pages.join('\n\n')).join('\n\n\n');
const xml = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const RTL = /[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]/, isRtl = t => { const m = /\p{L}/u.exec(t); return !!m && RTL.test(m[0]); };
/* Splits text into paragraphs at blank lines. Extra blank lines become empty paragraphs. */
function paras(text) { const out = []; let blank = 0; for (const l of text.split('\n')) { if (!l.trim()) { blank++; continue; } if (!out.length || blank) { for (let i = 1; i < blank && out.length; i++) out.push([]); out.push([l]); } else out[out.length - 1].push(l); blank = 0; } return out; }

const FORMATS = {
  txt: { type: 'text/plain;charset=utf-8', make: secs => flat(secs) + '\n' },

  html: { type: 'text/html;charset=utf-8', make: (secs, o) => `<!DOCTYPE html>\n<html lang="${langWeb()}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>${xml(o.title)}</title>\n<style>body{max-width:45rem;margin:2rem auto;padding:0 1rem;font:1.05rem/1.6 system-ui,sans-serif}p{white-space:pre-wrap;overflow-wrap:anywhere}</style>\n</head>\n<body>\n` +
    secs.map(s => (s.title ? `<h1 dir="auto">${xml(s.title)}</h1>\n` : '') + s.pages.map(p => paras(p).map(l => `<p dir="auto">${l.map(xml).join('<br>')}</p>`).join('\n')).join('\n')).join('\n') + '\n</body>\n</html>\n' },

  md: { type: 'text/markdown;charset=utf-8', make: secs => {
    const inline = t => t.replace(/[\\`*[\]<~]/g, '\\$&').replace(/(^|[^\p{L}\p{N}])_|_(?![\p{L}\p{N}])/gu, m => m.replace('_', '\\_')).replace(/&(?=#?\w+;)/g, '\\&');
    const line = (t, i) => { let lead = /^\s*/.exec(t)[0].replace(/\t/g, '    '), s = t.trimStart(), m; if ((m = /^[-*+•◦▪●‣]\s+/.exec(s))) return { s: lead.slice(0, 6) + '- ' + inline(s.slice(m[0].length)), li: true }; if ((m = /^(\d{1,9})([.)])\s+/.exec(s))) return { s: lead.slice(0, 6) + m[1] + m[2] + ' ' + inline(s.slice(m[0].length)), li: true };
      s = inline(s).replace(/^([#>+]|-(?=[-\s]*$)|=(?=[=\s]*$))/, '\\$1').replace(/^(\d{1,9})([.)])$/, '$1\\$2'); return { s: '&nbsp;'.repeat(lead.length > 3 ? lead.length : 0) + s, li: false }; };
    const block = ls => { const r = ls.map(line); return r.map((x, i) => x.s + (i < r.length - 1 && !(r[i + 1].li) ? '  ' : '') + (i < r.length - 1 && r[i + 1].li && !x.li ? '\n' : '')).join('\n'); };
    return secs.map(s => (s.title ? `# ${inline(s.title)}\n\n` : '') + s.pages.map(p => paras(p).filter(l => l.length).map(block).join('\n\n')).join('\n\n')).join('\n\n') + '\n';
  } },

  rtf: { type: 'application/rtf', make: (secs, o) => {
    const esc = t => t.replace(/[\\{}]/g, '\\$&').replace(/\t/g, '\\tab ').replace(/[^\x00-\x7f]/g, c => { const n = c.charCodeAt(0); return `\\u${n > 32767 ? n - 65536 : n}?`; });
    const para = (ls, f = '') => `\\pard${isRtl(ls.join(' ')) ? '\\rtlpar\\qr' : ''}\\sa160 ${f}${ls.map(esc).join('\\line ')}${f ? '\\b0\\fs22' : ''}\\par\n`;
    return `{\\rtf1\\ansi\\ansicpg1252\\deff0\\uc1{\\fonttbl{\\f0\\fswiss\\fcharset0 Arial;}}{\\info{\\title ${esc(o.title)}}}\\f0\\fs22\n` +
      secs.map((s, i) => (i && o.breaks ? '\\page\n' : '') + (s.title ? para([s.title], '\\b\\fs30 ') : '') + s.pages.map(p => paras(p).map(l => para(l)).join('')).join(o.breaks ? '\\page\n' : '')).join('') + '}';
  } },

  docx: { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', make: async (secs, o) => {
    const { api: D } = await lib('docx'), kids = [];
    const runs = ls => ls.map((l, i) => new D.TextRun({ break: i ? 1 : 0, rightToLeft: isRtl(l) || undefined, children: l.split('\t').flatMap((t, k) => k ? [new D.Tab(), t] : [t]) }));
    secs.forEach((s, si) => {
      let brk = si > 0 && o.breaks;
      if (s.title) { kids.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, pageBreakBefore: brk, children: [new D.TextRun(s.title)] })); brk = false; }
      s.pages.forEach((p, pi) => paras(p).forEach((l, li) => { kids.push(new D.Paragraph({ children: runs(l), bidirectional: isRtl(l.join(' ')) || undefined, pageBreakBefore: brk || (o.breaks && pi > 0 && li === 0) || undefined, spacing: { after: 160 } })); brk = false; }));
    });
    const doc = new D.Document({ title: o.title, creator: 'Text Extractor', styles: { default: { document: { run: { size: 22, font: 'Calibri' } }, heading1: { run: { size: 32, bold: true, font: 'Calibri' }, paragraph: { spacing: { before: 240, after: 160 } } } } }, sections: [{ properties: { page: { size: o.paper === 'LETTER' ? { width: 12240, height: 15840 } : { width: 11906, height: 16838 } } }, children: kids.length ? kids : [new D.Paragraph('')] }] });
    return D.Packer.toBlob(doc);
  } },

  pdf: { type: 'application/pdf', make: makePdf }
};

/* PDF: real, selectable text. Plain Western text uses a built-in font. Anything else downloads the free font it needs. */
const NOTO = n => {
  if (n === 'arabic') return '@expo-google-fonts/vazirmatn/400Regular/Vazirmatn_400Regular.ttf';   // Noto draws letters and dots apart, which spoils copied Arabic text
  const f = { sc: 'SC', tc: 'TC', jp: 'JP', kr: 'KR' }[n] || n.split('-').map(w => w && w[0].toUpperCase() + w.slice(1)).join(''); return `@expo-google-fonts/noto-sans${n ? '-' + n : ''}/400Regular/NotoSans${f}_400Regular.ttf`; };
const fontVer = { '': '0.4.2', arabic: '0.4.1', hebrew: '0.4.1', devanagari: '0.4.2', bengali: '0.4.4', tamil: '0.4.3', thai: '0.4.2', sc: '0.4.4', tc: '0.4.4', jp: '0.4.4', kr: '0.4.4', symbols: '0.4.1', 'symbols-2': '0.4.1', math: '0.4.2' };
const fontCache = {}, getFont = n => fontCache[n] ||= fetchBytes(NOTO(n).replace('/400', '@' + fontVer[n] + '/400'), 'a font for the PDF').catch(e => { delete fontCache[n]; throw e; });
const WESTERN = /^[\t\n\x20-\x7e\u00a0-\u00ff€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ]*$/;
async function makePdf(secs, o) {
  const { api: PDFDocument } = await lib('pdfkit'), all = secs.map(s => s.title + '\n' + s.pages.join('\n')).join('\n'), size = 11, lead = 17, M = 56;
  const pdf = new PDFDocument({ size: o.paper, margin: 0, autoFirstPage: true, info: { Title: o.title, Creator: 'Text Extractor' }, lang: langWeb(), displayTitle: true });
  const chunks = [], ready = new Promise((ok, no) => { pdf.on('data', c => chunks.push(new Uint8Array(c))); pdf.on('end', ok); pdf.on('error', no); });
  const fonts = [], add = async n => { pdf.registerFont('f' + n, await getFont(n)); pdf.font('f' + n); fonts.push({ name: 'f' + n, has: (f => cp => f.hasGlyphForCodePoint(cp))(pdf._font.font) }); };
  const simple = WESTERN.test(all); let bidi = null;
  if (simple) fonts.push({ name: 'Helvetica', has: () => true });
  else {
    await add('');
    for (const [n, re] of [['arabic', /\p{Script=Arabic}/u], ['hebrew', /\p{Script=Hebrew}/u], ['devanagari', /\p{Script=Devanagari}/u], ['bengali', /\p{Script=Bengali}/u], ['tamil', /\p{Script=Tamil}/u], ['thai', /\p{Script=Thai}/u]]) if (re.test(all)) await add(n);
    if (/[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}\u3000-\u303f\uff00-\uffef]/u.test(all)) {
      const L = S.langs, first = /[\p{Script=Hiragana}\p{Script=Katakana}]/u.test(all) ? 'jp' : /\p{Script=Hangul}/u.test(all) ? 'kr' : L.includes('chi_tra') ? 'tc' : L.includes('jpn') ? 'jp' : 'sc'; await add(first);
      const miss = () => [...new Set(all)].some(c => c.codePointAt(0) > 0x2e7f && /[\p{Script=Han}\p{Script=Hangul}\p{Script=Hiragana}]/u.test(c) && !fonts.some(f => f.has(c.codePointAt(0)))); if (miss()) await add(first === 'sc' ? 'tc' : 'sc'); if (/\p{Script=Hangul}/u.test(all) && first !== 'kr') await add('kr');
    }
    for (const n of ['symbols', 'symbols-2', 'math']) if ([...new Set(all)].some(c => c.trim() && c.codePointAt(0) > 0x2000 && !/[\u200b-\u200f\ufe0e\ufe0f]/.test(c) && !fonts.some(f => f.has(c.codePointAt(0))))) await add(n);
    if (RTL.test(all)) bidi = (await lib('bidi')).api();
  }
  const W = pdf.page.width - 2 * M, H = pdf.page.height - M, missing = new Set(), wCache = new Map(); let y = M + size;
  const pickFont = (ch, now) => { const cp = ch.codePointAt(0); if (simple) return 0; if (now >= 0 && (/[\p{M}\u200c\u200d]/u.test(ch) || (/[\p{P}\p{Z}\p{N}]/u.test(ch) && fonts[now].has(cp)))) return now; const i = fonts.findIndex(f => f.has(cp)); if (i < 0) missing.add(ch); return i; };
  /* Swap anything no font can draw for "?", and note which font each character uses. */
  const prep = t => { let s = '', f = [], now = -1; for (let ch of t.replace(/\t/g, '    ').replace(/[\u200b\u200e\u200f\u2060\ufe0e\ufe0f\u00ad]/g, '')) { let i = pickFont(ch, now); if (i < 0) { ch = '?'; i = 0; } now = i; for (let k = 0; k < ch.length; k++) f.push(i); s += ch; } return { s, f }; };
  const width = (s, f, a, b, pt) => { let w = 0; for (let i = a; i < b;) { let j = i + 1; while (j < b && f[j] === f[i]) j++; const k = f[i] + '|' + pt + '|' + s.slice(i, j); let v = wCache.get(k); if (v === undefined) { pdf.font(fonts[f[i]].name).fontSize(pt); v = pdf.widthOfString(s.slice(i, j), { features: [] }); wCache.set(k, v); } w += v; i = j; } return w; };
  const breaks = s => { const t = []; for (const m of s.matchAll(/\s+|[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef][\u3001\u3002\uff0c\uff01\uff1f\uff1a\uff1b\u300d\u300f\uff09]*|[^\s\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef]+[\u3001\u3002\uff0c\u300d\u300f\uff09]*/g)) { if (segmenter && /\p{Script=Thai}/u.test(m[0])) for (const g of segmenter.segment(m[0])) t.push([m.index + g.index, m.index + g.index + g.segment.length]); else t.push([m.index, m.index + m[0].length]); } return t; };
  const draw = (s, f, a, b, lv, base, pt) => {
    const runs = []; for (let i = a; i < b;) { let j = i + 1; while (j < b && f[j] === f[i] && (!lv || lv[j] === lv[i])) j++; runs.push({ a: i, b: j, l: lv ? lv[i] : 0 }); i = j; }
    for (let k = Math.max(...runs.map(r => r.l)); k > 0; k--) for (let i = 0; i < runs.length; i++) if (runs[i].l >= k) { let j = i; while (j < runs.length && runs[j].l >= k) j++; runs.splice(i, j - i, ...runs.slice(i, j).reverse()); i = j; }
    let x = base ? M + W - width(s, f, a, b, pt) : M;
    for (const r of runs) { let t = s.slice(r.a, r.b); if (r.l % 2) t = [...t].map(c => bidi.getMirroredCharacter(c) || c).join(''); const joined = /[\u0900-\u109f]/.test(t); if (joined) pdf.markContent('Span', { actual: s.slice(r.a, r.b) });   // joined-up scripts: store the real letters, so copying from the PDF is exact
      pdf.font(fonts[f[r.a]].name).fontSize(pt).text(t, x, y, { lineBreak: false, baseline: 'alphabetic', features: [] }); if (joined) pdf.endMarkedContent(); x += width(s, f, r.a, r.b, pt); }
  };
  const put = (text, pt, gap) => {
    const { s, f } = prep(text), info = bidi && RTL.test(s) ? bidi.getEmbeddingLevels(s) : null, lv = info && info.levels, base = info && info.paragraphs[0] ? info.paragraphs[0].level % 2 : 0;
    const line = (a, b) => { while (b > a && /\s/.test(s[b - 1])) b--; if (y > H) { pdf.addPage(); y = M + pt; } if (b > a) draw(s, f, a, b, lv, base, pt); y += gap; };
    let a = 0, w = 0; for (let [i, j] of breaks(s)) {
      let tw = width(s, f, i, j, pt);
      if (w + tw > W && w > 0 && s.slice(i, j).trim()) { line(a, i); a = i; w = 0; }
      while (tw > W && s.slice(i, j).trim()) { let k = i + 1; while (k < j && width(s, f, i, k + 1, pt) <= W) k++; if (/[\udc00-\udfff]/.test(s[k] || '') && k - 1 > i) k--; line(i, k); i = a = k; tw = width(s, f, i, j, pt); }
      w += tw;
    }
    line(a, s.length);
  };
  let n = 0;
  for (const [si, s] of secs.entries()) {
    if (si && y > M + size) { if (o.breaks) { pdf.addPage(); y = M + size; } else y += lead; }
    if (s.title) { if (y > H - 60) { pdf.addPage(); y = M + size; } y += 5; put(s.title, 16, 23); y += 4; }
    for (const [pi, p] of s.pages.entries()) {
      if (pi && o.breaks) { pdf.addPage(); y = M + size; }
      for (const ls of paras(p)) { for (const l of ls) put(l, size, lead); y += ls.length ? 8 : lead; if (++n % 40 === 0) await nextFrame(); }
    }
  }
  pdf.end(); await ready;
  if (missing.size) o.warn = `The PDF fonts have no picture for ${[...missing].slice(0, 12).join(' ')}, so these show as "?". Word and TXT files keep them.`;
  return new Blob(chunks, { type: 'application/pdf' });
}

/* ---- Export controls ---- */
function drawOut() {
  const docs = doneDocs(); if (!docs.length || !S.cur) return;
  $('whatbox').hidden = docs.length < 2; const w = what(), fmt = $('fmt').value;
  $('oneLabel').textContent = `Only the file on screen (${S.cur.name})`;
  $('w-heads').hidden = w !== 'combined'; $('w-breaks').hidden = !['docx', 'pdf', 'rtf'].includes(fmt) || (w !== 'combined' && target().every(d => d.pages.length < 2)); $('w-paper').hidden = !['docx', 'pdf'].includes(fmt);
  $('onamelab').textContent = w === 'zip' ? 'ZIP file name' : 'File name';
  if (w === 'one') $('oname').value = S.cur.outName; else if (!S.nameTouched) $('oname').value = docs[0].outName + (w === 'zip' ? '-files' : '-combined');
  $('names').hidden = w !== 'zip';
  if (w === 'zip' && !$('names').contains(document.activeElement)) $('names').replaceChildren(el('span', { className: 'lab', textContent: 'Names of the files inside' }), ...docs.map(d => { const i = el('input', { type: 'text', value: d.outName, ariaLabel: 'New name for ' + d.name, spellcheck: false, oninput: () => { d.outName = i.value; } }); return i; }));
}
function save(blob, name) { const a = el('a', { href: URL.createObjectURL(blob), download: name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); }
async function download() {
  const btn = $('dl'); if (btn.disabled) return; const docs = target(), w = what(), fmt = $('fmt').value, F0 = FORMATS[fmt], warn = new Set();
  await asciiReady(docs);
  const text = docs.some(d => d.pages.some(p => p.text.trim())); if (!text) { $('outmsg').textContent = 'There is no text to export yet.'; return; }
  btn.disabled = true; btn.textContent = 'Preparing'; $('outmsg').textContent = ''; await nextFrame();
  const build = async (list, title, heads) => { const o = { title, breaks: $('breaks').checked, paper: $('paper').value, warn: '' }, r = await F0.make(sections(list, heads), o); if (o.warn) warn.add(o.warn); return r instanceof Blob ? r : new Blob([r], { type: F0.type }); };
  try {
    const name = safeName($('oname').value.replace(new RegExp(`\\.(${w === 'zip' ? 'zip' : fmt})$`, 'i'), ''));
    if (w === 'zip') {
      const { api: JSZip } = await lib('zip'), z = new JSZip(), used = new Set();
      for (const d of docs) { const b = safeName(d.outName); let n = b, i = 2; while (used.has(n.toLowerCase())) n = `${b} (${i++})`; used.add(n.toLowerCase()); z.file(`${n}.${fmt}`, await (await build([d], n, false)).arrayBuffer()); }
      save(await z.generateAsync({ type: 'blob', compression: 'DEFLATE' }), name + '.zip'); $('outmsg').textContent = `Downloaded ${name}.zip`;
    } else { save(await build(docs, name, w === 'combined' && $('heads').checked), `${name}.${fmt}`); $('outmsg').textContent = `Downloaded ${name}.${fmt}`; }
    S.saved = true; if (warn.size) $('outmsg').textContent += '. ' + [...warn].join(' ');
  } catch (e) { console.warn(e); $('outmsg').textContent = e instanceof AppErr ? e.message : 'The file could not be made. Try another format, such as TXT.'; }
  btn.disabled = false; btn.textContent = 'Download';
}
async function copyText(text, btn) {
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch { const t = el('textarea', { value: text, style: 'position:fixed;top:0;opacity:0' }); document.body.append(t); t.select(); try { ok = document.execCommand('copy'); } catch {} t.remove(); btn.focus(); }
  if (!ok) { toast('Your browser blocked copying. Select the text and copy it yourself.'); return; }
  btn.dataset.name ||= btn.textContent; btn.textContent = 'Copied'; toast(`Copied ${plural(words(text), 'word')} to the clipboard.`); later('copy' + btn.id, () => { btn.textContent = btn.dataset.name; }, 2500);
}

/* ==================================================================
   9. BUTTONS, DRAG AND DROP, PASTE, THEME
   ================================================================== */
$('pick').onclick = () => $('file').click(); $('cam').onclick = () => $('camfile').click();
for (const i of [$('file'), $('camfile')]) i.onchange = () => { addFiles(i.files); i.value = ''; };
$('cam').hidden = !matchMedia('(any-pointer: coarse)').matches;
let depth = 0; const hasFiles = e => e.dataTransfer && [...e.dataTransfer.types].includes('Files');
addEventListener('dragenter', e => { if (hasFiles(e)) { depth++; $('drop').classList.add('over'); } });
addEventListener('dragleave', e => { if (hasFiles(e) && --depth <= 0) { depth = 0; $('drop').classList.remove('over'); } });
addEventListener('dragover', e => { if (hasFiles(e)) { e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; } });
addEventListener('drop', e => { if (hasFiles(e)) { e.preventDefault(); depth = 0; $('drop').classList.remove('over'); addFiles(e.dataTransfer.files); } });
let pasted = 0; const namePasted = f => new File([f], `pasted-picture-${++pasted}.${(f.type.split('/')[1] || 'png').replace('jpeg', 'jpg')}`, { type: f.type });
addEventListener('paste', e => {
  const files = [...(e.clipboardData ? e.clipboardData.files : [])]; if (!files.length || $('dlg').open) return;
  if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName) && e.clipboardData.getData('text/plain')) return;
  e.preventDefault(); addFiles(files.map(f => /^image\.\w+$/.test(f.name) || !f.name ? namePasted(f) : f)); toast('Picture added.');
});
$('pasteBtn').onclick = async () => {
  try {
    const got = []; for (const it of await navigator.clipboard.read()) { const t = it.types.find(x => x.startsWith('image/')); if (t) got.push(namePasted(await it.getType(t))); }
    if (got.length) { addFiles(got); toast('Picture added.'); } else toast('There is no picture on the clipboard. Copy a picture first.');
  } catch { toast(matchMedia('(pointer: coarse)').matches ? 'Your browser did not allow this. Use Choose files instead.' : 'Your browser did not allow this. Press Ctrl+V (or Cmd+V on a Mac) instead.'); }
};
$('clear').onclick = async () => { if (S.docs.some(d => d.edited) && !await confirmBox('Remove all files?', 'All extracted text and your changes will be lost.', 'Remove all')) return; S.docs.forEach(freeDoc); S.docs = []; S.cur = null; S.saved = true; drawFiles(); showEditor(null); };
$('addlang').onchange = () => { if ($('addlang').value) { S.langs.push($('addlang').value); drawLangs(); } };
$('go').onclick = extractAll; $('cancel').onclick = () => { if (S.run) S.run.cancel(); };
$('docsel').onchange = () => showEditor(S.docs.find(d => d.id === +$('docsel').value), 0);
$('prev').onclick = () => { S.page--; drawStrip(); loadPage(); }; $('next').onclick = () => { S.page++; drawStrip(); loadPage(); };
$('undo').onclick = undo; $('redo').onclick = redo; $('reread').onclick = rereadBox;
$('join').onclick = () => { const n = applyAll(scoped(), (t, d) => joinLines(t, d.pages.map(p => p.text).join('\n'))); toast(n ? `Lines joined on ${plural(n, 'page')}. Undo puts them back.` : 'No broken lines found.'); };
$('findbtn').onclick = () => $('findbar').hidden ? openFind() : closeFind(); $('fclose').onclick = closeFind;
$('findbar').onsubmit = e => { e.preventDefault(); move(1); }; $('findbar').onkeydown = e => { if (e.key === 'Escape') closeFind(); if (e.key === 'Enter' && e.shiftKey && e.target === $('fq')) { e.preventDefault(); move(-1); } };
$('fprev').onclick = () => move(-1); $('frep').onclick = replaceOne; $('fall').onclick = replaceAll;
$('fq').oninput = $('fcase').onchange = () => refind(true); $('scope').onchange = () => { if (!$('findbar').hidden) refind(false); };
$('zin').onclick = () => setZoom(zoom * 1.25); $('zout').onclick = () => setZoom(zoom / 1.25); $('zfit').onclick = () => setZoom(1);
$('copypage').onclick = () => copyText(ta.value, $('copypage'));
$('copyall').onclick = async () => { await asciiReady(target()); const w = what(); copyText(flat(sections(target(), w !== 'one' && $('heads').checked)), $('copyall')); };
$('dl').onclick = download; $('fmt').onchange = drawOut; document.querySelectorAll('[name=what]').forEach(r => { r.onchange = () => { S.nameTouched = false; drawOut(); }; });
$('oname').oninput = () => { if (what() === 'one') S.cur.outName = $('oname').value; else S.nameTouched = true; };
addEventListener('beforeunload', e => { if (!S.saved && S.docs.some(d => d.edited)) e.preventDefault(); });
drawLangs(); drawFiles();
})();
