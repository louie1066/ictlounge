// Turns SVG shapes into plain lines and curves that a PDF understands.
import { parseColour } from './util.js';

/** SVG path text -> [['M',x,y],['L',x,y],['C',x1,y1,x2,y2,x,y],['Z']] in absolute numbers. */
export function parsePath(d) {
  const out = [];
  const re = /([MmLlHhVvCcSsQqTtAaZz])|([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)/g;
  const t = [];
  let k;
  while ((k = re.exec(d))) t.push(k[1] || +k[2]);
  let i = 0, x = 0, y = 0, sx = 0, sy = 0, cmd = '', px = 0, py = 0, prev = '';
  const N = () => { const v = t[i++]; return typeof v === 'number' ? v : NaN; };
  // Arc flags may be written without gaps ("0 01.5"), so read them from the raw text.
  if (/[aA]/.test(d)) return parseWithArcs(d);
  while (i < t.length) {
    if (typeof t[i] === 'string') cmd = t[i++]; else if (!cmd) return out;
    step(cmd, N);
    if (cmd === 'M') cmd = 'L'; else if (cmd === 'm') cmd = 'l';
    else if (/[zZ]/.test(cmd) && typeof t[i] === 'number') break;
  }
  return out;

  function step(c, n) {
    const r = c === c.toLowerCase(), C = c.toUpperCase(), bx = r ? x : 0, by = r ? y : 0;
    let a, b, e, f, g, q;
    switch (C) {
      case 'M': x = bx + n(); y = by + n(); sx = x; sy = y; out.push(['M', x, y]); break;
      case 'L': x = bx + n(); y = by + n(); out.push(['L', x, y]); break;
      case 'H': x = bx + n(); out.push(['L', x, y]); break;
      case 'V': y = by + n(); out.push(['L', x, y]); break;
      case 'C': a = bx + n(); b = by + n(); e = bx + n(); f = by + n(); g = bx + n(); q = by + n(); out.push(['C', a, b, e, f, g, q]); px = e; py = f; x = g; y = q; break;
      case 'S': a = 'CS'.includes(prev) && prev ? 2 * x - px : x; b = 'CS'.includes(prev) && prev ? 2 * y - py : y; e = bx + n(); f = by + n(); g = bx + n(); q = by + n(); out.push(['C', a, b, e, f, g, q]); px = e; py = f; x = g; y = q; break;
      case 'Q': case 'T':
        if (C === 'Q') { a = bx + n(); b = by + n(); } else { a = 'QT'.includes(prev) && prev ? 2 * x - px : x; b = 'QT'.includes(prev) && prev ? 2 * y - py : y; }
        g = bx + n(); q = by + n();
        out.push(['C', x + 2 / 3 * (a - x), y + 2 / 3 * (b - y), g + 2 / 3 * (a - g), q + 2 / 3 * (b - q), g, q]);
        px = a; py = b; x = g; y = q; break;
      case 'A': {
        const rx = n(), ry = n(), rot = n(), la = n(), sw = n(); g = bx + n(); q = by + n();
        arc(out, x, y, rx, ry, rot, la, sw, g, q); x = g; y = q; break;
      }
      case 'Z': out.push(['Z']); x = sx; y = sy; break;
    }
    prev = C;
    if (out.length && out[out.length - 1].some(v => v !== v)) { out.pop(); i = t.length; }
  }
  function parseWithArcs(str) {
    const segs = str.match(/[MmLlHhVvCcSsQqTtAaZz][^MmLlHhVvCcSsQqTtAaZz]*/g) || [];
    const num = /^[\s,]*([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)/, flag = /^[\s,]*([01])/;
    for (const sg of segs) {
      let c = sg[0], rest = sg.slice(1), k2 = 0;
      const n = () => {
        const isFlag = c.toUpperCase() === 'A' && (k2 % 7 === 3 || k2 % 7 === 4);
        const m = (isFlag ? flag : num).exec(rest);
        if (!m) return NaN;
        rest = rest.slice(m[0].length); k2++;
        return +m[1];
      };
      do {
        const len = rest.length;
        step(c, n);
        if (c === 'M') c = 'L'; else if (c === 'm') c = 'l';
        if (/[zZ]/.test(c) || rest.length === len) break;
      } while (/[\d.]/.test(rest));
    }
    return out;
  }
}

function arc(out, x1, y1, rx, ry, deg, la, sw, x2, y2) {
  rx = Math.abs(rx); ry = Math.abs(ry);
  if (!rx || !ry || (x1 === x2 && y1 === y2)) { out.push(['L', x2, y2]); return; }
  const p = deg * Math.PI / 180, c = Math.cos(p), s = Math.sin(p);
  const dx = (x1 - x2) / 2, dy = (y1 - y2) / 2, xp = c * dx + s * dy, yp = -s * dx + c * dy;
  const l = xp * xp / rx / rx + yp * yp / ry / ry;
  if (l > 1) { rx *= Math.sqrt(l); ry *= Math.sqrt(l); }
  const q = Math.max(0, (rx * rx * ry * ry - rx * rx * yp * yp - ry * ry * xp * xp) / (rx * rx * yp * yp + ry * ry * xp * xp));
  const k = (!!la === !!sw ? -1 : 1) * Math.sqrt(q), cx = k * rx * yp / ry, cy = -k * ry * xp / rx;
  const X = c * cx - s * cy + (x1 + x2) / 2, Y = s * cx + c * cy + (y1 + y2) / 2;
  const a1 = Math.atan2((yp - cy) / ry, (xp - cx) / rx);
  let da = Math.atan2((-yp - cy) / ry, (-xp - cx) / rx) - a1;
  if (sw && da < 0) da += 2 * Math.PI; if (!sw && da > 0) da -= 2 * Math.PI;
  const n = Math.max(1, Math.ceil(Math.abs(da) / (Math.PI / 2) - 1e-6)), st = da / n, t = 4 / 3 * Math.tan(st / 4);
  const at = (u, v) => [X + c * rx * u - s * ry * v, Y + s * rx * u + c * ry * v];
  for (let i = 0; i < n; i++) {
    const a = a1 + i * st, b = a + st;
    out.push(['C', ...at(Math.cos(a) - t * Math.sin(a), Math.sin(a) + t * Math.cos(a)), ...at(Math.cos(b) + t * Math.sin(b), Math.sin(b) - t * Math.cos(b)), ...(i === n - 1 ? [x2, y2] : at(Math.cos(b), Math.sin(b)))]);
  }
}
export function ellipsePath(cx, cy, rx, ry) {
  const o = [['M', cx + rx, cy]];
  arc(o, cx + rx, cy, rx, ry, 0, 0, 1, cx - rx, cy);
  arc(o, cx - rx, cy, rx, ry, 0, 0, 1, cx + rx, cy);
  o.push(['Z']);
  return o;
}
export function rectPath(x, y, w, h, rx = 0, ry = rx) {
  rx = Math.min(rx, w / 2); ry = Math.min(ry, h / 2);
  if (!(rx > 0) || !(ry > 0)) return [['M', x, y], ['L', x + w, y], ['L', x + w, y + h], ['L', x, y + h], ['Z']];
  const o = [['M', x + rx, y], ['L', x + w - rx, y]];
  arc(o, x + w - rx, y, rx, ry, 0, 0, 1, x + w, y + ry); o.push(['L', x + w, y + h - ry]);
  arc(o, x + w, y + h - ry, rx, ry, 0, 0, 1, x + w - rx, y + h); o.push(['L', x + rx, y + h]);
  arc(o, x + rx, y + h, rx, ry, 0, 0, 1, x, y + h - ry); o.push(['L', x, y + ry]);
  arc(o, x, y + ry, rx, ry, 0, 0, 1, x + rx, y); o.push(['Z']);
  return o;
}
export function shapePath(el) {
  const v = n => el[n]?.baseVal?.value ?? 0;
  switch (el.localName) {
    case 'rect': {
      let rx = v('rx'), ry = v('ry');
      if (!el.hasAttribute('ry')) ry = rx; if (!el.hasAttribute('rx')) rx = ry;
      return v('width') > 0 && v('height') > 0 ? rectPath(v('x'), v('y'), v('width'), v('height'), rx, ry) : [];
    }
    case 'circle': return v('r') > 0 ? ellipsePath(v('cx'), v('cy'), v('r'), v('r')) : [];
    case 'ellipse': return ellipsePath(v('cx'), v('cy'), v('rx'), v('ry'));
    case 'line': return [['M', v('x1'), v('y1')], ['L', v('x2'), v('y2')]];
    case 'polyline': case 'polygon': {
      const p = [...el.points].map((q, i) => [i ? 'L' : 'M', q.x, q.y]);
      if (p.length && el.localName === 'polygon') p.push(['Z']);
      return p;
    }
  }
  return [];
}

const OK = new Set('svg g a defs path rect circle ellipse line polyline polygon text tspan title desc style metadata linearGradient radialGradient stop image symbol clipPath mask pattern marker filter'.split(' '));
/** True when an SVG uses effects that cannot be written as simple PDF shapes. */
export function svgNeedsPicture(svg) {
  for (const el of svg.querySelectorAll('*')) {
    if (el.namespaceURI !== 'http://www.w3.org/2000/svg') continue;
    if (el.closest('defs, symbol, clipPath, mask, pattern, marker, filter') && !/^(defs|symbol)$/.test(el.localName)) continue;
    if (!OK.has(el.localName)) return true;
    const cs = getComputedStyle(el);
    if (cs.filter !== 'none' || cs.clipPath !== 'none' || (cs.mask && !/^none/.test(cs.mask)) || (cs.mixBlendMode && cs.mixBlendMode !== 'normal')) return true;
    if (cs.markerStart !== 'none' || cs.markerEnd !== 'none' || cs.markerMid !== 'none') return true;
    if (/^(text|tspan)$/.test(el.localName) && (cs.fill.startsWith('url') || (cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0) || el.hasAttribute('rotate') || el.hasAttribute('textLength'))) return true;
    if (cs.fill.startsWith('url') && !gradientOf(el, cs.fill)) return true;
    if (cs.stroke.startsWith('url') && el.localName !== 'g') return true;
    if (el.localName === 'g' && parseFloat(cs.opacity) < 1 && el.childElementCount > 1) return true;
  }
  return false;
}
/** Simple straight or round colour blends. Returns null for anything the PDF writer cannot do. */
export function gradientOf(el, fill) {
  const id = /url\(["']?[^#"')]*#([^"')]+)/.exec(fill)?.[1];
  let g = id && el.getRootNode().querySelector?.('#' + CSS.escape(id));
  if (!g || !/^(linear|radial)Gradient$/.test(g.localName)) return null;
  const get = n => { let q = g, i = 0; while (q && i++ < 5) { if (q.hasAttribute(n)) return q.getAttribute(n); q = ref(q); } return null; };
  const ref = q => { const r = q.getAttribute('href') || q.getAttribute('xlink:href'); return r?.startsWith('#') ? q.getRootNode().querySelector('#' + CSS.escape(r.slice(1))) : null; };
  let src = g; for (let i = 0; i < 5 && src && !src.querySelector('stop'); i++) src = ref(src);
  if (!src || (get('spreadMethod') || 'pad') !== 'pad') return null;
  const stops = [...src.querySelectorAll('stop')].map(q => {
    const cs = getComputedStyle(q), c = parseColour(cs.stopColor), o = q.getAttribute('offset') || '0';
    return { at: Math.min(1, Math.max(0, o.endsWith('%') ? parseFloat(o) / 100 : +o)), c, a: (c?.a ?? 1) * parseFloat(cs.stopOpacity || 1) };
  });
  if (!stops.length || stops.some(q => !q.c || Math.abs(q.a - stops[0].a) > 0.01)) return null;
  const user = get('gradientUnits') === 'userSpaceOnUse';
  const num = (n, d) => { const v = get(n) ?? d; return String(v).endsWith('%') ? (user ? NaN : parseFloat(v) / 100) : +v; };
  const lin = g.localName[0] === 'l';
  const at = lin ? [num('x1', '0%'), num('y1', '0%'), num('x2', user ? NaN : '100%'), num('y2', '0%')] : [num('fx', get('cx') ?? '50%'), num('fy', get('cy') ?? '50%'), num('cx', '50%'), num('cy', '50%'), num('r', '50%')];
  if (at.some(v => v !== v)) return null;
  let tm = null;
  const tf = get('gradientTransform');
  if (tf) { const m = g.gradientTransform?.baseVal?.consolidate()?.matrix; if (!m) return null; tm = [m.a, m.b, m.c, m.d, m.e, m.f]; }
  return { lin, at, user, stops, alpha: stops[0].a, tm };
}
