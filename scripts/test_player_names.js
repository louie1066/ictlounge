// Tests for js/player-names.js. Run with: node scripts/test_player_names.js
// Words that must be blocked are written in ROT13, so nobody has to read them here.
"use strict";
require("../js/player-names.js");
const P = globalThis.PlayerNames;
const rot = (s) => s.replace(/[a-z]/gi, (c) => String.fromCharCode((c.charCodeAt(0) - (c <= "Z" ? 65 : 97) + 13) % 26 + (c <= "Z" ? 65 : 97)));

const BLOCKED = ["shpx", "SHPX", "ShPx", "s.h.p.x", "s-h-p-x", "s_h_p_x", "shhhpx", "süpx", "shсx", "kkshpxkk", "Shpx_Lbh", "sh_px", "s*px", "zbgureshpxre", "shpxvat", "shpxre", "fuvg", "f~u~v~g", "fuvvvg", "fu1g", "$uvg", "5u!g", "fu|g", "FuVg", "OhyyFuvg", "fuvgurnq", "f*u*v*g", "Fnz_fuvg", "nff", "@ff", "@$$", "n55", "n.f.f", "nff1", "OvtNff", "ovt_nff", "nffubyr", "n$$ubyr", "nefrubyr", "nefr", "phag", "p.h.a.g", "ovgpu", "o1gpu", "8vgpu", "o!gpu", "ovgpurf", "avttre", "a1ttre", "a!tt3e", "av99re", "avttn", "avvvttre", "snttbg", "snt", "s4t", "jnaxre", "j4axre", "jnax", "cravf", "c3avf", "intvan", "qvpxurnq", "q1px", "qvpx", "QvpxFzvgu99", "p0px", "pbpx", "q.v.p.x", "fyhg", "51hg", "f|hg", "juber", "ju0er", "chffl", "chѕfl", "onfgneq", "o4fgneq", "obyybpxf", "gjng", "gvgf", "o00of", "phz", "5rk", "frk", "frkl", "cbea", "c0ea", "encr", "encvfg", "ergneq", "e3gneq", "fcnfgvp", "uvgyre", "U1gy3e", "u.v.g.y.r.e", "Nqbys_Uvgyre", "anmv", "a4mv", "AnmvObl_anmv", "xxx", "fjnfgvxn", "cvff", "penc", "gheq", "jbt", "cnxv", "puvax", "fcvp", "xvxr", "pbba", "qvyqb", "wvmm", "betnfz", "kkk", "oybjwbo", "crqb", "cnrqbcuvyr", "s​hpx", "f u v g", "s h p x", "n f f", "Ovt Nff", "ѕuіg", "аff", "ｆｕｃｋ", "sh px", "lbh ner n qvpx"];
const ALLOWED = ["Hancock", "Babcock", "Peacock", "Cockburn", "Dickson", "Dickinson", "Dickens", "Scunthorpe", "Penistone", "Cassandra", "Cassidy", "Bass", "Grass", "Glass", "Assam", "Hassan", "Massimo", "Therapist", "Sussex", "Essex", "Middlesex", "Titus", "Titan", "Matsushita", "Shitake", "Shiitake", "Nishit", "Harshit", "Akshit", "Rakshit", "Kshitij", "Ishita", "Yamashita", "Kinoshita", "Yoshito", "Dikshit", "Fukuda", "Fuka", "Phuc", "Phúc", "Nigel", "Nigeria", "Niger", "Snigdha", "Analise", "Ana Lisa", "Arsenal", "Arsene", "Buttercup", "Button", "Saturday", "Swank", "Pussycat", "Kumar", "Cumming", "Document", "Cucumber", "Mishti", "Wang", "Wong", "Dong", "Hoare", "Shorer", "Wankhede", "Raper", "Draper", "Grape", "Trapeze", "Constance", "Untamed", "Mike Hunt", "Tom Itsuki", "Class Hit", "Bass Hole Fan", "Van Dyke", "Nazir", "Nazia", "Porntip", "Siriporn", "Spicer", "Pakistan", "Raccoon", "Semenov", "Debugger", "Scrappy", "Saltwater", "Montenegro", "Slutsky", "Pissarro", "Clitheroe", "Prickett", "Sexton", "Analia", "Sean O'Brien", "Mary-Jane", "José", "Zoë", "Владимир", "Ελένη", "李明", "محمد", "Sam 2", "Alex 13", "A. J. Smith", "J.K.", "Ashton","Ashit","Lipshitz","Shital","Sushita","Wankel","Ana L", "Bashir", "Shi Ting", "As Ahmed", "Liam", "Olivia", "Amelia", "Noah", "Muhammad", "Aisha", "Ng", "Xu", "Butt", "Lass Hitomi"];

