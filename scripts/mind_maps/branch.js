// Lays out the tree on both sides of the centre and draws the curved branches.
const W = 1587, H = 1122, EDGE = 16, TOP = 14, BOTTOM = 14, GUTTER = 120;   // GUTTER: centre line to the topic boxes
const CX = W / 2 + 58;                     // the centre sits a little to the right: the left side has longer lines
let side = "R";
const svg = document.getElementById("lines"), nodes = [];
const PARENT_MAX = [104, 92, 84, 78];        // widest a branch label may be at each level

function make(node, depth, colour) {
  const el = document.createElement("div");
  el.className = "n" + (depth === 0 ? " topic" : node.kids.length ? " parent" : "");
  el.style.setProperty("--c", colour);
  el.innerHTML = node.html;
  document.body.append(el);
  node.el = el; node.depth = depth; node.colour = colour;
  nodes.push(node);
  node.kids.forEach(k => make(k, depth + 1, colour));
}

// x = distance from the centre line to the inner edge of the node
function measure(node, x, gap) {
  const room = (side === "R" ? W - CX : CX) - EDGE - x;
  node.el.style.maxWidth = (node.kids.length ? Math.min(PARENT_MAX[node.depth], room) : room) + "px";
  if (node.kids.length) node.el.style.width = "min-content", node.el.style.width = Math.min(PARENT_MAX[node.depth], Math.max(node.el.offsetWidth, 0)) + "px";
  node.x = x; node.w = node.el.getBoundingClientRect().width; node.h = node.el.getBoundingClientRect().height;
  const kidGap = node.depth === 0 ? gap.sub : node.depth === 1 && node.kids.some(k => k.kids.length) ? gap.leaf * 1.6 : gap.leaf;
  node.gap = kidGap;
  const inner = node.kids.reduce((s, k) => s + measure(k, x + node.w + gap.x, gap), 0) + kidGap * Math.max(0, node.kids.length - 1);
  node.inner = inner;
  return node.total = Math.max(node.h, inner);
}

function place(node, top) {
  let y = top + (node.total - node.inner) / 2;
  node.kids.forEach(k => { place(k, y); y += k.total + node.gap; });
  const a = node.kids[0], b = node.kids[node.kids.length - 1];
  node.y = node.kids.length ? Math.min(Math.max((a.y + a.h / 2 + b.y + b.h / 2) / 2 - node.h / 2, top), top + node.total - node.h) : top + (node.total - node.h) / 2;
}

const path = (d, colour, width, fill = "none") => {
  const p = document.createElementNS("http://www.w3.org/2000/svg", "path");
  p.setAttribute("d", d); p.setAttribute("fill", fill);
  if (fill === "none") { p.setAttribute("stroke", colour); p.setAttribute("stroke-width", width); }
  svg.append(p);
};

function tryFit(size) {
  document.body.style.fontSize = size + "px";
  const gap = { leaf: 1.3, sub: 4.5, x: 17 }, spare = {};
  for (side of ["R", "L"]) {
    const ts = TOPICS.filter(t => t.side === side);
    const used = ts.reduce((s, t) => s + measure(t, GUTTER, gap), 0);
    spare[side] = (H - TOP - BOTTOM - used) / (ts.length - 1);
  }
  return spare;
}

function draw() {
  TOPICS.forEach(t => make(t, 0, t.colour));
  let size = 13, spare;
  while (size > 8 && (spare = tryFit(size), Math.min(spare.R, spare.L) < 11)) size -= 0.02;
  const cy = (TOP + H - BOTTOM) / 2, s = { R: 1, L: -1 };
  for (const side of ["R", "L"]) {
    let y = TOP;
    TOPICS.filter(t => t.side === side).forEach(t => { place(t, y); y += t.total + spare[side]; });
  }
  const X = (side, d) => CX + s[side] * d;
  const centre = document.getElementById("centre");
  centre.style.left = CX + "px"; document.getElementById("logo").style.left = document.getElementById("foot").style.left = CX + "px"; centre.style.top = cy + "px";
  TOPICS.forEach(t => {
    const sd = t.side, ty = t.y + t.h / 2, k = (ty - cy) / (H / 2);
    // tapered main branch: thick at the centre, thin at the topic box
    const x0 = X(sd, 30 + 40 * (1 - Math.abs(k))), y0 = cy + k * 40, x1 = X(sd, t.x), mx = X(sd, 78), t0 = 5.5, t1 = 1.8;
    path(`M${x0 - t0} ${y0} C${x0} ${(y0 + ty) / 2} ${mx - 20 * s[sd]} ${ty - t1} ${x1} ${ty - t1} L${x1} ${ty + t1} C${mx - 8 * s[sd]} ${ty + t1} ${x0 + 2 * t0} ${(y0 + ty) / 2} ${x0 + t0} ${y0} Z`, 0, 0, t.colour);
    (function walk(n) {
      n.el.style.left = (sd === "R" ? X(sd, n.x) : X(sd, n.x + n.w)) + "px";
      n.el.style.top = n.y + "px";
      const out = X(sd, n.x + n.w), ny = n.depth === 0 ? n.y + n.h / 2 : n.y + n.h;
      if (n.depth > 0) path(`M${X(sd, n.x)} ${n.y + n.h} H${out}`, n.colour, n.kids.length ? 1.8 : 0.9);
      n.kids.forEach(c => {
        const cx = X(sd, c.x), y = c.y + c.h, m = (out + cx) / 2;
        path(`M${out} ${ny} C${m} ${ny} ${m} ${y} ${cx} ${y}`, n.colour, n.depth === 0 ? 1.8 : 1.1);
      });
      n.kids.forEach(walk);
    })(t);
  });
  let bad = 0;
  nodes.forEach((a, i) => {
    const r = a.el.getBoundingClientRect();
    if (r.left < 4 || r.right > W - 4 || r.top < 4 || r.bottom > H - 4 || a.el.scrollWidth > a.el.clientWidth + 1) { bad++; console.log("out", a.html); }
    nodes.slice(i + 1).forEach(b => { const q = b.el.getBoundingClientRect(); if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 1 && q.top < r.bottom - 1) bad++; });
  });
  return { textPx: +size.toFixed(2), textPt: +(size * .75).toFixed(1), spareRight: Math.round(spare.R), spareLeft: Math.round(spare.L), problems: bad };
}
