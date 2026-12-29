// Picture compression. Pictures are only ever made smaller, never larger.
import { assets, UserError } from './util.js';

export const PRESETS = {
  small: { dpi: 96, jpeg: 0.6, lossless: 1.0 },
  balanced: { dpi: 150, jpeg: 0.78, lossless: 1.25 },
  high: { dpi: 300, jpeg: 0.94, lossless: 3 },
};
const MAX_PIXELS = 16e6; // iPhones refuse canvases much larger than this

export async function deflate(bytes) {
  const st = new Blob([bytes]).stream().pipeThrough(new CompressionStream('deflate'));
  return new Uint8Array(await new Response(st).arrayBuffer());
}
export function canvas(w, h) {
  const c = document.createElement('canvas');
  c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h));
  return c;
}

/** Read a JPEG's own header: size, colour channels, and whether the camera turned it. */
function jpegInfo(b) {
  if (b[0] !== 0xFF || b[1] !== 0xD8) return null;
  let i = 2, turned = false;
  while (i < b.length - 9) {
    if (b[i] !== 0xFF) { i++; continue; }
    const m = b[i + 1], len = (b[i + 2] << 8) | b[i + 3];
    if (m === 0xFF) { i++; continue; }
    if (m === 0xE1 && b[i + 4] === 0x45 && b[i + 5] === 0x78) {
      const le = b[i + 10] === 0x49, o = i + 10;
      const u16 = p => le ? b[p] | b[p + 1] << 8 : b[p] << 8 | b[p + 1];
      const u32 = p => le ? (b[p] | b[p + 1] << 8 | b[p + 2] << 16 | b[p + 3] << 24) >>> 0 : (b[p] << 24 | b[p + 1] << 16 | b[p + 2] << 8 | b[p + 3]) >>> 0;
      const d = o + u32(o + 4), n = u16(d);
      for (let k = 0; k < n && k < 100; k++) if (u16(d + 2 + k * 12) === 0x112) turned = u16(d + 2 + k * 12 + 8) > 1;
    }
    if (m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC)
      return { bits: b[i + 4], h: b[i + 5] << 8 | b[i + 6], w: b[i + 7] << 8 | b[i + 8], n: b[i + 9], turned };
    if (m === 0xDA) break;
    i += 2 + len;
  }
  return null;
}

const bitmaps = new Map();
export function forgetBitmaps() { for (const b of bitmaps.values()) b.then?.(x => x.close?.(), () => {}); bitmaps.clear(); }
export async function toBlob(url) {
  return assets.get(url) || (await fetch(url)).blob();
}
export function bitmapOf(blob) {
  if (!bitmaps.has(blob)) {
    if (bitmaps.size > 6) { const [k, v] = bitmaps.entries().next().value; v.then(x => x.close?.(), () => {}); bitmaps.delete(k); }
    bitmaps.set(blob, (async () => {
      try { return await createImageBitmap(blob); } catch {
        // SVG and a few other types only load through an <img>.
        const u = URL.createObjectURL(blob), im = new Image();
        im.src = u;
        try { await im.decode(); return im; } catch { throw new UserError('This picture could not be opened. It may be damaged or not really a picture.'); }
        finally { setTimeout(() => URL.revokeObjectURL(u), 1000); }
      }
    })());
  }
  return bitmaps.get(blob);
}

/**
 * Prepare one picture for the PDF.
 * wIn/hIn: printed size in inches. crop: [left, top, right, bottom] as shares of the picture.
 */
export async function encodePicture(blob, wIn, hIn, crop, quality) {
  const Q = PRESETS[quality];
  const bmp = await bitmapOf(blob);
  const W = bmp.width || bmp.naturalWidth, H = bmp.height || bmp.naturalHeight;
  const [cl, ct, cr, cb] = crop || [0, 0, 0, 0];
  const sw = Math.max(1, W * (1 - cl - cr)), sh = Math.max(1, H * (1 - ct - cb));
  let k = Math.min(1, Math.max(wIn * Q.dpi / sw, hIn * Q.dpi / sh));
  k = Math.min(k, Math.sqrt(MAX_PIXELS / (sw * sh)));
  if (k > 0.95) k = Math.min(1, Math.sqrt(MAX_PIXELS / (sw * sh)));
  const bytes = new Uint8Array(await blob.arrayBuffer());
  const info = jpegInfo(bytes);
  const direct = info && !info.turned && info.bits === 8 && (info.n === 1 || info.n === 3) && !crop
    ? { w: info.w, h: info.h, jpeg: bytes, gray: info.n === 1 } : null;
  if (direct && quality === 'high' && k === 1) return direct;
  const c = canvas(sw * k, sh * k), g = c.getContext('2d', { willReadFrequently: true });
  g.imageSmoothingQuality = 'high';
  g.drawImage(bmp, W * cl, H * ct, sw, sh, 0, 0, c.width, c.height);
  const out = await encodeCanvas(c, Q, !!info);
  c.width = c.height = 0;
  // Keep the original if squeezing it again would not make it smaller.
  if (direct && direct.jpeg.length <= size(out)) return direct;
  return out;
}
const size = o => (o.jpeg || o.flate).length + (o.mask?.length || 0);

