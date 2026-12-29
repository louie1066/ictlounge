// Writes the drawing list into a PDF, using pdf-lib for the file format.
import { stackFor, covers } from './fonts.js';
import { PRESETS, encodePicture, encodeCanvas, toBlob, canvas } from './images.js';
import { ellipsePath, rectPath } from './svgpath.js';
import { breathe } from './util.js';

const n = v => { const r = Math.round(v * 1000) / 1000; return Object.is(r, -0) ? '0' : String(r).includes('e') ? '0' : String(r); };
const rgb = c => `${n(c.r)} ${n(c.g)} ${n(c.b)}`;
const CAP = { butt: 0, round: 1, square: 2 }, JOIN = { miter: 0, round: 1, bevel: 2 };

export class Pdf {
  constructor(settings, signal) { this.quality = settings.quality; this.signal = signal; }
  async start(title) {
    const L = this.L = window.PDFLib;
    const d = this.doc = await L.PDFDocument.create();
    d.registerFontkit(window.fontkit);
    d.setTitle(title, { showInWindowTitleBar: true });
    d.setCreator('File to PDF Converter'); d.setProducer('pdf-lib');
    this.fonts = new Map(); this.res = new Map(); this.pics = new Map(); this.gs = new Map();
    this.pages = 0; this.hidden = null;
    return this;
  }

  addPage(w, h) {
    this.pages++;
    return { w, h, ops: [], res: { Font: {}, XObject: {}, ExtGState: {}, Shading: {} }, links: [] };
  }
  /** Finish a page: compress its instructions and attach the fonts and pictures it uses. */
  closePage(p) {
    const { PDFName, PDFString } = this.L, cx = this.doc.context;
    const page = this.doc.addPage([p.w, p.h]);
    const r = {};
    for (const k in p.res) if (Object.keys(p.res[k]).length) r[k] = p.res[k];
    page.node.set(PDFName.of('Resources'), cx.obj(r));
    page.node.set(PDFName.of('Contents'), cx.register(cx.flateStream(p.ops.join('\n'))));
    if (p.links.length) page.node.set(PDFName.of('Annots'), cx.obj(p.links.map(l => cx.register(cx.obj({
      Type: 'Annot', Subtype: 'Link', Rect: l.rect, Border: [0, 0, 0], A: { Type: 'Action', S: 'URI', URI: PDFString.of(encodeURI(decodeSafe(l.url)).replace(/[()\\]/g, c => '%' + c.charCodeAt(0).toString(16))) },
    })))));
    p.ops = null;
  }

  async font(rec) {
    let f = this.fonts.get(rec.key);
    if (!f) {
      const pf = await this.doc.embedFont(rec.bytes, { subset: true });
      // Letter outlines must start on even positions in small fonts, or viewers show gaps.
      const sub = pf.embedder.subset, add = sub._addGlyph;
      sub._addGlyph = function (id) {
        const r = add.call(this, id), g = this.glyf[r], extra = -g.length & 3;
        if (extra) { this.glyf[r] = g.constructor.concat([g, g.constructor.alloc(extra)]); this.offset += extra; }
        return r;
      };
      f = { name: 'F' + (this.fonts.size + 1), pf, emb: pf.embedder, chars: new Map(), up: 1000 / pf.embedder.font.unitsPerEm };
      this.fonts.set(rec.key, f);
    }
    return f;
  }
  /** One letter -> its code in the PDF font, and its width. Only used letters are stored. */
  glyph(f, cp) {
    let g = f.chars.get(cp);
    if (!g) {
      const e = f.emb, gl = e.font.glyphForCodePoint(cp), id = e.subset.includeGlyph(gl.id);
      e.glyphs[id - 1] = gl; e.glyphIdMap.set(gl.id, id); e.glyphCache.invalidate(); f.pf.modified = true;
      g = { hex: id.toString(16).padStart(4, '0'), w: gl.advanceWidth * f.up };
      f.chars.set(cp, g);
    }
    return g;
  }
  alpha(p, fa, sa = fa) {
    if (fa > 0.996 && sa > 0.996) return '';
    const k = n(fa) + '/' + n(sa);
    if (!this.gs.has(k)) this.gs.set(k, { name: 'G' + (this.gs.size + 1), ref: this.doc.context.register(this.doc.context.obj({ Type: 'ExtGState', ca: +n(fa), CA: +n(sa) })) });
    const g = this.gs.get(k);
    p.res.ExtGState[g.name] = g.ref;
    return `/${g.name} gs `;
  }

