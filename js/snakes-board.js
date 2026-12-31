/* Snakes and Ladders, the drawing of the board: SnakesBoard.svg(board) gives one SVG picture. The shapes come from js/snakes-engine.js,
   which also uses them to work out which squares are occupied. One square is 100 units wide. */
(function (g) {
  "use strict";
  const E = g.SnakesEngine, INK = "#2b2a3a";
  const TINTS = { red: ["#ab3a36", "#fff4d0"], gold: ["#dfa126", "#2b2a3a"], blue: ["#9cc7cf", "#2b2a3a"], cream: ["#f3ebc3", "#2b2a3a"], green: ["#b8d9a5", "#2b2a3a"] };   // square, number
  const ORDER = ["blue", "cream", "red", "green", "gold"];   // moved along by two in each row, so no two neighbours match
  const SNAKES = [["#c8322f", "#f0b63a"], ["#3f8f5b", "#f6efc6"], ["#2f7fa3", "#e9f6f2"], ["#e08a1e", "#fff3cf"], ["#7a4fa3", "#f3dcef"], ["#c2487a", "#ffe3ea"], ["#5d7f1f", "#f4e27a"]];
  const RAILS = ["#e9f3f5", "#f7d774", "#ffb0a0", "#c9ecb4", "#cfe4ff", "#f8efcf", "#ffd2ee"];
  const f = (n) => (n * 100).toFixed(1);

  function square(n, card) {
    const c = E.centre(n), x = (c.x - 0.5) * 100, y = (c.y - 0.5) * 100, tint = TINTS[ORDER[(E.colOf(n) + E.rowOf(n) * 2) % 5]];
    return '<rect x="' + x + '" y="' + y + '" width="100" height="100" fill="' + tint[0] + '" stroke="' + INK + '" stroke-width="2"/>' +
      (n === 1 || n === 100 ? '<text class="sl-word" x="' + (x + 50) + '" y="' + (y + 90) + '" fill="' + tint[1] + '">' + (n === 1 ? "START" : "FINISH") + "</text>" : "") +
      (card ? '<g transform="translate(' + (x + 56) + " " + (y + 57) + ') rotate(6)"><rect x="-24" y="-31" width="48" height="62" rx="8" fill="' + INK + '" opacity=".35" transform="translate(3 4)"/><rect x="-24" y="-31" width="48" height="62" rx="8" fill="#fff" stroke="' + INK + '" stroke-width="3.500"/><rect x="-18" y="-25" width="36" height="50" rx="4" fill="#6a35e8"/><text class="sl-q" y="16">?</text></g>' : "");
  }
  // The squares where a snake or ladder runs across the middle, so that it would hide a full card. One that only clips a corner does not count.
  function hidden(board) {
    const lines = board.snakes.map((s) => [E.snakeLine(s, 90), E.thick]).concat(board.ladders.map((l) => [E.ladderLine(l, 90), () => E.LADDER]));
    return new Set(board.cards.filter((n) => { const c = E.centre(n); return lines.some(([line, half]) => line.some((p) => Math.hypot(p.x - c.x, p.y - c.y) < half(p.t) + 0.22)); }));
  }
  // A Question square with part of a snake or ladder across it gets a small card on top, in the bottom right corner, so it can be seen.
  function smallCard(n) {
    const c = E.centre(n);
    return '<g transform="translate(' + (c.x * 100 + 24) + " " + (c.y * 100 + 22) + ') rotate(6)"><rect x="-17" y="-22" width="34" height="44" rx="6" fill="#6a35e8" stroke="#fff" stroke-width="4"/><text class="sl-q" y="12" style="font-size:34px">?</text></g>';
  }
  // Numbers sit in the top left corner, above the snakes and ladders, with an edge in the square's colour so they can always be read.
  function number(n) {
    const c = E.centre(n), tint = TINTS[ORDER[(E.colOf(n) + E.rowOf(n) * 2) % 5]];
    const text = (cls, line) => '<text class="sl-n' + cls + '" x="' + ((c.x - 0.5) * 100 + 6) + '" y="' + ((c.y - 0.5) * 100 + 30) + '" fill="' + tint[1] + '" stroke="' + line + '">' + n + "</text>";
    return text(" sl-n-edge", tint[0]) + text("", tint[1]);   // the second one is a little thicker than the font's own bold
  }
  function ladder(l, i) {
    const a = E.centre(l[0]), b = E.centre(l[1]), dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy), w = E.LADDER - 0.045, nx = -dy / len * w, ny = dx / len * w, colour = RAILS[i % RAILS.length];
    const line = (x1, y1, x2, y2) => "M" + f(x1) + " " + f(y1) + "L" + f(x2) + " " + f(y2); let d = line(a.x + nx, a.y + ny, b.x + nx, b.y + ny) + line(a.x - nx, a.y - ny, b.x - nx, b.y - ny);
    const rungs = Math.max(2, Math.round(len / 0.27));
    for (let k = 0; k < rungs; k++) { const t = (k + 0.5) / rungs, x = a.x + dx * t, y = a.y + dy * t; d += line(x + nx, y + ny, x - nx, y - ny); }
    return '<g fill="none" stroke-linecap="round"><path d="' + d + '" stroke="' + INK + '" stroke-width="13"/><path d="' + d + '" stroke="' + colour + '" stroke-width="7"/></g>';
  }
  function snake(s, i) {
    const line = E.snakeLine(s, 90), pair = SNAKES[i % SNAKES.length], sides = [[], []];
    const at = (k, half) => { const p = line[k], q = line[Math.min(90, k + 1)], o = line[Math.max(0, k - 1)], dx = q.x - o.x, dy = q.y - o.y, d = Math.hypot(dx, dy) || 1; return [[p.x - dy / d * half, p.y + dx / d * half], [p.x + dy / d * half, p.y - dx / d * half]]; };
    line.forEach((p, k) => { const e = at(k, E.thick(p.t) - 0.02); sides[0].push(e[0]); sides[1].unshift(e[1]); });
    const path = (pts) => "M" + pts.map((p) => f(p[0]) + " " + f(p[1])).join("L") + "Z";
    let bands = ""; const step = Math.max(4, Math.round(90 / (s[0] - s[1] > 0 ? Math.hypot(line[90].x - line[0].x, line[90].y - line[0].y) * 3.2 : 9)));
    for (let k = step; k < 86; k += step) { const m = Math.min(90, k + Math.max(1, Math.round(step / 2))), a = at(k, E.thick(line[k].t) - 0.035), b = at(m, E.thick(line[m].t) - 0.035); bands += i % 2 ? "M" + f(a[0][0]) + " " + f(a[0][1]) + "L" + f(line[m].x) + " " + f(line[m].y) + "L" + f(a[1][0]) + " " + f(a[1][1]) + "Z" : path([a[0], b[0], b[1], a[1]]); }
    const h = line[0], n = line[5], turn = Math.atan2(h.y - n.y, h.x - n.x) * 180 / Math.PI;   // the head looks away from the body
    return '<path d="' + path(sides[0].concat(sides[1])) + '" fill="' + pair[0] + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/><path d="' + bands + '" fill="' + pair[1] + '"/>' +
      '<g transform="translate(' + f(h.x) + " " + f(h.y) + ") rotate(" + turn.toFixed(1) + ')"><path d="M22 0H36M36 0l7-5M36 0l7 5" fill="none" stroke="#d3262b" stroke-width="3.500" stroke-linecap="round"/>' +
      '<path d="M-20-13C-10-24 14-20 24-8c4 5 4 11 0 16C14 20-10 24-20 13z" fill="' + pair[0] + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/><circle cx="4" cy="-10" r="6.500" fill="#fff" stroke="' + INK + '" stroke-width="2"/><circle cx="4" cy="10" r="6.500" fill="#fff" stroke="' + INK + '" stroke-width="2"/><circle cx="6" cy="-10" r="3" fill="' + INK + '"/><circle cx="6" cy="10" r="3" fill="' + INK + '"/></g>';
  }
  function svg(board) {
    const cards = new Set(board.cards), covered = hidden(board), all = Array.from({ length: 100 }, (_, i) => i + 1); let edge = "";
    for (let i = 0; i < 40; i++) { const x = i * 25, c = i % 2 ? "#ab3a36" : "#35484b"; edge += '<path fill="' + c + '" d="M' + x + "-4h25l-12.500-17zM" + x + " 1004h25l-12.500 17zM-4 " + x + "v25l-17-12.500zM1004 " + x + 'v25l17-12.500z"/>'; }
    return '<svg class="sl-svg" viewBox="-30 -30 1060 1060" role="img" aria-label="Board with squares 1 to 100, ' + board.snakes.length + " snakes, " + board.ladders.length + " ladders and " + board.cards.length + ' Question squares">' +
      '<rect x="-29" y="-29" width="1058" height="1058" rx="22" fill="#f6eeca" stroke="' + INK + '" stroke-width="2"/>' + edge + all.map((n) => square(n, cards.has(n) && !covered.has(n))).join("") + '<rect width="1000" height="1000" fill="none" stroke="' + INK + '" stroke-width="5"/>' +
      board.ladders.map(ladder).join("") + board.snakes.map(snake).join("") + board.cards.filter((n) => covered.has(n)).map(smallCard).join("") + all.map(number).join("") + "</svg>";
  }
  // Where a playing piece stands, as a share of the picture's width and height.
  const place = (p) => ({ x: (p.x * 100 + 30) / 1060, y: (p.y * 100 + 30) / 1060 });
  g.SnakesBoard = { svg: svg, place: place };
})(globalThis);
