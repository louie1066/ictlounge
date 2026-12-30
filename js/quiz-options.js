/* Snakes and Ladders: suggests believable wrong answers for questions that do not have enough (js/snakes-setup.js shows them for
   checking). No page code here, so it can be tested on its own: scripts/test_quiz_options.js.
   QuizOptions.index(parts) reads the site's question bank and key words once. parts = [{ quiz: [{ n, qs }], cards: [{ n, t }] }, ...],
   the files in tools/quiz-sets and tools/card-sets. QuizOptions.suggest(question, need, index, others) gives up to "need" wrong
   answers, best first. It gives fewer when it cannot find good ones, and then the page asks the user to write their own.

   Where they come from, best first:
   1. FAMILIES below: terms students often mix up, checked by hand. To improve a topic, add a line there.
   2. The bank: words that stand beside the same right answer in questions people wrote ("Router" beside "Switch" and "Hub")
   3. Key words from the same unit as the right answer
   4. Right answers to the user's other questions
   5. For a plain number: the slips people make (double, half, 1,000 for 1,024)
   Then each one must look like the right answer (length, form, kind) and must not be another name for it, or right as well. */
(function (g) {
  "use strict";
  const STOP = new Set("a an the of to in on for and or is are was were be been it its this that these those which what who whom whose when where why how does do did can could would should will with by from as at into not no you your they their there has have had one two used use uses using most best main called name term word means mean meaning matches following between than more some any each all".split(" "));
  const tidy = (s) => String(s == null ? "" : s).replace(/\s+/g, " ").trim();
  const key = (s) => tidy(s).toLowerCase().replace(/^(an?|the) /, "").replace(/\s*\([^)]*\)/g, "").replace(/[^\p{L}\p{N}+#.%/<>*=-]+/gu, " ").replace(/[.\s]+$/, "").trim();
  const stem = (w) => w.replace(/(ies)$/, "y").replace(/(sses|shes|ches|xes)$/, (m) => m.slice(0, -2)).replace(/([^s])s$/, "$1").replace(/(ing|ed)$/, "");
  const topic = (s) => new Set(key(s).split(/[\s/-]+/).filter((w) => w.length > 2 && !STOP.has(w)).map(stem));
  const overlap = (a, b) => { let n = 0; a.forEach((w) => { if (b.has(w)) n++; }); return n ? n / Math.sqrt(a.size * b.size) : 0; };
  const count = (s) => s.split(/\s+/).length;
  const number = (s) => /^[£$€]?\s?-?[\d,]+(\.\d+)?\s?(%|[a-zA-Z°]{1,12})?$/.test(s);
  const acronym = (s) => /^[A-Z][A-Z0-9/.-]{1,6}s?$/.test(s);
  const initials = (s) => key(s).split(/[\s-]+/).filter((w) => !/^(of|the|and|for|a|to|in)$/.test(w)).map((w) => w[0]).join("");
  // What kind of words these are. Wrong answers of a different kind give the right one away.
  const form = (s) => (number(s) ? "number" : acronym(s) ? "acronym" : /^(to )?[a-z]+ing\b/i.test(s) && !/^(string|thing|king|ring|spring|morning|evening|building|ceiling)\b/i.test(s) ? "ing" : /^(it|they|you|he|she|we|because|so|by|to|if|when)\b/i.test(s) ? "start:" + s.split(" ")[0].toLowerCase() : /^<.+>$/.test(s) ? "tag" : count(s) > 4 ? "phrase" : "term");

  // One family on each line, separated by commas: each term can be a wrong answer for the others. "RAM: ROM, HDD" works one way only, for
  // when a term would also be right the other way round. Only terms that are clearly different things: never two names for one thing.
  const FAMILIES = `
Router, Switch, Hub, Bridge, Wireless access point, Modem, Network interface card, Repeater
LAN: WAN, PAN, VPN
WAN: LAN, WLAN, PAN, VPN
WLAN: WAN, PAN, VPN
Local area network, Wide area network, Personal area network, Virtual private network
Intranet, Extranet, Internet, World Wide Web
MAC address, IP address, Port number, Web address
Bus, Star, Ring, Mesh
HTTP: FTP, SMTP, DNS, POP3
HTTPS: HTTP, FTP, SMTP, DNS
FTP, SMTP, DNS, HTTP
POP3: SMTP, FTP, DNS, HTTP
IMAP: SMTP, FTP, DNS, HTTP
Ethernet cable, Fibre optic cable, Coaxial cable, USB cable
Bluetooth, Wi-Fi, NFC, RFID, Infrared
RAM: ROM, EEPROM, HDD, SSD
ROM: RAM, HDD, SSD, USB
Random access memory, Read-only memory, Virtual memory, Cache memory, Flash memory
SSD: HDD, DVD, CD-ROM
HDD: SSD, DVD, CD-ROM, RAM
Solid-state drive, Hard disk drive, Magnetic tape drive, Optical disc drive
Bit, Nibble, Byte, Kibibyte, Mebibyte, Gibibyte
Kilobyte, Megabyte, Gigabyte, Terabyte, Petabyte
ALU, CU, MAR, MDR, PC, ACC, CIR
Arithmetic logic unit, Control unit, Program counter, Accumulator, Memory address register, Memory data register
Fetch, Decode, Execute, Store
Data bus, Address bus, Control bus
Ransomware, Spyware, Adware, Worm, Virus, Trojan horse, Rootkit
Phishing, Pharming, Smishing, Vishing, Hacking, Card cloning
Firewall, Antivirus software, Encryption, Two-factor authentication, Biometrics, Digital certificate
Primary key, Foreign key, Composite key, Secondary key
Field, Record, Table, Query, Form, Report
Range check, Length check, Type check, Presence check, Format check, Check digit
Validation, Verification, Normalisation, Authentication
<h1>, <h6>, <head>, <title>, <header>, <strong>
<ul>, <ol>, <li>, <dl>
<a>, <link>, <img>, <src>
<table>, <tr>, <td>, <th>
SELECT, WHERE, FROM, ORDER BY, GROUP BY, HAVING
SUM, COUNT, AVERAGE, MAX, MIN, COUNTIF
VLOOKUP, HLOOKUP, COUNTIF, SUMIF
Integer, Real, Boolean, Char, String
Sequence, Selection, Iteration, Recursion
Compiler, Interpreter, Assembler, Linker
Syntax error, Logic error, Runtime error, Rounding error
Linear search, Binary search, Bubble sort, Merge sort, Insertion sort
AND gate, OR gate, NOT gate, NAND gate, NOR gate, XOR gate
AND, OR, NOT, NAND, NOR, XOR
Variable, Constant, Array, Parameter, Function
Procedure: Variable, Constant, Array, Parameter
Light sensor, Pressure sensor, Temperature sensor, Moisture sensor, Proximity sensor, pH sensor
Barcode reader, Magnetic stripe reader, RFID reader, QR code scanner, Optical mark reader, Chip and PIN reader
OCR, OMR, MICR, RFID
Laser printer, Inkjet printer, Dot matrix printer, 3D printer, Graph plotter
Parallel running, Direct changeover, Pilot running, Phased implementation
Operating system, Utility software, Application software, Device driver, Firmware
JPEG, PNG, GIF, BMP, SVG
CSV, PDF, RTF, TXT, DOCX
Mitochondria, Ribosomes, Nucleus, Chloroplasts, Vacuole, Cell membrane
Nucleus, Cytoplasm, Cell membrane, Cell wall, Vacuole
Arteries, Veins, Capillaries, Venules
Artery, Vein, Capillary, Venule
Left atrium, Right atrium, Left ventricle, Right ventricle
Red blood cells, White blood cells, Platelets, Plasma
Oxygen, Carbon dioxide, Nitrogen, Hydrogen, Argon, Methane
Osmosis, Diffusion, Active transport, Transpiration
Photosynthesis, Respiration, Transpiration, Digestion, Fermentation
Amylase, Protease, Lipase, Maltase
Carbohydrates, Proteins, Fats, Vitamins, Minerals
Stomach, Small intestine, Large intestine, Oesophagus, Pancreas, Liver
Trachea, Bronchi, Bronchioles, Alveoli, Diaphragm
Mitosis, Meiosis, Fertilisation, Mutation
Stigma, Style, Ovary, Anther, Filament
Xylem, Phloem, Stomata, Root hair
Producer, Primary consumer, Secondary consumer, Decomposer
Solid, Liquid, Gas, Plasma
Melting, Freezing, Evaporation, Condensation, Sublimation
Filtration, Distillation, Evaporation, Chromatography, Crystallisation
Proton, Neutron, Electron, Nucleus
Element, Compound, Mixture, Molecule
Current, Voltage, Resistance, Power
Ampere, Volt, Ohm, Watt, Joule
Newton, Joule, Watt, Pascal
Kinetic energy, Thermal energy, Chemical energy, Gravitational potential energy, Elastic potential energy
Conduction, Convection, Radiation, Insulation
Reflection, Refraction, Diffraction, Dispersion
Igneous, Sedimentary, Metamorphic
Igneous rock, Sedimentary rock, Metamorphic rock, Molten rock
Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune
Pacific Ocean, Atlantic Ocean, Indian Ocean, Arctic Ocean, Southern Ocean
Pacific, Atlantic, Indian, Arctic
Africa, Asia, Europe, South America, North America, Antarctica
Erosion, Deposition, Transportation, Weathering, Saltation
Hydraulic action, Abrasion, Attrition, Solution
Crust, Mantle, Outer core, Inner core
Meander, Waterfall, Ox-bow lake, Floodplain, Delta, Levee
Canberra, Sydney, Melbourne, Perth, Brisbane
Paris, Lyon, Marseille, Nice
Ottawa, Toronto, Montreal, Vancouver
Rome, Milan, Venice, Naples
Madrid, Barcelona, Seville, Valencia
Brasilia, Rio de Janeiro, Sao Paulo, Salvador
King John, Henry II, Richard I, Edward I
Henry VII, Henry VIII, Edward VI, Mary I, Elizabeth I, James I
Noun, Verb, Adjective, Adverb, Pronoun, Preposition
Simile, Metaphor, Personification, Alliteration, Onomatopoeia
Mean, Median, Mode, Range
Equilateral, Isosceles, Scalene, Right-angled
Acute, Obtuse, Reflex, Right
Pentagon, Hexagon, Heptagon, Octagon, Nonagon
`.trim().split("\n").map((l) => { const [all, one] = l.split(": ").reverse(), list = all.split(",").map((w) => w.trim()); return { for: one ? [one] : list, words: list }; });

  function index(parts) {
    const beside = new Map(), known = new Map(), units = [];   // beside: answer to [{ word, q }], known: answer to what it is right for
    const put = (map, k, v) => { if (!map.has(k)) map.set(k, []); map.get(k).push(v); };
    parts.forEach((part) => {
      (part.quiz || []).forEach((u) => u.qs.forEach((q) => {
        if (!q.w || q.z) return;
        const about = topic(q.q); put(known, key(q.c), about);
        [q.c].concat(q.w).forEach((a, i, all) => all.forEach((b, k) => { if (k !== i) put(beside, key(a), { word: b, about: about, right: i === 0 }); }));
      }));
      (part.cards || []).forEach((u) => {
        const terms = (u.t || []).map((t) => ({ word: t[0], key: key(t[0]), about: topic(t[1]) }));
        terms.forEach((t) => put(known, t.key, t.about));
        if (terms.length > 3) units.push({ keys: new Set(terms.map((t) => t.key)), terms: terms });
      });
    });
    return { beside: beside, known: known, units: units };
  }

  // Another name for the right answer, part of it, or a word the question gives away.
  function tooClose(word, right, question) {
    const a = key(word), b = key(right);
    if (!a || a === b || stem(a) === stem(b)) return true;
    if (number(word) && number(right)) return Number(word.replace(/[^\d.-]/g, "")) === Number(right.replace(/[^\d.-]/g, ""));
    const wa = a.split(/[\s-]+/).map(stem), wb = b.split(/[\s-]+/).map(stem), inside = (x, y) => x.every((w) => y.includes(w));
    if (inside(wa, wb) || inside(wb, wa)) return true;   // "Wireless router" could be right when "Router" is
    if ((acronym(word) && word.toLowerCase() === initials(right)) || (acronym(right) && right.toLowerCase() === initials(word))) return true;
    const both = [word, right].map((s) => (/\(([^)]+)\)/.exec(s) || [])[1]).filter(Boolean).map(key); if (both.includes(a) || both.includes(b)) return true;
    return (" " + key(question) + " ").includes(" " + a + " ");
  }
  // How well it would hide among the answers: 0 means it stands out.
  function likeness(word, right, trusted) {
    if (trusted) return 1;
    if (form(word) !== form(right)) return 0;
    const a = word.length, b = right.length, ratio = Math.min(a, b) / Math.max(a, b), gap = Math.abs(a - b);
    if (gap > 8 && ratio < 0.5) return 0;
    if (count(right) > 4 && ratio < 0.6) return 0;
    let s = 0.5 + ratio / 2;
    if (/[^s]s$/i.test(word) !== /[^s]s$/i.test(right)) s *= 0.75;                       // one thing or several
    if (/^(an?|the) /i.test(word) !== /^(an?|the) /i.test(right)) s *= 0.8;
    if (/^[A-Z][^A-Z]*( [A-Z]|$)/.test(right) !== /^[A-Z][^A-Z]*( [A-Z]|$)/.test(word)) s *= 0.85;
    return s;
  }
  // Capital letters and full stops like the right answer's. Names and short forms such as USB keep theirs.
  function dress(word, right) {
    word = tidy(word).replace(/(\S)\s*\[[^\]]*\]$/, "$1"); if (!/\.$/.test(right)) word = word.replace(/([^.])\.$/, "$1");
    if (acronym(word) || !/^\p{L}\p{Ll}/u.test(word)) return word;
    if (/^\p{Lu}/u.test(right)) return word.charAt(0).toUpperCase() + word.slice(1);
    return word;
  }

  // Slips for a plain number, with the same unit and the same way of writing it.
  function numbers(right) {
    const m = /^([£$€]?\s?)(-?[\d,]+(?:\.\d+)?)(\s?(?:%|[a-zA-Z°]{1,12})?)$/.exec(right); if (!m) return [];
    const n = Number(m[2].replace(/,/g, "")), dec = (m[2].split(".")[1] || "").length, two = n >= 2 && Number.isInteger(Math.log2(n)), out = [];
    if (!Number.isFinite(n)) return [];
    if (!dec && n >= 1000 && n <= 2100 && !m[1] && !m[3] && !two && !m[2].includes(",")) out.push(n - 7, n + 5, n + 12);   // a year
    else if (two && n >= 512) out.push(n === 1024 ? 1000 : n - 1, n / 2, n * 2);
    else if (two) out.push(n * 2, n / 2 >= 2 ? n / 2 : n + 4, n > 4 ? n + 2 : n + 3, n * 4);
    else if (dec) out.push(n + 0.5, n * 2, n / 2, n * 10);
    else if (n >= 100) out.push(n * 1.5, n / 2, n * 2, n * 1.2);
    else if (n >= 10) out.push(n + (n % 10 ? 10 : 5), n - (n % 10 ? 2 : 5), n * 2);
    else out.push(n + 1, n > 1 ? n - 1 : n + 3, n + 2);
    const show = (x) => { let s = dec ? x.toFixed(dec) : String(Math.round(x)); if (m[2].includes(",") || Math.abs(x) >= 1e4) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ","); return m[1] + s + m[3]; };
    return [...new Set(out.filter((x) => (m[3].trim() !== "%" || n > 100 || x <= 100) && x >= 0).map(show))];
  }

  // question = { q, right, wrong: [the ones already written] }, others = the user's other questions [{ q, right }]
  function suggest(question, need, idx, others) {
    const right = tidy(question.right), about = topic(question.q), had = (question.wrong || []).map(tidy), found = new Map();
    if (!right || need < 1) return [];
    const add = (word, points, trusted) => {
      word = dress(word, right); const k = key(word);
      if (word.length > 120 || !k || /\b(all|none|both|neither|either|any) of\b|^(true|false|yes|no|nothing|everything)$/i.test(word)) return;
      if (tooClose(word, right, question.q) || had.some((h) => key(h) === k || tooClose(word, h, ""))) return;
      const like = likeness(word, right, trusted); if (!like) return;
      const now = found.get(k) || { word: word, points: 0 }; now.points = Math.min(now.points + points * like, trusted ? 90 : 28); found.set(k, now);
    };
    FAMILIES.filter((f) => f.for.some((w) => key(w) === key(right))).forEach((f) => f.words.forEach((w) => add(w, 30 + Math.random() * 8, true)));   // a different mix each time
    (idx.beside.get(key(right)) || []).forEach((b) => add(b.word, (b.right ? 6 : 3) + 14 * overlap(about, b.about)));
    const home = idx.units.filter((u) => u.keys.has(key(right)));
    home.forEach((u) => { const mine = u.terms.find((t) => t.key === key(right)).about; u.terms.forEach((t) => add(t.word, 2.5 + 8 * overlap(mine, t.about) + 4 * overlap(about, t.about))); });
    // Another answer from the user's own set, when the questions share words or the set is big enough to be about one topic
    others.forEach((o) => { if (key(o.q) !== key(question.q) && (others.length >= 7 || overlap(about, topic(o.q)) > 0)) add(o.right, 3.5 + 6 * overlap(about, topic(o.q))); });
    if (form(right) === "number") numbers(right).forEach((w, i) => add(w, (Number.isInteger(Math.log2(Number(w.replace(/[^\d.]/g, "")))) || /^10\d\d$/.test(right) ? 22 : 3) - i * 0.2));
    // It may be right as well: the bank or the user's own set has it as the answer to a question very like this one.
    const alsoRight = (k) => (idx.known.get(k) || []).some((t) => t.size > 1 && overlap(about, t) > (form(right) === "number" ? 0.9 : 0.6)) || others.some((o) => key(o.right) === k && overlap(about, topic(o.q)) > 0.75);
    const out = [];
    [...found.entries()].sort((a, b) => b[1].points - a[1].points).forEach(([k, f]) => {
      if (out.length < need && f.points >= 2 && !alsoRight(k) && !out.some((w) => tooClose(f.word, w, ""))) out.push(f.word);
    });
    return out;
  }
  g.QuizOptions = { index: index, suggest: suggest, key: key };
})(globalThis);
