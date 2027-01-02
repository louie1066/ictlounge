/* Flash Card Builder, part 2: turning study material into front and back pairs (tools/flash-cards.html). No page code here, so it can be
   tested on its own (scripts/test_flash_make.js).
   1. Small helpers   2. Pairs from one line   3. Cards from the blocks of a file (js/flash-read.js)   4. Cards from spreadsheet columns
   5. Ready-made cards   6. Joining lists, without repeats   7. Fill in the blank   8. A key word as a question
   Every word on a card comes from the material. A card is { front, back, kind } and kind is "term", "qa" or "concept". */
(function () {
  "use strict";
  const FRONT = 15, BACK = 40;   // the most words on each side that the rules make

  /* ---------- 1. Helpers ---------- */
  const tidy = (s) => String(s == null ? "" : s).replace(/[\u0000-\u0008\u000b-\u001f\u007f\u200b\ufeff]/g, " ").replace(/\s+/g, " ").trim();
  const words = (s) => (s.match(/\S+/g) || []).length;
  const upper = (s) => (/^[a-z][a-z]*[A-Z]/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1));   // leaves iPad as it is
  const key = (s) => { const k = tidy(s).toLowerCase().replace(/^(an?|the) /, "").replace(/[^\p{L}\p{N}+#*/<>=&|%$.-]+/gu, " ").replace(/[.\s]+$/, "").trim(); return k || tidy(s); };
  const sentences = (s) => (typeof Intl !== "undefined" && Intl.Segmenter ? [...new Intl.Segmenter("en", { granularity: "sentence" }).segment(s)].map((x) => x.segment.trim()) : s.split(/(?<=[.!?])\s+/)).filter(Boolean)
    .reduce((out, x) => { if (out.length && /\b(e\.g|i\.e|etc|vs|no|fig|dr|mr|mrs|approx)\.$/i.test(out[out.length - 1])) out[out.length - 1] += " " + x; else out.push(x); return out; }, []);   // "e.g." does not end a sentence
  // Cuts a long back at the end of a sentence, or at a semicolon. Gives "" when there is nowhere tidy to cut.
  function shorten(s) {
    if (words(s) <= BACK) return s;
    let out = "";
    for (const x of sentences(s)) { if (words(out + " " + x) > BACK) break; out = (out + " " + x).trim(); }
    if (out) return out;
    for (const x of s.split(/;\s+/)) { if (words(out + " " + x) > BACK) break; out = out ? out + "; " + x : x; }
    return out && out !== s ? out : "";
  }
  const SKIP_TERM = /^(for example|example|examples|e\.?g|i\.?e|note|notes|nb|remember|tip|tips|hint|warning|important|task|tasks|activity|homework|exercise|answer|answers|question|questions|q|a|source|sources|figure|fig|table|page|unit|chapter|lesson|section|date|name|class|teacher|aim|aims|objective|objectives|learning objectives|by the end|in this lesson|however|therefore|also|step \d+|\d+|https?|www)\b[\s\d.]*$/i;
  const SKIP_HEAD = /^(introduction|overview|summary|contents|table of contents|objectives?|aims?|learning (objectives|outcomes|aims)|key (words|terms|points)|keywords|glossary|vocabulary|starter|plenary|homework|activity.*|task.*|exercise.*|questions?|answers?|quiz|references|bibliography|sources|slide \d+|page \d+.*|pages \d+.*|chapter \d+|unit \d+|lesson \d+|thank you.*|the end|notes?|examples?|conclusion|more information|further reading|(any )?questions\?)$/i;
  const NOT_SUBJECT = /^(it|this|that|these|those|they|there|he|she|we|you|i|its|their|his|her|our|your|my|here|what|which|who|when|where|why|how|if|all|some|many|most|each|every|both|one|another|other|others|such|and|but|or|so|because|although|while|as|in|on|at|for|to|from|with|by|of|not|no|sometimes|usually|often|today|now|then|only|also|first|second|third|next|finally|another)\b/i;

  function make(front, back, kind) {
    front = tidy(front).replace(/^[\s\u2022*\u25cf\u25aa-]+(?=\p{L})/u, "").replace(/\s*[:\u2013\u2014=]$/, ""); back = tidy(back).replace(/^[:\u2013\u2014=]\s*/, "");
    if (!front || !back || words(front) > FRONT || key(front) === key(back)) return null;
    back = shorten(back); if (!back) return null;
    return { front: upper(front), back: upper(back), kind: kind };
  }

  /* ---------- 2. One line ---------- */
  // "Term - meaning", "Term: meaning", "Term = meaning" or a tab. Gives [front, back] or null.
  function pair(line) {
    const t = String(line).trim(); let m = /^([^\t]+?)\s*\t+\s*(.+)$/.exec(t);
    if (m) return [m[1], m[2].replace(/\t+/g, " ")];
    const s = tidy(t);
    m = /^(.{1,90}?)\s+[-\u2013\u2014=]{1,2}>?\s+(.+)$/.exec(s) || /^([^:]{1,90}?)\s*:\s+(.+)$/.exec(s) || /^([^\u2013\u2014]{1,60}?)[\u2013\u2014](.+)$/.exec(s);
    if (!m) return null;
    const front = m[1].replace(/^(\d+[.)]|[-*\u2022])\s+/, ""), back = m[2];
    if (words(front) > 10 || SKIP_TERM.test(front) || /[.!;]$/.test(front) || !/[\p{L}\p{N}]/u.test(front) || !/[\p{L}\p{N}]/u.test(back)) return null;
    return [front, back];
  }
  // "A router is a device that joins networks." and "A device that joins networks is called a router."
  function defines(sentence) {
    const s = tidy(sentence).replace(/^(\d+[.)]|[-*\u2022])\s+/, ""), end = (x) => x.replace(/[.;:]+$/, "");
    let m = /^(.{1,60}?)\s+(?:stands for|is short for|is an acronym for)\s+(.+?)[.]?$/i.exec(s);
    if (m && words(m[1]) <= 5 && !NOT_SUBJECT.test(m[1])) return { front: "What does " + m[1].replace(/^(The|An?) /, (x) => x.toLowerCase()) + " stand for?", back: m[2], kind: "qa" };
    m = /^((?:An?|The|Any|When|Data|Software|Hardware)\b.{12,}?),?\s+(?:is|are)\s+(?:called|known as|referred to as|named)\s+(?:an?\s+|the\s+)?(.{2,50})$/i.exec(s);
    if (m && words(m[2]) <= 5 && !/,/.test(m[2])) return { front: end(m[2]), back: m[1], kind: "term" };
    m = /^((?:An?|The)\s+)?([^,;:()?!]{2,60}?(?:\s*\([^)]{1,40}\))?)\s+(is|are|means|refers to|is defined as|are defined as|is when|is where|describes)\s+(.{8,})$/i.exec(s);
    if (!m) return null;
    const front = m[2].trim(), verb = m[3].toLowerCase(), rest = m[4];
    if (NOT_SUBJECT.test(front) || words(front) > 5 || /\b(is|are|was|were|can|will|has|have|that|which|who|of the|used|between|than)\b/i.test(front)) return null;
    if (/^(is|are)$/.test(verb) && !/^(an?|the|any|all|when|where|how|one|data|software|hardware|devices?|programs?|small|large|special|electronic|physical|parts?|sets?|groups?|types?|rules?|instructions?|used to|something|someone|information|computers?|systems?|networks?)\b/i.test(rest)) return null;   // "The mouse is broken" is not a meaning
    if (/^(the (same|best|most|main|first|last|next|only|reason|case)|one of the (most|main|best)|a (good|bad|great|lot|problem|risk) )/i.test(rest)) return null;
    return { front: front, back: rest, kind: "term" };
  }

  /* ---------- 3. The blocks of a file ---------- */
  const Q_HEAD = /^(q(uestion)?|front|term|word|key ?words?|vocabulary|concept|name|item|device|command|function|keyword)s?\b/i, A_HEAD = /^(a(nswer)?|back|meaning|definition|description|explanation|what it (does|is|means)|purpose|use|uses|value|function|translation)s?\b/i;
  // Which two columns of a table are the front and the back, and is the first row a heading? { front, back, head }
  function columns(rows) {
    const wide = Math.max(0, ...rows.map((r) => r.length)), top = (rows[0] || []).map(tidy), used = [];
    for (let c = 0; c < wide; c++) { const cells = rows.slice(0, 60).map((r) => tidy(r[c])).filter(Boolean); if (cells.length && !(wide > 2 && cells.slice(1).every((x) => /^\d+[.)]?$/.test(x)))) used.push(c); }   // a column of row numbers is not a side of a card
    const q = top.findIndex((x) => Q_HEAD.test(x) && words(x) <= 4), a = top.findIndex((x, i) => i !== q && A_HEAD.test(x) && words(x) <= 5);
    const front = q >= 0 ? q : used.find((c) => c !== a) || 0, back = a >= 0 ? a : used.find((c) => c !== front);
    return { front: front, back: back == null ? Math.min(front + 1, Math.max(0, wide - 1)) : back, head: q >= 0 || a >= 0 };
  }
  function fromTable(rows, headed) {
    if (rows.length < 2 || Math.max(...rows.map((r) => r.length)) < 2) return [];
    const c = columns(rows), kind = /^q/i.test(tidy(rows[0][c.front])) ? "qa" : "term";
    return rows.slice(c.head || headed ? 1 : 0).map((r) => make(r[c.front] || "", r[c.back] || "", /\?$/.test(tidy(r[c.front])) ? "qa" : kind)).filter(Boolean);
  }
  function fromBlocks(blocks) {
    const out = [], put = (card) => { if (card) out.push(card); return !!card; };
    let head = null, i = 0;
    const text = (b) => (b && (b.t === "p" || b.t === "li") ? tidy(b.text) : "");
    while (i < blocks.length) {
      const b = blocks[i];
      if (b.t === "row") { const rows = []; let headed = !!b.head; while (i < blocks.length && blocks[i].t === "row") rows.push(blocks[i++].cells); fromTable(rows, headed).forEach(put); head = null; continue; }
      if (b.t === "h" && !/\?$/.test(tidy(b.text))) { head = SKIP_HEAD.test(tidy(b.text).replace(/^[\d.]+\s+/, "")) ? null : { text: tidy(b.text).replace(/^\d+(\.\d+)*[.)]?\s+/, ""), at: i }; i++; continue; }
      const s = tidy(b.text), next = text(blocks[i + 1]);
      // A question, with its answer on the same line or in the next block
      let m = /^(?:q(?:uestion)?\s*\d*\s*[:.)-]\s*)?(?:\d+\s*[.)]\s*)?(.{4,}?\?)\s*(?:a(?:nswer|ns)?\s*[:.)-]\s*)?(.*)$/i.exec(s);
      if (m) {
        if (m[2] && !/\?/.test(m[2])) { put(make(m[1], m[2], "qa")); head = null; i++; continue; }
        if (!m[2] && next && !/\?$/.test(next)) {
          let answer = next.replace(/^a(nswer|ns)?\s*\d*\s*[:.)-]\s*/i, ""), n = i + 2;
          if (blocks[i + 1].t === "li") { const items = [answer]; while (blocks[n] && blocks[n].t === "li" && !/\?$/.test(text(blocks[n])) && words(items.join("; ") + " " + text(blocks[n])) <= BACK) items.push(text(blocks[n++])); answer = items.map((x) => x.replace(/[.;]$/, "")).join("; "); }
          put(make(m[1], answer, "qa")); head = null; i = n; continue;
        }
      }
      const q = /^q(?:uestion)?\s*\d*\s*[:.)]\s*(.+)$/i.exec(s);
      if (q && /^a(nswer|ns)?\s*\d*\s*[:.)]/i.test(next)) { put(make(q[1], next.replace(/^a(nswer|ns)?\s*\d*\s*[:.)]\s*/i, ""), "qa")); head = null; i += 2; continue; }
      let found = false;
      if (b.lead && words(b.lead) <= 8 && !SKIP_TERM.test(tidy(b.lead).replace(/:$/, "")) && s.length > b.lead.length) {   // starts with bold words: "Router connects two networks"
        const rest = tidy(s.slice(s.indexOf(tidy(b.lead)) + tidy(b.lead).length)).replace(/^[:\u2013\u2014=-]\s*/, "").replace(/^(is|are|means)\s+/i, "");
        if (words(rest) > 1 && !/^[,.;)]/.test(rest)) found = put(make(b.lead, rest, "term"));
      }
      if (!found) { const p = pair(b.text); if (p && (words(p[1]) > 1 || b.t === "li" || words(s) < 8)) found = put(make(p[0], p[1], /\?$/.test(p[0]) ? "qa" : "term")); }
      if (!found) sentences(s).forEach((x) => { const d = defines(x); if (d && put(make(d.front, d.back, d.kind))) found = true; });
      // A heading and the first thing said about it
      if (!found && head) {
        if (b.t === "p" && words(s) >= 5 && !/[:?]$/.test(s)) put(make(head.text, sentences(s)[0].length < s.length && words(sentences(s)[0]) < 6 ? sentences(s).slice(0, 2).join(" ") : sentences(s)[0], "concept"));
        else if (b.t === "li") {
          const items = []; let n = i; while (blocks[n] && blocks[n].t === "li") items.push(text(blocks[n++]).replace(/[.;]$/, ""));
          if (items.length > 1 && items.length <= 6 && !items.some((x) => pair(x) || defines(x) || /\?$/.test(x)) && words(items.join("; ")) <= BACK) { put(make(head.text, items.join("; "), "concept")); head = null; i = n; continue; }
        }
      }
      if (!(b.t === "p" && /:$/.test(s))) head = null;   // "There are three types:" keeps the heading for the list that follows
      i++;
    }
    return out;
  }
  // The words of some sections, for the AI.
  const plainText = (sections) => sections.map((s) => s.blocks.map((b) => (b.t === "row" ? b.cells.map(tidy).join(" | ") : (b.t === "li" ? "- " : "") + tidy(b.text))).join("\n")).join("\n\n").trim();

  // Pasted text where most lines are pairs, such as a list copied from Quizlet. null when it is ordinary notes.
  function fromLines(raw) {
    const lines = raw.split(/\r?\n/).map((l) => l.trim()).filter(Boolean), pairs = lines.map(pair), good = pairs.filter(Boolean).length;
    if (!good || good < lines.length * 0.6 || lines.some((l) => /^q(uestion)?\s*\d*\s*[:.)]/i.test(l))) return null;
    return pairs.filter(Boolean).map((p) => make(p[0], p[1], /\?$/.test(p[0]) ? "qa" : "term") || long(p[0], p[1])).filter(Boolean);
  }

  /* ---------- 4. Spreadsheet columns, chosen by the user, so long cells are kept ---------- */
  function long(front, back) { front = tidy(front).slice(0, 200); back = tidy(back).slice(0, 500); return front && back ? { front: front, back: back, kind: /\?$/.test(front) ? "qa" : "term" } : null; }
  const fromColumns = (rows, front, back, head) => rows.slice(head ? 1 : 0).map((r) => long(r[front], r[back])).filter(Boolean);

  /* ---------- 5. Ready-made cards: one unit of card-sets/<part>.json. want: "", "t" (key words) or "q" (questions) ---------- */
  const fromUnit = (u, want, core) => (want === "q" ? [] : u.t.map((c) => ({ front: c[0], back: c[1], kind: "term" }))).concat(want === "t" ? [] : u.q.filter((c) => !(core && c[2])).map((c) => ({ front: c[0], back: c[1], kind: "qa" })));

  /* ---------- 6. Joining ---------- */
  // sections: [{ cards }]. Takes up to n cards, from the start or shared evenly, and leaves out any front already used. "had" are cards already in the set.
  function choose(sections, n, evenly, had) {
    const seen = new Set((had || []).map((c) => key(c.front))), clean = sections.map((s) => s.cards.filter((c) => { const k = key(c.front); if (seen.has(k)) return false; seen.add(k); return true; }));
    const total = clean.reduce((sum, c) => sum + c.length, 0), take = clean.map(() => 0); let left = Math.min(n, total);
    if (evenly) while (left > 0) clean.forEach((c, i) => { if (left > 0 && take[i] < c.length) { take[i]++; left--; } });
    else clean.forEach((c, i) => { take[i] = Math.min(left, c.length); left -= take[i]; });
    return { total: total, cards: clean.flatMap((c, i) => c.slice(0, take[i]).map((x) => Object.assign({}, x))) };
  }

  /* ---------- 7. Fill in the blank ---------- */
  // [[double brackets]] mark the hidden words. Without them the card's front is hidden in its back, or shown as a gap before it.
  const GAP = "_______", strip = (s) => s.replace(/\[\[(.+?)\]\]/g, "$1");
  function cloze(card) {
    const marked = /\[\[(.+?)\]\]/.test(card.back) ? card.back : /\[\[(.+?)\]\]/.test(card.front) ? card.front : "";
    if (marked) return { front: marked.replace(/\[\[(.+?)\]\]/g, GAP), back: [...marked.matchAll(/\[\[(.+?)\]\]/g)].map((m) => m[1]).join(", ") };
    const front = card.front.trim(), back = card.back.trim();
    if (/\?$/.test(front)) return { front: front + "\n" + GAP, back: back };
    const bare = front.replace(/\s*\([^)]*\)\s*$/, ""), at = bare.length > 1 ? back.toLowerCase().search(new RegExp("(?<![\\p{L}\\p{N}])" + bare.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "(?![\\p{L}\\p{N}])", "u")) : -1;
    if (at >= 0) return { front: back.slice(0, at) + GAP + back.slice(at + bare.length), back: front };
    return { front: GAP + ": " + (/^[A-Z][a-z]/.test(back) ? back.charAt(0).toLowerCase() + back.slice(1) : back), back: front };
  }

  /* ---------- 8. A key word as a question ---------- */
  // The Question and answer layout: "Linker" becomes "What is a linker?". "a" or "an" is only used with the nouns in COUNT, and no article with
  // the endings in MASS. Every other word gets "What does “...” mean?", which is always correct. Questions and tasks stay as they are.
  const ASKS = /^(what|who|whose|which|when|where|why|how|is|are|was|were|does|did|can|could|should|would|will)\s+\S/i, TASK = /^(name|list|give|state|explain|describe|define|complete|identify|compare|write|calculate|convert|true or false|fill in) .*\s/i;
  const DOES = /^(accepts|adds|aligns|allows|applies|arranges|asks|blocks|boosts|brings|builds|calculates|captures|carries|centres|changes|checks|chooses|closes|combines|compares|connects|controls|converts|copies|counts|creates|cuts|deletes|detects|digitises|draws|fills|finds|fixes|gives|helps|hides|holds|identifies|inserts|joins|keeps|lets|limits|locks|makes|manages|measures|moves|opens|picks|plays|produces|protects|provides|puts|reads|receives|removes|repeats|replaces|returns|runs|saves|scans|searches|sends|shows|slants|sorts|splits|sprays|starts|stops|stores|switches|takes|tells|translates|turns|undoes|uses|warns|works out)\s(?!(that|which|who|from|of|for|and|or)\b)/i;
  const COUNT = /(^|[\s-])(act|actuator|address|algorithm|animation|app|applet|application|attachment|average|barcode|base|battery|blog|board|border|bridge|browser|budget|bus|button|byte|cable|camera|card|category|cell|certificate|chart|check|cheque|circuit|clipboard|code editor|column|compiler|component|computer|condition|controller|converter|cursor|dashboard|database|device|diagram|digit|dimension|disc|disk|display|document|drive|driver|engine|error|extranet|field|file|filter|firewall|flowchart|folder|font|form|format|formula|forum|function|gate|graph|group|guide|handle|handout|histogram|hub|hyperlink|image|instruction|interface|interview|intranet|invoice|joystick|key|keyboard|keypad|programming language|laptop|layout|legend|length|library|line|link|linker|list|loop|machine|map|margin|median|menu|message|method|microphone|microprocessor|millimetre|model|module|monitor|motherboard|mouse|network|nozzle|number|object|operator|outlier|overhang|packet|page|paragraph|password|pen|phablet|phone|photo|picture|pixel|PivotTable|PivotChart|placeholder|player|plotter|poster|presentation|printer|process|processor|program|projector|protocol|prototype|QR code|query|questionnaire|range|rate|reader|record|reference|register|relationship|remote control|report|robot|router|routine|row|rule|scanner|scheme|screen|sensor|sentence|server|shape|shortcut|slicer|slide|smartphone|socket|speaker|spreadsheet|stick|storyboard|strategy|string|structure|style|subroutine|subtotal|switch|symbol|system|table|tablet|tag|template|terminal|test|theme|thumbnail|title|text box|token|tool|touchpad|trackpad|transition|translator|trendline|truth table|variable|vehicle|vessel|video call|virus|website|wheel|wiki|wildcard|window|workbook|worksheet|worm)$/i;
  const MASS = /(ware|[a-z]{3,}ing|data|storage|memory|piracy|recognition|encryption|authentication|intelligence|reality|fraud|spam|ability|technology|netiquette|copyright|legislation|Bluetooth|Wi-Fi)$/i, NOT_MASS = /\b(ascending|descending|warning|heading|setting|string|drawing|building)$/i;
  const NAMES = /^(Bluetooth|Excel|Word(?! process)|PowerPoint|Access|Windows|Linux|Python|Google|Microsoft|Apple|Android|Internet|English|Boolean|Ethernet|Gantt|Unicode|Cartesian|Caesar|Morse|Wi-Fi)\b/;
  function ask(card) {
    const front = tidy(strip(card.front)), back = tidy(strip(card.back)), plain = tidy(front.replace(/\s*\[[^\]]*\]/g, "")) || front, letters = front.replace(/[^\p{L}]/gu, "");   // [other names for the same word] are left out
    if (!front || card.kind === "qa" || (/[?.:;]$/.test(front) && !/^#\S+$|\.\.\.$/.test(front)) || /_{2,}/.test(front) || TASK.test(front)) return front;
    if (ASKS.test(front) && words(front) > 2 && !/^[A-Z]\S* [A-Z]/.test(front)) return front + "?";
    if (!letters || /[^\p{Script=Latin}]/u.test(letters) || words(plain) > 10 || (words(back) > 5 && !/\b(an?|the|of|to|in|into|is|are|that|for|and|or|with|it|you|your|on|by|from|as|at|not|this|what|when|where|how)\b/i.test(back) && !DOES.test(back))) return front;   // sums, and words in other languages
    const bare = plain.replace(/\s*\([^)]*\)/g, ""), named = bare.split(" ").slice(1).some((w) => /^[A-Z][a-z]/.test(w)), known = NAMES.test(plain);
    const low = known || !/^[A-Z][a-z]+(?![\p{L}\p{N}])/u.test(plain) ? plain : plain.charAt(0).toLowerCase() + plain.slice(1), quoted = "\u201c" + plain + "\u201d";
    const simple = !named && !/[^\p{L}\p{N}\s()'\u2019,.-]/u.test(plain) && !/^\W/.test(plain) && !/\s(of|in|on|to|for|from|by|and|or|as|if|without)\s/i.test(bare) && !/^(to|not|if|or|by|over|show|new|save|insert|find|go|add|print|select|delete|all)\s/i.test(bare);
    const article = /^(?:[aeio]|u(?!ni[a-mo-z]|s[abe]|ti|rl|k\b)|[AEFHILMNORSX](?:[A-Z]|\d)|xD|hour|honest)/.test(low) && !/^(one|eu|RAM|ROM|LAN|MAN|SIM|RAID|MIDI)/.test(low) ? "an " : "a ";
    const thing = !simple ? "" : COUNT.test(bare) && !/^to\s/i.test(back) ? article + low : MASS.test(bare) && !NOT_MASS.test(bare) ? low : "";
    if (DOES.test(back)) return "What does " + (thing || quoted) + " do?";
    if (thing) return "What is " + thing + "?";
    if (simple && !known && /[a-z]s$/.test(bare) && !/(ss|us|is|ics|news|canvas|alias|lens|bias)$/i.test(bare) && !/^(an?|one|to|how|what|when|where)\s/i.test(back)) return "What are " + low + "?";
    return "What does " + quoted + " mean?";
  }

  const api = { fromBlocks: fromBlocks, fromLines: fromLines, fromColumns: fromColumns, columns: columns, fromUnit: fromUnit, choose: choose, plainText: plainText, cloze: cloze, ask: ask, strip: strip, key: key, tidy: tidy, words: words };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else window.FlashMake = api;
})();
