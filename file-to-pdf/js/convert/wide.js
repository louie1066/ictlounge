// Shared by CSV and Excel: choose a readable size and direction for wide tables.
import { paperOf, marginOf } from './paginate.js';

const PX = 0.75; // one layout pixel is 0.75 points at full size
/**
 * colEdges: x positions of the column borders, in layout pixels.
 * Returns the page frame, the scale, and the strips to print side by side.
 */
export function planTable(colEdges, settings, leadCols = 1) {
  const total = colEdges.at(-1), m = marginOf(settings, 36);
  const make = dir => { const [w, h] = paperOf({ ...settings, orientation: dir }); return { w, h, left: m, top: m, width: w - 2 * m, height: h - 2 * m }; };
  let frame = make(settings.orientation === 'landscape' ? 'landscape' : 'portrait');
  if (settings.orientation === 'auto' && frame.width / total < PX * 0.8) frame = make('landscape');
  const fit = Math.min(PX, frame.width / total);
  if (settings.wide === 'fit' || fit >= PX * 0.999) return { frame, scale: fit, strips: [[0, total]], tiny: fit < PX * 0.5 };
  if (settings.wide === 'auto' && fit >= PX * 0.6) return { frame, scale: fit, strips: [[0, total]] };
  // Split between columns. A column wider than the page is shrunk to fit.
  let widest = 0;
  for (let i = 1; i < colEdges.length; i++) widest = Math.max(widest, colEdges[i] - colEdges[i - 1]);
  const scale = Math.min(PX * 0.85, frame.width / (widest + 1)), room = frame.width / scale + 0.5;
  // Repeat the first column (usually names) on every strip, if it is not too wide.
  let lead = colEdges[Math.min(leadCols, colEdges.length - 1)];
  if (lead > room * 0.4) lead = 0;
  const strips = [];
  let from = 0;
  for (let i = 1; i < colEdges.length; i++) {
    if (colEdges[i] - from > room - (strips.length ? lead : 0) && colEdges[i - 1] > from) { strips.push([from, colEdges[i - 1]]); from = colEdges[i - 1]; }
  }
  strips.push([from, total]);
  return { frame, scale, strips, lead };
}
