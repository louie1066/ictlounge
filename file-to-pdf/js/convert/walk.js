// Reads a finished layout and turns it into a flat list of things to draw:
//   t text | b hidden+drawn text (Arabic, emoji...) | r box | l line | p shape | i picture | a link
// plus "atoms": vertical stretches that a page break must not cut through.
import { parseColour, mul, boxOf, pt, breathe } from './util.js';
import { stackFor, covers, metrics, COMPLEX } from './fonts.js';
import { parsePath, shapePath, svgNeedsPicture, gradientOf } from './svgpath.js';

const range = document.createRange();
const isSpace = c => c === 32 || c === 9 || c === 10 || c === 13 || c === 12 || c === 0xA0;
const isGlue = c => (c >= 0x200B && c <= 0x200F) || (c >= 0xFE00 && c <= 0xFE0F) || c === 0x20E3 || (c >= 0x1F3FB && c <= 0x1F3FF) || c === 0x2060 || c === 0xFEFF || (c >= 0xE0020 && c <= 0xE007F);

/** Split text into words, gaps, and stretches the PDF fonts cannot write. */
function tokens(str, stack) {
  const out = [];
  let cur = null, joined = false;
  for (let i = 0; i < str.length;) {
    const cp = str.codePointAt(i), n = cp > 0xFFFF ? 2 : 1;
    let k;
    if (isSpace(cp)) k = 's';
    else if (cur && cur.k !== 's' && (isGlue(cp) || joined)) k = cur.k;
    else if (cp < 0x250) k = 'w';
    else if (COMPLEX.test(String.fromCodePoint(cp))) k = 'b';
    // Colour emoji look better drawn by the device than as a plain outline.
    else if (cp >= 0x1F000 && cp < 0x20000) k = 'b';
    else k = stack.some(f => covers(f, cp)) ? 'w' : 'b';
    if (cur && str.charCodeAt(i) === 0xFE0F && cur.k === 'w' && cur.e - cur.s <= 2) cur.k = 'b';
    if (!cur || cur.k !== k) out.push(cur = { k, s: i, e: i });
    cur.e = i + n;
    joined = cp === 0x200D;
    i += n;
  }
  return out;
}

/** Where a stretch of text sits. Splits itself when the browser wrapped it. */
function place(node, s, e, out) {
  range.setStart(node, s); range.setEnd(node, e);
  const rs = range.getClientRects();
  let one = null, many = false;
  for (const r of rs) {
    if (!r.width && !r.height) continue;
    if (!one) one = r; else if (Math.abs(r.top - one.top) > 1 || Math.abs(r.left - one.right) > 1) { many = true; break; }
  }
  if (!one) return out;
  if (!many) {
    const b = rs.length > 1 ? range.getBoundingClientRect() : one;
    out.push({ s, e, l: b.left, t: b.top, w: b.width, h: b.height });
  } else if (e - s > 1) {
    let mid = (s + e) >> 1;
    const c = node.data.charCodeAt(mid);
    if (c >= 0xDC00 && c <= 0xDFFF) mid++;
    if (mid >= e) mid = s + ((e - s) >> 1);
    place(node, s, mid, out); place(node, mid, e, out);
    // Join halves that turned out to be on one line.
    for (let i = out.length - 1; i > 0; i--) {
      const a = out[i - 1], b = out[i];
      if (a.e === b.s && Math.abs(a.t - b.t) < 1 && Math.abs(a.l + a.w - b.l) < 1) { a.e = b.e; a.w = b.l + b.w - a.l; out.splice(i, 1); }
    }
  }
  return out;
}

