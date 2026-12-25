/* Draws the labelled pictures of Flowcharts Advanced into images/flowchart-course-2/ (640 wide, words 24px or bigger). Run: node scripts/make_flowchart2_diagrams.js
   The symbols come from js/flowchart-core.js, so shapes and colours match the lessons. Give every changed picture a new file name once it is live (browsers keep the old one),
   and check the alt text in scripts/make_flowchart2_section1.py. */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js");
const OUT = path.join(__dirname, "..", "images", "flowchart-course-2"), INK = "#1e293b", ARROW = "#1f2937", ORANGE = "#c2410c", GREEN = "#15803d", RED = "#b91c1c", MONO = "Consolas, Menlo, 'DejaVu Sans Mono', monospace";
const COLOURS = { terminator: ["#dcfce7", "#15803d"], io: ["#dbeafe", "#1d4ed8"], process: ["#fef9c3", "#a16207"], decision: ["#f3e8ff", "#7e22ce"], subroutine: ["#ccfbf1", "#0f766e"] };      // as COLOURS in js/flowchart-core.js

const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;");
const text = (x, y, t, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 27}" font-weight="${o.plain ? 400 : 700}" text-anchor="${o.at || "start"}" fill="${o.fill || INK}"${o.mono ? ` font-family="${MONO}" xml:space="preserve"` : ""}>${esc(t)}</text>`;
const mid = (x, y, t, o) => text(x, y, t, { at: "middle", ...o });
const rect = (x, y, w, h, c, o = {}) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.rx === undefined ? 6 : o.rx}" fill="${c[0]}" stroke="${c[1]}" stroke-width="${o.sw || 3}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ""}/>`;
const wire = (d, c = ARROW, w = 4, dash) => `<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linejoin="round"${dash ? ` stroke-dasharray="${dash}"` : ""}/>`;
const tip = (x, y, dir, c = ARROW) => `<path d="M${x} ${y}${{ down: "l-9 -16h18z", up: "l-9 16h18z", right: "l-16 -9v18z", left: "l16 -9v18z" }[dir]}" fill="${c}"/>`;
const down = (x, y1, y2, c) => wire(`M${x} ${y1}V${y2 - 12}`, c) + tip(x, y2, "down", c);
const across = (x1, x2, y, c) => wire(`M${x1} ${y}H${x2 - 12}`, c) + tip(x2, y, "right", c);
const tick = (x, y) => `<circle cx="${x}" cy="${y}" r="15" fill="${GREEN}"/><path d="M${x - 7} ${y + 1}l5 6l9 -11" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`;
const cross = (x, y) => `<circle cx="${x}" cy="${y}" r="15" fill="${RED}"/><path d="M${x - 6} ${y - 6}l12 12m0 -12l-12 12" stroke="#fff" stroke-width="4" stroke-linecap="round"/>`;
// A symbol with its top centre at x, y, drawn k times as big as on the board
function symbol(type, words, x, y, k) {
  const s = { type, text: words }, z = F.size(s), c = COLOURS[type];
  return `<g transform="translate(${x} ${y}) scale(${k})">` + F.outline(s).filter(Boolean).map((d, i) => `<path d="${d}" fill="${i ? "none" : c[0]}" stroke="${c[1]}" stroke-width="${3 / k}" stroke-linejoin="round"/>`).join("") +
    z.lines.map((t, i) => `<text x="0" y="${F.textY(z, i)}" text-anchor="middle" fill="#111827" font-family="${MONO}" font-size="13">${esc(t)}</text>`).join("") + "</g>";
}
const high = (type, words, k) => F.size({ type, text: words }).h * k, wide = (type, words, k) => F.size({ type, text: words }).w * k;
function save(name, body, tall = 480) {
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, name + ".svg"), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${tall}" width="640" height="${tall}" font-family="Arial, Helvetica, sans-serif"><rect width="640" height="${tall}" rx="10" fill="#ffffff"/>${body}</svg>\n`);
}