  /**
   * Draw a window of a drawing list onto a page.
   * view: the part of the layout to show, in layout pixels. at: top-left corner on the page, in points.
   */
  async draw(p, items, view, at, scale, opt = {}) {
    const { x0, y0, x1, y1 } = view, o = p.ops, E = 0.6;
    const tx = at.x - x0 * scale, ty = p.h - at.y + y0 * scale;
    o.push(`q ${n(scale)} 0 0 ${n(-scale)} ${n(tx)} ${n(ty)} cm`);
    if (opt.clip) o.push(`${n(x0 - 0.6)} ${n(y0 - 0.6)} ${n(x1 - x0 + 1.2)} ${n(y1 - y0 + 1.2)} re W n`);
    let i = 0;
    for (const it of items) {
      if (++i % 100 === 0) await breathe(this.signal);
      const [bx0, by0, bx1, by1] = it.box;
      if (bx1 < x0 - E || bx0 > x1 + E) continue;
      let cut = false;
      if (it.k === 't' || it.k === 'b' || it.k === 'a') { const c = (by0 + by1) / 2; if (c < y0 || c >= y1) continue; }
      else if (it.k === 'l' && !it.shared && !it.m && by1 - by0 < 8) { const c = (by0 + by1) / 2; if (c < y0 - E || c >= y1 - E / 2) continue; }
      else {
        if (by1 <= y0 - E || by0 >= y1 + E) continue;
        if (it.k !== 'l' && (by1 <= y0 + E || by0 >= y1 - E) && by1 - by0 > E) continue;
        cut = by0 < y0 - 1.5 || by1 > y1 + 1.5;
      }
      const wrap = it.m || it.clip || cut;
      if (it.k === 'a') { this.link(p, it, scale, tx, ty); continue; }
      if (wrap) {
        o.push('q');
        if (cut) o.push(`${n(x0 - 2)} ${n(y0 - (it.k === 'l' ? .5 : 0))} ${n(x1 - x0 + 4)} ${n(y1 - y0 + (it.k === 'l' ? 1 : 0))} re W n`);
        if (it.clip) {
          const [a, b, c, d] = it.clip.r;
          if (it.clip.m && it.clip.m !== it.m) { const q = corners(it.clip.m, a, b, c, d); o.push(q.map((v, j) => `${n(v[0])} ${n(v[1])} ${j ? 'l' : 'm'}`).join(' ') + ' W n'); }
          else if (!it.clip.m) o.push(`${n(a)} ${n(b)} ${n(c - a)} ${n(d - b)} re W n`);
        }
        if (it.m) { o.push(it.m.map(n6).join(' ') + ' cm'); if (it.clip?.m === it.m) { const [a, b, c, d] = it.clip.r; o.push(`${n(a)} ${n(b)} ${n(c - a)} ${n(d - b)} re W n`); } }
      }
      await this['_' + it.k](p, it, scale);
      if (wrap) o.push('Q');
    }
    o.push('Q');
  }

  link(p, it, s, tx, ty) {
    const [a, b, c, d] = it.box;
    p.links.push({ url: it.url, rect: [a * s + tx, ty - d * s, c * s + tx, ty - b * s].map(v => +n(v)) });
  }

