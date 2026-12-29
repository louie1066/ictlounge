// The hidden place where documents are laid out before they are copied to the PDF.
import { h } from './util.js';

const CSS = `
:host{all:initial}
.page{position:absolute;left:0;top:0;color:#000;background:none;font:15px/normal PLiberationSans,Arial,sans-serif;
 text-rendering:geometricPrecision;font-kerning:none;font-variant-ligatures:none;font-optical-sizing:none;
 -webkit-text-size-adjust:none;text-size-adjust:none;hyphens:manual;letter-spacing:normal;text-align:left;
 overflow-wrap:break-word;display:flow-root;box-sizing:border-box}
.page,.page *{font-kerning:none!important;font-variant-ligatures:none!important;box-sizing:border-box}
.page svg{overflow:visible;display:block}
.page img{display:inline-block}
.page table{border-spacing:0}
`;
let host, root;
export function stage(width, extraCss) {
  if (!host) {
    host = h('div', { 'aria-hidden': 'true', id: 'conversion-stage', style: { position: 'absolute', left: '-30000px', top: '0', width: '0', height: '0', overflow: 'visible', visibility: 'visible' } });
    host.inert = true;
    root = host.attachShadow({ mode: 'open' });
    document.body.append(host);
  }
  root.replaceChildren(h('style', null, CSS + (extraCss || '')));
  return newBox(width);
}
/** Another independent sheet on the same stage (headers, notes, ...). */
export function newBox(width) {
  const box = h('div', { class: 'page', style: { width: width + 'px' } });
  root.append(box);
  return box;
}
export function clearStage() { root?.replaceChildren(); }

/** Wait until every picture in the box is decoded. Returns those that failed. */
export async function imagesReady(box) {
  const bad = [];
  await Promise.all([...box.querySelectorAll('img')].map(async i => {
    try { await i.decode(); } catch { if (!i.naturalWidth) bad.push(i); }
  }));
  return bad;
}
