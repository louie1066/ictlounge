/* Snakes and Ladders: finds questions in a file that js/flash-read.js has read. No page code here, so it can be tested on its own.
   QuizImport.find(file, lines) gives { rows, items }. rows is a table with named columns, for the builder's own CSV rules.
   items are [{ q, options, right, explain }], where right is the words of the right answer, or "" when the file does not say.
   lines are the lines of a plain text file, or null. It understands:
     1. multiple choice: a question, then A) B) C) D), then "Answer: B", or a * or a tick beside the right one
     2. a question and its answer: "Q: ... A: ...", "What is RAM? Memory that ..." or the answer on the next line
     3. key words: "Router - joins networks" becomes "Which term matches this meaning?" (js/flash-make.js finds the pairs) */
(function (g) {
  "use strict";
  const tidy = (s) => String(s == null ? "" : s).replace(/\s+/g, " ").trim();
  const ANSWER = /^(?:the )?(?:correct answer|correct option|right answer|correct|answer|ans|key)(?: is)?\s*[:=.)-]\s*(.+)$/i, WHY = /^(?:explanation|explain|reason|why|because|feedback)\s*[:=-]\s*(.+)$/i;
  const OPTION = /^[([]?([A-Fa-f])\s*[)\].:]\s*(\S.*)$/, NUMBERED = /^(?:q(?:uestion)?\s*)?\d{1,3}\s*[.):]\s*(\S.*)$/i, LETTER = /^q(?:uestion)?\s*\d*\s*[:.)]\s*(\S.*)$/i;
  const MARK = /^\s*[*\u2713\u2714\u2705]\s*|\s*(?:[*\u2713\u2714\u2705]|\((?:correct|right|answer)\))\s*$/gi;

  // Several answers on one line, which PDF files often have: "A) Hub  B) Switch  C) Router  Answer: C". Cut into one line for each.
  function apart(line) {
    const round = /[([]?a\s*[)\]]\s*\S.*[([]?b\s*[)\]]\s*\S|[?:.]\s+[([]?a\s*[)\]]\s*\S/i.test(line), dots = /(^|\s)A\.\s+\S.*\sB\.\s+\S|[?:]\s+A\.\s+\S/.test(line);
    if (!round && !dots) return [line];
    let s = line.replace(/\s+(?=(?:the )?(?:correct answer|right answer|answer|ans)\s*[:=])/gi, "\n").replace(/((?:answer|ans)\s*[:=]\s*[([]?[A-F][)\].]?)\s+(?=\S)/gi, "$1\n");
    s = round ? s.replace(/\s+(?=[([]?[a-f]\s*[)\]]\s*\S)/gi, "\n") : s.replace(/\s+(?=[A-F]\.\s+\S)/g, "\n");
    return s.split("\n");
  }
  function choices(lines) {
    const items = []; let now = null;
    const done = () => { if (now && now.options.length > 1) items.push({ q: now.q, options: now.options.slice(0, 4), right: now.right, explain: now.explain, many: now.options.length > 4 }); now = null; };
    const letter = (l) => { const m = OPTION.exec(l.text.replace(/^\s*[*\u2713\u2714\u2705]\s*/, "")); return m && now && m[1].toLowerCase().charCodeAt(0) - 97 === now.options.length ? m[2] : ""; };
    lines.flatMap((l) => apart(tidy(l.text)).map((t) => ({ text: t, li: l.li }))).forEach((l) => {
      const t = l.text; let m; if (!t) return;
      const o = letter(l), number = NUMBERED.exec(t) || LETTER.exec(t);
      if (now && (o || (l.li && now.q && !number && !now.right && !/\?$/.test(t) && !ANSWER.test(t) && now.options.length < 5 && !now.lettered))) {
        if (o) now.lettered = true;
        const words = tidy((o || t).replace(MARK, "")); if (MARK.test(t)) now.right = words; MARK.lastIndex = 0; now.options.push(words);
      } else if (now && now.options.length && (m = ANSWER.exec(t))) {
        const v = tidy(m[1]).replace(/^[([]?([A-Fa-f])[)\].:](?:\s.*)?$/, "$1"), at = /^[A-Fa-f]$/.test(v) ? v.toLowerCase().charCodeAt(0) - 97 : -1;
        now.right = now.options.find((x) => x.toLowerCase().replace(/\.$/, "") === v.toLowerCase().replace(/\.$/, "")) || now.options[at] || "";
      } else if (now && now.options.length && (m = WHY.exec(t))) now.explain = tidy(m[1]);
      else if (number || !now || now.options.length || (/\?$/.test(t) && (!now.begun || /[?.!:]$/.test(now.q)))) { done(); now = { q: tidy(number ? number[1] : t), options: [], right: "", explain: "", lettered: false, begun: !!number || /^(which|what|who|whose|when|where|why|how|name|choose|select|in|if|the|a|an)\b/i.test(t) }; }
      else now.q = tidy(now.q + " " + t);   // a question that runs over two lines
      if (now && now.q.length > 400 && !now.options.length) now = null;   // ordinary writing, not a question
    });
    done();
    return items;
  }
  // A table is used as it is when its headings name a question column and an answer column.
  const headed = (rows) => { const h = (rows[0] || []).map((x) => tidy(x).toLowerCase()); return h.some((x) => /^(question|questions|question text)$/.test(x)) && h.some((x) => /^(correct|right|answer key|key)\b|^answer$/.test(x)); };

  function find(file, lines) {
    const tables = file.tables.map((t) => t.rows);
    file.sections.forEach((s) => { let run = null; s.blocks.forEach((b) => { if (b.t === "row") { if (!run) tables.push(run = []); run.push(b.cells); } else run = null; }); });
    const rows = tables.find(headed) || (file.kind === "csv" && tables[0] && Math.max(...tables[0].map((r) => r.length)) > 2 ? tables[0] : null);
    if (rows) return { rows: rows, items: [] };
    const blocks = file.sections.flatMap((s) => s.blocks), M = g.FlashMake;
    const items = choices(lines ? lines.map((t) => ({ text: t, li: false })) : blocks.filter((b) => b.t !== "row" || /^[([]?[A-Fa-f]\s*[)\].]/.test(b.cells[0])).flatMap((b) => (b.t === "row" ? b.cells : [b.text]).map((x) => ({ text: x, li: b.t === "li" }))));
    // A list of questions and answers can look like choices, so the way that finds more questions is used.
    const pairs = file.sections.flatMap((s) => M.fromBlocks(s.blocks)).concat(file.tables.flatMap((t) => { const c = M.columns(t.rows); return M.fromColumns(t.rows, c.front, c.back, c.head); }));
    const asked = pairs.filter((c) => c.kind !== "concept").map((c) => c.kind === "qa" ? { q: c.front, options: [], right: c.back.replace(/^([^.]{1,60})\.$/, "$1"), explain: "" } : { q: "Which term matches this meaning: " + c.back, options: [], right: c.front, explain: "" });
    return { rows: null, items: items.length && items.length * 2 >= asked.length ? items : asked };
  }
  g.QuizImport = { find: find, choices: choices };
})(globalThis);