let total = 0, failed = 0;
const ok = (pass, label) => { total++; if (!pass) { failed++; console.log("FAIL " + label); } };

// Cyrillic look-alikes and full-width letters are not changed by rot(); Latin letters are.
BLOCKED.forEach((w) => ok(P.rude(rot(w)), "should block (ROT13) " + w));
ALLOWED.forEach((w) => ok(!P.rude(w) && P.check(w).why === "", "should allow " + w));

// clean()
[["  Sam   Lee  ", "Sam Lee"], ["Sa\u200bm", "Sa m"], ["A\u202eB", "A B"], ["Tom\u0000\n!", "Tom"], ["<b>Jo</b>", "bJob"], ["Jose\u0301", "Jos\u00e9"],
  ["O'Neil-J.r", "O'Neil-J.r"], ["Abcdefghijklmnopqrstu", "Abcdefghijklmnop"], ["Abcdefghijklmno pq", "Abcdefghijklmno"], ["a @ b", "a b"], [null, ""], [undefined, ""], [42, "42"]]
  .forEach(([v, want]) => ok(P.clean(v) === want, "clean " + JSON.stringify(v) + " gave " + JSON.stringify(P.clean(v))));
ok(P.clean("Abcdefgh", 4) === "Abcd", "clean with max");

// check()
const is = (raw, name, why, max) => { const c = P.check(raw, max); ok(c.why === why && (name === null || c.name === name), "check " + JSON.stringify(raw) + " gave " + JSON.stringify(c)); };
is("", "", ""); is("   ", "", ""); is(null, "", ""); is(undefined, "", "");
is("!!!", "", "name"); is("...", "", "name"); is("\u200b\u200b", "", "name"); is("\ud83d\ude00", "", "name");
is("Priya", "Priya", ""); is("Priya!", "Priya", ""); is("Christopher", "Chris", "", 5);
is(rot("@$$"), null, "rude"); is(rot("$u!g"), null, "rude"); is(rot("Fnz shpx"), null, "rude");
ok(P.usable("Priya") && !P.usable("") && !P.usable("??") && !P.usable(rot("fuvg")), "usable");

// madeUp()
const seq = (...n) => { let i = 0; return () => n[i++ % n.length]; };
ok(P.madeUp(new Set(), seq(0, 0)) === "Turbo Otter", "madeUp first pair");
ok(P.madeUp(new Set(["turbo otter"]), seq(0, 0, 1, 1)) === "Cosmic Panda", "madeUp skips a taken name");
const all = new Set();
for (let i = 0; i < 256; i++) {
  const n = P.madeUp(all, (m) => Math.floor(Math.random() * m));
  ok(!all.has(n.toLowerCase()) && n.length <= 15 && P.clean(n) === n && P.usable(n), "made-up name " + n);
  all.add(n.toLowerCase());
}
ok(!all.has(P.madeUp(all, () => 0).toLowerCase()), "madeUp when every pair is taken");

console.log(BLOCKED.length + " blocked, " + ALLOWED.length + " allowed, " + (total - failed) + "/" + total + " passed");
process.exit(failed ? 1 : 0);