  async _r(p, it) {
    const a = this.alpha(p, it.a);
    const shape = it.rad > 0.5 ? path(rectPath(it.x, it.y, it.w, it.h, Math.min(it.rad, it.w / 2, it.h / 2))) : `${n(it.x)} ${n(it.y)} ${n(it.w)} ${n(it.h)} re`;
    p.ops.push(`${a ? 'q ' + a : ''}${rgb(it.color)} rg ${shape} f${a ? ' Q' : ''}`);
  }
  async _l(p, it) {
    const a = this.alpha(p, it.a);
    p.ops.push(`q ${a}${rgb(it.color)} RG ${n(it.w)} w ${it.dash ? `[${it.dash.map(n).join(' ')}] 0 d ` : ''}${n(it.x1)} ${n(it.y1)} m ${n(it.x2)} ${n(it.y2)} l S Q`);
  }
  async _p(p, it) {
    const o = p.ops, d = path(it.d), eo = it.rule === 'evenodd' ? '*' : '';
    o.push('q');
    if (it.grad) {
      o.push('q ' + this.alpha(p, it.fa) + d + ` W${eo} n`);
      if (!it.grad.user) o.push(`${n6(it.bb.width || 1)} 0 0 ${n6(it.bb.height || 1)} ${n(it.bb.x)} ${n(it.bb.y)} cm`);
      if (it.grad.tm) o.push(it.grad.tm.map(n6).join(' ') + ' cm');
      const nm = 'S' + (Object.keys(p.res.Shading).length + 1);
      p.res.Shading[nm] = this.shading(it.grad);
      o.push(`/${nm} sh Q`);
    }
    let set = this.alpha(p, it.fa ?? 1, it.sa ?? 1);
    if (it.fill) set += rgb(it.fill) + ' rg ';
    if (it.stroke) set += `${rgb(it.stroke)} RG ${n(it.sw)} w ${CAP[it.cap] || 0} J ${JOIN[it.join] || 0} j ${n(it.miter)} M ` + (it.dash ? `[${it.dash.map(n).join(' ')}] 0 d ` : '');
    const op = it.fill ? (it.stroke ? 'B' + eo : 'f' + eo) : it.stroke ? 'S' : 'n';
    if (op !== 'n') o.push(set + d + ' ' + op);
    o.push('Q');
  }
  shading(g) {
    const cx = this.doc.context, st = [...g.stops].sort((a, b) => a.at - b.at);
    if (st[0].at > 0) st.unshift({ ...st[0], at: 0 });
    if (st.at(-1).at < 1) st.push({ ...st.at(-1), at: 1 });
    const C = s => [s.c.r, s.c.g, s.c.b].map(v => +n(v));
    const F = [], B = [], En = [];
    for (let i = 1; i < st.length; i++) { F.push({ FunctionType: 2, Domain: [0, 1], C0: C(st[i - 1]), C1: C(st[i]), N: 1 }); if (i < st.length - 1) B.push(Math.min(0.9999 , Math.max(st[i].at, (B.at(-1) ?? 0) + 1e-5))); En.push(0, 1); }
    const fn = F.length === 1 ? F[0] : { FunctionType: 3, Domain: [0, 1], Functions: F, Bounds: B, Encode: En };
    const a = g.at;
    return cx.register(cx.obj({ ShadingType: g.lin ? 2 : 3, ColorSpace: 'DeviceRGB', Coords: g.lin ? a : [a[0], a[1], 0, a[2], a[3], a[4]], Function: fn, Extend: [true, true] }));
  }

  async _t(p, it) {
    const o = p.ops, st = stackFor(it.fam, it.b, it.i), K = 1000 / it.size;
    const first = st[0];
    let cur = null, arr = [], out = [];
    let cursor = it.words[0].x;
    const flush = () => { if (arr.length) out.push(`[${arr.join('')}] TJ`); arr = []; };
    let hex = '';
    const endHex = () => { if (hex) arr.push(`<${hex}>`); hex = ''; };
    for (const w of it.words) {
      const gap = w.x - cursor;
      if (Math.abs(gap) > 0.01) { endHex(); arr.push(` ${n(-gap * K)} `); cursor = w.x; }
      for (const ch of w.s) {
        const cp = ch === '\u00A0' || ch === '\t' ? 32 : ch.codePointAt(0);
        const rec = covers(first, cp) ? first : st.find(f => covers(f, cp)) || first;
        if (rec !== cur) {
          endHex(); flush();
          const f = await this.font(rec);
          p.res.Font[f.name] = f.pf.ref;
          const lean = it.i && !rec.italic ? 0.21 : 0;
          if (!cur || lean !== out.lean) { /* the slant belongs to the text matrix, so it needs a fresh start */
            out.push(`1 0 ${lean} -1 ${n(cursor)} ${n(it.base)} Tm`); out.lean = lean;
          }
          const fat = it.b && !rec.bold;
          out.push(it.hide ? '3 Tr' : fat ? `2 Tr ${n(it.size / 32)} w ${rgb(it.color)} RG` : '0 Tr', `/${f.name} ${n(it.size)} Tf`);
          cur = rec; cur.f = f;
        }
        const g = this.glyph(this.fonts.get(rec.key), cp);
        hex += g.hex;
        cursor += g.w / K + it.ls;
      }
    }
    endHex(); flush();
    const a = this.alpha(p, it.a);
    o.push(`${a ? 'q ' + a : ''}BT ${rgb(it.color)} rg ${it.ls ? n(it.ls) + ' Tc ' : '0 Tc '}${out.join(' ')} ET${a ? ' Q' : ''}`);
  }

