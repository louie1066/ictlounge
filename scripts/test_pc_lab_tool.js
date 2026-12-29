/* Rules of the activities tool and term (js/pc-lab-tool.js, js/pc-lab-term.js). Run: node scripts/test_pc_lab_tool.js   Expected: "N checks, 0 bad" */
const L = require("../js/pc-lab.js");
let n = 0, bad = 0;
const ok = (c, t) => { n++; if (!c) { bad++; console.log("BAD", t); } };
const cfg = { lab: "tool", title: "T", vars: { a: false, k: "", pw: "admin", n: 5, sec: "open" }, start: "m", want: { a: true, k: "x" },
  pages: { m: { title: "M {n}", nav: "Main", body: [{ p: "Hi {pw}" }, { table: ["N", "V"], rows: [{ id: "x", cells: ["X", "{n}"] }, { id: "y", cells: ["Y", "1"], when: { a: true } }], pick: "k" },
    { button: "go", label: "Go" }, { switch: "A", var: "a", cases: [{ if: { to: true, k: "" }, no: "Pick first." }] }, { input: "Password", var: "pw", cases: [{ if: { to: { not: { } } }, say: "x" }].slice(1).concat([{ if: [{ to: "admin" }, { to: "1234" }], no: "Too easy." }]) }, { choice: "S", var: "sec", options: [["open", "Open"], ["wpa3", "WPA3"]] }] },
    o: { title: "O", body: [{ link: "Back", go: "m" }] } },
  buttons: { go: [{ if: { k: "" }, no: "Choose a drive." }, { if: { k: "x" }, set: { a: true }, add: { n: 2 }, go: "o", say: "Now {n}" }] } };
let m = L.machine(cfg);
ok(!m.act("press", { id: "go" }).ok, "refused without a pick"); ok(!m.act("pick", { var: "k", to: "y" }).ok, "hidden row"); ok(!m.act("turn", { var: "a", on: true }).ok, "switch says no");
ok(m.act("pick", { var: "k", to: "x" }).ok, "pick"); ok(!m.act("type", { var: "pw", text: "1234" }).ok, "bad password"); ok(m.act("type", { var: "pw", text: "seven green pots" }).ok && m.s.v.pw === "seven green pots", "type");
ok(m.act("choose", { var: "sec", to: "wpa3" }).ok && m.s.v.sec === "wpa3", "choose"); const r = m.act("press", { id: "go" }); ok(r.ok && r.message === "Now 7" && m.s.page === "o" && m.s.done, "press");
ok(!m.act("press", { id: "go" }).ok, "button of another page"); ok(m.act("go", { page: "m" }).ok, "link");
let threw = false; try { L.machine({ lab: "tool", title: "x", vars: {}, pages: { m: { body: [{ button: "zz", label: "Z" }] } }, buttons: {} }); } catch (e) { threw = true; } ok(threw, "a missing button is found");
const t = L.machine({ lab: "term", fat32max: 32, vars: { fixed: false }, commands: [{ like: "^sfc /scannow$", cases: [{ if: { fixed: false }, out: ["repaired"], set: { fixed: true } }, { out: ["fine"] }] }],
  disks: [{ n: 0, gb: 238, boot: true, name: "PC", parts: [{ fs: "NTFS", letter: "C", label: "Windows", gb: 238 }] }, { n: 1, gb: 931, name: "backup", parts: [{ fs: "NTFS", letter: "D", label: "Backup", gb: 931 }] }, { n: 2, gb: 29, name: "stick", parts: [{ fs: "exFAT", letter: "E", label: "OLD", gb: 29 }] }] });