export async function walk(root, { signal } = {}) {
  const O = root.getBoundingClientRect();
  const ox = O.left, oy = O.top;
  const items = [], atoms = [], breaks = [], repeats = [], anchors = [], keep = [], blocks = new Map();
  const seen = new Set();
  let count = 0;

  const add = (it, m, x0, y0, x1, y1, c) => {
    it.m = m; it.clip = c.clip; it.href = c.href;
    it.box = boxOf(m, x0, y0, x1, y1);
    (it.k === 'l' && c.later ? c.later : items).push(it);
    return it;
  };
  const line = (x1, y1, x2, y2, w, color, style, m, c, alpha, shared) => {
    const key = m ? null : [x1, y1, x2, y2, w].map(v => v.toFixed(1)).join();
    if (key) { if (seen.has(key + style)) return; seen.add(key + style); }
    const dash = style === 'dashed' ? [w * 3, w * 2] : style === 'dotted' ? [w, w * 1.5] : style === 'leader' ? [w, w * 3] : null;
    const p = w / 2;
    add({ k: 'l', x1, y1, x2, y2, w, color, dash, shared, a: alpha * color.a }, m, Math.min(x1, x2) - p, Math.min(y1, y2) - p, Math.max(x1, x2) + p, Math.max(y1, y2) + p, c);
  };

  function text(node, el, cs, c) {
    const str = node.data;
    if (!str || !el._pf) return;
    const size = parseFloat(cs.fontSize);
    if (!size) return;
    const color = parseColour(c.svg ? cs.fill : cs.color);
    if (!color || !color.a) return;
    const b = +cs.fontWeight >= 600, i = cs.fontStyle !== 'normal', fam = el._pf;
    const stack = stackFor(fam, b, i), mt = metrics(fam, b, i);
    const vertical = cs.writingMode.startsWith('vertical') || cs.writingMode.startsWith('sideways');
    const pre = cs.whiteSpace.startsWith('pre') || cs.whiteSpace.startsWith('break');
    const upper = cs.textTransform === 'uppercase';
    const ls = parseFloat(cs.letterSpacing) || 0;
    const sz = c.svg ? size * c.scale : size;
    let run = null;
    const flush = () => {
      if (!run) return;
      const w = run.words, l = w[w.length - 1], end = l.x + l.w;
      if (run.k === 't') {
        add(run, run.vm || c.m, run.x, run.top, end, run.bot, c);
        for (const d of c.deco) {
          const th = Math.max(0.6, sz / 16);
          const y = d.what === 'u' ? run.base + sz * 0.12 : run.base - sz * 0.27;
          line(run.x, y, end, y, th, d.color, d.style, run.vm || c.m, c, c.alpha);
          if (d.style === 'double') line(run.x, y + th * 2, end, y + th * 2, th, d.color, 'solid', run.vm || c.m, c, c.alpha);
        }
      }
      if (!c.m && !vertical && c.block) {
        let ln = blocks.get(c.block);
        if (!ln) blocks.set(c.block, ln = []);
        const p = ln[ln.length - 1];
        if (p && run.top < p[1] - 2 && run.bot > p[0] + 2) { p[0] = Math.min(p[0], run.top); p[1] = Math.max(p[1], run.bot); }
        else ln.push([run.top, run.bot]);
      }
      run = null;
    };
    for (const tk of tokens(str, stack)) {
      if (tk.k === 's') {
        if (!run && !pre) continue;
        const ps = place(node, tk.s, tk.e, []);
        const p = ps[0];
        if (!p || p.w < 0.01) continue;
        if (vertical) { if (run) run.words.at(-1).s += ' '; continue; }
        if (run && Math.abs(p.t - oy - run.top) < 2) {
          // Spaces travel with the word before them, so copied text keeps its gaps.
          const l = run.words.at(-1), n = pre ? Math.max(1, [...str.slice(tk.s, tk.e)].filter(x => x !== '\n' && x !== '\r').length) : 1;
          l.s += ' '.repeat(n); l.w = p.l - ox + p.w - l.x; l.gap = true;
        } else if (pre && ps.length === 1 && !/[\n\r]/.test(str.slice(tk.s, tk.e))) {
          flush();
          start(p, ' '.repeat(tk.e - tk.s));
        }
        continue;
      }
      for (const p of place(node, tk.s, tk.e, [])) {
        let word = str.slice(p.s, p.e).replace(/[\u00AD\u200B\u2060\uFEFF]/g, '');
        if (upper) word = word.toUpperCase();
        if (!word) continue;
        if (tk.k === 'b') {
          flush();
          const x = p.l - ox, y = p.t - oy;
          add({ k: 'b', x, y, w: p.w, h: p.h, s: word, size: sz, up: mt.up / (mt.up + mt.down), color: cs.color, font: `${i ? 'italic ' : ''}${b ? 700 : 400} `, fam: cs.fontFamily, a: c.alpha, rtl: /[\u0590-\u08FF\uFB1D-\uFEFE]/.test(word) }, c.m, x, y, x + p.w, y + p.h, c);
          if (!c.m && c.block) { let ln = blocks.get(c.block); if (!ln) blocks.set(c.block, ln = []); ln.push([y, y + p.h]); }
          continue;
        }
        if (vertical) { flush(); startVertical(p, word); continue; }
        const x = p.l - ox, l = run?.words.at(-1);
        if (run && Math.abs(p.t - oy - run.top) < 2 && x > l.x + l.w - 1.5) {
          if (!l.gap && x - (l.x + l.w) < 0.05) { l.s += word; l.w = x + p.w - l.x; }
          else run.words.push({ x, w: p.w, s: word });
        } else { flush(); start(p, word); }
      }
    }
    flush();

    function start(p, word) {
      const top = p.t - oy, x = p.l - ox;
      run = { k: 't', x, top, bot: top + p.h, base: top + p.h * mt.up / (mt.up + mt.down), size: sz, fam, b, i, color, a: c.alpha * color.a, ls: ls * (c.svg ? c.scale : 1), words: [{ x, w: p.w, s: word }] };
      if (c.anchor) run.words[0].x = x;
    }
    function startVertical(p, word) {
      // Text turned a quarter to the right: write it flat, then rotate it into place.
      const turn = cs.writingMode === 'sideways-lr' ? -1 : 1;
      const up = mt.up / (mt.up + mt.down);
      const bx = turn > 0 ? p.l - ox + p.w * (1 - up) : p.l - ox + p.w * up;
      const by = turn > 0 ? p.t - oy : p.t - oy + p.h;
      const vm = mul(c.m, turn > 0 ? [0, 1, -1, 0, bx, by] : [0, -1, 1, 0, bx, by]);
      run = { k: 't', vm, x: 0, top: -p.w * up, bot: p.w * (1 - up), base: 0, size: sz, fam, b, i, color, a: c.alpha * color.a, ls, words: [{ x: 0, w: p.h, s: word }] };
    }
  }

  function svgText(el, cs, c) {
    // Turned SVG text: place the whole string from its first letter along its own direction.
    const M = el.getScreenCTM();
    if (!M) return;
    const turned = Math.abs(M.b) > 1e-3 || Math.abs(M.c) > 1e-3 || M.a < 0 || M.d < 0;
    const scale = Math.hypot(M.c, M.d);
    const c2 = { ...c, svg: true, scale, block: null };
    if (!turned) { for (const n of el.childNodes) if (n.nodeType === 3) text(n, el, cs, c2); return; }
    const str = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').replace(/\s+/g, ' ').trim();
    if (!str || !el._pf || !el.getNumberOfChars()) return;
    const color = parseColour(cs.fill);
    if (!color) return;
    const q = el.getStartPositionOfChar(0), w = el.getComputedTextLength(), size = parseFloat(cs.fontSize);
    const m = mul(c.m, [M.a, M.b, M.c, M.d, M.e - ox, M.f - oy]);
    add({ k: 't', x: q.x, base: q.y, size, fam: el._pf, b: +cs.fontWeight >= 600, i: cs.fontStyle !== 'normal', color, a: c.alpha * color.a, ls: 0, words: [{ x: q.x, w, s: str }] }, m, q.x, q.y - size, q.x + w, q.y + size * 0.3, c);
  }

  function svg(el, c) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const tag = el.localName;
    if (/^(defs|title|desc|style|metadata|linearGradient|radialGradient|clipPath|mask|pattern|symbol|marker|script|filter)$/.test(tag)) return;
    c = { ...c, alpha: c.alpha * (parseFloat(cs.opacity) || 0) };
    if (!c.alpha) return;
    if (tag === 'text' || tag === 'tspan') svgText(el, cs, c);
    else if (tag === 'image') {
      const M = el.getScreenCTM(), href = el.getAttribute('href') || el.getAttribute('xlink:href');
      const x = el.x.baseVal.value, y = el.y.baseVal.value, w = el.width.baseVal.value, hh = el.height.baseVal.value;
      if (M && href && w && hh) add({ k: 'i', url: href, x, y, w, h: hh, fit: true, a: c.alpha, sc: Math.hypot(M.a, M.b) }, mul(c.m, [M.a, M.b, M.c, M.d, M.e - ox, M.f - oy]), x, y, x + w, y + hh, c);
    } else if (tag !== 'g' && tag !== 'svg' && tag !== 'a') {
      const d = tag === 'path' ? (el._d ||= parsePath(el.getAttribute('d') || '')) : shapePath(el);
      const M = el.getScreenCTM();
      if (d?.length && M) {
        const it = { k: 'p', d, rule: cs.fillRule, cap: cs.strokeLinecap, join: cs.strokeLinejoin, miter: parseFloat(cs.strokeMiterlimit) || 4 };
        const fo = (parseFloat(cs.fillOpacity) ?? 1) * c.alpha, so = (parseFloat(cs.strokeOpacity) ?? 1) * c.alpha;
        if (cs.fill.startsWith('url')) { it.grad = gradientOf(el, cs.fill); it.fa = fo * (it.grad?.alpha ?? 1); }
        else if (cs.fill !== 'none' && tag !== 'line') { const f = parseColour(cs.fill); if (f?.a) { it.fill = f; it.fa = f.a * fo; } }
        const sw = parseFloat(cs.strokeWidth);
        if (cs.stroke !== 'none' && sw > 0) {
          const f = parseColour(cs.stroke.replace(/^url\([^)]*\)\s*/, '')) || { r: .3, g: .3, b: .3, a: 1 };
          if (f.a) { it.stroke = f; it.sa = f.a * so; it.sw = sw; if (cs.strokeDasharray !== 'none') it.dash = cs.strokeDasharray.split(/[\s,]+/).map(parseFloat); }
        }
        if (it.fill || it.stroke || it.grad) {
          let bb; try { bb = el.getBBox(); } catch { bb = { x: 0, y: 0, width: 0, height: 0 }; }
          const p = (it.sw || 0) / 2;
          it.bb = bb;
          add(it, mul(c.m, [M.a, M.b, M.c, M.d, M.e - ox, M.f - oy]), bb.x - p, bb.y - p, bb.x + bb.width + p, bb.y + bb.height + p, c);
        }
      }
    }
    for (const k of el.children) svg(k, c);
  }

  async function visit(el, c) {
    if (++count % 200 === 0) await breathe(signal);
    const cs = getComputedStyle(el);
    if (cs.display === 'none') return;
    const tag = el.localName;
    if (tag === 'style' || tag === 'script' || tag === 'template') return;
    if (cs.display === 'contents') { for (const n of el.childNodes) if (n.nodeType === 1) await visit(n, c); else if (n.nodeType === 3) text(n, el, cs, c); return; }
    const R = el.getBoundingClientRect();
    const ds = el.dataset || {};
    if (ds.anchor != null) { anchors.push({ el, y: R.top - oy, x: R.left - ox }); return; }
    if (ds.pb != null) { breaks.push(R.top - oy); }
    const x = R.left - ox, y = R.top - oy, w = R.width, hh = R.height;
    const inline = cs.display === 'inline';
    c = { ...c };
    if (!inline) c.block = el;
    // Table lines are drawn after all cell colours, so a coloured cell never hides its neighbour's line.
    const later = tag === 'table' && cs.borderCollapse === 'collapse' ? (c.later = []) : null;
    if (tag !== 'table' && !/^(tr|tbody|thead|tfoot|td|th|colgroup|col)$/.test(tag)) c.later = null;
    const op = parseFloat(cs.opacity);
    if (op < 1) c.alpha *= op;
    if (ds.rot || ds.flip) {
      const cx = x + w / 2, cy = y + hh / 2, a = (+ds.rot || 0) * Math.PI / 180, co = Math.cos(a), si = Math.sin(a);
      const fx = ds.flip?.includes('h') ? -1 : 1, fy = ds.flip?.includes('v') ? -1 : 1;
      const r = [co * fx, si * fx, -si * fy, co * fy];
      c.m = mul(c.m, [...r, cx - r[0] * cx - r[2] * cy, cy - r[1] * cx - r[3] * cy]);
      c.flat = true;
    }
    if (tag === 'a' && /^(https?:|mailto:)/i.test(el.getAttribute('href') || '')) {
      c.href = el.getAttribute('href');
      for (const r of el.getClientRects()) if (r.width) add({ k: 'a', url: c.href, x: r.left - ox, y: r.top - oy, w: r.width, h: r.height }, c.m, r.left - ox, r.top - oy, r.right - ox, r.bottom - oy, c);
    }
    const visible = cs.visibility !== 'hidden';
    if (visible && (w || hh)) {
      const bg = parseColour(cs.backgroundColor);
      const rad = parseFloat(cs.borderTopLeftRadius) || 0;
      const rects = inline ? [...el.getClientRects()].map(r => [r.left - ox, r.top - oy, r.width, r.height]) : [[x, y, w, hh]];
      if (bg?.a) for (const [X, Y, W, H] of rects) if (W > 0 && H > 0) add({ k: 'r', x: X, y: Y, w: W, h: H, rad, color: bg, a: bg.a * c.alpha }, c.m, X, Y, X + W, Y + H, c);
      const collapse = cs.borderCollapse === 'collapse' && (tag === 'td' || tag === 'th');
      if (!(cs.borderCollapse === 'collapse' && tag === 'table')) for (const [X, Y, W, H] of rects) {
        const side = (n, x1, y1, x2, y2, dx, dy) => {
          const st = cs[`border${n}Style`], bw = parseFloat(cs[`border${n}Width`]);
          if (st === 'none' || st === 'hidden' || !(bw > 0)) return;
          const col = parseColour(cs[`border${n}Color`]);
          if (!col?.a) return;
          const o = collapse ? 0 : bw / 2;
          if (st === 'double') {
            const t = bw / 3, q = collapse ? t : t / 2, q2 = collapse ? -t : bw - t / 2;
            line(x1 + dx * q, y1 + dy * q, x2 + dx * q, y2 + dy * q, t, col, 'solid', c.m, c, c.alpha);
            line(x1 + dx * q2, y1 + dy * q2, x2 + dx * q2, y2 + dy * q2, t, col, 'solid', c.m, c, c.alpha);
          } else line(x1 + dx * o, y1 + dy * o, x2 + dx * o, y2 + dy * o, bw, col, st, c.m, c, c.alpha, collapse && !(n === 'Top' && el.parentElement.rowIndex === 0));
        };
        side('Top', X, Y, X + W, Y, 0, 1); side('Bottom', X, Y + H, X + W, Y + H, 0, -1);
        side('Left', X, Y, X, Y + H, 1, 0); side('Right', X + W, Y, X + W, Y + H, -1, 0);
      }
      if (ds.leader) line(x + 2, y + hh * 0.74, x + w - 2, y + hh * 0.74, 1, parseColour(cs.color), ds.leader === 'dot' ? 'leader' : 'solid', c.m, c, c.alpha);
    }
    if (!c.flat) {
      if (tag === 'img' || ds.keep != null) atoms.push([y, y + hh]);
      else if (tag === 'tr') atoms.push([y, y + hh, 'row']);
      if (ds.kn != null) keep.push(el);
      if (tag === 'table' && el.tHead) {
        const t = el.tHead.getBoundingClientRect();
        const r1 = el.tBodies[0]?.rows[0]?.getBoundingClientRect();
        if (r1) atoms.push([t.top - oy, r1.bottom - oy]); // never leave a heading row alone at the foot of a page
        repeats.push({ top: y, bottom: y + hh, h0: t.top - oy, h1: t.bottom - oy });
      }
    }
    if (tag === 'img') {
      if (visible && w && hh && el.naturalWidth) add({ k: 'i', url: el.src, x, y, w, h: hh, crop: ds.crop?.split(',').map(Number), a: c.alpha }, c.m, x, y, x + w, y + hh, c);
      return;
    }
    if (tag === 'svg') {
      if (!c.flat) atoms.push([y, y + hh]);
      if (visible) {
        if (ds.picture != null || svgNeedsPicture(el)) add({ k: 's', el, x, y, w, h: hh, a: c.alpha }, c.m, x, y, x + w, y + hh, c), hiddenText(el, c);
        else svg(el, c);
      }
      return;
    }
    if (cs.overflowX === 'hidden' || cs.overflowX === 'clip') {
      let r = [x, y, x + w, y + hh];
      const p = c.clip;
      if (p && p.m === c.m) r = [Math.max(r[0], p.r[0]), Math.max(r[1], p.r[1]), Math.min(r[2], p.r[2]), Math.min(r[3], p.r[3])];
      c.clip = { m: c.m, r };
    }
    if (!inline || cs.textDecorationLine !== 'none') {
      const dl = cs.textDecorationLine;
      if (dl !== 'none') {
        const color = parseColour(cs.textDecorationColor) || parseColour(cs.color);
        c.deco = [...c.deco];
        if (dl.includes('underline')) c.deco.push({ what: 'u', color, style: cs.textDecorationStyle });
        if (dl.includes('line-through')) c.deco.push({ what: 's', color, style: cs.textDecorationStyle });
      } else if (cs.display === 'inline-block' || cs.position === 'absolute') c.deco = [];
    }
    for (const n of el.childNodes) {
      if (n.nodeType === 1) await visit(n, c);
      else if (n.nodeType === 3 && visible) text(n, el, cs, c);
    }
    if (later) for (const l of later) items.push(l);
  }
  /** SVG drawn as a picture: keep its words selectable. */
  function hiddenText(el, c) {
    const from = items.length;
    for (const t of el.querySelectorAll('text, tspan')) svgText(t, getComputedStyle(t), c);
    for (let i = from; i < items.length; i++) items[i].hide = true;
  }

  await visit(root, { m: null, clip: null, deco: [], alpha: 1, href: null, block: root });

  for (const ln of blocks.values()) {
    ln.sort((a, b) => a[0] - b[0]);
    const n = ln.length;
    for (const l of ln) atoms.push(l);
    if (n > 1) { atoms.push([ln[0][0], ln[1][1]]); atoms.push([ln[n - 2][0], ln[n - 1][1]]); }
  }
  for (const el of keep) {
    const nx = el.nextElementSibling;
    if (!nx) continue;
    const a = el.getBoundingClientRect(), b = nx.getBoundingClientRect();
    if (b.top >= a.top) atoms.push([a.top - oy, b.top - oy + Math.min(b.height, 44)]);
  }
  return { items, atoms, breaks, repeats, anchors, width: Math.max(O.width, root.scrollWidth), height: root.scrollHeight };
}