  /** Letters our fonts cannot write: draw them with the device's own fonts, then lay hidden text on top. */
  async _b(p, it, scale) {
    if (!it.hide) {
      const dpi = Math.max(200, PRESETS[this.quality].dpi), k = Math.min(8, dpi / 72 * scale), pad = Math.ceil(it.size * 0.25);
      const key = ['b', it.s, it.font, it.size, it.color, k.toFixed(2)].join('|');
      if (!this.pics.has(key)) {
        const c = canvas((it.w + pad * 2) * k, (it.h + pad * 2) * k), g = c.getContext('2d', { willReadFrequently: true });
        g.scale(k, k);
        g.font = it.font + it.size + 'px ' + it.fam;
        g.fillStyle = it.color; g.direction = it.rtl ? 'rtl' : 'ltr'; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
        g.fillText(it.s, pad, pad + it.h * it.up);
        this.pics.set(key, this.picture(await encodeCanvas(c, { jpeg: 0.8, lossless: 3 })));
      }
      this.put(p, this.pics.get(key), it.x - pad, it.y - pad, it.w + pad * 2, it.h + pad * 2, it.a);
    }
    const H = this.hidden ||= { chars: new Map(), ref: this.doc.context.nextRef() };
    let hex = '', c = 0;
    for (const ch of it.s) { if (!H.chars.has(ch)) H.chars.set(ch, H.chars.size + 1); hex += H.chars.get(ch).toString(16).padStart(4, '0'); c++; }
    p.res.Font.FH = H.ref;
    p.ops.push(`q BT 3 Tr /FH ${n(it.size)} Tf ${n(it.w / (c * it.size * 0.5) * 100)} Tz 1 0 0 -1 ${n(it.x)} ${n(it.y + it.h * it.up)} Tm <${hex}> Tj ET Q`);
  }

  async _i(p, it, scale) {
    const blob = await toBlob(it.url);
    let { x, y, w, h } = it;
    const s = scale * (it.sc || 1);
    if (it.fit) { const { bitmapOf } = await import('./images.js'); const b = await bitmapOf(blob), r = Math.min(w / b.width, h / b.height); x += (w - b.width * r) / 2; y += (h - b.height * r) / 2; w = b.width * r; h = b.height * r; }
    const key = ['i', it.url, Math.ceil(w * s / 8), Math.ceil(h * s / 8), it.crop].join('|');
    if (!this.pics.has(key)) this.pics.set(key, this.picture(await encodePicture(blob, w * s / 72, h * s / 72, it.crop, this.quality)));
    await breathe(this.signal);
    this.put(p, this.pics.get(key), x, y, w, h, it.a);
  }
  async _s(p, it, scale) {
    const copy = it.el.cloneNode(true);
    copy.setAttribute('width', it.w); copy.setAttribute('height', it.h); copy.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
    const blob = new Blob([new XMLSerializer().serializeToString(copy)], { type: 'image/svg+xml' });
    const u = URL.createObjectURL(blob), im = new Image();
    im.src = u; await im.decode();
    const k = Math.min(PRESETS[this.quality].dpi / 72 * scale, Math.sqrt(16e6 / (it.w * it.h)));
    const c = canvas(it.w * k, it.h * k);
    c.getContext('2d', { willReadFrequently: true }).drawImage(im, 0, 0, c.width, c.height);
    URL.revokeObjectURL(u);
    this.put(p, this.picture(await encodeCanvas(c, PRESETS[this.quality])), it.x, it.y, it.w, it.h, it.a);
  }