// Lesson 1: the life cycle, abstraction, iterative testing
{
  const rows = [["1", "Analysis", "Find out what is needed", COLOURS.io], ["2", "Design", "Plan it", COLOURS.decision], ["3", "Coding", "Write it", COLOURS.process], ["4", "Testing", "Check it", COLOURS.terminator]], H = 108, G = 44, top = 16;
  save("life-cycle", rows.map(([n, a, b, c], k) => {
    const y = top + k * (H + G);
    return rect(24, y, 410, H, c, { rx: 12 }) + `<circle cx="76" cy="${y + H / 2}" r="30" fill="${c[1]}"/>` + mid(76, y + H / 2 + 12, n, { size: 34, fill: "#ffffff" }) + text(122, y + 46, a, { size: 33 }) + text(122, y + 82, b, { size: 26, plain: true }) + (k < 3 ? down(229, y + H, y + H + G) : "");
  }).join("") + wire(`M434 ${top + 3 * (H + G) + H / 2}H486V${top + H / 2}H450`, ORANGE, 5) + [0, 1, 2].map((k) => (k ? wire(`M486 ${top + k * (H + G) + H / 2}H450`, ORANGE, 5) : "") + tip(436, top + k * (H + G) + H / 2, "left", ORANGE)).join("") +
    ["Found a", "mistake?", "Go back", "and fix it"].map((t, k) => text(500, 292 + k * 34, t, { fill: ORANGE, size: 26 })).join(""), 624);
}
{
  const list = (x, title, items, c, mark) => rect(x, 16, 292, 380, [c[0], c[1]], { rx: 12 }) + mid(x + 146, 66, title, { size: 33, fill: c[1] }) + items.map(([a, b], k) => mark(x + 34, 124 + k * 92) + text(x + 62, 122 + k * 92, a, { size: 26 }) + text(x + 62, 154 + k * 92, b, { size: 26 })).join("");
  save("abstraction", list(16, "Keep", [["The price", "of a cake"], ["How many", "cakes"], ["How much", "money"]], ["#f0fdf4", GREEN], tick) + list(332, "Leave out", [["The colour", "of the cake"], ["The name of", "the customer"], ["The", "weather"]], ["#fef2f2", RED], cross) +
    mid(320, 446, "Does it change the answer?", { size: 31 }));
}
{
  const box = (y, a, c) => rect(150, y, 280, 82, c, { rx: 10 }) + mid(290, y + 51, a, { size: 29 });
  save("iterative-testing", box(16, "Write a small part", COLOURS.process) + down(290, 98, 160) + box(160, "Test it", COLOURS.terminator) + down(290, 242, 334, RED) + text(306, 296, "Wrong", { fill: RED }) + box(334, "Fix it", COLOURS.io) +
    wire("M150 375H70V201H134", ORANGE, 5) + tip(150, 201, "right", ORANGE) + text(16, 450, "Test it again", { fill: ORANGE, size: 28 }) + wire("M430 201H522V322", GREEN) + tip(522, 338, "down", GREEN) + text(448, 188, "Right", { fill: GREEN }) + mid(522, 372, "The next", { size: 28 }) + mid(522, 406, "small part", { size: 28 }));
}
// Lesson 2: sub-systems, and the four parts
save("sub-systems", rect(14, 14, 612, 452, ["#f8fafc", INK], { rx: 14 }) + mid(320, 62, "Shop app", { size: 36 }) + rect(38, 90, 262, 96, COLOURS.io, { rx: 10 }) + mid(169, 148, "Find an item", { size: 29 }) + rect(340, 90, 262, 96, COLOURS.process, { rx: 10 }) + mid(471, 148, "Basket", { size: 29 }) +
  rect(38, 214, 564, 228, COLOURS.subroutine, { rx: 10 }) + mid(320, 260, "Payment", { size: 31 }) + rect(62, 286, 244, 128, ["#ffffff", "#0f766e"], { rx: 8 }) + mid(184, 340, "Check", { size: 29 }) + mid(184, 376, "the card", { size: 29 }) + rect(334, 286, 244, 128, ["#ffffff", "#0f766e"], { rx: 8 }) + mid(456, 340, "Send", { size: 29 }) + mid(456, 376, "a receipt", { size: 29 }));
{
  const part = (x, title, a, c) => rect(x, 20, 184, 214, c, { rx: 10 }) + mid(x + 92, 62, title, { size: 31, fill: c[1] }) + a.map((t, k) => mid(x + 92, 112 + k * 34, t, { size: 26, plain: true })).join("");
  save("four-parts", part(10, "Input", ["Cakes", "Money paid"], COLOURS.io) + across(194, 228, 127) + part(228, "Process", ["Work out", "the cost and", "the change"], COLOURS.process) + across(412, 446, 127) + part(446, "Output", ["Show the", "change"], COLOURS.io) +
    wire("M320 250V296") + tip(320, 312, "down") + tip(320, 236, "up") + rect(170, 312, 300, 150, COLOURS.subroutine, { rx: 10 }) + mid(320, 354, "Storage", { size: 31, fill: "#0f766e" }) + mid(320, 396, "A file of sales,", { size: 26, plain: true }) + mid(320, 430, "to use again later", { size: 26, plain: true }));
}
// Lesson 3: the parts of a structure diagram
{
  const C = COLOURS.subroutine, W = ["#ffffff", "#0f766e"], box = (x, y, w, lines, c) => rect(x, y, w, 76, c, { rx: 4 }) + lines.map((t, k) => mid(x + w / 2, y + 47 + (k - (lines.length - 1) / 2) * 30, t, { size: 25 })).join(""), L = "#475569", tag = (y, a) => rect(12, y, 616, 42, ["#fff7ed", "#fff7ed"]) + mid(320, y + 30, a, { size: 26, fill: ORANGE });
  save("tree-parts", tag(8, "Level 1: the whole job") + box(215, 60, 210, ["Cake stall"], C) + wire(`M320 136V204M113 226V204H527V226M320 204V226`, L, 3) + `<rect x="12" y="150" width="616" height="42" fill="#fff7ed"/>` + mid(320, 180, "Level 2: smaller jobs", { size: 26, fill: ORANGE }) +
    box(14, 226, 198, ["Take", "the order"], C) + box(221, 226, 198, ["Work out", "the change"], C) + box(428, 226, 198, ["Finish", "the sale"], C) +
    `<rect x="250" y="336" width="378" height="42" fill="#fff7ed"/>` + mid(439, 366, "Level 3: one small job each", { size: 26, fill: ORANGE }) + wire("M34 302V498H58M34 398H58", L, 3) + box(58, 360, 176, ["Input", "the cakes"], W) + box(58, 460, 176, ["Input", "the money"], W) +
    text(260, 440, "A line means:") + text(260, 474, "\u201cis part of the box above\u201d", { size: 26 }), 552);
}
// Lesson 4: the six symbols, and a subroutine
{
  const k = 1.75, X = 175, rows = [["terminator", "START", "Terminator", "Start or stop"], ["io", "INPUT Paid", "Input / output", "Data in or out"], ["process", "Cost \u2190 6", "Process", "Do something"], ["decision", "Paid >= Cost?", "Decision", "Yes or No"], ["subroutine", "Heat oven", "Subroutine", "Its own flowchart"]];
  let y = 18, s = "";
  rows.forEach(([type, words, a, b]) => { const h = high(type, words, k); s += symbol(type, words, X, y, k) + text(372, y + h / 2 - 3, a, { size: 31 }) + text(372, y + h / 2 + 29, b, { size: 26, plain: true }); y += h + 34; });
  s += across(90, 262, y + 24) + text(372, y + 21, "Flow line", { size: 31 }) + text(372, y + 53, "Shows the next step", { size: 26, plain: true });
  save("six-symbols", s, 700);
  console.log("six-symbols needs", Math.ceil(y + 70));
}
{
  const k = 1.7, A = 152, B = 480, h = high("terminator", "START", k), s = high("subroutine", "Heat oven", k), w = wide("subroutine", "Heat oven", k) / 2, t = wide("terminator", "Heat oven", k) / 2;
  save("subroutine-symbol", mid(A, 40, "Main flowchart", { size: 28 }) + mid(B, 40, "The subroutine", { size: 28 }) + `<path d="M316 16V470" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 8"/>` + symbol("terminator", "START", A, 70, k) + down(A, 70 + h, 216) + symbol("subroutine", "Heat oven", A, 216, k) + down(A, 216 + s, 372) + symbol("terminator", "STOP", A, 372, k) +
    symbol("terminator", "Heat oven", B, 70, k) + down(B, 70 + h, 216) + rect(B - 104, 216, 208, s, COLOURS.process, { rx: 0 }) + mid(B, 216 + s / 2 + 9, "The steps", { size: 26 }) + down(B, 216 + s, 372) + symbol("terminator", "STOP", B, 372, k) +
    wire(`M${A + w} 232C330 210 300 ${70 + h / 2} ${B - t - 16} ${70 + h / 2}`, ORANGE, 5, "9 7") + tip(B - t - 2, 70 + h / 2, "right", ORANGE) + wire(`M${B - t} ${372 + h / 2}C300 ${372 + h / 2} 340 268 ${A + w + 16} 262`, ORANGE, 5, "9 7") + tip(A + w + 2, 260, "left", ORANGE) +
    mid(320, 516, "Jump there, do the steps,", { size: 29, fill: ORANGE }) + mid(320, 554, "and come back at STOP", { size: 29, fill: ORANGE }), 580);
}
// Lesson 5: IF and REPEAT beside their flowcharts. The same colour shows the same part
const CODE = (y, lines) => lines.map(([t, c], k) => `<rect x="314" y="${y + k * 46 - 31}" width="320" height="43" rx="4" fill="${c}"/>` + text(320, y + k * 46, t, { mono: true, size: 22 })).join("");
const diamond = (x, y, w, h, words, c) => `<path d="M${x} ${y}L${x + w / 2} ${y + h / 2}L${x} ${y + h}L${x - w / 2} ${y + h / 2}Z" fill="${c}" stroke="#7e22ce" stroke-width="3" stroke-linejoin="round"/>` + words.map((t, k) => mid(x, y + h / 2 + 8 + (k - (words.length - 1) / 2) * 27, t, { mono: true, size: 22 })).join("");
{
  const Y = "#bbf7d0", N = "#fecaca", Q = "#e9d5ff", E = "#fed7aa", X = 152, L = 76, R = 232, y2 = 262, join = 384;
  const plain = (x, w, a, b, c) => `<path d="M${x - w / 2 + 10} ${y2}H${x + w / 2 + 10}L${x + w / 2 - 10} ${y2 + 72}H${x - w / 2 - 10}Z" fill="${c}" stroke="#1d4ed8" stroke-width="3" stroke-linejoin="round"/>` + mid(x, y2 + (b ? 31 : 45), a, { size: 24 }) + (b ? mid(x, y2 + 59, b, { size: 24 }) : "");
  save("if-in-pseudocode", down(X, 6, 44) + diamond(X, 44, 204, 128, ["Weight", "> 20?"], Q) + wire(`M50 108H30V210H${L}V${y2 - 12}`) + tip(L, y2, "down") + wire(`M254 108H276V210H${R}V${y2 - 12}`) + tip(R, y2, "down") + text(6, 94, "Yes", { size: 25, fill: GREEN }) + text(262, 94, "No", { size: 25, fill: RED }) +
    plain(L, 118, "Too", "heavy", Y) + plain(R, 124, "Accepted", "", N) + wire(`M${L} ${y2 + 72}V${join}H${R}V${y2 + 72}`) + `<circle cx="${X}" cy="${join}" r="11" fill="#ea580c"/>` + down(X, join, 446) + mid(X, 484, "The paths join", { size: 26, fill: ORANGE }) +
    CODE(98, [["IF Weight > 20", Q], ["  THEN", Y], ['    OUTPUT "Too heavy"', Y], ["  ELSE", N], ['    OUTPUT "Accepted"', N], ["ENDIF", E]]) + mid(474, 48, "Pseudocode", { size: 28 }) + mid(320, 546, "THEN is the Yes path.", { size: 30 }) + mid(320, 586, "ELSE is the No path.", { size: 30 }), 610);
}
{
  const X = 172, B = "#fef9c3", Q = "#e9d5ff", E = "#fed7aa", box = (y, a, b) => rect(62, y, 220, 78, [B, "#a16207"], { rx: 0 }) + mid(X, y + 33, a, { mono: true, size: 22 }) + mid(X, y + 62, b, { mono: true, size: 22 });
  save("repeat-in-pseudocode", down(X, 8, 58) + box(58, "Height \u2190", "Height + 3") + down(X, 136, 172) + box(172, "Jumps \u2190", "Jumps + 1") + down(X, 250, 286) + diamond(X, 286, 232, 136, ["Height >=", "Depth?"], Q) + down(X, 422, 486) + text(X + 14, 460, "Yes", { size: 26, fill: GREEN }) +
    wire("M56 354H18V97H48", "#ea580c", 5) + tip(62, 97, "right", "#ea580c") + text(24, 400, "No", { size: 26, fill: ORANGE }) +
    CODE(134, [["REPEAT", E], ["    Height \u2190 Height + 3", B], ["    Jumps \u2190 Jumps + 1", B], ["UNTIL Height >= Depth", Q]]) + mid(474, 84, "Pseudocode", { size: 28 }) + text(322, 346, "No: go back to", { fill: ORANGE, size: 27 }) + text(322, 380, "REPEAT", { fill: ORANGE, size: 27 }) + text(322, 432, "Yes: leave the loop", { fill: GREEN, size: 27 }) + mid(320, 542, "Stop when UNTIL is true", { size: 32 }), 570);
}
console.log("Pictures drawn in images/flowchart-course-2/");
