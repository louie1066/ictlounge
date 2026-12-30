// Tests the wrong answers that Snakes and Ladders suggests (js/quiz-options.js). Build the site first (python3 generate.py),
// because it reads build/tools/quiz-sets and card-sets. Run: node scripts/test_quiz_options.js
const fs = require("fs"), dir = __dirname + "/../build/tools/";
require("../js/quiz-options.js");
const O = globalThis.QuizOptions, read = (f) => (fs.existsSync(dir + f) ? JSON.parse(fs.readFileSync(dir + f)) : []);
const idx = O.index(read("quiz-sets/units.json").map((p) => ({ quiz: read("quiz-sets/" + p.k + ".json"), cards: read("card-sets/" + p.k + ".json") })));
// Questions a teacher might type or upload with only the right answer. None is copied from the bank.
const SAMPLE = [
  ["Which device forwards data packets between different networks?", "Router"], ["Which part of the CPU carries out calculations?", "ALU"], ["Which type of memory loses its contents when the power goes off?", "RAM"],
  ["What do we call software that locks your files and asks for money?", "Ransomware"], ["Which storage device has no moving parts?", "SSD"], ["Which key links two database tables together?", "Foreign key"],
  ["Which tag makes the largest heading on a web page?", "<h1>"], ["Which organelle releases energy in respiration?", "Mitochondria"], ["Which gas do plants take in for photosynthesis?", "Carbon dioxide"],
  ["Which blood vessels carry blood away from the heart?", "Arteries"], ["Which king signed Magna Carta?", "King John"], ["What is the capital of Australia?", "Canberra"], ["Which planet is closest to the Sun?", "Mercury"],
  ["What is the largest ocean on Earth?", "Pacific Ocean"], ["What is wearing away of rock by a river called?", "Erosion"], ["How many bits are in one byte?", "8"], ["How many bytes are in one kibibyte?", "1024"], ["In which year did the Second World War end?", "1945"],
  ["Which sensor would control an automatic street light?", "Light sensor"], ["Which SQL word picks out rows that match a condition?", "WHERE"], ["Which cyber attack uses fake emails to steal passwords?", "Phishing"], ["Which input device reads printed barcodes at a till?", "Barcode reader"]
].map(([q, right]) => ({ q, right }));
let short = 0;
SAMPLE.forEach((s) => { const w = O.suggest(s, 3, idx, SAMPLE.filter((x) => x !== s && process.argv[2] === "set")); if (w.length < 3) short++; console.log((w.length < 3 ? "SHORT " : "      ") + s.q + "  [" + s.right + "]  " + w.join(" | ")); });
console.log(SAMPLE.length - short + " of " + SAMPLE.length + " got three wrong answers.");
// Rules that must hold for every suggestion
let bad = 0; const ok = (yes, what) => { if (!yes) { bad++; console.log("FAIL " + what); } };
SAMPLE.forEach((s) => { const w = O.suggest(s, 3, idx, []); ok(new Set([s.right, ...w].map(O.key)).size === w.length + 1, "repeat in " + s.q); ok(!w.some((x) => /all of|none of/i.test(x)), "all or none in " + s.q); });
ok(!O.suggest({ q: "Which device joins networks?", right: "Router" }, 3, idx, [{ q: "a", right: "Wireless router" }]).includes("Wireless router"), "another kind of router");
ok(O.suggest({ q: "Zblorp?", right: "Quizzaciously" }, 3, idx, []).length === 0, "made-up word");
console.log(bad ? bad + " FAILED" : "All passed."); process.exit(bad ? 1 : 0);
