// The project of a section of PowerPoint Advanced as data for scripts/make_powerpoint_advanced_practice.py: the slides at the start and the finished slides.
// Usage: node scripts/dump_powerpoint_advanced.js 3 [which project of the section, from 0]
const M = require("../js/powerpoint-advanced.js");
const P = require("../js/powerpoint-course.js"), fs = require("fs"), n = process.argv[2];
const jobs = JSON.parse(fs.readFileSync(`content/powerpoint-advanced/section-${n}.json`, "utf8")).lessons.flatMap(l => l.steps).filter(s => s.project);
const st = jobs[Number(process.argv[3] || 0)], start = P.startSlides(st.deck), end = P.parseSolution(st.solution, start);
const tidy = l => l.map(s => ({ ...s, pics: s.pics.map(p => ["web", "screenrec", "bottle3", "boat3"].includes(p.pic) ? { ...p, art: M.adv.OWN[p.pic](p) } : p.pic === "smart" ? { ...p, lay: M.adv.smartLay(p) } : p.ad && p.ad.cn && p.ad.cs ? { ...p, route: M.adv.routeOf(p) } : p), looks: Object.fromEntries(Object.keys(s.text).map(b => [b, s.text[b].split("\n").map((t, i) => { const f = (s.fmt[b] || [])[i] || [0, ""]; return { t, m: f[0] || [], f: f[1] }; })])), names: s.pics.map(P.objName), skin: P.readSkin(s.skin) }));
console.log(JSON.stringify({ title: st.title, start: { slides: tidy(start), ad: st.deck.ad || {}, did: {} }, end: { slides: tidy(end.slides), ad: { ...st.deck.ad, ...end.did.ad }, did: end.did } }));
