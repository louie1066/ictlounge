// Fonts. Text is laid out by the browser AND written to the PDF with the same
// font files, so every letter lands in the same place in both.
import { BASE, UserError } from './util.js';

const V = '?v=1';
// family -> which styles exist as files. Missing ones are imitated (slanted or thickened).
const FAMILIES = {
  LiberationSans: 4, LiberationSerif: 4, LiberationMono: 4,
  Carlito: 4, Caladea: 4, ComicRelief: 2, Gelasio: 4, DejaVuSans: 2, NotoSansSC: 1,
};
const STYLE = ['Regular', 'Bold', 'Italic', 'BoldItalic'];

// Common document fonts -> the free font with the same (or nearest) letter widths.
const MAP = [
  [/calibri|carlito|candara|corbel|gill sans|optima|trebuchet|century gothic light|avenir/i, 'Carlito'],
  [/cambria|caladea|constantia/i, 'Caladea'],
  [/comic|kristen|chalkboard|segoe print|bradley|ink free|handwrit/i, 'ComicRelief'],
  [/georgia|gelasio|palatino|book antiqua|bookman|garamond|baskerville|century(?! gothic)/i, 'Gelasio'],
  [/verdana|dejavu/i, 'DejaVuSans'],
  [/courier|consol|mono|menlo|monaco|lucida console|source code|fira code|cascadia/i, 'LiberationMono'],
  [/arial|helvetica|liberation sans|segoe|tahoma|aptos|roboto|open sans|inter\b/i, 'LiberationSans'],
  [/times|liberation serif|roman|song|ming|simsun|mincho|batang|(^|[^-])\bserif/i, 'LiberationSerif'],
];
const EXACT = /^(calibri|carlito|cambria|caladea|georgia|gelasio|arial|helvetica|times|times new roman|courier new|comic sans ms|comic sans|courier|liberation (sans|serif|mono)|symbol|wingdings.*|webdings|cambria math|system-ui|sans-serif|serif|monospace)$/i;

