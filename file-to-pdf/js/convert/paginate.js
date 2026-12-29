// Cuts one long layout into pages without slicing through lines, pictures or table rows.
import { breathe } from './util.js';

export const PAPER = { a4: [595.28, 841.89], letter: [612, 792] };
const MARGIN = { none: 0, narrow: 28.35, normal: 56.7, wide: 85 }; // points: 0, 1, 2 and 3 cm
export const marginOf = (settings, auto) => settings.margin === 'auto' ? auto : MARGIN[settings.margin];
export function paperOf(settings, natural = 'portrait') {
  const [a, b] = PAPER[settings.paper];
  return (settings.orientation === 'auto' ? natural : settings.orientation) === 'landscape' ? [b, a] : [a, b];
}

/** Returns [{y0, y1, head}] in layout pixels. `room(y0, y1)` may reserve space at the foot (footnotes). */
export function cutPages(list, H, room) {
  const { items, breaks, repeats } = list;
  let end = 0;
  for (const it of items) if (it.box[3] > end && it.k !== 'a') end = it.box[3];
  const atoms = list.atoms.filter(a => a[1] - a[0] <= (a[2] === 'row' ? H * 0.6 : H)).sort((a, b) => a[0] - b[0]);
  const tops = items.filter(i => i.k !== 'a').map(i => i.box[1]).sort((a, b) => a - b);
  const brk = [...breaks].sort((a, b) => a - b);
  const pages = [];
  let y = 0, ai = 0, ti = 0;
  while (y < end - 0.6 && pages.length < 20000) {
    const head = repeats.find(r => r.h1 - r.h0 > 1 && r.h1 - r.h0 < H * 0.4 && y > r.h1 - 1 && y < r.bottom - 1) || null;
    const free = H - (head ? head.h1 - head.h0 : 0);
    let limit = y + free;
    if (room) for (let i = 0; i < 4; i++) { const l = Math.max(y + 40, y + free - room(y, limit)); if (Math.abs(l - limit) < 0.5) break; limit = l; }
    const b = brk.find(v => v > y + 1 && v <= limit);
    let cut;
    if (b !== undefined) cut = b;
    else if (limit >= end - 0.5) cut = end + 1;
    else {
      cut = limit;
      while (ai < atoms.length && atoms[ai][0] < y - H) ai++;
      for (let moved = true, i; moved;) {
        moved = false;
        for (i = ai; i < atoms.length && atoms[i][0] < cut - 0.5; i++) {
          const a = atoms[i];
          if (a[1] > cut + 0.8 && a[0] > y + 1) { cut = a[0]; moved = true; break; }
        }
      }
      if (cut < y + 8) cut = limit;
    }
    pages.push({ y0: y, y1: cut, head });
    while (ti < tops.length && tops[ti] < cut - 0.8) ti++;
    y = ti < tops.length ? Math.max(cut, Math.min(tops[ti], tops[ti] + 0)) : end;
  }
  return pages;
}

/** Give each page only the items it needs, so long documents stay fast. */
export function sortByPage(items, pages) {
  const out = pages.map(() => []);
  let lo = 0;
  for (const it of items) {
    const [, a, , b] = it.box;
    // Items come roughly in reading order, so start searching near the last hit.
    while (lo > 0 && pages[lo].y0 > a - 2) lo--;
    while (lo < pages.length - 1 && pages[lo].y1 < a - 2) lo++;
    for (let i = lo; i < pages.length && pages[i].y0 <= b + 2; i++) out[i].push(it);
  }
  return out;
}

/**
 * Draw a flowing layout (text, tables, Markdown) onto as many pages as it needs.
 * frame: {w, h, left, top, width, height} in points; scale: points per layout pixel;
 * strips: [[x0, x1], ...] when a wide table is split across pages.
 */
export async function flow(pdf, list, frame, scale, { strips, lead = 0, last = true, progress } = {}) {
  const H = frame.height / scale;
  const pages = cutPages(list, H);
  const keep = last ? pages.length : Math.max(1, pages.length - 1);
  const per = sortByPage(list.items, pages);
  strips ||= [[0, Math.max(list.width, 1)]];
  for (let i = 0; i < keep; i++) {
    const p = pages[i];
    for (const [x0, x1] of strips) {
      const page = pdf.addPage(frame.w, frame.h), clip = strips.length > 1;
      // On later strips, show the first column again so each row can still be recognised.
      const parts = x0 > 0 && lead ? [[0, lead, 0], [x0, x1, lead * scale]] : [[x0, x1, 0]];
      let top = frame.top;
      if (p.head) {
        const rows = list.items.filter(t => t.box[1] >= p.head.h0 - 1 && t.box[3] <= p.head.h1 + 1);
        for (const [a, b, dx] of parts) await pdf.draw(page, rows, { x0: a, x1: b, y0: p.head.h0, y1: p.head.h1 }, { x: frame.left + dx, y: top }, scale, { clip });
        top += (p.head.h1 - p.head.h0) * scale;
      }
      for (const [a, b, dx] of parts) await pdf.draw(page, per[i], { x0: a, x1: b, y0: p.y0, y1: p.y1 }, { x: frame.left + dx, y: top }, scale, { clip });
      pdf.closePage(page);
    }
    progress?.((i + 1) / keep);
    await breathe(pdf.signal);
  }
  return keep < pages.length ? pages[keep].y0 : null;
}
