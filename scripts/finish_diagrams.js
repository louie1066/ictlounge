/* Finish for the still diagrams of the Logic Gates and Flowcharts courses: light and shade (js/art-finish.js), soft shadows, and arrow heads
   that have the colour of their line and fit its length. The scripts that draw the diagrams call this at the end, so there is no need to run it by hand:
     node scripts/finish_diagrams.js FILE.svg ...
   A finished file is left alone. finish(svg) is also used by the JavaScript diagram scripts. */
"use strict";
const fs = require("fs"), A = require("../js/art-finish.js"), INK = "#1e293b", DONE = "<!-- finished -->", BADGE = ["#15803d", "#475569", "#1d4ed8", "#6d28d9", "#b45309", "#b91c1c", "#7e22ce", "#a16207", "#be123c", "#0f766e"];
const attr = (tag, name) => (new RegExp(" " + name + '="([^"]*)"').exec(tag) || [])[1];

// The length of the last (or first) straight part of a line, so that a head never covers the whole of it
function ends(d) {
  let x = 0, y = 0; const parts = [];
  for (const m of d.matchAll(/([MLHVQCAZ])([^A-Za-z]*)/gi)) {
    const n = (m[2].match(/-?\d*\.?\d+/g) || []).map(Number), c = m[1].toUpperCase(), rel = c !== m[1], from = [x, y];
    if (c === "H") { x = n[0] + (rel ? x : 0); } else if (c === "V") { y = n[0] + (rel ? y : 0); } else if (n.length > 1) { x = n[n.length - 2] + (rel ? x : 0); y = n[n.length - 1] + (rel ? y : 0); }
    if (c !== "M" && c !== "Z") { parts.push(Math.hypot(x - from[0], y - from[1])); }
  }
  return parts.length ? [parts[0], parts[parts.length - 1]] : [99, 99];
}

function arrows(svg) {
  const made = {};
  svg = svg.replace(/<path [^>]*marker-(?:end|start)="url\(#a[^"]*"[^>]*>/g, (tag) => {
    const w = +attr(tag, "stroke-width") || 1, colour = attr(tag, "stroke"), long = ends(attr(tag, "d"));
    return tag.replace(/marker-(end|start)="url\(#a[^"]*"/g, (all, side) => {
      const size = Math.round(Math.min(8 + 2.6 * w, w + 0.7 * long[side === "end" ? 1 : 0]) * 10) / 10, id = "h" + colour.slice(1) + "-" + String(size).replace(".", "_") + "-" + w;
      made[id] = `<marker id="${id}" viewBox="0 0 10 10" refX="${(10 - 10 * w / size).toFixed(2)}" refY="5" markerWidth="${size}" markerHeight="${size}" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M.6 .6L9.6 5L.6 9.4z" fill="${colour}" stroke="${colour}" stroke-width=".8" stroke-linejoin="round"/></marker>`;
      return `marker-${side}="url(#${id})"`;
    });
  });
  return svg.replace(/<marker id="a[^"]*".*?<\/marker>/gs, "").replace(/<defs>\s*<\/defs>/, "").replace(/(<svg[^>]*>(?:\s*<title>[^<]*<\/title>)?)/, (all) => all + (Object.keys(made).length ? "<defs>" + Object.values(made).join("") + "</defs>" : ""));
}

function finish(svg, name) {
  if (svg.includes(DONE)) { return svg; }
  let shadow = false;
  const id = "f" + (name || "").replace(/[^a-z0-9]/gi, "").slice(-14), top = /^[\s\S]*?<svg[^>]*>(?:\s*<title>[^<]*<\/title>)?/.exec(svg)[0];
  let body = arrows(svg).slice(top.length).replace(/<\/svg>\s*$/, ""), keep = [];
  // White shapes keep their black outline: gates look as they do in an exam paper
  body = body.replace(/<(rect|circle|path|ellipse|polygon) [^>]*fill="#(?:ffffff|fff|f8fafc)"[^>]*>/g, (tag) => { keep.push(tag); return `<keep n="${keep.length - 1}"/>`; });
  body = A.finish(body, { id, paint(tag, kind, fill, size) {
    const w = +attr(tag, "width"), h = +attr(tag, "height"), pale = A.light(fill) > 0.8;
    if (/fill="none"/.test(tag)) { return false; }
    if (kind === "rect" && !attr(tag, "rx")) { return attr(tag, "data-solid") !== undefined ? null : false; }      // a cell of a table stays flat
    if (kind === "rect" && pale && attr(tag, "data-solid") === undefined) { return "card"; }
    if (kind === "circle" && BADGE.includes(fill)) { return "badge"; }      // a number stands on it, so it stays quiet
    if ((kind === "path" || kind === "polygon") && pale && size > 18) { return "card"; }
    return null;
  } });
  body = body.replace(/<keep n="(\d+)"\/>/g, (all, n) => keep[+n]);
  // A soft shadow under cards and flowchart symbols
  body = body.replace(/<(rect|path|polygon) [^>]*>/g, (tag, kind) => {
    const stroke = attr(tag, "stroke"), fill = attr(tag, "fill"), card = kind === "rect" && +attr(tag, "rx") >= 5 && +attr(tag, "width") > 60 && +attr(tag, "height") > 24;
    if (!stroke || !fill || fill === "none" || attr(tag, "stroke-dasharray") || attr(tag, "opacity") || !(card || (kind !== "rect" && /card/.test(fill)))) { return tag; }
    shadow = true;
    return tag.replace(/\/?>$/, ` filter="url(#${id}-s)"$&`);
  });
  return top + (shadow ? `<defs><filter id="${id}-s" x="-6%" y="-8%" width="112%" height="125%"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#0f172a" flood-opacity=".2"/></filter></defs>` : "") + body + DONE + "</svg>\n";
}

module.exports = { finish };
if (require.main === module) { process.argv.slice(2).forEach((f) => fs.writeFileSync(f, finish(fs.readFileSync(f, "utf8"), f.split("/").pop().replace(".svg", "")))); }
