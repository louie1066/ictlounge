// The project of a section of PowerPoint Expert as data for scripts/make_powerpoint_expert_practice.py: the slides at the start and the finished slides.
// Usage: node scripts/dump_powerpoint_expert.js 3 [which project of the section, from 0]
const M = require("../js/powerpoint-expert.js");
require("../js/powerpoint-vba.js");
const P = require("../js/powerpoint-course.js"), fs = require("fs"), n = process.argv[2];
const jobs = JSON.parse(fs.readFileSync(`content/powerpoint-expert/section-${n}.json`, "utf8")).lessons.flatMap(l => l.steps).filter(s => s.project);
const st = jobs[Number(process.argv[3] || 0)], start = P.startSlides(st.deck), end = P.parseSolution(st.solution, start);
const leaves = n => { if (n.o) { leaves(n.a); if (n.b) leaves(n.b); } else { n.l = M.exp.flat(M.exp.lineOf(n)); } return n; };
const fz = q => { const p = q.ad && (q.ad.mg || q.ad.pts || q.pic === "letters") ? { ...q, ad: JSON.parse(JSON.stringify(q.ad)), ink: M.exp.hexOf(q.ad.zf || "teal") } : q; if (p !== q && p.ad.mg) leaves(p.ad.mg.n); if (p !== q && p.ad.pts) p.outline = M.exp.flat(M.exp.lineOf({ s: "path", pts: p.ad.pts, w: p.w, h: p.h })); return p; };
const own = q => { const p = fz(q); return own1(p); };
const own1 = p => p.pic && M.adv.OWN[p.pic] && p.pic !== "sheet" && p.pic !== "zoom" && p.pic !== "smart" ? { ...p, art: M.adv.OWN[p.pic](p) } : p.pic === "smart" ? { ...p, lay: M.adv.smartLay(p) } : p.ad && p.ad.cn && p.ad.cs ? { ...p, route: M.adv.routeOf(p) } : p;
const tidy = l => l.map(s => ({ ...s, pics: s.pics.map(own), looks: Object.fromEntries(Object.keys(s.text).map(b => [b, s.text[b].split("\n").map((t, i) => { const f = (s.fmt[b] || [])[i] || [0, ""]; return { t, m: f[0] || [], f: f[1] }; })])), names: s.pics.map(P.objName), skin: P.readSkin(s.skin) }));
const ai = (st.deck.ad || {}).aia;   // the practice file starts with the slides that the AI made
console.log(JSON.stringify({ title: st.title, start: { slides: tidy(ai ? P.startSlides({ slides: ai.good }) : start), ad: st.deck.ad || {}, did: {} }, end: { slides: tidy(end.slides), ad: { ...st.deck.ad, ...end.did.ad }, did: end.did } }));