const T = (x) => t.act("type", { line: x }), last = (k) => t.s.lines.filter((l) => l.k === k).pop().t;
T("SFC  /scannow"); ok(t.s.v.fixed && t.s.ran[0] === "sfc /scannow", "command"); T("sfc/scannow"); ok(/not recognized/.test(t.s.lines.filter((l) => l.k === "bad")[0].t), "unknown");
["diskpart", "clean"].forEach(T); ok(/no disk selected/.test(last("bad")), "nothing chosen"); ["select disk 0", "clean"].forEach(T); ok(/not allowed/.test(last("bad")) && t.s.disks[0].parts.length === 1, "the boot disk is safe");
["select disk 2", "clean", "create partition primary", "format fs=fat32 quick label=GARDEN", "active", "assign letter=F", "list disk", "exit"].forEach(T);
ok(t.s.disks[2].parts[0].fs === "FAT32" && t.s.disks[2].parts[0].label === "GARDEN" && t.s.disks[2].parts[0].letter === "F" && t.s.mode === "" && String(t.s.wiped) === "2", "stick made");
["diskpart", "select disk 1", "clean", "create partition primary", "format fs=fat32 quick"].forEach(T); ok(/too big/.test(last("bad")), "FAT32 limit"); T("select disk 2"); T("format fs=ntfs quick"); ok(/no volume selected/.test(last("bad")), "another disk: nothing is formatted by mistake"); T("select disk 1"); T("format fs=ntfs quick"); ok(/no volume selected/.test(last("bad")), "choose or make the partition again"); T("clean"); T("create partition primary"); T("format fs=ntfs quick"); ok(t.s.disks[1].parts[0].fs === "NTFS", "ntfs");
const v = L.machine({ lab: "term", files: { "a b.mov": { w: 1920, h: 1080, fps: 30, sec: 60, v: "hevc", a: "aac", vk: 16000, ak: 192 }, "c.mov": { w: 3840, h: 2160, fps: 30, sec: 30, v: "h264", a: "aac", vk: 45000, ak: 192 }, "n.txt": {} } });
const V = (x) => v.act("type", { line: x }), F = v.s.files;
V("ffmpeg -i a b.mov x.mp4"); ok(!v.s.files["x.mp4"], "spaces need quotes"); V('ffmpeg -i "a b.mov" -c copy x.mp4'); ok(v.s.files["x.mp4"].mb === v.s.files["a b.mov"].mb && v.s.files["x.mp4"].v === "hevc", "copy");
V('ffmpeg -i "a b.mov" -c:v libx264 -crf 23 -vf scale=-2:720 -c:a aac -b:a 128k small.mp4'); ok(v.s.files["small.mp4"].w === 1280 && v.s.files["small.mp4"].mb < 40, "smaller " + JSON.stringify(v.s.files["small.mp4"]));
V("ffmpeg -i c.mov small.mp4"); ok(v.s.mode === "ask", "asks"); V("n"); ok(v.s.files["small.mp4"].w === 1280, "kept"); V("ffmpeg -i c.mov small.mp4"); V("y"); ok(v.s.files["small.mp4"].w === 3840, "overwritten");
V("ffmpeg -i c.mov -vf scale=-1:405 odd.mp4"); ok(!v.s.files["odd.mp4"], "odd height"); V("ffmpeg -ss 00:00:10 -to 00:00:20 -i c.mov -an cut.mp4"); ok(v.s.files["cut.mp4"].sec === 10 && !v.s.files["cut.mp4"].a, "cut");
V("mkdir out"); V('for %f in (*.mov) do ffmpeg -i "%f" -crf 26 "out\\%~nf.mp4"'); ok(v.s.files["out/a b.mp4"] && v.s.files["out/c.mp4"], "loop"); V('for %%f in (*.mov) do ffmpeg -i "%%f" "out\\%%~nf.mp4"'); ok(/%%f was/.test(v.s.lines.filter((l) => l.k === "bad").pop().t), "batch signs");
V("dir out"); ok(/c\.mp4/.test(v.s.lines[v.s.lines.length - 1].t), "dir"); V("ffmpeg -i c.mov c.mov"); ok(/in-place/.test(v.s.lines.filter((l) => l.k === "bad").pop().t), "in place"); V("ffmpeg -i c.mov s.mp3"); ok(v.s.files["s.mp3"].a === "mp3" && !v.s.files["s.mp3"].v, "sound only");
ok(m.load(m.save()) && v.load(v.save()), "save and load");
console.log(n + " checks, " + bad + " bad"); process.exit(bad ? 1 : 0);