const famCache = new Map();
export function familyFor(css) {
  if (!famCache.has(css)) {
    let hit = null;
    for (const one of css.split(',')) {
      const n = one.trim().replace(/^["']|["']$/g, '');
      if (n[0] === 'P' && FAMILIES[n.slice(1)]) { hit = n.slice(1); break; }
      const m = MAP.find(([re]) => re.test(n));
      if (m) { hit = m[1]; break; }
    }
    famCache.set(css, hit || 'LiberationSans');
  }
  return famCache.get(css);
}
export const isExact = name => EXACT.test(name.trim().replace(/^["']|["']$/g, ''));

const CJK = /[\u2E80-\u2FDF\u3000-\u30FF\u3100-\u312F\u31A0-\u31FF\u3400-\u9FFF\uF900-\uFAFF\uFE30-\uFE4F\uFF00-\uFFEF\u{20000}-\u{3FFFF}]/u;
export const hasCJK = t => CJK.test(t);
// Scripts whose letters join, stack or run right to left. The PDF writer cannot shape
// these, so the browser draws them and hidden, selectable text is laid on top.
export const COMPLEX = /[\u0590-\u08FF\u0900-\u0DFF\u0E00-\u109F\u1780-\u18AF\uFB1D-\uFDFF\uFE70-\uFEFE]/;

const loaded = new Map(); // "Family-Style" -> Promise<{bytes, kit, name}>
export function loadFont(family, bold, italic) {
  const n = FAMILIES[family];
  let i = (bold ? 1 : 0) + (italic ? 2 : 0);
  if (n === 2) i &= 1;
  if (n === 1) i = 0;
  const key = family + '-' + STYLE[i];
  if (!loaded.has(key)) loaded.set(key, (async () => {
    let bytes;
    try {
      const r = await fetch(new URL(`fonts/${key}.ttf${V}`, BASE));
      if (!r.ok) throw 0;
      bytes = await r.arrayBuffer();
    } catch {
      loaded.delete(key);
      throw new UserError('A font could not be loaded. Check your internet connection and try again.');
    }
    const face = new FontFace('P' + family, bytes, { weight: i & 1 ? '700' : '400', style: i & 2 ? 'italic' : 'normal' });
    await face.load();
    document.fonts.add(face);
    const kit = window.fontkit.create(new Uint8Array(bytes));
    const rec = { key, bytes, kit, bold: !!(i & 1), italic: !!(i & 2), cover: new Map() };
    ready.set(key, rec);
    return rec;
  })());
  return loaded.get(key);
}
const ready = new Map();
export function getFont(family, bold, italic) {
  const n = FAMILIES[family];
  let i = (bold ? 1 : 0) + (italic ? 2 : 0);
  if (n === 2) i &= 1;
  if (n === 1) i = 0;
  return ready.get(family + '-' + STYLE[i]);
}
export function covers(font, cp) {
  let v = font.cover.get(cp);
  if (v === undefined) { v = font.kit.hasGlyphForCodePoint(cp); font.cover.set(cp, v); }
  return v;
}

/**
 * Swap every font in a piece of laid-out content for one of ours, and load what is needed.
 * Returns the names of fonts that were replaced by something of a different width.
 */
export async function useOurFonts(root) {
  const swapped = new Set(), need = new Map();
  let cjk = false;
  const jobs = [];
  const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let prev = null;
  while (walk.nextNode()) {
    const t = walk.currentNode, el = t.parentElement;
    if (!el || !/\S/.test(t.data) || el.localName === 'style') continue;
    if (!cjk && hasCJK(t.data)) cjk = true;
    if (el === prev || el._pf) continue;
    prev = el;
    const cs = getComputedStyle(el);
    const css = cs.fontFamily, fam = familyFor(css);
    const b = +cs.fontWeight >= 600, i = cs.fontStyle !== 'normal';
    const first = css.split(',')[0].trim().replace(/^["']|["']$/g, '');
    if (first && !first.startsWith('P') && !isExact(first)) swapped.add(first);
    need.set(fam + b + i, [fam, b, i]);
    jobs.push([el, fam]);
  }
  for (const [, [, b]] of [...need]) need.set('dj' + b, ['DejaVuSans', b, false]);
  if (cjk) need.set('sc', ['NotoSansSC', false, false]);
  await Promise.all([...need.values()].map(a => loadFont(...a)));
  const tail = ', PDejaVuSans' + (cjk ? ', PNotoSansSC' : '') + ', sans-serif';
  for (const [el, fam] of jobs) {
    // Chinese and Japanese punctuation should come from the Chinese font, letters from the main one.
    el.style.setProperty('font-family', 'P' + fam + tail, 'important');
    el._pf = fam;
  }
  return swapped;
}

/** The fonts the browser will try, in order, for text in this element. */
export function stackFor(fam, bold, italic) {
  return [getFont(fam, bold, italic), getFont('DejaVuSans', bold, false), getFont('NotoSansSC', false, false)].filter(Boolean);
}

const ctx = document.createElement('canvas').getContext('2d');
const ratios = new Map();
/** Height of the letters above and below the line, as a share of the font size. */
export function metrics(fam, bold, italic) {
  const k = fam + bold + italic;
  if (!ratios.has(k)) {
    ctx.font = `${italic ? 'italic ' : ''}${bold ? 700 : 400} 200px P${fam}`;
    const m = ctx.measureText('x');
    ratios.set(k, { up: m.fontBoundingBoxAscent / 200, down: m.fontBoundingBoxDescent / 200 });
  }
  return ratios.get(k);
}
export function measure(text, px, fam = 'LiberationSans', bold = false) {
  ctx.font = `${bold ? 700 : 400} ${px}px P${fam}`;
  return ctx.measureText(text).width;
}
