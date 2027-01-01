// Places every page: three columns round the centre oval, pills joined to it by coloured branches. Returns a report for each page.
// A page can fix its columns with "=== page 1 / 2 ^ 1 / 1": sections on the left / above ^ below the oval / on the right.
() => [...document.querySelectorAll('.page')].map(page => {
  const W = page.clientWidth, H = page.clientHeight, big = W > 1300;
  const M = big ? 30 : 23, GAP = 10, PILL = 32, FOOT = 18, LANE = 9, TOP = M, BOTTOM = H - M;
  const secs = [...page.querySelectorAll('section')].map(el => ({
    el, pill: el.querySelector('.pill'), rows: [...el.querySelectorAll('.row')], c: getComputedStyle(el).getPropertyValue('--c') }));
  const hub = page.querySelector('.hub'), foot = page.querySelector('.foot'), lines = page.querySelector('.lines');
  const problems = [], HUBH = big ? 118 : 96;
  const heights = (s, w) => { s.h ||= {}; return s.h[w] ||= s.rows.map(r => { r.style.width = w + 'px'; return Math.ceil(r.getBoundingClientRect().height); }); };
  const fits = (s, w) => { s.f ||= {}; if (w in s.f) return s.f[w]; heights(s, w); s.rows.forEach(r => r.style.width = w + 'px');
    return s.f[w] = s.pill.offsetWidth <= w && s.rows.every(r => [...r.querySelectorAll('.card')].every(c => c.scrollWidth <= c.clientWidth + 1))
      && s.rows.every(r => [...r.querySelectorAll('.diagram')].every(g => g.getBoundingClientRect().width >= .88 * g.getAttribute('width'))); };   // diagrams stay readable
  const secH = (s, w) => heights(s, w).reduce((a, h) => a + h + GAP, 0) + PILL;
  const SEP = 14;                                       // smallest gap between two sections in a column
  const sum = (list, w) => list.reduce((a, s) => a + secH(s, w), 0) + Math.max(0, list.length - 1) * SEP;

  // 1. Choose the columns: reading order is left, centre (above, below), right; the best plan has the shortest tallest column.
  const n = secs.length, plans = [], fixed = page.dataset.layout.match(/(\d+)\s*\/\s*(\d+)\s*\^\s*(\d+)\s*\/\s*(\d+)/);
  if (fixed) plans.push(fixed.slice(1).map(Number));
  else for (let l = 0; l <= n; l++) for (let t = 0; l + t <= n && t < 2; t++) for (let b = 0; l + t + b <= n && b < 2; b++) plans.push([l, t, b, n - l - t - b]);
  let best = null;
  const step = big ? 15 : 12, min = big ? 300 : 225;
  const tryPlan = (plan, as, ds) => {
    const [l, t, b, r] = plan;
    if (n >= 3 && (!l || !r || !(t + b)) && !fixed) return;
    const L = secs.slice(0, l), T = secs.slice(l, l + t), B = secs.slice(l + t, l + t + b), R = secs.slice(l + t + b);
    const g1 = l ? 24 + LANE * l : 0, g2 = r ? 24 + LANE * r : 0, free = W - 2 * M - g1 - g2;
    for (const a of l ? as : [0]) for (const d of r ? ds : [0]) {
      const c = free - a - d; if ((l && a < min) || (r && d < min)) continue;
      if (c < (big ? 380 : 300)) continue;
      const room = BOTTOM - TOP;
      const hl = l ? sum(L, a) / room : 0, hr = r ? sum(R, d) / room : 0;
      const hc = (sum(T, c) + sum(B, c) + HUBH + (t ? 16 : 0) + (b ? 16 : 0) + FOOT) / room;
      const top = Math.max(hl, hr, hc), narrow = (l ? Math.max(0, 430 - a) : 0) + (r ? Math.max(0, 430 - d) : 0),
        score = Math.max(top, .97) + (big ? narrow / 1500 : 0) + .15 * (top - Math.min(hl || top, hr || top, hc)) + (t && b ? 0 : .3) + (top > 1 ? 1 + 20 * (top - 1) : 0);
      if (best && score >= best.score) continue;
      if (![...L.map(s => [s, a]), ...[...T, ...B].map(s => [s, c]), ...R.map(s => [s, d])].every(([s, w]) => fits(s, w))) continue;
      best = { score, plan, L, T, B, R, a, c, d, g1, g2, fill: [hl, hc, hr] };
    }
  };
  const range = (from, to, by) => Array.from({ length: Math.floor((to - from) / by) + 1 }, (_, i) => from + i * by);
  plans.forEach(plan => tryPlan(plan, range(min, W / 1.6, step), range(min, W / 1.6, step)));
  if (best) tryPlan(best.plan, range(best.a - 12, best.a + 12, 4), range(best.d - 12, best.d + 12, 4));   // fine tuning
  if (!best) return { info: 'no layout fits', problems: ['No layout: a card, table or pill is too wide for its column'] };
  const { L, T, B, R, a, c, d, g1, g2, fill } = best;
  const xl = M, xc = M + a + g1, xr = W - M - d;

  // 2. Place rows and pills.
  const put = (el, x, y, w) => { el.style.left = x + 'px'; el.style.top = y + 'px'; if (w) el.style.width = w + 'px'; };
  const place = (s, x, w, y, at, side) => {             // at: how many rows stand above the pill
    const hs = heights(s, w); s.x = x; s.w = w; s.cx = x + w / 2; s.side = side; s.y0 = null;
    const pill = () => { const pw = s.pill.offsetWidth, px = side === 'L' ? x + w - pw : side === 'R' ? x : s.cx - pw / 2; put(s.pill, px, y); s.px = px; s.pw = pw; s.py = y + PILL / 2; y += PILL + GAP; };
    s.rows.forEach((r, i) => { if (i === at) pill(); put(r, x, y, w); s.y0 ??= y; s.y1 = y + 12; y += hs[i] + GAP; });
    if (at >= s.rows.length) pill();
    return y - GAP;
  };
  const side = (list, x, w, name) => {
    if (!list.length) return;
    const spare = Math.max(0, BOTTOM - TOP - sum(list, w)), gaps = list.length - 1, each = gaps ? Math.min(spare / gaps, 70) : 0;
    let y = TOP + (spare - each * gaps) / 2;
    list.forEach((s, i) => {
      let at = i ? 0 : s.rows.length;
      if (!gaps) { const hs = heights(s, w); let acc = y, bd = 1e9; at = 0;            // one section: pill at the row gap nearest the oval
        for (let k = 0; k <= hs.length; k++) { const dist = Math.abs(acc + PILL / 2 - (hubY + HUBH / 2)); if (dist < bd) { bd = dist; at = k; } acc += (hs[k] || 0) + GAP; } }
      y = place(s, x, w, y, at, name) + SEP + each;
    });
  };
  const used = sum(T, c) + sum(B, c) + HUBH + (T.length ? 16 : 0) + (B.length ? 16 : 0) + FOOT;
  const spare = Math.max(0, BOTTOM - TOP - used), near = Math.min(spare / ((T.length ? 1 : 0) + (B.length ? 1 : 0) || 1), 46);
  let y = TOP + (spare - near * ((T.length ? 1 : 0) + (B.length ? 1 : 0))) / 2;
  T.forEach((s, i) => { y = place(s, xc, c, y, s.rows.length, 'T') + (i < T.length - 1 ? SEP : 16 + near); });
  const hubW = Math.min(c - 20, big ? 390 : 372), hubY = y, hx = xc + c / 2;
  put(hub, hx - hubW / 2, y, hubW); hub.style.height = HUBH + 'px'; y += HUBH;
  B.forEach((s, i) => { y = place(s, xc, c, y + (i ? SEP : 16 + near), 0, 'B'); });
  put(foot, xc, Math.max(y + 2, BOTTOM - FOOT + 2));
  side(L, xl, a, 'L'); side(R, xr, d, 'R');

  // 3. Draw the branches.
  const hy = hubY + HUBH / 2, out = [], lanes = [];
  const path = (d, w, col) => out.push(`<path d="${d}" fill="none" stroke="${col}" stroke-width="${w}"/>`);
  for (const s of secs) {
    path(`M${s.cx} ${Math.min(s.y0 + 12, s.py)}V${Math.max(s.y1, s.py)}`, 3.4, s.c);
    if (s.side === 'L' || s.side === 'R') path(`M${s.px + s.pw / 2} ${s.py}H${s.cx}`, 3.4, s.c);
    for (const r of s.rows) if (r.classList.contains('pair')) {
      const box = r.getBoundingClientRect(), P = page.getBoundingClientRect(), top = box.top - P.top;
      [...r.children].forEach((col, k) => [...col.children].forEach(cd => {
        const q = cd.getBoundingClientRect(), yy = q.top - P.top + 14, edge = (k ? q.left : q.right) - P.left;
        path(`M${edge} ${yy}Q${s.cx} ${yy} ${s.cx} ${yy + 12}`, 2.6, s.c); s.y1 = Math.max(s.y1, yy + 12);
        path(`M${s.cx} ${top}V${yy + 12}`, 3.4, s.c);
      }));
    }
  }
  const centre = [...T, ...B];
  [[T, s => s.py], [B, s => s.py]].forEach(([list]) => list.forEach((s, i) => {
    const direct = list === T ? i === list.length - 1 : i === 0;
    if (direct) path(`M${hx} ${hy}V${s.py}`, 6.8, s.c);
    else problems.push(`"${s.pill.textContent}" is hidden behind another centre section: put at most one section above and one below the oval`);
  }));
  for (const [list, name] of [[L, 'L'], [R, 'R']]) {
    const sgn = name === 'L' ? -1 : 1, inner = name === 'L' ? xc : xc + c, k = list.length;
    const up = list.filter(s => s.py < hy), down = list.filter(s => s.py >= hy);
    const order = [...up, ...down], r = 10;
    order.forEach((s, i) => {
      // higher pills use the lane nearest the oval; lower pills mirror that
      const lane = s.py < hy ? i : order.length - 1 - i, x = inner + sgn * (12 + LANE * lane), from = hy + (i - (k - 1) / 2) * LANE;
      const end = name === 'L' ? s.px + s.pw - 12 : s.px + 12, v = Math.sign(s.py - from), rr = Math.min(r, Math.abs(s.py - from) / 2, Math.abs(end - x));
      path(rr < 1 ? `M${hx} ${from}H${end}` : `M${hx} ${from}H${x - sgn * rr}Q${x} ${from} ${x} ${from + v * rr}V${s.py - v * rr}Q${x} ${s.py} ${x + sgn * rr} ${s.py}H${end}`, 5.3, s.c);
      lanes.push([x, Math.min(from, s.py), Math.max(from, s.py), s]);
    });
  }
  lines.innerHTML = out.join('');

  // 4. Check: nothing overlaps, leaves the page or is cut off.
  const P = page.getBoundingClientRect(), rel = e => { const q = e.getBoundingClientRect(); return [q.left - P.left, q.top - P.top, q.right - P.left, q.bottom - P.top]; };
  const boxes = [...page.querySelectorAll('.card,.pill,.hub,.foot')].map(e => [e, rel(e), (e.querySelector('h3,h1') || e).textContent.slice(0, 40)]);
  boxes.forEach(([e, q, name], i) => {
    if (q[0] < M - 8 || q[2] > W - M + 8 || q[1] < TOP - 2 || q[3] > BOTTOM + 8) problems.push(`Off the page: "${name}" ends ${Math.round(q[3] - BOTTOM)} px too low`);
    if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 2) problems.push(`Text cut off: "${name}"`);
    for (const [, o, other] of boxes.slice(i + 1)) if (q[0] < o[2] - 1 && o[0] < q[2] - 1 && q[1] < o[3] - 1 && o[1] < q[3] - 1) problems.push(`Overlap: "${name}" and "${other}"`);
    for (const [x, y0, y1, s] of lanes) if (!e.closest('.hub') && x > q[0] - 2 && x < q[2] + 2 && y1 > q[1] && y0 < q[3] && e !== s.pill) problems.push(`Branch of "${s.pill.textContent}" crosses "${name}"`);
  });
  page.querySelectorAll('td,th').forEach(t => { if (t.scrollWidth > t.clientWidth + 1) problems.push(`Table cell cut off: "${t.textContent.slice(0, 40)}"`); });
  const pc = v => Math.round(v * 100) + '%';
  return { info: `left ${L.length} (${a}px, ${pc(fill[0])} full), above ${T.length} / below ${B.length} (${c}px, ${pc(fill[1])}), right ${R.length} (${d}px, ${pc(fill[2])})`, problems };
})
