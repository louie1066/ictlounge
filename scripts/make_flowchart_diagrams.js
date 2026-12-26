/* Draws the labelled pictures of the Flowcharts courses into images/flowchart-course/ (640 wide, words 26px or bigger). Run: node scripts/make_flowchart_diagrams.js
   The symbols come from js/flowchart-core.js and the teddy and the present from js/flowchart-scenes.js, so shapes and colours always match the lessons.
   Give every changed picture a new file name (browsers keep the old one), and check the alt text in scripts/make_flowchart_section1.py. */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js"), S = require("../js/flowchart-scenes.js");
const { finish } = require("./finish_diagrams.js");      // light, shade and shadows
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
  fs.writeFileSync(path.join(OUT, name + ".svg"), finish(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${tall}" width="640" height="${tall}" font-family="Arial, Helvetica, sans-serif"><rect width="640" height="${tall}" rx="10" fill="#ffffff"/>${body}</svg>\n`, name));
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

// Lesson 2: the process symbol, the arrow, and one step in each box
const lines = (list, x = 372, size = 27) => list.map(([y, from, words, two]) => label(x - 10, y, from, y) + text(x, y + (two ? -7 : 9), words, { size, bold: true }) + (two ? text(x, y + 25, two, { size, bold: true }) : "")).join("");
{
  const k = 2.3, x = 170, h = high("process", "Fill the kettle", k), y = 240 - h / 2;
  save("process-symbol", arrow(x, y - 110, y) + symbol("process", "Fill the kettle", x, y, k) + arrow(x, y + h, y + h + 110) +
    lines([[y - 62, 180, "One arrow goes in"], [y + h / 2, 334, "One step", "to do"], [y + h + 48, 180, "One arrow goes out"]]));
}
{
  const k = 2.1, x = 170, h = high("process", "Open the door", k), y1 = 20, y2 = 460 - h;
  save("flow-line", symbol("process", "Open the door", x, y1, k) + arrow(x, y1 + h, y2) + symbol("process", "Go inside", x, y2, k) +
    lines([[y1 + h / 2, 324, "Do this first"], [(y1 + h + y2) / 2, 180, "The arrow shows", "the way"], [y2 + h / 2, 324, "Then do this"]]));
}
{
  const tick = (x, y) => `<circle cx="${x}" cy="${y}" r="26" fill="#15803d"/><path d="M${x - 12} ${y + 1}l9 10l16 -19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
  const cross = (x, y) => `<circle cx="${x}" cy="${y}" r="26" fill="#b91c1c"/><path d="M${x - 10} ${y - 10}l20 20m0 -20l-20 20" stroke="#fff" stroke-width="6" stroke-linecap="round"/>`;
  const box = (x, y, w, h, words) => `<rect x="${x - w / 2}" y="${y}" width="${w}" height="${h}" fill="${COLOURS.process[0]}" stroke="${COLOURS.process[1]}" stroke-width="3"/>` + words.map((t, i) => text(x, y + h / 2 + 9 + (i - (words.length - 1) / 2) * 36, t, { size: 27, at: "middle" })).join("");
  save("one-step-in-each-box", `<path d="M320 20V460" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 8"/>` + cross(160, 44) + text(160, 112, "Three steps in a box", { size: 27, bold: true, at: "middle" }) + box(160, 170, 270, 190, ["Get a glass,", "fill it and", "drink the water"]) +
    tick(480, 44) + text(480, 112, "One step in each box", { size: 27, bold: true, at: "middle" }) + box(480, 140, 270, 66, ["Get a glass"]) + arrow(480, 206, 258) + box(480, 258, 270, 66, ["Fill it"]) + arrow(480, 324, 376) + box(480, 376, 270, 66, ["Drink the water"]));
}
// Lesson 3: the decision symbol
const bend = (d, x, y) => `<path d="${d}V${y - 12}" stroke="${ARROW}" stroke-width="4" fill="none" stroke-linejoin="round"/><path d="M${x} ${y}l-9 -16h18z" fill="${ARROW}"/>`;
{
  const k = 2.3, x = 230, z = F.size({ type: "decision", text: "Is it raining?" }), h = z.h * k, w = z.w * k, y = 74, right = x + w / 2;
  save("decision-symbol", arrow(x, 8, y) + symbol("decision", "Is it raining?", x, y, k) + arrow(x, y + h, 400) + bend(`M${right} ${y + h / 2}H${right + 90}`, right + 90, 400) +
    text(x + 16, y + h + 46, "Yes", { size: 32, bold: true }) + text(right + 14, y + h / 2 - 14, "No", { size: 32, bold: true }) +
    text(x, 440, "Go this way", { size: 27, bold: true, at: "middle" }) + text(x, 470, "for Yes", { size: 27, bold: true, at: "middle" }) + text(right + 90, 440, "Go this way", { size: 27, bold: true, at: "middle" }) + text(right + 90, 470, "for No", { size: 27, bold: true, at: "middle" }) +
    label(410, 40, x + 62, y + h / 2 - 40) + text(420, 48, "A question", { size: 27, bold: true }));
}
// Lesson 4: two paths that join again
{
  const k = 2, top = 14, z = F.size({ type: "decision", text: "Cheese?" }), h = z.h * k, x = 180, x2 = 480, right = x + z.w * k / 2, p = high("process", "Add cheese", k), y2 = top + h + 62, y3 = y2 + p + 92;
  save("paths-join", symbol("decision", "Cheese?", x, top, k) + arrow(x, top + h, y2) + bend(`M${right} ${top + h / 2}H${x2}`, x2, y2) + text(x + 14, top + h + 36, "Yes", { size: 30, bold: true }) + text(right + 16, top + h / 2 - 12, "No", { size: 30, bold: true }) +
    symbol("process", "Add cheese", x, y2, k) + symbol("process", "Add tomato", x2, y2, k) + arrow(x, y2 + p, y3) + `<path d="M${x2} ${y2 + p}v44H${x + 4}" stroke="${ARROW}" stroke-width="4" fill="none" stroke-linejoin="round"/><circle cx="${x}" cy="${y2 + p + 44}" r="8" fill="#ea580c"/>` +
    symbol("process", "Put the top on", x, y3, k) + text(x + 22, y2 + p + 78, "The paths join here", { size: 27, bold: true, fill: "#c2410c" }) + label(396, y3 + p / 2, 320, y3 + p / 2) + text(404, y3 + p / 2 + 9, "Every time", { size: 27, bold: true }), Math.ceil(y3 + p + 16));
}
// Lesson 5: the parts of a loop
{
  const k = 2, x = 250, p = high("process", "Wash", k), z = F.size({ type: "decision", text: "Clean?" }), h = z.h * k, y1 = 44, y2 = y1 + p + 66, left = x - z.w * k / 2, pw = F.size({ type: "process", text: "Wash" }).w * k / 2, end = y2 + h + 74;
  save("loop-parts", arrow(x, 2, y1) + symbol("process", "Wash", x, y1, k) + arrow(x, y1 + p, y2) + symbol("decision", "Clean?", x, y2, k) + arrow(x, y2 + h, end) +
    `<path d="M${left} ${y2 + h / 2}H70V${y1 + p / 2}H${x - pw - 12}" stroke="#ea580c" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M${x - pw} ${y1 + p / 2}l-16 -9v18z" fill="#ea580c"/>` +
    text(left - 6, y2 + h / 2 + 38, "No", { size: 30, bold: true, at: "end" }) + text(x + 14, y2 + h + 42, "Yes", { size: 30, bold: true }) + symbol("process", "Hang it up", x, end, k) +
    lines([[y1 + p / 2, x + pw + 4, "Do the step"], [y2 + h / 2, x + z.w * k / 2 + 4, "Ask: is it done?"]], 404, 26) + text(404, y2 + h + 42, "The way out", { size: 26, bold: true }) + label(396, y2 + h + 33, x + 74, y2 + h + 33) +
    text(84, y1 + p + 46, "Do it", { size: 27, bold: true, fill: "#c2410c" }) + text(84, y1 + p + 76, "again", { size: 27, bold: true, fill: "#c2410c" }), Math.ceil(end + p + 16));
}
// ---------- Section 2 ----------
const cap = (x, y, t, o) => text(x, y, t, { size: 27, bold: true, ...o }), wrongMark = (x, y) => `<circle cx="${x}" cy="${y}" r="26" fill="#b91c1c"/><path d="M${x - 10} ${y - 10}l20 20m0 -20l-20 20" stroke="#fff" stroke-width="6" stroke-linecap="round"/>`;
const rightMark = (x, y) => `<circle cx="${x}" cy="${y}" r="26" fill="#15803d"/><path d="M${x - 12} ${y + 1}l9 10l16 -19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
const mono = (x, y, t, size, fill, anchor = "middle") => `<text x="${x}" y="${y}" font-size="${size}" font-weight="700" text-anchor="${anchor}" fill="${fill || INK}" font-family="Consolas, Menlo, 'DejaVu Sans Mono', monospace">${esc(t)}</text>`;
const boxOf = (x, y, w, h, name, value) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="#ffffff" stroke="${INK}" stroke-width="4"/><rect x="${x + w / 2 - 70}" y="${y - 26}" width="140" height="48" rx="6" fill="#fde047" stroke="${INK}" stroke-width="3"/>` + text(x + w / 2, y + 8, name, { size: 28, bold: true, at: "middle" }) + mono(x + w / 2, y + h - 30, value, 64);
// Lesson 1: the parallelogram, and what an output says
{
  const k = 2, x = 178, h = high("io", "INPUT Name", k), y1 = 70, y2 = 290;
  save("io-symbol", arrow(x, 4, y1) + symbol("io", "INPUT Name", x, y1, k) + arrow(x, y1 + h, y2) + symbol("io", 'OUTPUT "Hi"', x, y2, k) + arrow(x, y2 + h, y2 + h + 56) +
    lines([[y1 + h / 2, 330, "INPUT", "A value goes in"], [y2 + h / 2, 330, "OUTPUT", "The screen shows it"]], 380, 26));
}
{
  const part = (x, w, t, c) => `<rect x="${x}" y="40" width="${w}" height="70" rx="6" fill="${c}"/>` + mono(x + w / 2, 87, t, 38), down = (x, y) => `<path d="M${x} 116V${y}" stroke="#64748b" stroke-width="3" stroke-dasharray="6 5"/>`;
  save("output-parts", part(20, 150, "OUTPUT", "#dbeafe") + part(186, 202, '"Hello "', "#fde68a") + part(396, 32, ",", "#e2e8f0") + part(444, 120, "Name", "#bbf7d0") +
    down(270, 160) + down(504, 250) + cap(30, 192, "Text in speech marks.") + cap(30, 226, "It shows as it is.") + cap(610, 284, "A variable. No speech marks.", { at: "end" }) + cap(610, 318, "Its value shows: Ana", { at: "end" }) +
    `<rect x="110" y="356" width="420" height="94" rx="10" fill="#0f172a"/>` + mono(320, 417, "Hello Ana", 44, "#facc15"));
}
// Lesson 2: a variable, an assignment, and a new value
save("variable-box", boxOf(60, 150, 230, 190, "Score", "10") + label(362, 156, 256, 150) + cap(372, 148, "The name") + cap(372, 182, "on the box") + label(362, 290, 226, 290) + cap(372, 282, "The value") + cap(372, 316, "in the box") + cap(320, 420, "A variable keeps one value.", { at: "middle", size: 30 }));
{
  const k = 3, x = 320, h = high("process", "Score \u2190 10", k), y = 130, d = (x1, y1, x2, y2) => label(x1, y1, x2, y2);
  save("assignment-parts", symbol("process", "Score \u2190 10", x, y, k) + d(140, 104, 232, y + h / 2 - 22) + cap(120, 60, "Which box?", { at: "middle" }) + cap(120, 94, "Score", { at: "middle" }) + d(520, 104, 425, y + h / 2 - 22) + cap(520, 60, "Which value?", { at: "middle" }) + cap(520, 94, "10", { at: "middle" }) +
    d(320, y + h + 36, 338, y + h / 2 + 20) + cap(320, y + h + 66, "The arrow means: put into", { at: "middle" }) + `<rect x="60" y="396" width="520" height="66" rx="10" fill="#f1f5f9"/>` + cap(320, 439, "Say: put 10 into Score", { at: "middle", size: 32 }));
}
save("new-value", boxOf(40, 110, 190, 170, "Score", "10") + boxOf(410, 110, 190, 170, "Score", "15") + `<path d="M250 200H378" stroke="${ARROW}" stroke-width="6"/><path d="M394 200l-22 -14v28z" fill="${ARROW}"/>` + mono(320, 160, "Score \u2190 15", 23) +
  cap(135, 330, "Before", { at: "middle" }) + cap(505, 330, "After", { at: "middle" }) + cap(320, 400, "The new value goes in.", { at: "middle", size: 30 }) + cap(320, 442, "The old value is gone.", { at: "middle", size: 30, fill: "#b91c1c" }));
// Lesson 3: input, process, output
{
  const k = 2.05, x = 190, a = high("io", "INPUT Number", k), b = high("process", "Answer \u2190 Number * 2", k), y1 = 20, y2 = y1 + a + 76, y3 = y2 + b + 76;
  save("input-process-output", symbol("io", "INPUT Number", x, y1, k) + arrow(x, y1 + a, y2) + symbol("process", "Answer \u2190 Number * 2", x, y2, k) + arrow(x, y2 + b, y3) + symbol("io", "OUTPUT Answer", x, y3, k) +
    [[y1 + a / 2, "Input", "7 goes in"], [y2 + b / 2, "Process", "7 * 2 = 14"], [y3 + a / 2, "Output", "14 comes out"]].map(([y, one, two]) => cap(408, y - 5, one, { size: 31 }) + text(408, y + 27, two, { size: 27 })).join(""), Math.ceil(y3 + a + 20));
}
// Lesson 5: the wrong symbol
{
  const k = 1.7, h = high("process", "OUTPUT Answer", k);
  save("wrong-symbol", `<path d="M320 20V340" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 8"/>` + wrongMark(160, 44) + rightMark(480, 44) + arrow(160, 90, 160) + symbol("process", "OUTPUT Answer", 160, 160, k) + arrow(160, 160 + h, 230 + h) + arrow(480, 90, 160) + symbol("io", "OUTPUT Answer", 480, 160, k) + arrow(480, 160 + h, 230 + h) +
    cap(160, 346, "A rectangle: wrong", { at: "middle" }) + cap(480, 346, "A parallelogram", { at: "middle" }), 360);
}
// ---------- Section 3 ----------
const GREEN = "#15803d", RED = "#b91c1c", mid = { at: "middle" };
// Lesson 1: the parts of a condition
{
  const part = (x, w, t, c) => `<rect x="${x}" y="126" width="${w}" height="76" rx="6" fill="${c}"/>` + mono(x + w / 2, 178, t, 44), up = (x) => `<path d="M${x} 84V120" stroke="#64748b" stroke-width="3" stroke-dasharray="6 5"/>`;
  const row = (y, sum, word, go, c) => `<rect x="30" y="${y}" width="580" height="84" rx="10" fill="#f8fafc" stroke="${c}" stroke-width="3"/>` + mono(140, y + 55, sum, 36) + cap(256, y + 53, word, { size: 32, fill: c }) + cap(384, y + 53, "Follow " + go, { size: 32 });
  save("condition-parts", cap(150, 44, "The variable", mid) + cap(150, 74, "to look at", mid) + cap(360, 44, "The sign:", mid) + cap(360, 74, "more than", mid) + cap(530, 44, "Compare", mid) + cap(530, 74, "with this", mid) + up(150) + up(360) + up(530) +
    part(50, 200, "People", "#bbf7d0") + part(320, 80, ">", "#e9d5ff") + part(480, 100, "10", "#fde68a") + row(252, "11 > 10", "True", "Yes", GREEN) + row(364, "10 > 10", "False", "No", RED));
}
// Lesson 2: one path each time
{
  const k = 1.9, x = 160, top = 58, q = 1.55, z = F.size({ type: "decision", text: "Score >= 50?" }), h = z.h * k, right = x + z.w * k / 2, x2 = 480, y2 = top + h + 70, o = high("io", 'OUTPUT "Pass"', q);
  save("one-path", arrow(x, 4, top) + symbol("decision", "Score >= 50?", x, top, k) + arrow(x, top + h, y2) + bend(`M${right} ${top + h / 2}H${x2}`, x2, y2) + text(x + 14, top + h + 42, "Yes", { size: 32, bold: true }) + text(right + 16, top + h / 2 - 14, "No", { size: 32, bold: true }) +
    symbol("io", 'OUTPUT "Pass"', x, y2, q) + symbol("io", 'OUTPUT "Try again"', x2, y2, q) + cap(x, y2 + o + 44, "50 or more", mid) + cap(x2, y2 + o + 44, "Under 50", mid) + cap(320, y2 + o + 104, "Only one path each time", { at: "middle", size: 31, fill: "#c2410c" }), Math.ceil(y2 + o + 126));
}
// Lesson 3: the edge
{
  const cell = (k, n, yes) => `<rect x="${30 + k * 118}" y="112" width="108" height="96" rx="8" fill="${yes ? "#dcfce7" : "#fee2e2"}" stroke="${yes ? GREEN : RED}" stroke-width="${k === 1 || k === 2 ? 7 : 3}"/>` + mono(84 + k * 118, 158, n, 38) + cap(84 + k * 118, 194, yes ? "Yes" : "No", { at: "middle", fill: yes ? GREEN : RED });
  save("edge-values", mono(320, 62, "Height >= 140", 42) + [138, 139, 140, 141, 142].map((n, k) => cell(k, n, n >= 140)).join("") + `<path d="M261 226V262" stroke="#c2410c" stroke-width="6"/><path d="M261 212l-13 22h26z" fill="#c2410c"/>` +
    cap(320, 298, "The answer changes here.", { at: "middle", size: 32, fill: "#c2410c" }) + cap(320, 346, "139 and 140 are edge values.", { at: "middle", size: 32 }), 400);
}
// Lesson 4: three ranges
{
  const bar = (x, w, c, line, age, pay) => `<rect x="${x}" y="70" width="${w}" height="110" fill="${c}" stroke="${line}" stroke-width="4"/>` + cap(x + w / 2, 118, age, { at: "middle", size: 32 }) + cap(x + w / 2, 160, pay, { at: "middle", size: 29 }), edge = (x, a, b) => `<path d="M${x} 184V226" stroke="#c2410c" stroke-width="5"/><path d="M${x} 180l-11 18h22z" fill="#c2410c"/>` + cap(x, 260, a + " and " + b, { at: "middle", size: 30, fill: "#c2410c" });
  save("ticket-ranges", cap(320, 44, "Age and ticket price", { at: "middle", size: 30 }) + bar(20, 170, "#dcfce7", GREEN, "0 to 4", "pays 0") + bar(190, 230, "#dbeafe", "#1d4ed8", "5 to 15", "pays 6") + bar(420, 200, "#fef9c3", "#a16207", "16 and over", "pays 10") + edge(190, 4, 5) + edge(420, 15, 16) + cap(320, 322, "The edge values of the ranges", { at: "middle", size: 30 }), 360);
}
// Lesson 5: AND and OR, condition by condition
{
  const grid = (name, ages, first, second, word) => {
    const X = [310, 396, 482, 568], cellAt = (x, y, on, big) => `<rect x="${x - 38}" y="${y}" width="76" height="60" rx="8" fill="${on ? "#dcfce7" : "#fee2e2"}" stroke="${on ? GREEN : RED}" stroke-width="${big ? 6 : 2.5}"/>` + (on ? `<path d="M${x - 14} ${y + 31}l10 11l19 -23" fill="none" stroke="${GREEN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>` : `<path d="M${x - 12} ${y + 18}l24 24m0 -24l-24 24" stroke="${RED}" stroke-width="7" stroke-linecap="round"/>`);
    const line = (y, t, f, big) => (big ? cap(24, y + 42, t, { size: 38 }) : mono(24, y + 41, t, 32, null, "start")) + ages.map((a, k) => cellAt(X[k], y, f(a), big)).join("");
    save(name, cap(24, 56, "Age", { size: 34 }) + ages.map((a, k) => mono(X[k], 58, a, 40)).join("") + line(88, first[0], first[1]) + line(166, second[0], second[1]) + `<path d="M20 248H620" stroke="${INK}" stroke-width="3"/>` + line(270, word, (a) => word === "AND" ? first[1](a) && second[1](a) : first[1](a) || second[1](a), true) + cap(320, 388, word === "AND" ? "AND: both must be true" : "OR: one true is enough", { at: "middle", size: 32, fill: "#c2410c" }), 420);
  };
  grid("and-range", [7, 8, 12, 13], ["Age >= 8", (a) => a >= 8], ["Age <= 12", (a) => a <= 12], "AND");
  grid("or-range", [4, 5, 64, 65], ["Age < 5", (a) => a < 5], ["Age >= 65", (a) => a >= 65], "OR");
}
// ---------- Section 4 ----------
// Lesson 1: what happens in Count <- Count - 1, and the four parts of a counting loop
const sumPicture = (name, box, sum, parts, was, now) => save(name, mono(320, 62, box, 34) + `<rect x="30" y="92" width="580" height="78" rx="10" fill="#f1f5f9"/>` + mono(320, 145, sum, 44) + cap(parts[0][0], 208, parts[0][1], mid) + cap(parts[1][0], 208, parts[1][1], mid) + cap(parts[2][0], 208, parts[2][1], mid) +
  boxOf(50, 280, 190, 130, was[0], was[1]) + boxOf(400, 280, 190, 130, now[0], now[1]) + `<path d="M256 345H366" stroke="${ARROW}" stroke-width="6"/><path d="M382 345l-22 -14v28z" fill="${ARROW}"/>` + cap(145, 456, "Before", mid) + cap(495, 456, "After", mid));
sumPicture("counter-parts", "Count \u2190 Count - 1", "5 - 1 = 4", [[150, "Old value"], [320, "Take 1 away"], [494, "New value"]], ["Count", "5"], ["Count", "4"]);
sumPicture("total-parts", "Total \u2190 Total + Price", "4 + 3 = 7", [[150, "Old total"], [320, "Add the price"], [494, "New total"]], ["Total", "4"], ["Total", "7"]);
{
  const k = 1.75, x = 230, a = high("process", "Count \u2190 5", k), z = F.size({ type: "decision", text: "Count = 0?" }), h = z.h * k, y1 = 10, y2 = y1 + a + 50, y3 = y2 + a + 40, y4 = y3 + a + 40, left = x - z.w * k / 2, io = F.size({ type: "io", text: "OUTPUT Count" }).w * k / 2 - 14, end = y4 + h + 52;
  save("counting-loop", symbol("process", "Count \u2190 5", x, y1, k) + arrow(x, y1 + a, y2) + symbol("io", "OUTPUT Count", x, y2, k) + arrow(x, y2 + a, y3) + symbol("process", "Count \u2190 Count - 1", x, y3, k) + arrow(x, y3 + a, y4) + symbol("decision", "Count = 0?", x, y4, k) + arrow(x, y4 + h, end) +
    `<path d="M${left} ${y4 + h / 2}H34V${y2 + a / 2}H${x - io - 12}" stroke="#ea580c" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M${x - io + 2} ${y2 + a / 2}l-16 -9v18z" fill="#ea580c"/>` + text(left - 6, y4 + h / 2 + 36, "No", { size: 28, bold: true, at: "end" }) + text(x + 14, y4 + h + 36, "Yes: go on", { size: 28, bold: true }) +
    [[y1, "1", "Start"], [y2, "2", "Do"], [y3, "3", "Change"], [y4 + h / 2 - a / 2, "4", "Ask"]].map(([y, n, t]) => `<circle cx="454" cy="${y + a / 2}" r="25" fill="#1d4ed8"/>` + text(454, y + a / 2 + 11, n, { size: 30, bold: true, at: "middle", fill: "#ffffff" }) + text(490, y + a / 2 + 11, t, { size: 31, bold: true })).join(""), 580);
}
// Lesson 3: where the No arrow goes
{
  const k = 1.7, q = high("io", "INPUT", k), z = F.size({ type: "decision", text: "Right?" }), h = z.h * k, y1 = 122, y2 = y1 + q + 36, y3 = y2 + q + 36, box = (x, y, t) => `<path d="M${x - 84} ${y}H${x + 104}L${x + 84} ${y + q}H${x - 104}Z" fill="${COLOURS.io[0]}" stroke="${COLOURS.io[1]}" stroke-width="3" stroke-linejoin="round"/>` + mono(x, y + q / 2 + 9, t, 26), orange = (x, y, dir) => `<path d="M${x} ${y}l${-14 * dir} -9v18z" fill="#ea580c"/>`;
  const side = (x, good) => {
    const L = x - z.w * k / 2, X = x - 142, to = good ? y1 : y2, w = 95;
    const mids = good ? "" : arrow(x, y1 + q, y2) + box(x, y2, "OUTPUT"), dy = good ? y2 + 40 : y3;
    return (good ? rightMark : wrongMark)(x, 40) + cap(x, 98, good ? "Back to the input" : "Back to the output", mid) + box(x, y1, "INPUT") + mids + arrow(x, good ? y1 + q : y2 + q, dy) + symbol("decision", "Right?", x, dy, k) + arrow(x, dy + h, dy + h + 46) + text(x + 12, dy + h + 32, "Yes", { size: 24, bold: true }) +
      `<path d="M${L} ${dy + h / 2}H${X}V${to + q / 2}H${x - w - 8}" stroke="#ea580c" stroke-width="4" fill="none" stroke-linejoin="round"/>` + orange(x - w + 2, to + q / 2, 1) + text(X + 6, dy + h / 2 + 34, "No", { size: 24, bold: true });
  };
  save("back-to-the-input", `<path d="M320 16V610" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 8"/>` + side(168, false) + side(488, true) + cap(160, 576, "Checks the same", mid) + cap(160, 608, "answer for ever", mid) + cap(480, 576, "The user can type", mid) + cap(480, 608, "a new answer", mid), 626);
}
// Lesson 4: the parts of a trace table (the pyramid of cans)
{
  const X = [150, 290, 430], W = 140, H = 52, top = 74, rowsOf = [["0", "1", ""], ["1", "2", ""], ["3", "3", ""], ["6", "4", ""], ["10", "5", "10"]];
  save("trace-table-parts", cap(290, 44, "One column for each variable", mid) + ["Cans", "Row", "OUTPUT"].map((t, i) => `<rect x="${X[i]}" y="${top}" width="${W}" height="${H}" fill="#fde047" stroke="${INK}" stroke-width="3"/>` + mono(X[i] + W / 2, top + 36, t, 28)).join("") +
    rowsOf.map((r, j) => r.map((t, i) => `<rect x="${X[i]}" y="${top + H * (j + 1)}" width="${W}" height="${H}" fill="${j ? "#ffffff" : "#dbeafe"}" stroke="${INK}" stroke-width="3"/>` + (t ? mono(X[i] + W / 2, top + H * (j + 1) + 37, t, 32) : "")).join("")).join("") +
    cap(134, top + H + 24, "Starting", { at: "end" }) + cap(134, top + H + 52, "values", { at: "end" }) + `<path d="M138 ${top + 2 * H + 8}h-14V${top + 6 * H - 6}h14" stroke="#c2410c" stroke-width="4" fill="none"/>` + cap(112, top + 4 * H - 8, "A row", { at: "end", fill: "#c2410c", size: 25 }) + cap(112, top + 4 * H + 22, "each", { at: "end", fill: "#c2410c", size: 25 }) + cap(112, top + 4 * H + 52, "time", { at: "end", fill: "#c2410c", size: 25 }) +
    cap(360, 432, "An empty box:", mid) + cap(360, 466, "nothing changed here", mid), 490);
}
// Lesson 5: the spaces show the loop
{
  const y = (n) => 74 + n * 56, code = ["count = 5", "while count > 0:", "    print(count)", "    count = count - 1", 'print("Lift off!")'];
  save("loop-in-python", `<rect x="16" y="22" width="608" height="296" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="3"/><rect x="26" y="${y(2) - 38}" width="588" height="110" rx="8" fill="#ffedd5"/>` +
    [2, 3].map((n) => `<rect x="36" y="${y(n) - 30}" width="72" height="42" rx="4" fill="#fdba74"/>`).join("") + code.map((t, n) => `<text xml:space="preserve" x="36" y="${y(n)}" font-size="32" font-weight="700" fill="${INK}" font-family="Consolas, Menlo, 'DejaVu Sans Mono', monospace">${esc(t)}</text>`).join("") +
    cap(604, y(2) - 2, "In the loop", { at: "end", fill: "#c2410c" }) + `<rect x="30" y="350" width="50" height="34" rx="4" fill="#fdba74"/>` + cap(94, 377, "4 spaces: this line is in the loop", { size: 28 }), 410);
}
console.log("Pictures drawn in images/flowchart-course/");
