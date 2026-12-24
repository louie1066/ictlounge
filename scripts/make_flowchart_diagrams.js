/* Draws the labelled pictures of the Flowcharts courses into images/flowchart-course/ (640 x 480, words 18px or bigger). Run: node scripts/make_flowchart_diagrams.js
   The symbols come from js/flowchart-core.js and the small scenes from js/flowchart-scenes.js, so shapes and colours always match the lessons.
   Give every changed picture a new file name (browsers keep the old one), and check the alt text in scripts/make_flowchart_section1.py. */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js"), S = require("../js/flowchart-scenes.js"), C = require("../js/flowchart-course.js");
const OUT = path.join(__dirname, "..", "images", "flowchart-course"), INK = "#1e293b", ARROW = "#1f2937";
const COLOURS = { terminator: ["#dcfce7", "#15803d"], io: ["#dbeafe", "#1d4ed8"], process: ["#fef9c3", "#a16207"], decision: ["#f3e8ff", "#7e22ce"] };      // as COLOURS in js/flowchart-core.js

const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;");
const text = (x, y, t, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 20}" font-weight="${o.bold ? 700 : 400}" text-anchor="${o.at || "start"}" fill="${o.fill || INK}">${esc(t)}</text>`;
const lines = (x, y, list, o = {}) => list.map((t, k) => text(x, y + k * (o.gap || 25), t, Object.assign({}, o, { bold: o.bold && !k }))).join("");
// A symbol with its top centre at x, y, drawn k times as big as on the board
function symbol(type, words, x, y, k) {
  const s = { type, text: words }, z = F.size(s), c = COLOURS[type];
  return `<g transform="translate(${x} ${y}) scale(${k})"><path d="${F.outline(s)[0]}" fill="${c[0]}" stroke="${c[1]}" stroke-width="${3 / k}" stroke-linejoin="round"/>` +
    z.lines.map((t, i) => `<text x="0" y="${F.textY(z, i)}" text-anchor="middle" fill="#111827" font-family="Consolas, Menlo, 'DejaVu Sans Mono', monospace" font-size="13">${esc(t)}</text>`).join("") + "</g>";
}
const high = (type, words, k) => F.size({ type, text: words }).h * k;
const arrow = (x, y1, y2) => `<path d="M${x} ${y1}V${y2 - 12}" stroke="${ARROW}" stroke-width="4" fill="none"/><path d="M${x} ${y2}l-9 -16h18z" fill="${ARROW}"/>`;
const label = (x1, y1, x2, y2) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5" fill="none"/><circle cx="${x2}" cy="${y2}" r="4" fill="#64748b"/>`;
function save(name, body) {
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, name + ".svg"), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" width="640" height="480" font-family="Arial, Helvetica, sans-serif"><rect width="640" height="480" rx="10" fill="#ffffff"/>${body}</svg>\n`);
}
// A live picture as it looks at the end of a flowchart
function scene(name, code, x, y, wide) {
  const chart = F.fromPseudocode(code), list = C.frames(chart, {}), s = S.SCENES[name], g = s.see(S.fromFrames(chart, list, list.length - 1));
  let art = s.art.replace(/<g data-slot="(\w+)"><\/g>/g, (m, k) => g.slots[k] || "");
  const flags = (rule) => rule.split(" ").every((f) => (f[0] === "!" ? !g.flags[f.slice(1)] : g.flags[f]));
  art = art.replace(/<g data-when="([^"]+)">/g, (m, rule) => (flags(rule) ? "<g>" : '<g display="none">'));
  return `<svg x="${x}" y="${y}" width="${wide}" height="${wide * 140 / 320}" viewBox="0 0 320 140">${art}</svg><rect x="${x}" y="${y}" width="${wide}" height="${wide * 140 / 320}" rx="6" fill="none" stroke="${INK}" stroke-width="3"/>`;
}

// Lesson 1
save("two-orders", scene("shoes", "Put on your socks\nPut on your shoes", 24, 24, 380) + scene("shoes", "Put on your shoes\nPut on your socks", 24, 262, 380) +
  lines(424, 74, ["Right order", "1. Socks", "2. Shoes"], { bold: true, size: 24, gap: 34, fill: "#166534" }) + lines(424, 312, ["Wrong order", "1. Shoes", "2. Socks"], { bold: true, size: 24, gap: 34, fill: "#b91c1c" }));
{
  const k = 1.75, x = 170, t = high("terminator", "START", k), p = high("process", "Eat the apple", k), y1 = 24, y2 = y1 + t + 66, y3 = y2 + p + 66;
  save("flowchart-parts", symbol("terminator", "START", x, y1, k) + arrow(x, y1 + t, y2) + symbol("process", "Eat the apple", x, y2, k) + arrow(x, y2 + p, y3) + symbol("terminator", "STOP", x, y3, k) +
    [[y1 + t / 2, 270, ["START", "The flowchart begins here."]], [y1 + t + 28, 176, ["Arrow", "It points to the next step."]], [y2 + p / 2, 294, ["Box", "One step to do."]], [y3 + t / 2, 270, ["STOP", "The flowchart ends here."]]]
      .map(([y, from, words]) => label(362, y, from, y) + lines(372, y - 4, words, { bold: true, size: 20 })).join(""));
}
{
  const k = 2.1, h = high("terminator", "START", k), x = 320;
  save("terminator-symbol", symbol("terminator", "START", x, 92, k) + arrow(x, 92 + h, 92 + h + 62) + `<path d="M${x} 300v24" stroke="${ARROW}" stroke-width="4"/>` + arrow(x, 300, 346) + symbol("terminator", "STOP", x, 346, k) +
    lines(24, 40, ["The ends are round"], { bold: true }) + label(116, 50, 206, 118) + lines(420, 40, ["The word goes inside"], { bold: true }) + label(500, 50, 350, 114) +
    lines(386, 214, ["START: one arrow goes out."], { size: 19 }) + label(380, 208, 330, 204) + lines(386, 322, ["STOP: an arrow goes in."], { size: 19 }) + label(380, 316, 330, 316) + lines(320, 464, ["No arrow leaves STOP."], { at: "middle", size: 19 }));
}
console.log("Pictures drawn in images/flowchart-course/");
