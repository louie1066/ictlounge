// Player names for the games: the live quiz (worker/quiz-room.js), the board game's room and the board game's page in the browser.
// One file for all three, so it is a plain script: it puts globalThis.PlayerNames there, with no import or export lines.
//   PlayerNames.check(raw, max) gives { name, why }: why is "" (fine), "name" (no letters or digits left) or "rude".
//   clean(value, max), rude(name), usable(name) and madeUp(taken, random) are the parts.
(function (g) {
  "use strict";

  /* ---------- Made-up names (every pair is 15 characters or fewer) ---------- */

  const FIRST = ["Turbo", "Cosmic", "Pixel", "Solar", "Lunar", "Mega", "Rapid", "Binary", "Neon", "Super", "Quantum", "Starry", "Zippy", "Brave", "Clever", "Jolly"];
  const SECOND = ["Otter", "Panda", "Falcon", "Tiger", "Robot", "Comet", "Koala", "Dolphin", "Dragon", "Penguin", "Fox", "Gecko", "Rocket", "Badger", "Owl", "Yak"];

  /* ---------- Word lists ---------- */

  // The lists are written in ROT13 so nobody has to read the words here. The host can also remove a player.
  const words = (s) => s.replace(/[a-z]/g, (c) => String.fromCharCode((c.charCodeAt(0) - 84) % 26 + 97)).trim().split(/\s+/);
  // A letter may be repeated any number of times, but never fewer times than the word has it (so Niger stays allowed).
  const pattern = (w) => w.replace(/(.)\1*/g, (run, c) => c + (run.length > 1 ? "{" + run.length + ",}" : "+"));
  // Strong words are found anywhere inside a name.
  const STRONG = words(
    "shpx spx fuvg phag ovgpu ogpu avttre avttn snttbg jnaxre jnaxvat jnax cravf intvan qvpxurnq nffubyr nefrubyr qhzonff wnpxnff onfgneq juber fyhg chffl " +
    "obyybpx xabournq oryyraq pbpxfhpx phzfubg oybjwbo unaqwbo qvyqb wvmm betnfz znfgheong rwnphyng grfgvpyr fpebghz uragnv ohxxnxr sryyngvb phaavyvathf " +
    "crqbcuvy cnrqbcuvy encvfg ergneq fcnfgvp uvgyre fjnfgvxn fvrturvy kkk "
  ).map((w) => new RegExp(pattern(w), "y"));
  // Short or unclear words sit inside many real names, so they only count as a whole word, or spelled out (a.b.c).
  const WEAK = new RegExp("^(?:" + words(
    "nff nffrf nefr nefrf pbpx pbpxf qvpx qvpxf cevpx cevpxf gjng gjngf gvg gvgf gvggl gvggvrf obbo obbof phz phzf frk frkl nany nahf penc penccl cvff " +
    "cvffrq cvffre cvffvat gheq gheqf ohttre gbffre snt sntf shx shd fug pag xabo pyvg chor chorf frzra avccyr avccyrf ubeal zvys cbea cbeab cbeauho " +
    "cbeafgne crqb cnrqb zbyrfg zbyrfgre encr encrq encrf encvat anmv anmvf anmvfz arbanmv xxx urvy avt arteb pbba pbbaf puvax puvaxf fcvp fcvpf xvxr xvxrf " +
    "cnxv cnxvf jbt jbtf tbbx tbbxf qlxr qlxrf fcnm genaal ubzb ubrf fxnax "
  ).map(pattern).join("|") + ")$");
  const VAN = words("qlxr")[0];   // allowed only after "Van", as in the surname
  // Real names and words that happen to hold a strong word. They are blanked out before the search.
  const ALLOW = new RegExp(words(
    "fphagubecr cravfgbar gurencvfg zngfhfuvg lnznfuvg xvabfuvg zvlnfuvg gnxrfuvg zbevfuvg lbfuvg ubfuvg fuvgnxr fuvvgnxr xfuvg avfuvg evfuvg unefuvg " +
    "vfuvgn lnfuvg nfuvg fjnax jnaxu fyhgfx chfflpng " +
    "yvcfuvg fuvgny fhfuvg jnaxry "
  ).join("|"), "g");

  /* ---------- Reading a name the way a person would ---------- */

  // Cyrillic, Greek and other letters that look like Latin ones, then numbers and symbols used in place of letters.
  const ALIKE = { "а": "a", "в": "b", "е": "e", "к": "k", "м": "m", "н": "h", "о": "o", "р": "p", "с": "c", "т": "t", "у": "y", "х": "x", "ѕ": "s", "і": "i", "ј": "j", "ԁ": "d",
    "α": "a", "β": "b", "ε": "e", "ι": "i", "κ": "k", "ν": "v", "ο": "o", "ρ": "p", "τ": "t", "υ": "u", "χ": "x", "ı": "i", "ł": "l", "ø": "o" };
  const SWAPS = { 0: "o", 3: "e", 4: "a", 5: "s", 7: "t", 8: "b", 9: "g", "@": "a", $: "s", "!": "i", "+": "t" };

  // Splits into words. one: what 1 and | stand for ("i" or "l"), or "" to treat every number and symbol as a gap.
  function split(plain, one) {
    const s = one ? plain.replace(/[1|]/g, one).replace(/[034579@$!+8]/g, (c) => SWAPS[c]) : plain;
    return s.split(/[^\p{L}]+/u).filter(Boolean);
  }

  // True when the words hold a rude word.
  function found(parts) {
    const text = parts.map((p) => p.replace(ALLOW, (w) => "#".repeat(w.length))).join("");
    const edges = [0];
    for (const p of parts) edges.push(edges[edges.length - 1] + p.length);
    // A strong word inside one word counts. Across words it must start and end where words do, so two innocent words
    // that only run together by accident are let through.
    for (const re of STRONG) {
      for (let i = 0; i < text.length; i++) {
        re.lastIndex = i;
        if (!re.test(text)) continue;
        const end = re.lastIndex;
        if (!edges.some((e) => e > i && e < end) || (edges.includes(i) && edges.includes(end))) return true;
      }
    }
    // Short words: one word on its own, or several small pieces that spell it.
    for (let a = 0; a < parts.length; a++) {
      let joined = "", longest = 0;
      if (parts[a - 1] === "van" && parts[a] === VAN) continue;
      for (let b = a; b < parts.length && joined.length < 24; b++) {
        joined += parts[b];
        longest = Math.max(longest, parts[b].length);
        if ((b === a || longest <= 2 || (parts[a].length === 1 && longest <= 3)) && WEAK.test(joined)) return true;
      }
    }
    return false;
  }

  function rude(name) {
    // Accents and invisible characters are taken out first.
    const bare = String(name == null ? "" : name).slice(0, 64).normalize("NFKD").replace(/[\p{M}\p{Cf}]/gu, "");
    const lower = (s) => s.toLowerCase().replace(/[^\u0000-\u007f]/g, (c) => ALIKE[c] || c);
    const plain = lower(bare), humps = lower(bare.replace(/(\p{Ll})(\p{Lu})/gu, "$1 $2"));   // the second reading splits likeThis
    return [split(plain, "i"), split(plain, "l"), split(plain, ""), split(humps, "i")].some(found);
  }

  /* ---------- Cleaning and checking ---------- */

  // Takes out control, zero-width and direction characters and anything that is not a letter, number, space, . ' or -
  function clean(value, max = 16) {
    return String(value == null ? "" : value).replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]+/g, " ").replace(/\s+/g, " ").trim().slice(0, 40)
      .normalize("NFC").replace(/[^\p{L}\p{M}\p{N} .'-]/gu, "").replace(/ +/g, " ").trim().slice(0, max).trim();
  }

  // The filter reads what was typed as well as the cleaned name, because cleaning drops symbols that stand in for letters.
  function check(raw, max) {
    if (!String(raw == null ? "" : raw).trim()) return { name: "", why: "" };
    const name = clean(raw, max);
    if (rude(raw) || rude(name)) return { name, why: "rude" };
    if (!/[\p{L}\p{N}]/u.test(name)) return { name: "", why: "name" };
    return { name, why: "" };
  }
  const usable = (name) => { const c = check(name); return !!c.name && !c.why; };

  // A made-up name that is not in taken (a Set of lower-case names). random(n) gives a whole number from 0 to n - 1.
  function madeUp(taken, random) {
    for (let i = 0; i < 1000; i++) {
      const name = FIRST[random(FIRST.length)] + " " + SECOND[random(SECOND.length)];
      if (!taken.has(name.toLowerCase())) return name;
    }
    for (const a of FIRST) for (const b of SECOND) if (!taken.has((a + " " + b).toLowerCase())) return a + " " + b;   // 256 names
    let n = 2;
    while (taken.has("player " + n)) n++;
    return "Player " + n;
  }

  g.PlayerNames = { check, clean, rude, madeUp, usable };
})(globalThis);
