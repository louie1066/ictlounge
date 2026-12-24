/* Draws the labelled pictures of the Flowcharts courses into images/flowchart-course/ (640 wide, words 26px or bigger). Run: node scripts/make_flowchart_diagrams.js
   The symbols come from js/flowchart-core.js and the teddy and the present from js/flowchart-scenes.js, so shapes and colours always match the lessons.
   Give every changed picture a new file name (browsers keep the old one), and check the alt text in scripts/make_flowchart_section1.py. */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js"), S = require("../js/flowchart-scenes.js");
const OUT = path.join(__dirname, "..", "images", "flowchart-course"), INK = "#1e293b", ARROW = "#1f2937";
const COLOURS = { terminator: ["#dcfce7", "#15803d"], io: ["#dbeafe", "#1d4ed8"], process: ["#fef9c3", "#a16207"], decision: ["#f3e8ff", "#7e22ce"] };      // as COLOURS in js/flowchart-core.js

const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;");
const text = (x, y, t, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 20}" font-weight="${o.bold ? 700 : 400}" text-anchor="${o.at || "start"}" fill="${o.fill || INK}">${esc(t)}</text>`;
// A symbol with its top centre at x, y, drawn k times as big as on the board
function symbol(type, words, x, y, k) {
  const s = { type, text: words }, z = F.size(s), c = COLOURS[type];
  return `<g transform="translate(${x} ${y}) scale(${k})"><path d="${F.outline(s)[0]}" fill="${c[0]}" stroke="${c[1]}" stroke-width="${3 / k}" stroke-linejoin="round"/>` +
    z.lines.map((t, i) => `<text x="0" y="${F.textY(z, i)}" text-anchor="middle" fill="#111827" font-family="Consolas, Menlo, 'DejaVu Sans Mono', monospace" font-size="13">${esc(t)}</text>`).join("") + "</g>";
}
const high = (type, words, k) => F.size({ type, text: words }).h * k;
const arrow = (x, y1, y2) => `<path d="M${x} ${y1}V${y2 - 12}" stroke="${ARROW}" stroke-width="4" fill="none"/><path d="M${x} ${y2}l-9 -16h18z" fill="${ARROW}"/>`;
const label = (x1, y1, x2, y2) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5" fill="none"/><circle cx="${x2}" cy="${y2}" r="4" fill="#64748b"/>`;
function save(name, body, tall = 480) {
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, name + ".svg"), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${tall}" width="640" height="${tall}" font-family="Arial, Helvetica, sans-serif"><rect width="640" height="${tall}" rx="10" fill="#ffffff"/>${body}</svg>\n`);
}
const at = (x, y, k, art) => `<g transform="translate(${x} ${y}) scale(${k})">${art}</g>`;

// Lesson 1. A phone shows these at about half size, so the words are 26 or bigger, and there are only a few
{
  const { teddy, present } = S.ART, X = 84, RED = "#dc2626";
  const rows = [["Put the toy", "in the box", at(X, 0, 1.45, present({})) + at(X + 44, -34, 1.3, teddy()) + at(X, 0, 1.45, `<rect x="0" y="34" width="100" height="50" fill="#d6a56b" stroke="${INK}" stroke-width="2"/>`) + `<path d="M${X + 170} -26v52" stroke="${RED}" stroke-width="7"/><path d="M${X + 170} 46l-15 -22h30z" fill="${RED}"/>`],
    ["Close", "the lid", at(X, 0, 1.45, present({ toy: true, lid: true }))],
    ["Wrap", "the box", at(X, 0, 1.45, present({ toy: true, lid: true, wrap: true }))],
    ["Tie", "the ribbon", at(X, 0, 1.45, present({ toy: true, lid: true, wrap: true, bow: true }))]];
  const H = 184, GAP = 38;
  save("present-steps", rows.map(([one, two, art], k) => {
    const y = 12 + k * (H + GAP);
    return `<rect x="12" y="${y}" width="616" height="${H}" rx="14" fill="#f8fafc" stroke="#94a3b8" stroke-width="3"/><g transform="translate(0 ${y + 44})">${art}</g>` +
      `<circle cx="352" cy="${y + H / 2}" r="32" fill="#1d4ed8"/>` + text(352, y + H / 2 + 13, k + 1, { size: 38, bold: true, at: "middle", fill: "#ffffff" }) + text(402, y + H / 2 - 6, one, { size: 37, bold: true }) + text(402, y + H / 2 + 36, two, { size: 37, bold: true }) +
      (k < 3 ? `<path d="M320 ${y + H + 3}v16" stroke="${ARROW}" stroke-width="8"/><path d="M320 ${y + H + GAP - 1}l-18 -20h36z" fill="${ARROW}"/>` : "");
  }).join(""), 12 * 2 + 4 * H + 3 * GAP);
}
{
  const k = 2.1, x = 170, t = high("terminator", "START", k), p = high("process", "Close the lid", k), y1 = 16, y2 = y1 + t + 84, y3 = y2 + p + 84;
  save("flowchart-parts", symbol("terminator", "START", x, y1, k) + arrow(x, y1 + t, y2) + symbol("process", "Close the lid", x, y2, k) + arrow(x, y2 + p, y3) + symbol("terminator", "STOP", x, y3, k) +
    [[y1 + t / 2, 296, "Begin here"], [y1 + t + 40, 180, "Go to the next step"], [y2 + p / 2, 320, "Do this step"], [y3 + t / 2, 296, "The job is finished"]]
      .map(([y, from, words]) => label(362, y, from, y) + text(372, y + 9, words, { size: 27, bold: true })).join(""));
}
{
  const k = 2.5, x = 175, h = high("terminator", "START", k), y1 = 14, y2 = 466 - h;
  save("terminator-symbol", symbol("terminator", "START", x, y1, k) + arrow(x, y1 + h, y1 + h + 78) + arrow(x, y2 - 78, y2) + symbol("terminator", "STOP", x, y2, k) +
    [[y1 + h / 2, 322, "Round ends"], [y1 + h + 34, 184, "An arrow goes out"], [y2 - 44, 184, "An arrow goes in"], [y2 + h / 2, 322, "No arrow goes out"]]
      .map(([y, from, words]) => label(362, y, from, y) + text(372, y + 9, words, { size: 28, bold: true })).join(""));
}
console.log("Pictures drawn in images/flowchart-course/");
