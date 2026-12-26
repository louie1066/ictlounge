/* Draws the labelled pictures of Flowcharts Advanced into images/flowchart-course-2/ (640 wide, words 24px or bigger). Run: node scripts/make_flowchart2_diagrams.js
   The symbols come from js/flowchart-core.js, so shapes and colours match the lessons. Give every changed picture a new file name once it is live (browsers keep the old one),
   and check the alt text in scripts/make_flowchart2_section1.py. */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js");
const { finish } = require("./finish_diagrams.js");      // light, shade and shadows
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
  fs.writeFileSync(path.join(OUT, name + ".svg"), finish(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${tall}" width="640" height="${tall}" font-family="Arial, Helvetica, sans-serif"><rect width="640" height="${tall}" rx="10" fill="#ffffff"/>${body}</svg>\n`, name));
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

// ---------- Section 2 (alt text in make_flowchart2_section2.py) ----------
// A trace table: x, y of its top left corner, the width of each column, rows of text. mark(row, column) gives a fill colour
const grid = (x, y, w, heads, rows, mark = () => "#ffffff", h = 46, size = 26) => [heads, ...rows].map((r, k) => r.map((t, c) => {
  const left = x + w.slice(0, c).reduce((a, b) => a + b, 0);
  return `<rect x="${left}" y="${y + k * h}" width="${w[c]}" height="${h}" fill="${k ? mark(k - 1, c) : "#e2e8f0"}" stroke="#64748b" stroke-width="2"/>` + mid(left + w[c] / 2, y + k * h + h / 2 + size * 0.35, t, { size, plain: !!k });
}).join("")).join("");
{
  const card = (y, h, title, sub, c) => rect(16, y, 608, h, c, { rx: 12 }) + text(42, y + 48, title, { size: 34, fill: c[1] }) + text(42, y + 84, sub, { size: 26, plain: true });
  save("purpose-and-processes", card(14, 206, "Purpose", "The whole job, in one sentence", COLOURS.io) + text(42, 154, "It works out the cost of", { size: 31 }) + text(42, 192, "hiring a bike.", { size: 31 }) +
    card(240, 306, "Processes", "The steps, one after the other", COLOURS.process) + [["1", "Multiply the hours by 4."], ["2", "If the cost is more than 20,"], ["", "make it 20."], ["3", "Show the cost."]].map(([n, t], k) => (n ? text(42, 376 + k * 44, n + ".", { size: 29, fill: "#a16207" }) : "") + text(80, 376 + k * 44, t, { size: 29 })).join(""), 560);
}
{
  const t = grid(60, 100, [170, 170, 180], ["Coins", "Lives", "OUTPUT"], [["12", "3", ""], ["", "4", ""], ["2", "", "4"]], (r, c) => (r === 1 && c === 0 ? "#ffedd5" : "#ffffff"), 62, 29);
  save("trace-table-columns", t + mid(230, 34, "A column for each variable", { size: 27, fill: GREEN }) + wire("M145 46V84M315 46V84", GREEN, 4) + tip(145, 96, "down", GREEN) + tip(315, 96, "down", GREEN) + mid(560, 34, "The output", { size: 27, fill: "#1d4ed8" }) + wire("M530 46L500 82", "#1d4ed8", 4) + `<path d="M490 96l2 -19l15 11z" fill="#1d4ed8"/>` +
    wire("M44 255H24V400H40", ORANGE, 4) + tip(58, 255, "right", ORANGE) + text(50, 410, "Empty box: nothing changed here", { size: 29, fill: ORANGE }) + text(50, 456, "Read each row from left to right", { size: 29 }), 500);
}
{
  const rows = [["80", "0", ""], ["40", "1", ""], ["20", "2", ""], ["10", "3", ""], ["5", "4", "4"]], h = 62, y = 24, tint = ["#f1f5f9", "#fef9c3", "#dbeafe", "#fef9c3", "#dbeafe"];
  save("one-row-each-time", grid(16, y, [128, 142, 130], ["Height", "Bounces", "OUTPUT"], rows, (r) => tint[r], h, 28) + ["Before the loop", "1st time round", "2nd time round", "3rd time round", "4th time round"].map((t, k) => text(430, y + (k + 1) * h + 41, t, { size: 26, fill: k ? "#1e40af" : "#475569" })).join("") +
    mid(320, 446, "5 < 10 is true, so the loop stops.", { size: 30 }) + mid(320, 488, "Then the program shows 4.", { size: 30 }), 520);
}
{
  const B = "#1d4ed8", X = [112, 320, 528], step = (x, y, a, c = COLOURS.process) => rect(x - 78, y, 156, 58, c, { rx: 0 }) + mid(x, y + 38, a, { size: 25 }), ask = (x, y, a) => `<path d="M${x} ${y}L${x + 74} ${y + 48}L${x} ${y + 96}L${x - 74} ${y + 48}Z" fill="#f3e8ff" stroke="#7e22ce" stroke-width="3"/>` + mid(x, y + 57, a, { size: 25 });
  const head = (x, a, b, c) => mid(x, 40, a, { size: 28 }) + mid(x, 78, b, { size: 26, fill: B, mono: true }) + mid(x, 634, c[0], { size: 26, fill: ORANGE }) + mid(x, 668, c[1], { size: 26, fill: ORANGE });
  const back = (x, y1, y2) => wire(`M${x} ${y1}V${y1 + 24}H${x - 96}V${y2}H${x - 92}`, "#ea580c", 4) + tip(x - 74, y2, "right", "#ea580c");
  save("three-kinds-of-loop", wire("M216 20V680M424 20V680", "#cbd5e1", 3) +
    head(X[0], "Check first", "WHILE", ["Maybe", "zero times"]) + down(X[0], 100, 180) + ask(X[0], 180, "Go on?") + down(X[0], 276, 330) + text(X[0] + 10, 312, "Yes", { size: 24, fill: GREEN }) + step(X[0], 330, "Steps") + back(X[0], 388, 228) + wire(`M${X[0] + 74} 228H${X[0] + 92}V560`, ARROW) + tip(X[0] + 92, 572, "down") + text(X[0] + 42, 446, "No", { size: 24, fill: RED }) +
    head(X[1], "Check last", "REPEAT", ["At least", "one time"]) + down(X[1], 100, 180) + step(X[1], 180, "Steps") + down(X[1], 238, 300) + ask(X[1], 300, "Stop?") + down(X[1], 396, 572) + text(X[1] + 10, 470, "Yes", { size: 24, fill: GREEN }) + wire(`M${X[1] - 74} 348H${X[1] - 94}V209H${X[1] - 92}`, "#ea580c", 4) + tip(X[1] - 78, 209, "right", "#ea580c") + text(X[1] - 92, 392, "No", { size: 24, fill: RED }) +
    head(X[2], "Count", "FOR", ["A set number", "of times"]) + down(X[2], 100, 134) + step(X[2], 134, "Set to 1") + down(X[2], 192, 228) + ask(X[2], 228, "More?") + down(X[2], 324, 372) + text(X[2] + 10, 357, "Yes", { size: 24, fill: GREEN }) + step(X[2], 372, "Steps") + down(X[2], 430, 462) + step(X[2], 462, "Add 1") + back(X[2], 520, 276) + wire(`M${X[2] + 74} 276H${X[2] + 94}V560`, ARROW) + tip(X[2] + 94, 572, "down") + text(X[2] + 52, 566, "No", { size: 24, fill: RED }), 690);
}
{
  const H = 106, G = 28, rows = [["1", "Expected result", "By hand: 10", COLOURS.terminator], ["2", "Actual result", "The program shows: 6", COLOURS.io], ["3", "Dry run", "Find the first wrong value", COLOURS.decision], ["4", "Correct it", "Write the right line", COLOURS.process]];
  save("find-an-error", rows.map(([n, a, b, c], k) => {
    const y = 16 + k * (H + G);
    return rect(20, y, 460, H, c, { rx: 12 }) + `<circle cx="70" cy="${y + H / 2}" r="29" fill="${c[1]}"/>` + mid(70, y + H / 2 + 12, n, { size: 33, fill: "#ffffff" }) + text(116, y + 45, a, { size: 32 }) + text(116, y + 81, b, { size: 27, plain: true }) + (k < 3 ? down(250, y + H, y + H + G) : "");
  }).join("") + wire(`M480 ${16 + 3 * (H + G) + H / 2}H532V${16 + H + G + H / 2}H498`, ORANGE, 5) + tip(482, 16 + H + G + H / 2, "left", ORANGE) + ["Test", "it", "again"].map((t, k) => text(546, 316 + k * 34, t, { size: 28, fill: ORANGE })).join(""), 560);
}
{
  const h = 52, bad = ["4", "6", "4", "6", "4", "6"].map((v) => [v]), good = ["4", "6", "8", "10"].map((v) => [v]);
  save("taxi-trace-tables", mid(158, 46, "With the error", { size: 31, fill: RED }) + mid(482, 46, "Corrected", { size: 31, fill: GREEN }) + grid(78, 68, [160], ["Fare"], bad, (r) => (r % 2 === 0 && r ? "#fecaca" : "#ffffff"), h, 28) + grid(402, 68, [160], ["Fare"], good, () => "#dcfce7", h, 28) +
    mid(158, 474, "Back to 4 each time", { size: 27, fill: RED }) + mid(482, 370, "It grows by 2", { size: 27, fill: GREEN }) + mid(482, 404, "each time", { size: 27, fill: GREEN }), 500);
}
// ---------- Section 3 (alt text in make_flowchart2_section3.py) ----------
{
  const half = (x, c, title, line, notes) => rect(x, 14, 298, 440, c, { rx: 12 }) + mid(x + 149, 62, title, { size: 34, fill: c[1] }) + rect(x + 14, 84, 270, 92, ["#ffffff", c[1]], { rx: 4 }) + line.map((t, k) => mid(x + 149, 122 + k * 36, t, { mono: true, size: 25 })).join("") + notes.map(([a, b], k) => mid(x + 149, 222 + k * 42, a, { size: b ? 30 : 27, plain: !b })).join("");
  save("totalling-or-counting", half(14, COLOURS.io, "Totalling", ["Total \u2190", "Total + Bottles"], [["Add the value", 1], ["12, then 20,", 0], ["then 25"], ["0 + 12 = 12"], ["12 + 20 = 32"], ["32 + 25 = 57"]]) +
    half(328, COLOURS.terminator, "Counting", ["GoodDays \u2190", "GoodDays + 1"], [["Add 1", 1], ["12: not a good day", 0], ["20: a good day"], ["0 + 1 = 1"], ["25: a good day"], ["1 + 1 = 2"]]), 470);
}
{
  const dots = (x, y, n, c) => Array.from({ length: n }, (_, k) => `<circle cx="${x + (k % 3) * 34}" cy="${y - Math.floor(k / 3) * 34}" r="14" fill="${c}" stroke="${INK}" stroke-width="2.5"/>`).join(""), four = [3, 7, 5, 9], X = [58, 214, 370, 526], C = ["#fca5a5", "#93c5fd", "#86efac", "#fcd34d"];
  save("average-is-fair-sharing", mid(320, 40, "Before", { size: 30 }) + four.map((n, k) => dots(X[k] - 6, 168, n, C[k]) + mid(X[k] + 28, 220, String(n), { size: 30 })).join("") + wire("M20 236H620", "#cbd5e1", 3) + mid(320, 278, "3 + 7 + 5 + 9 = 24", { size: 31, mono: true }) + mid(320, 320, "24 / 4 = 6", { size: 31, mono: true, fill: "#1d4ed8" }) + wire("M20 340H620", "#cbd5e1", 3) +
    mid(320, 380, "After fair sharing", { size: 30 }) + X.map((x, k) => dots(x - 6, 446, 6, "#c4b5fd") + mid(x + 28, 500, "6", { size: 30 })).join(""), 520);
}
{
  const Y = 150, box = (x, t, c, d) => rect(x, Y, 108, 84, c, { rx: 8, dash: d }) + mid(x + 54, Y + 55, t, { size: 38 });
  save("stop-value", mid(230, 44, "The data", { size: 32, fill: GREEN }) + wire("M30 118V84H430V118", GREEN, 4) + box(30, "4", COLOURS.terminator) + box(176, "5", COLOURS.terminator) + box(322, "3", COLOURS.terminator) + box(496, "-1", ["#fee2e2", RED], "9 7") + mid(550, 44, "Stop value", { size: 32, fill: RED }) + down(550, 60, 140, RED) +
    mid(230, 290, "Total = 12", { size: 31 }) + mid(230, 330, "Count = 3", { size: 31 }) + mid(550, 290, "Do not", { size: 29, fill: RED }) + mid(550, 326, "add it", { size: 29, fill: RED }) + mid(550, 362, "or count it", { size: 29, fill: RED }) + mid(320, 420, "12 / 3 = 4", { size: 34, mono: true, fill: "#1d4ed8" }), 446);
}
{
  const rows = [["-3", "first value", "-3"], ["2", "2 > -3: yes", "2"], ["-7", "-7 > 2: no", "2"], ["1", "1 > 2: no", "2"]];
  save("highest-so-far", grid(20, 20, [120, 300, 180], ["Temp", "Is it higher?", "Highest"], rows, (r, c) => (c === 2 ? (r < 2 ? "#bbf7d0" : "#f1f5f9") : "#ffffff"), 64, 29) + mid(320, 386, "Green: Highest gets a new value", { size: 29, fill: GREEN }) + mid(320, 430, "Grey: Highest stays the same", { size: 29, fill: "#475569" }), 456);
}
{
  const card = (x, c, a, b, v, end) => rect(x, 14, 298, 418, c, { rx: 12 }) + mid(x + 149, 58, a, { size: 31, fill: c[1] }) + mid(x + 149, 96, b, { mono: true, size: 25 }) + grid(x + 30, 118, [110, 128], ["Temp", "Highest"], v, (r, k) => (k ? "#fef9c3" : "#ffffff"), 46, 26) + mid(x + 149, 386, end[0], { size: 30, fill: c[1] }) + mid(x + 149, 420, end[1], { size: 26, fill: c[1] });
  save("start-with-the-first-value", card(14, ["#fef2f2", RED], "Start with 0", "Highest \u2190 0", [["-5", "0"], ["-2", "0"], ["-8", "0"], ["-4", "0"]], ["Shows 0", "Nobody typed 0!"]) + card(328, ["#f0fdf4", GREEN], "Start with the first", "INPUT Highest", [["-5", "-5"], ["-2", "-2"], ["-8", "-2"], ["-4", "-2"]], ["Shows -2", "Right!"]), 446);
}
{
  const X = 150, W = 116, Y = 150, v = ["4", "8", "6", "10"];
  save("array-parts", text(18, Y + 60, "Score", { size: 38, mono: true }) + v.map((t, k) => mid(X + W * k + W / 2, Y - 16, `[${k + 1}]`, { size: 32, mono: true, fill: "#7e22ce" }) + rect(X + W * k, Y, W, 94, k === 1 ? ["#fef9c3", "#a16207"] : ["#ffffff", "#475569"], { rx: 0 }) + mid(X + W * k + W / 2, Y + 62, t, { size: 40 })).join("") +
    mid(X + W * 2, 40, "Index: the position", { size: 30, fill: "#7e22ce" }) + wire(`M${X + W / 2} 98V72H${X + W * 3.5}V98`, "#7e22ce", 3) + tip(X + W * 1.5, Y + 104, "up", "#a16207") + wire(`M${X + W * 1.5} ${Y + 118}V${Y + 150}`, "#a16207") + mid(X + W * 1.5, Y + 182, "Element: one value", { size: 30, fill: "#a16207" }) +
    text(18, 262, "Name", { size: 28, fill: "#1d4ed8" }) + wire("M58 236V224", "#1d4ed8") + mid(320, 398, "Score[2] is 8", { size: 38, mono: true }) + mid(320, 444, "Say: \u201cScore, number 2, is 8\u201d", { size: 30, plain: true }), 470);
}
// Lessons 5 to 8 (alt text in make_flowchart2_section3b.py)
{
  const T = ["sock", "map", "ruby", "?", "?"], W = 116, X = (k) => 30 + k * W, box = (k) => rect(X(k), 130, 104, 86, k === 2 ? ["#fde047", "#a16207"] : k > 2 ? ["#e2e8f0", "#64748b"] : ["#fef3c7", "#a16207"], { rx: 8 }) + mid(X(k) + 52, 183, T[k], { size: 30 }) + mid(X(k) + 52, 116, String(k + 1), { size: 29, fill: "#7e22ce", mono: true });
  save("linear-search-steps", mid(320, 48, "Find the ruby", { size: 34 }) + T.map((_, k) => box(k)).join("") + [0, 1].map((k) => cross(X(k) + 52, 250) + mid(X(k) + 52, 306, "No", { size: 30, fill: RED })).join("") + tick(X(2) + 52, 250) + mid(X(2) + 52, 306, "Yes!", { size: 30, fill: GREEN }) + mid(X(3) + 110, 262, "Still closed", { size: 28, fill: "#475569" }) +
    mid(320, 366, "Go from left to right.", { size: 30 }) + mid(320, 408, "Stop at chest 3. The answer is 3.", { size: 30, fill: GREEN }), 440);
}
{
  const card = (x, c, a, b, v, end) => rect(x, 14, 298, 412, c, { rx: 12 }) + mid(x + 149, 58, a, { size: 32, fill: c[1] }) + mid(x + 149, 96, b, { size: 27 }) + rect(x + 34, 118, 230, 236, ["#0f172a", INK], { rx: 8 }) + v.map((t, k) => text(x + 52, 156 + k * 43, t, { size: 27, fill: t === "3" ? "#4ade80" : "#fca5a5", mono: true })).join("") + mid(x + 149, 398, end, { size: 29, fill: c[1] });
  save("not-here-after-the-loop", card(14, ["#fef2f2", RED], "Wrong", "Inside the loop", ["Not here", "Not here", "3", "Not here", "Not here"], "Too soon!") + card(328, ["#f0fdf4", GREEN], "Right", "After the loop", ["3"], "Only the answer"), 440);
}
{
  const X = [250, 390, 530], glass = (x, y, t) => `<path d="M${x - 46} ${y}l10 78h72l10 -78z" fill="#ffffff" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>` + (t ? `<path d="M${x - 42} ${y + 22}l7 53h70l7 -53z" fill="${t === "milk" ? "#fef9c3" : "#7dd3fc"}"/>` + mid(x, y + 58, t, { size: 25 }) : "");
  const rows = [["Start", "milk", "", "water"], ["Step 1", "", "milk", "water"], ["Step 2", "water", "milk", ""], ["Step 3", "water", "", "milk"]], move = (a, b, y) => wire(`M${X[a]} ${y - 8}q${(X[b] - X[a]) / 2} -26 ${X[b] - X[a]} -4`, ORANGE, 5) + tip(X[b], y + 8, "down", ORANGE);
  save("swap-with-temp", ["Red", "Temp", "Blue"].map((t, k) => mid(X[k], 42, t, { size: 32, fill: [RED, "#475569", "#1d4ed8"][k] })).join("") + rows.map((r, k) => { const y = 80 + k * 116; return text(24, y + 50, r[0], { size: 31 }) + [1, 2, 3].map((n) => glass(X[n - 1], y, r[n])).join("") + (k ? move(...[[0, 1], [2, 0], [1, 2]][k - 1], y) : ""); }).join(""), 560);
}
{
  const row = (y, v, a, note, c) => text(20, y + 48, note[0], { size: 28 }) + v.map((t, k) => rect(140 + k * 84, y, 84, 72, a.includes(k) ? c : ["#ffffff", "#64748b"], { rx: 0 }) + mid(182 + k * 84, y + 48, String(t), { size: 34 })).join("") + text(496, y + 48, note[1], { size: 27, fill: c[1] }), S = ["#ffedd5", ORANGE], K = ["#dcfce7", GREEN];
  save("one-pass-three-pairs", mid(320, 42, "One pass", { size: 34 }) + row(70, [5, 2, 8, 4], [0, 1], ["Pair 1", "5 > 2"], S) + text(496, 170, "Swap", { fill: ORANGE }) + row(192, [2, 5, 8, 4], [1, 2], ["Pair 2", "5 > 8"], K) + text(496, 292, "No swap", { fill: GREEN }) + row(314, [2, 5, 8, 4], [2, 3], ["Pair 3", "8 > 4"], S) + text(496, 414, "Swap", { fill: ORANGE }) + row(436, [2, 5, 4, 8], [3], ["After", "8 is last"], ["#e9d5ff", "#7e22ce"]), 530);
}
{
  const rows = [["Start", [5, 2, 8, 4], ""], ["Pass 1", [2, 5, 4, 8], "2 swaps"], ["Pass 2", [2, 4, 5, 8], "1 swap"], ["Pass 3", [2, 4, 5, 8], "0 swaps"]];
  save("passes-until-no-swaps", rows.map(([a, v, b], k) => { const y = 20 + k * 100, c = k === 3 ? ["#dcfce7", GREEN] : k ? ["#ffedd5", ORANGE] : ["#ffffff", "#64748b"]; return text(20, y + 50, a, { size: 31 }) + v.map((t, n) => rect(146 + n * 82, y, 82, 74, c, { rx: 0 }) + mid(187 + n * 82, y + 50, String(t), { size: 35 })).join("") + text(490, y + 50, b, { size: 30, fill: k === 3 ? GREEN : ORANGE }); }).join("") +
    mid(320, 456, "No swaps: every pair is fine.", { size: 31, fill: GREEN }) + mid(320, 496, "The array is in order, so stop.", { size: 31, fill: GREEN }), 520);
}
{
  const rows = [["How much altogether?", "Totalling", COLOURS.io], ["How many times?", "Counting", COLOURS.terminator], ["The fair share?", "Average", COLOURS.process], ["The largest? The smallest?", "Max, min", COLOURS.decision], ["Where is it?", "Linear search", COLOURS.subroutine], ["In what order?", "Bubble sort", ["#ffedd5", ORANGE]]];
  save("which-method", rows.map(([q, a, c], k) => { const y = 14 + k * 83; return rect(14, y, 612, 74, c, { rx: 10 }) + text(32, y + 47, q, { size: 27, plain: true }) + text(610, y + 47, a, { size: 29, fill: c[1], at: "end" }); }).join(""), 520);
}
// ---------- Section 4 (alt text in make_flowchart2_section4.py) ----------
{
  const pill = (x, y, t, c) => rect(x, y, 104, 66, ["#ffffff", c], { rx: 33 }) + mid(x + 52, y + 45, t, { size: 32, fill: c });
  save("check-at-the-door", mid(80, 44, "Data", { size: 31 }) + mid(300, 44, "Check", { size: 31, fill: "#7e22ce" }) + mid(540, 44, "Program", { size: 31 }) + rect(216, 64, 168, 270, COLOURS.decision, { rx: 10 }) + mid(300, 184, "Is it", { size: 31 }) + mid(300, 222, "sensible?", { size: 31 }) + rect(466, 64, 148, 150, COLOURS.process, { rx: 10 }) + mid(540, 134, "The fish", { size: 29 }) + mid(540, 170, "are safe", { size: 29 }) +
    pill(28, 96, "25", GREEN) + across(140, 210, 129, GREEN) + across(390, 460, 129, GREEN) + pill(28, 236, "80", RED) + across(140, 210, 269, RED) + wire("M300 338V378H80V326", RED) + tip(80, 310, "up", RED) + mid(500, 270, "Yes: go in", { size: 30, fill: GREEN }) + text(320, 390, "No: ask again", { size: 30, fill: RED }), 420);
}
{
  const X = (n) => 48 + (n - 20) * 54;
  save("range-check-line", mid(320, 36, "Good temperatures: 22 to 28", { size: 32 }) + rect(20, 128, 600, 80, ["#fecaca", RED], { rx: 8 }) + rect(X(22) - 27, 128, 54 * 7, 80, ["#bbf7d0", GREEN], { rx: 0 }) + Array.from({ length: 11 }, (_, k) => mid(X(20 + k), 180, String(20 + k), { size: 31, fill: k > 1 && k < 9 ? "#14532d" : "#991b1b" })).join("") +
    down(X(22), 90, 126, GREEN) + down(X(28), 90, 126, GREEN) + mid(X(22), 82, "lowest", { size: 27, fill: GREEN }) + mid(X(28), 82, "highest", { size: 27, fill: GREEN }) + mid(75, 246, "Reject", { size: 28, fill: RED }) + mid(318, 246, "Accept", { size: 30, fill: GREEN }) + mid(565, 246, "Reject", { size: 28, fill: RED }) +
    mid(320, 308, "Temp >= 22 AND Temp <= 28", { mono: true, size: 31 }) + mid(320, 352, "Both parts must be true", { size: 29, plain: true }), 380);
}
{
  const box = (x, t, c, k) => rect(x, 74, 88, 88, c, { rx: 6 }) + mid(x + 44, 134, t, { size: 46, mono: true }) + mid(x + 44, 58, k, { size: 26, mono: true, fill: "#475569" }), bad = [["PL481", "The letters are wrong"], ["PK48", "Too short"], ["PK4A1", "A is not a digit"]];
  save("format-check-parts", [..."PK481"].map((t, k) => box(100 + k * 90, t, k < 2 ? COLOURS.io : COLOURS.process, String(k + 1))).join("") + wire("M104 178V190H274V178", "#1d4ed8", 4) + wire("M284 178V190H544V178", "#a16207", 4) + mid(189, 224, "The letters PK", { size: 27, fill: "#1d4ed8" }) + mid(424, 224, "3 digits", { size: 27, fill: "#a16207" }) +
    bad.map(([a, b], k) => cross(50, 286 + k * 56) + text(84, 296 + k * 56, a, { size: 33, mono: true }) + text(232, 296 + k * 56, b, { size: 30, plain: true })).join(""), 440);
}
{
  const r = [["5", "3", "15"], ["2", "2", "4"], ["7", "1", "7"]];
  save("check-digit-steps", mid(320, 46, "The number is 527", { size: 34 }) + r.map(([a, b, c], k) => { const y = 70 + k * 78; return rect(70, y, 70, 66, COLOURS.process) + mid(105, y + 46, a, { size: 38 }) + mid(178, y + 45, "\u00d7", { size: 36 }) + rect(216, y, 70, 66, COLOURS.decision) + mid(251, y + 46, b, { size: 38 }) + mid(326, y + 45, "=", { size: 36 }) + mid(400, y + 46, c, { size: 38 }); }).join("") + wire("M350 312H450", INK, 4) + text(70, 352, "Total", { size: 34 }) + mid(400, 354, "26", { size: 40 }) + text(488, 114, "Digit", { size: 28, fill: "#a16207" }) + text(488, 150, "\u00d7 weight", { size: 28, fill: "#7e22ce" }) +
    mid(320, 410, "26 divided by 10 leaves 6", { size: 33 }) + mid(236, 468, "Card:", { size: 34 }) + text(296, 470, "527", { size: 42, mono: true }) + rect(382, 432, 44, 50, COLOURS.subroutine, { rx: 6 }) + mid(404, 471, "6", { size: 42, mono: true, fill: "#0f766e" }), 500);
}
{
  const r = [["5276", "No mistake", "6", "Valid", GREEN], ["2576", "Two digits swapped", "3", "Found!", GREEN], ["5776", "One wrong digit", "6", "Missed!", RED]];
  save("check-digit-found-and-missed", r.map(([a, b, c, d, f], k) => { const y = 16 + k * 134; return rect(14, y, 612, 122, [f === RED ? "#fef2f2" : "#f0fdf4", f], { rx: 10 }) + text(34, y + 52, a, { size: 42, mono: true }) + text(34, y + 98, b, { size: 28, plain: true }) + text(306, y + 52, `The rule gives ${c}`, { size: 30 }) + (k === 0 ? tick(450, y + 90) : k === 1 ? tick(450, y + 90) : cross(450, y + 90)) + text(478, y + 101, d, { size: 31, fill: f }); }).join(""), 430);
}
{
  const card = (x, c, a, q, l) => rect(x, 14, 298, 300, c, { rx: 12 }) + mid(x + 149, 60, a, { size: 33, fill: c[1] }) + q.map((t, k) => mid(x + 149, 108 + k * 36, t, { size: 30 })).join("") + l.map((t, k) => mid(x + 149, 204 + k * 36, t, { size: 26, plain: true })).join("");
  save("validation-or-verification", card(14, COLOURS.io, "Validation", ["Is it", "sensible?"], ["The computer has", "a rule, such as", "1 to 5 people"]) + card(328, COLOURS.subroutine, "Verification", ["Was it entered", "correctly?"], ["Compare it with", "the original, or", "type it twice"]) +
    mid(320, 360, "The owner wrote Pickle. You typed Pikle.", { size: 28 }) + tick(70, 404) + text(96, 414, "Validation says: fine", { size: 27, fill: "#1d4ed8" }) + cross(70, 444) + text(96, 454, "Verification says: not the same", { size: 27, fill: "#0f766e" }), 470);
}
{
  const spot = (x, t, c) => rect(x - 32, 130, 64, 64, [c === GREEN ? "#bbf7d0" : "#fecaca", c], { rx: 8 }) + mid(x, 173, t, { size: 32 }), P = "#7e22ce";
  save("test-data-line", mid(320, 44, "Marks from 0 to 20", { size: 34 }) + wire("M14 162H626", "#94a3b8", 6) + spot(120, "-1", RED) + spot(192, "0", GREEN) + spot(300, "12", GREEN) + spot(408, "20", GREEN) + spot(480, "21", RED) + spot(588, "35", RED) +
    mid(300, 86, "Extreme: 0 and 20", { size: 29, fill: GREEN }) + wire("M192 124V100H408V124", GREEN) + wire("M84 206V222H228V206", P) + wire("M372 206V222H516V206", P) + mid(156, 256, "Boundary", { size: 28, fill: P }) + mid(444, 256, "Boundary", { size: 28, fill: P }) + wire("M300 262V214", GREEN) + tip(300, 200, "up", GREEN) + mid(300, 292, "Normal", { size: 28, fill: GREEN }) + wire("M588 262V214", RED) + tip(588, 200, "up", RED) + mid(560, 292, "Abnormal", { size: 28, fill: RED }) +
    rect(60, 330, 34, 34, ["#bbf7d0", GREEN]) + text(108, 357, "Accept", { size: 29 }) + rect(260, 330, 34, 34, ["#fecaca", RED]) + text(308, 357, "Reject", { size: 29 }) + mid(320, 408, "Boundary data is a pair: one of each colour", { size: 28, plain: true }), 430);
}
{
  const rows = [["Is anything there?", "Presence", COLOURS.io], ["Is it the right kind?", "Type", COLOURS.terminator], ["Too big or too small?", "Range", COLOURS.process], ["How many characters?", "Length", COLOURS.decision], ["Does it fit the pattern?", "Format", COLOURS.subroutine], ["Is a digit wrong?", "Check digit", ["#ffedd5", ORANGE]]];
  save("which-check", rows.map(([q, a, c], k) => { const y = 14 + k * 83; return rect(14, y, 612, 74, c, { rx: 10 }) + text(32, y + 47, q, { size: 29, plain: true }) + text(610, y + 47, a, { size: 31, fill: c[1], at: "end" }); }).join(""), 520);
}
// ---------- Section 5 (alt text in make_flowchart2_section5.py) ----------
{
  const rows = [["1", "Read", "Mark the inputs and outputs", COLOURS.io], ["2", "Plan", "Choose the method", COLOURS.decision], ["3", "Draw", "One symbol at a time", COLOURS.process], ["4", "Test", "Use the numbers given", COLOURS.terminator]], H = 100, G = 38;
  save("plan-an-answer", rows.map(([n, a, b, c], k) => { const y = 14 + k * (H + G); return rect(20, y, 470, H, c, { rx: 12 }) + `<circle cx="72" cy="${y + H / 2}" r="29" fill="${c[1]}"/>` + mid(72, y + H / 2 + 12, n, { size: 34, fill: "#ffffff" }) + text(120, y + 44, a, { size: 33 }) + text(120, y + 80, b, { size: 27, plain: true }) + (k < 3 ? down(255, y + H, y + H + G) : ""); }).join("") +
    wire("M490 478H524V340H506", ORANGE, 5) + tip(492, 340, "left", ORANGE) + ["Wrong?", "Correct", "it"].map((t, k) => text(532, 386 + k * 32, t, { size: 26, fill: ORANGE })).join(""), 560);
}
{
  const rows = [["\u201cType the pancakes", "for each table.\u201d", "Input", COLOURS.io], ["\u201cType 0 to stop.\u201d", "", "Loop", COLOURS.decision], ["\u201cShow the total.\u201d", "", "Totalling", COLOURS.process], ["\u201cShow how many tables", "ordered more than 5.\u201d", "Counting", COLOURS.terminator]];
  save("read-the-problem", rows.map(([a, b, t, c], k) => { const y = 14 + k * 112; return rect(14, y, 612, 100, c, { rx: 10 }) + text(32, y + (b ? 44 : 60), a, { size: 29, plain: true }) + (b ? text(32, y + 80, b, { size: 29, plain: true }) : "") + text(610, y + 60, t, { size: 31, fill: c[1], at: "end" }); }).join(""), 470);
}
{
  const row = (y, title, body) => rect(14, y, 612, 132, ["#f8fafc", "#64748b"], { rx: 10 }) + text(32, y + 42, title, { size: 30 }) + body;
  const box = (x, y, w, t, c, o = {}) => rect(x, y, w, 56, c, { rx: 4, ...o }) + mid(x + w / 2, y + 38, t, { size: 27, mono: true });
  save("three-ways-to-amend", row(14, "Change a value", box(40, 78, 206, "Count <= 3?", COLOURS.decision) + across(256, 316, 106, ORANGE) + box(326, 78, 284, "Count <= People?", COLOURS.decision)) + row(158, "Add an input", text(40, 262, "The user types it:", { size: 27, plain: true }) + box(326, 222, 284, "INPUT People", COLOURS.io)) + row(302, "Add a decision", text(40, 406, "There is a new rule:", { size: 27, plain: true }) + box(326, 366, 284, "Total > 12?", COLOURS.decision)), 450);
}
const marked = (items) => items.map(([a, c], k) => { const y = 14 + k * 80; return rect(14, y, 520, 68, c, { rx: 8 }) + text(34, y + 44, a, { size: 27 }) + `<circle cx="584" cy="${y + 34}" r="30" fill="${GREEN}"/>` + mid(584, y + 45, "1", { size: 32, fill: "#ffffff" }); }).join("") + text(34, 526, "Together", { size: 31 }) + text(614, 526, "6 marks", { size: 33, fill: GREEN, at: "end" });
save("marks-in-an-answer", marked([["Total \u2190 0", COLOURS.process], ["A loop for 3 days", COLOURS.decision], ["INPUT Minutes in the loop", COLOURS.io], ["Add Minutes to Total", COLOURS.process], ["Total / 3 after the loop", COLOURS.process], ["Average >= 30? and 2 messages", COLOURS.decision]]), 540);
save("jobs-and-marks", marked([["The bus begins with 0 people", COLOURS.process], ["Repeat for 3 stops", COLOURS.decision], ["2 inputs in the loop: on and off", COLOURS.io], ["Add on, take away off", COLOURS.process], ["Show the number after the loop", COLOURS.io], ["20 or more? and 2 messages", COLOURS.decision]]), 540);
{
  const small = (x, y, w, t, c, mono = true) => rect(x, y, w, 60, c, { rx: 4 }) + mid(x + w / 2, y + 40, t, { size: 26, mono });
  save("wrong-and-right", mid(172, 46, "Loses the mark", { size: 31, fill: RED }) + mid(478, 46, "Gets the mark", { size: 31, fill: GREEN }) + [0, 1, 2, 3].map((k) => rect(14, 66 + k * 106, 300, 96, ["#fef2f2", RED], { rx: 8 }) + rect(326, 66 + k * 106, 300, 96, ["#f0fdf4", GREEN], { rx: 8 })).join("") +
    mid(164, 106, "Average is", { size: 28, mono: true }) + mid(164, 140, "over 30", { size: 28, mono: true }) + mid(476, 124, "Average > 30", { size: 30, mono: true }) +
    [[164, 0], [476, 1]].map(([x, good]) => `<path d="M${x - 40} 185l36 28l-36 28l-36 -28z" fill="${COLOURS.decision[0]}" stroke="${COLOURS.decision[1]}" stroke-width="3"/>` + mid(x - 40, 223, "?", { size: 28 }) + across(x - 4, x + 62, 213) + (good ? text(x + 70, 222, "No", { size: 28 }) + text(x - 124, 252, "Yes", { size: 26 }) : "") + wire(`M${x - 40} 241V256`)).join("") +
    mid(164, 334, "Nothing", { size: 29, plain: true }) + small(366, 296, 220, "Total \u2190 0", COLOURS.process) + small(64, 402, 200, "INPUT Age", COLOURS.process) + `<path d="M388 402h204l-24 60h-204z" fill="${COLOURS.io[0]}" stroke="${COLOURS.io[1]}" stroke-width="3"/>` + mid(478, 441, "INPUT Age", { size: 26, mono: true }), 500);
}
{
  const rows = [["State", "One clear answer", COLOURS.io], ["Describe", "The main points", COLOURS.process], ["Explain", "How, or why", COLOURS.decision], ["Identify", "Find it and name it", COLOURS.subroutine], ["Suggest", "A good idea that fits", COLOURS.terminator]];
  save("command-words", rows.map(([a, b, c], k) => { const y = 14 + k * 92; return rect(14, y, 612, 82, c, { rx: 10 }) + text(34, y + 52, a, { size: 34, fill: c[1] }) + text(250, y + 52, b, { size: 30, plain: true }); }).join(""), 480);
}
// ---------- Section 6 (alt text in make_flowchart2_section6.py) ----------
{
  const L = [12, 19, 25, 34, 41, 56, 63], GREY = "#64748b", W = 84, X = 26;
  const row = (y, title, now, low, high, found) => text(X, y, title, { size: 28 }) + L.map((v, i) => {
    const x = X + i * W, gone = i < low || i > high, c = i === now ? (found ? COLOURS.terminator : ["#fef9c3", ORANGE]) : gone ? ["#e2e8f0", "#94a3b8"] : ["#ffffff", INK];
    return rect(x, y + 18, W, 78, c, { rx: 4, sw: i === now ? 6 : 3 }) + mid(x + W / 2, y + 69, v, { size: 33, fill: gone ? GREY : INK, plain: gone }) + (gone ? wire(`M${x + 14} ${y + 82}L${x + W - 14} ${y + 32}`, GREY, 3) : "");
  }).join("");
  save("halve-the-lockers", row(44, "Check 1: 41 is larger than 34", 3, 0, 6) + row(204, "Check 2: 41 is smaller than 56", 5, 4, 6) + row(364, "Check 3: this is 41. Found!", 4, 4, 4, true), 500);
}
{
  const row = (y, l, title, good) => (good ? tick : cross)(36, y + 8) + text(64, y + 18, title, { size: 29, fill: good ? GREEN : RED }) + l.map((v, i) => rect(64 + i * 128, y + 34, 128, 62, good ? COLOURS.terminator : ["#fef2f2", RED], { rx: 4 }) + mid(128 + i * 128, y + 76, v, { size: 33 })).join("");
  save("sorted-or-not", row(20, [12, 19, 25, 34], "Sorted: ascending", true) + row(156, [34, 25, 19, 12], "Sorted: descending", true) + row(292, [25, 12, 34, 19], "Not sorted", false), 420);
}
{
  const rows = [["Name the middle", "The middle value is 50.", COLOURS.io], ["Compare", "38 is smaller than 50.", COLOURS.decision], ["Throw away", "50 and everything before it.", COLOURS.process], ["Do it again, or stop", "The new middle is 21.", COLOURS.terminator]];
  save("describe-each-check", mid(320, 42, "Find 38 in 90, 77, 64, 50, 38, 21, 9", { size: 29 }) + rows.map(([a, b, c], k) => { const y = 64 + k * 122; return rect(14, y, 612, 110, c, { rx: 12 }) + `<circle cx="66" cy="${y + 55}" r="29" fill="${c[1]}"/>` + mid(66, y + 67, k + 1, { size: 34, fill: "#ffffff" }) + text(114, y + 46, a, { size: 32 }) + text(114, y + 86, b, { size: 29, plain: true }); }).join(""), 560);
}
{
  const L = [3, 7, 11, 18, 24, 30, 42, 55], W = 76, X = 16;
  save("two-in-the-middle", mid(320, 44, "8 items: two are in the middle", { size: 31 }) + L.map((v, i) => rect(X + i * W, 74, W, 84, i === 3 ? ["#fef9c3", ORANGE] : i === 4 ? ["#e2e8f0", INK] : ["#ffffff", INK], { rx: 4, sw: i === 3 ? 6 : 3 }) + mid(X + i * W + W / 2, 128, v, { size: 33 })).join("") +
    mid(X + 3.5 * W, 204, "Take the left one", { size: 30, fill: ORANGE }) + mid(X + 1.5 * W, 262, "3 items before", { size: 28, plain: true }) + mid(X + 6 * W, 262, "4 items after", { size: 28, plain: true }), 300);
}
{
  const W = 88, card = (x, y, v, c) => rect(x, y, W - 8, 96, c, { rx: 10 }) + mid(x + (W - 8) / 2, y + 62, v, { size: 40 }), hold = ["#fef9c3", ORANGE], G = COLOURS.terminator;
  const hand = (y, l, c) => l.map((v, i) => (v === "" ? rect(214 + i * W, y, W - 8, 96, ["#ffffff", ORANGE], { rx: 10, dash: "9 7" }) : card(214 + i * W, y, v, c(v)))).join("");
  const line = (y, a, b) => text(18, y + 44, a, { size: 28 }) + text(18, y + 78, b, { size: 28 });
  save("insert-a-card", line(20, "1. Take the", "next card") + hand(20, [3, 6, 8], () => G) + card(214 + 3 * W + 14, 20, 2, hold) + line(192, "2. Make", "room") + hand(192, ["", 3, 6, 8], () => G) + line(364, "3. Put it in", "its place") + hand(364, [2, 3, 6, 8], (v) => (v === 2 ? hold : G)) +
    mid(214 + 1.5 * W - 4, 150, "Sorted", { size: 27, fill: GREEN }) + text(214, 322, "8, 6 and 3 move right", { size: 27, plain: true }) + text(214, 494, "Now 4 cards are sorted", { size: 27, fill: GREEN }), 520);
}
{
  const R = [["Start", [6, 3, 8, 2, 5]], ["Stage 1", [3, 6, 8, 2, 5]], ["Stage 2", [3, 6, 8, 2, 5]], ["Stage 3", [2, 3, 6, 8, 5]], ["Stage 4", [2, 3, 5, 6, 8]]];
  save("insertion-stages", R.map(([a, l], k) => { const y = 16 + k * 78; return text(20, y + 44, a, { size: 31 }) + l.map((v, i) => rect(180 + i * 88, y, 88, 66, i <= k ? COLOURS.terminator : ["#ffffff", INK], { rx: 4 }) + mid(224 + i * 88, y + 45, v, { size: 34 })).join(""); }).join("") +
    rect(180, 412, 34, 34, COLOURS.terminator) + text(228, 440, "The sorted part", { size: 29 }), 470);
}
{
  const W = 54, G = COLOURS.terminator, A = COLOURS.io, B = COLOURS.decision, now = (c) => [c[0], ORANGE], gone = ["#f1f5f9", "#94a3b8"];
  const cell = (x, y, v, c, o) => rect(x, y, W, 58, c, { rx: 4, ...o }) + (v === "" ? "" : mid(x + W / 2, y + 41, v, { size: 33 }));
  const R = [["Compare 2 and 1", 0, 0, [1]], ["Compare 2 and 8", 0, 1, [1, 2]], ["Compare 5 and 8", 1, 1, [1, 2, 5]], ["Only 8 is left", 2, 1, [1, 2, 5, 8]]];
  const queue = (x, y, l, from, c) => l.map((v, i) => (i < from ? cell(x + i * W, y, "", gone, { dash: "7 6" }) : cell(x + i * W, y, v, i === from ? now(c) : c, { sw: i === from ? 6 : 3 }))).join("");
  save("merge-two-queues", mid(74, 34, "Queue A", { size: 27, fill: A[1] }) + mid(218, 34, "Queue B", { size: 27, fill: B[1] }) + mid(502, 34, "New queue", { size: 27, fill: G[1] }) + R.map(([t, a, b, l], k) => { const y = 84 + k * 100;
    return text(20, y - 10, t, { size: 26, plain: true }) + queue(20, y, [2, 5], a, A) + queue(164, y, [1, 8], b, B) + across(296, 380, y + 29) + l.map((v, i) => cell(394 + i * W, y, v, G, { sw: i === l.length - 1 ? 6 : 3 })).join(""); }).join(""), 480);
}
{
  const S = 96, X = 190, c = COLOURS, rows = [["Start", [[5, 2, 8, 1]], c.process], ["Split", [[5, 2], [8, 1]], c.process], ["Split", [[5], [2], [8], [1]], c.process], ["Merge", [[2, 5], [1, 8]], c.terminator], ["Merge", [[1, 2, 5, 8]], c.terminator]];
  save("split-then-merge", rows.map(([t, groups, col], k) => { const y = 16 + k * 98; let x = X;
    return text(20, y + 46, t, { size: 32, fill: col[1] }) + (k ? down(56, y - 24, y + 14, col[1]) : "") + groups.map((g) => { const s = rect(x + 5, y, g.length * S - 10, 68, col, { rx: 10 }) + g.map((v, i) => mid(x + i * S + S / 2, y + 47, v, { size: 37 })).join(""); x += g.length * S; return s; }).join(""); }).join(""), 500);
}
{
  const L = [1000, 500, 250, 125, 62, 31, 15, 7, 3, 1];
  save("halve-a-thousand", text(20, 40, "Items left at each check", { size: 31 }) + L.map((n, k) => { const y = 58 + k * 40, w = Math.max(8, n * 0.36); return text(20, y + 27, "Check " + (k + 1), { size: 26, plain: true }) + rect(154, y + 4, w, 28, COLOURS.io, { rx: 3 }) + text(166 + w, y + 27, n, { size: 27 }); }).join("") +
    text(20, 500, "10 checks are enough", { size: 31, fill: GREEN }), 520);
}
{
  const box = (x, w, a, b, c) => rect(x, 226, w, 104, c, { rx: 10 }) + mid(x + w / 2, b ? 270 : 288, a, { size: 32 }) + (b ? mid(x + w / 2, 306, b, { size: 27, plain: true }) : "");
  save("choose-a-search", `<path d="M320 14L500 92L320 170L140 92Z" fill="${COLOURS.decision[0]}" stroke="${COLOURS.decision[1]}" stroke-width="3" stroke-linejoin="round"/>` + mid(320, 84, "Is the list", { size: 29 }) + mid(320, 118, "sorted?", { size: 29 }) +
    wire("M140 92H100V214") + tip(100, 226, "down") + wire("M500 92H524V214") + tip(524, 226, "down") + text(54, 82, "Yes", { size: 28, fill: GREEN }) + text(540, 82, "No", { size: 28, fill: RED }) +
    box(14, 270, "Binary search", "", COLOURS.terminator) + box(356, 270, "Linear search", "or sort it first", COLOURS.io), 350);
}
{
  const W = 76, row = (x, y, l, c, o) => l.map((v, i) => rect(x + i * W, y, W, 62, c, { rx: 4, ...o }) + mid(x + i * W + W / 2, y + 43, v, { size: 34 })).join("");
  save("memory-for-a-sort", text(20, 46, "Bubble sort: the same list", { size: 31, fill: COLOURS.io[1] }) + row(20, 66, [5, 2, 8, 1], COLOURS.io) + row(400, 66, [""], COLOURS.process) + text(490, 106, "Temp", { size: 29 }) +
    `<path d="M20 164H620" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 8"/>` + text(20, 212, "Merge sort: a second list", { size: 31, fill: GREEN }) + row(20, 232, [5, 2, 8, 1], COLOURS.io) + text(340, 272, "The list", { size: 29 }) + down(172, 294, 342) + row(20, 342, [1, 2, 5, 8], COLOURS.terminator) + text(340, 382, "A new list", { size: 29 }), 430);
}
console.log("Pictures drawn in images/flowchart-course-2/");