/** Choose the smaller of JPEG (good for photos) and lossless (good for screenshots and logos). */
export async function encodeCanvas(c, Q, isPhoto) {
  const w = c.width, h = c.height, g = c.getContext('2d', { willReadFrequently: true });
  const px = g.getImageData(0, 0, w, h).data;
  let alpha = false;
  if (!isPhoto) for (let i = 3; i < px.length; i += 4) if (px[i] < 255) { alpha = true; break; }
  let mask = null;
  if (alpha) {
    const a = new Uint8Array(w * h);
    for (let i = 0; i < a.length; i++) a[i] = px[i * 4 + 3];
    mask = await deflate(filterRows(a, w, h, 1));
  }
  let flat = null;
  if (!isPhoto) flat = await lossless(px, w, h);
  let jpeg = null;
  if (!(flat?.palette && flat.flate.length < 4000)) {
    let jc = c;
    if (alpha) { jc = canvas(w, h); const q = jc.getContext('2d'); q.fillStyle = '#fff'; q.fillRect(0, 0, w, h); q.drawImage(c, 0, 0); }
    const b = await new Promise(r => jc.toBlob(r, 'image/jpeg', Q.jpeg));
    if (!b) throw new UserError('This picture is too large for this browser. Make it smaller and try again.');
    jpeg = new Uint8Array(await b.arrayBuffer());
  }
  if (flat && (!jpeg || flat.flate.length <= jpeg.length * Q.lossless)) return { ...flat, mask };
  return { w, h, jpeg, mask };
}

async function lossless(px, w, h) {
  const pal = new Map(), idx = new Uint8Array(w * h);
  let last = -1, li = 0, ok = true;
  for (let i = 0, p = 0; p < idx.length; i += 4, p++) {
    const v = px[i + 3] ? px[i] << 16 | px[i + 1] << 8 | px[i + 2] : 0xFFFFFF;
    if (v !== last) {
      let n = pal.get(v);
      if (n === undefined) { if (pal.size === 256) { ok = false; break; } pal.set(v, n = pal.size); }
      last = v; li = n;
    }
    idx[p] = li;
  }
  if (ok) {
    const palette = new Uint8Array(pal.size * 3);
    let i = 0;
    for (const v of pal.keys()) { palette[i++] = v >> 16; palette[i++] = v >> 8 & 255; palette[i++] = v & 255; }
    return { w, h, palette, flate: await deflate(idx) };
  }
  const rgb = new Uint8Array(w * h * 3);
  for (let i = 0, p = 0; i < px.length; i += 4) { const a = px[i + 3]; rgb[p++] = a ? px[i] : 255; rgb[p++] = a ? px[i + 1] : 255; rgb[p++] = a ? px[i + 2] : 255; }
  return { w, h, flate: await deflate(filterRows(rgb, w, h, 3)), predict: 3 };
}
/** PNG row filters: store differences between neighbours, which squeeze much better. */
function filterRows(b, w, h, n) {
  const row = w * n, out = new Uint8Array((row + 1) * h);
  for (let y = 0; y < h; y++) {
    const s = y * row, u = s - row, o = y * (row + 1);
    let a1 = 0, a2 = 0;
    for (let x = 0; x < row; x += 3) {
      const v = b[s + x], l = x >= n ? b[s + x - n] : 0, t = y ? b[u + x] : 0;
      let d = v - l & 255; a1 += d > 127 ? 256 - d : d;
      d = v - t & 255; a2 += d > 127 ? 256 - d : d;
    }
    if (a1 <= a2) { out[o] = 1; for (let x = 0; x < row; x++) out[o + 1 + x] = b[s + x] - (x >= n ? b[s + x - n] : 0); }
    else { out[o] = 2; for (let x = 0; x < row; x++) out[o + 1 + x] = b[s + x] - (y ? b[u + x] : 0); }
  }
  return out;
}
