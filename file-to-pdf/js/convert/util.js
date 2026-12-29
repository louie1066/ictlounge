// Small helpers shared by every part of the converter.

/** An error whose message is safe and helpful to show to the visitor. */
export class UserError extends Error {
  constructor(message) { super(message); this.name = 'UserError'; }
}

export const BASE = new URL('../../', import.meta.url);

const scripts = new Map();
/** Load a library from /vendor once, only when a file needs it. */
export function loadScript(name) {
  if (!scripts.has(name)) {
    scripts.set(name, new Promise((ok, fail) => {
      const s = document.createElement('script');
      s.src = new URL('vendor/' + name, BASE).href;
      s.onload = () => ok();
      s.onerror = () => {
        scripts.delete(name);
        fail(new UserError('A part of this tool could not be loaded. Check your internet connection, reload the page and try again.'));
      };
      document.head.append(s);
    }));
  }
  return scripts.get(name);
}

/** Let the browser redraw (progress bars) and stop if the visitor pressed Cancel. */
let last = 0;
export async function breathe(signal, force) {
  if (signal?.aborted) throw new DOMException('Cancelled', 'AbortError');
  if (!force && performance.now() - last < 40) return;
  await new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); r(); }; c.port2.postMessage(0); });
  last = performance.now();
  if (signal?.aborted) throw new DOMException('Cancelled', 'AbortError');
}

/** Make an element: h('p', {class:'x', style:{...}}, 'text', child) */
export function h(tag, attrs, ...kids) {
  const el = document.createElement(tag);
  for (const k in attrs || {}) {
    const v = attrs[k];
    if (v == null) continue;
    if (k === 'style') Object.assign(el.style, v); else el.setAttribute(k, v);
  }
  for (const c of kids.flat()) if (c != null) el.append(c);
  return el;
}
export function s(tag, attrs, ...kids) {
  const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const k in attrs || {}) if (attrs[k] != null) el.setAttribute(k, attrs[k]);
  for (const c of kids.flat()) if (c != null) el.append(c);
  return el;
}

/** CSS colour (as returned by getComputedStyle) to {r,g,b,a}, each 0 to 1. */
const colours = new Map();
export function parseColour(c) {
  if (colours.has(c)) return colours.get(c);
  let out = null;
  let m = /^rgba?\(([^)]+)\)/.exec(c);
  if (m) {
    const p = m[1].split(/[\s,/]+/).filter(Boolean).map(parseFloat);
    out = { r: p[0] / 255, g: p[1] / 255, b: p[2] / 255, a: p[3] ?? 1 };
  } else if ((m = /^color\(srgb ([^)]+)\)/.exec(c))) {
    const p = m[1].split(/[\s/]+/).filter(Boolean).map(parseFloat);
    out = { r: p[0], g: p[1], b: p[2], a: p[3] ?? 1 };
  } else if ((m = /^#([0-9a-f]{6})$/i.exec(c))) {
    const n = parseInt(m[1], 16);
    out = { r: (n >> 16) / 255, g: (n >> 8 & 255) / 255, b: (n & 255) / 255, a: 1 };
  }
  if (colours.size > 5000) colours.clear();
  colours.set(c, out);
  return out;
}

/** 2D matrices as [a,b,c,d,e,f], same order as SVG and PDF. */
export const mul = (m, n) => m ? (n ? [
  m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1],
  m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
  m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]] : m) : n;
export const pt = (m, x, y) => m ? [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]] : [x, y];
export function boxOf(m, x0, y0, x1, y1) {
  if (!m) return [x0, y0, x1, y1];
  const p = [pt(m, x0, y0), pt(m, x1, y0), pt(m, x0, y1), pt(m, x1, y1)];
  const X = p.map(q => q[0]), Y = p.map(q => q[1]);
  return [Math.min(...X), Math.min(...Y), Math.max(...X), Math.max(...Y)];
}

/** Pictures taken out of documents. The PDF writer needs the original bytes back later. */
export const assets = new Map();
export function asset(blob) {
  const url = URL.createObjectURL(blob);
  assets.set(url, blob);
  return url;
}
export function freeAssets() {
  for (const u of assets.keys()) URL.revokeObjectURL(u);
  assets.clear();
}