  picture(e) {
    const cx = this.doc.context, { PDFRawStream, PDFHexString } = this.L;
    const base = { Type: 'XObject', Subtype: 'Image', Width: e.w, Height: e.h, BitsPerComponent: 8 };
    const raw = (d, data) => cx.register(PDFRawStream.of(cx.obj({ ...d, Length: data.length }), data));
    const hexOf = b => PDFHexString.of([...b].map(v => v.toString(16).padStart(2, '0')).join(''));
    if (e.mask) base.SMask = raw({ ...base, ColorSpace: 'DeviceGray', Filter: 'FlateDecode', DecodeParms: { Predictor: 15, Colors: 1, BitsPerComponent: 8, Columns: e.w } }, e.mask);
    let ref;
    if (e.jpeg) ref = raw({ ...base, ColorSpace: e.gray ? 'DeviceGray' : 'DeviceRGB', Filter: 'DCTDecode' }, e.jpeg);
    else if (e.palette) ref = raw({ ...base, ColorSpace: ['Indexed', 'DeviceRGB', e.palette.length / 3 - 1, hexOf(e.palette)], Filter: 'FlateDecode' }, e.flate);
    else ref = raw({ ...base, ColorSpace: 'DeviceRGB', Filter: 'FlateDecode', DecodeParms: { Predictor: 15, Colors: 3, BitsPerComponent: 8, Columns: e.w } }, e.flate);
    this.count = (this.count || 0) + 1;
    return { name: 'I' + this.count, ref };
  }
  put(p, pic, x, y, w, h, a = 1) {
    p.res.XObject[pic.name] = pic.ref;
    p.ops.push(`q ${this.alpha(p, a)}${n(w)} 0 0 ${n(-h)} ${n(x)} ${n(y + h)} cm /${pic.name} Do Q`);
  }

  async finish() {
    const cx = this.doc.context;
    if (this.hidden) {
      const u16 = s => [...Array(s.length)].map((_, i) => s.charCodeAt(i).toString(16).padStart(4, '0')).join('');
      const all = [...this.hidden.chars], parts = [];
      for (let i = 0; i < all.length; i += 100) { const b = all.slice(i, i + 100); parts.push(`${b.length} beginbfchar\n${b.map(([c, id]) => `<${id.toString(16).padStart(4, '0')}> <${u16(c)}>`).join('\n')}\nendbfchar`); }
      const cmap = cx.register(cx.flateStream(`/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def /CMapName /Hidden def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n${parts.join('\n')}\nendcmap CMapName currentdict /CMap defineresource pop end end`));
      const { PDFString } = this.L;
      const desc = cx.register(cx.obj({ Type: 'FontDescriptor', FontName: 'HiddenText', Flags: 4, FontBBox: [0, -200, 500, 800], ItalicAngle: 0, Ascent: 800, Descent: -200, CapHeight: 700, StemV: 80 }));
      const kid = cx.register(cx.obj({ Type: 'Font', Subtype: 'CIDFontType2', BaseFont: 'HiddenText', CIDSystemInfo: { Registry: PDFString.of('Adobe'), Ordering: PDFString.of('Identity'), Supplement: 0 }, FontDescriptor: desc, DW: 500, CIDToGIDMap: 'Identity' }));
      cx.assign(this.hidden.ref, cx.obj({ Type: 'Font', Subtype: 'Type0', BaseFont: 'HiddenText', Encoding: 'Identity-H', DescendantFonts: [kid], ToUnicode: cmap }));
    }
    await breathe(this.signal, true);
    return this.doc.save({ addDefaultPage: false, updateFieldAppearances: false, objectsPerTick: 200 });
  }
}
const n6 = v => String(+v.toFixed(6)).replace(/^(-?\d)\.?\d*e-\d+$/, '0');
const decodeSafe = u => { try { return decodeURI(u); } catch { return u; } };
function corners(m, a, b, c, d) { const q = (x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]; return [q(a, b), q(c, b), q(c, d), q(a, d)]; }
const path = d => d.map(s => s[0] === 'Z' ? 'h' : s.slice(1).map(n).join(' ') + (s[0] === 'M' ? ' m' : s[0] === 'L' ? ' l' : ' c')).join(' ');
