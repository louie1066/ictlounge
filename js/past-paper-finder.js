/* Past Paper Question Finder (Tools menu, Teacher tools). tools/past-paper-finder.html.
   The teacher adds a syllabus extract (PDF) and up to 10 past question papers (PDF). The tool lists, paper by paper in year order,
   the questions whose text matches key words from the syllabus, with the question number and page number.
   Everything runs in the browser with PDF.js (js/vendor/pdfjs-6.5.438/). Nothing is uploaded.

   Parts of this file:
   1. Words: tidy text, split it into words, take plurals off (stem), common words to ignore
   2. Key words: pull key words and short phrases out of the syllabus text
   3. Papers: read each page's text lines, then cut the paper into questions by their numbers 1, (a), (i) in the left margin
   4. Year: the exam series and year from the file name (0417_s23_qp_12) or the front page (May/June 2023)
   5. Matching: score each question by the key words in it; rare words count more than words found in most questions
   6. Screen: drop boxes, paper list, results, Copy results */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;
  var MAX_PAPERS = 10;
  var NEED = { loose: 2, normal: 3, strict: 4 };   // score a question needs to count as a match (see "5. Matching")

  var root = document.querySelector("[data-ppf]");
  if (!root) { return; }

  var pdfjsPromise = null;
  function loadPdfJs() {
    if (!pdfjsPromise) {
      pdfjsPromise = import(PDFJS + "pdf.min.mjs").then(function (lib) {
        lib.GlobalWorkerOptions.workerSrc = PDFJS + "pdf.worker.min.mjs";
        return lib;
      });
      pdfjsPromise.catch(function () { pdfjsPromise = null; });
    }
    return pdfjsPromise;
  }

  /* ---------- 1. Words ---------- */
  // Everyday English words. They never make a useful key word, so they are dropped from the syllabus and never matched in questions.
  var STOP = words("a about above across after again against all almost along already also although always am among an and another any anyone " +
    "anything are around as at away be became because become becomes been before behind being below beside besides between beyond both but by " +
    "came can cannot could did do does doing done down during each either else enough especially even ever every everything few first for " +
    "found from further get gets getting give given gives go goes going gone got had has have having he her here hers herself him himself his " +
    "how however i if in indeed instead into is it its itself just keep kept last later least less let like likely little long made make makes " +
    "making many may maybe me might more most mostly much must my myself near nearly sure need needed needs neither never next no nobody none nor " +
    "not nothing now of off often old on once one ones only onto or other others otherwise our ours out over own part parts per perhaps put " +
    "quite rather really same say says see seen set several shall she should since so some someone something sometimes still such take taken " +
    "takes than that the their theirs them themselves then there therefore these they thing things this those though three through thus to " +
    "together too took toward towards two under unless until up upon us used uses using usually very want wants was way ways we well were what " +
    "whatever when whenever where whereas whether which while who whom whose why will with within without would yet you your yours " +
    "eg ie etc via vs also able lot lots new good best better bad high low large small big little full whole half own another next previous " +
    "include includes included including involve involves involved involving provide provides provided providing allow allows allowed " +
    "require requires required requiring ensure ensures ensured relate relates related relating depend depends depending based according " +
    "become begin begins start starts end ends finish call called calls name named names refer refers referred mean means meant meaning " +
    "show shows shown showing tell tells told ask asks asked look looks looked find finds found try tries tried work works worked working " +
    "come comes coming know knows known think thinks thought help helps helped lead leads led move moves moved run runs ran running add adds " +
    "added adding choose chooses chosen pick picks kind kinds number numbers amount amounts level " +
    "levels time times day days year years week weeks people person user users someone anyone everyone");
  // Words from exam papers and syllabuses that describe the exam or the wording of the syllabus, not the topic
  var SYLLABUS = words("back candidate candidates student students learner learners teacher teachers examiner examiners school class lesson lessons " +
    "mark marks marked marking scheme total question questions answer answers answered paper papers page pages section sections part parts " +
    "figure figures diagram diagrams example examples eg exercise task tasks activity activities " +
    "understand understanding describe describes described description describing explain explains explained explanation explaining " +
    "define defined definition definitions identify identified identifies state states stated give gives given name names list lists " +
    "outline outlines suggest suggests suggested justify justifies discuss discusses discussed discussion evaluate evaluation evaluating " +
    "compare compares compared comparison comparing analyse analyses analyze analysis demonstrate demonstrates demonstrated " +
    "apply applies applied application consider considers considered recognise recognize recognised appreciate awareness aware " +
    "know knowledge skill skills ability abilities competence assess assessed assessment assessments objective objectives outcome outcomes " +
    "syllabus syllabuses specification curriculum course courses unit units topic topics subject subjects content contents chapter chapters " +
    "cambridge igcse gcse ucles edexcel ocr aqa pearson international education examination examinations exam exams test tests " +
    "contents introduction overview summary notes note guidance guide reminder reminders see refer " +
    "advantage advantages disadvantage disadvantages benefit benefits drawback drawbacks strength strengths weakness weaknesses " +
    "positive negative effect effects impact impacts reason reasons cause causes result results use uses purpose purposes " +
    "difference differences similarity similarities feature features characteristic characteristics property properties " +
    "main common general various simple basic important importance relevant appropriate suitable specific particular typical " +
    "different similar same another additional further extra possible necessary essential recommended optional " +
    "situation situations scenario scenarios context contexts case cases problem problems solution solutions " +
    "following above below previous next first second third fourth fifth final tick circle underline complete completes completed " +
    "write written writes draw drawn show tick shade fill put choose ring space spaces " +
    "blank dotted correct incorrect true false statement statements sentence sentences word words phrase phrases tick " +
    "copyright permission reproduce reproduced publisher publishers owner owners acknowledge acknowledged third party parties blank");
  function words(s) {
    var set = Object.create(null);
    s.split(" ").forEach(function (w) { if (w) { set[w] = true; } });
    return set;
  }

  // Same tidy-up for syllabus and papers: joined words (e-mail -> email), curly quotes, dashes
  function tidy(s) {
    return s.replace(/[‘’']/g, "").replace(/([A-Za-z0-9])[-‐‑]([A-Za-z0-9])/g, "$1$2");
  }
  function tokens(s) {
    return tidy(s).toLowerCase().split(/[^a-z0-9+#]+/).filter(Boolean);
  }
  function stem(w) {
    if (w.length > 4 && /ies$/.test(w)) { return w.slice(0, -3) + "y"; }
    if (w.length > 4 && /sses$/.test(w)) { return w.slice(0, -2); }
    if (w.length > 3 && /s$/.test(w) && !/(ss|us|is)$/.test(w)) { return w.slice(0, -1); }
    if (w.length > 7 && /ing$/.test(w)) { return w.slice(0, -3); }   // printing -> print (backing stays, so it is not "back")
    return w;
  }
  // Ordinary words that turn up in questions about every topic. Taken from the syllabus they are allowed as key words, but they can only
  // add to a match that already has a stronger key word. (They count fully if the syllabus extract uses them 3 or more times,
  // or if the teacher types them in.)
  var WEAK = Object.create(null);
  ("data information computer computers system systems file files user users program programs software hardware network networks internet web " +
    "website websites online device devices memory media medium card cards drive drives company companies business businesses customer " +
    "customers shop shops store stores stored bank money cost costs price prices product products service services person people staff worker " +
    "workers manager employee employees office home house family friend doctor hospital school email message messages picture pictures image " +
    "images photo photos video videos music sound text document documents page pages item items object objects process processes method methods " +
    "size sizes speed speeds amount quantity back function functions").split(" ").forEach(function (w) { WEAK[stem(w)] = true; });
  var ACRO_SKIP = { ICT: 1, IGCSE: 1, UCLES: 1, UK: 1, USA: 1, NB: 1, OK: 1 };   // capital-letter words that are not topic words

  function isBreak(w) {
    return STOP[w] || SYLLABUS[w] || /^\d+$/.test(w) || w.length < 2;
  }

  /* ---------- 2. Key words from the syllabus ---------- */
  // Splits the text at punctuation and at common words. Each piece of 1 to 3 words is a key word or phrase;
  // longer pieces give their pairs of words. Short capital-letter words (RAM, CPU, ANPR) are kept as they are.
  function keyTerms(text) {
    var out = [], seen = Object.create(null);
    function add(term) {
      var key = tokens(term).map(stem).join(" ");
      if (!key || seen[key] || !/[a-z]/i.test(term)) { return; }   // not repeats, not numbers such as 2023-2025
      seen[key] = true;
      out.push(term);
    }
    var t = text.replace(/[\u2018\u2019']/g, "").replace(/\s+/g, " ");   // hyphens kept for display (solid-state)
    t.split(/[.,;:()\[\]{}•●▪"!?\/–—|*]+|\s-\s/).forEach(function (piece) {
      var chunk = [];
      function flush() {
        if (chunk.length >= 1 && chunk.length <= 3) {
          if (chunk.length > 1 || chunk[0].length >= 4 || /^[A-Z0-9]{2,6}$/.test(chunk[0])) { add(chunk.join(" ").toLowerCase()); }
        }
        if (chunk.length >= 3) {
          for (var i = 0; i + 1 < chunk.length; i++) { add((chunk[i] + " " + chunk[i + 1]).toLowerCase()); }
        }
        chunk = [];
      }
      piece.split(/\s+/).forEach(function (raw) {
        var w = raw.replace(/^[^A-Za-z0-9]+|[^A-Za-z0-9+#]+$/g, "");
        if (!w) { return; }
        if (/^[A-Z][A-Z0-9]{1,5}s?$/.test(w) && !ACRO_SKIP[w.replace(/s$/, "")]) {   // RAM, CPUs: keep in capitals
          flush();
          add(w.replace(/s$/, ""));
          return;
        }
        if (isBreak(w.toLowerCase())) { flush(); } else { chunk.push(w); }
      });
      flush();
    });
    return out;
  }

  function parseTerms(text) {
    var list = [], seen = Object.create(null);
    text.split(/\n/).forEach(function (line) {
      var raw = line.trim();
      var stems = tokens(raw).map(stem);
      var key = stems.join(" ");
      if (!stems.length || seen[key]) { return; }
      seen[key] = true;
      // tf: how many times the syllabus extract uses this word. null = no syllabus added; 0 = typed in by the teacher.
      list.push({ text: raw, stems: stems, acronym: /^[A-Z0-9]{2,6}$/.test(raw), tf: sylTf && stems.length === 1 ? (sylTf[stems[0]] || 0) : null });
    });
    return list;
  }

  /* ---------- 3. Papers: text lines, then questions ---------- */
  var ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"];
  var NOISE = /^(©|\(c\)\s*UCLES|UCLES|\[?Turn over|BLANK PAGE|DO NOT WRITE|\d{4}\/\d{2}\/[A-Z]\/[A-Z]\/\d{2}|\*\s*\d{6,})/i;

  // One page's text as lines (top to bottom), each with the x of its first word. Turned text (margin notes) is left out.
  function pageLines(content) {
    var items = content.items.filter(function (it) {
      return it.str && it.str.trim() && Math.abs(it.transform[1]) < 0.01 && Math.abs(it.transform[2]) < 0.01;
    }).map(function (it) {
      return { x: it.transform[4], y: it.transform[5], w: it.width || 0, h: Math.abs(it.transform[3]) || 10, s: it.str };
    });
    items.sort(function (a, b) { return b.y - a.y || a.x - b.x; });
    var lines = [];
    items.forEach(function (it) {
      var line = lines[lines.length - 1];
      if (line && Math.abs(line.y - it.y) <= Math.max(2.5, it.h * 0.3)) { line.items.push(it); } else { lines.push({ y: it.y, items: [it] }); }
    });
    return lines.map(function (line) {
      line.items.sort(function (a, b) { return a.x - b.x; });
      var text = "", prev = null;
      line.items.forEach(function (it) {
        if (prev && it.x - (prev.x + prev.w) > prev.h * 0.15) { text += " "; }
        text += it.s;
        prev = it;
      });
      return { x: line.items[0].x, text: text.replace(/\s+/g, " ").trim() };
    });
  }

  // Cuts a paper into questions. A question number counts only if it is the next number (or the one after) and sits in the
  // left margin. Parts (a), (b) and sub-parts (i), (ii) must also come in order. Text before question 1 (the front page) is skipped.
  function cutQuestions(pages) {
    var segs = [], cur = { q: 0, part: null, sub: null }, seg = null, qx = null, stopped = false;
    function label() { return cur.q + (cur.part ? "(" + cur.part + ")" : "") + (cur.sub ? "(" + cur.sub + ")" : ""); }
    function open(pageNo) {
      seg = { label: label(), q: cur.q, pages: [pageNo], text: "" };
      segs.push(seg);
    }
    pages.forEach(function (page, p) {
      var pageNo = p + 1, W = page.width;
      page.lines.forEach(function (line) {
        if (stopped) { return; }
        var t = line.text;
        if (/^Permission to reproduce items/i.test(t)) { stopped = true; return; }
        if (NOISE.test(t)) { return; }
        if (/^\d{1,3}$/.test(t) && line.x > W * 0.3) { return; }   // printed page number
        var changed = false, m;
        m = /^(\d{1,2})(?:[.)])?(?=\s|\(|$)\s*/.exec(t);
        if (m && line.x < W * 0.2) {
          var n = +m[1];
          var inMargin = qx === null ? true : Math.abs(line.x - qx) < 6;
          if ((cur.q === 0 && n === 1) || (cur.q > 0 && inMargin && (n === cur.q + 1 || n === cur.q + 2))) {
            if (qx === null) { qx = line.x; }
            cur = { q: n, part: null, sub: null };
            t = t.slice(m[0].length);
            changed = true;
          }
        }
        if (cur.q > 0 && line.x < W * 0.35) {
          for (var guard = 0; guard < 2; guard++) {
            m = /^\(?([a-z]{1,4})\)\s*/.exec(t);
            if (!m) { break; }
            var tok = m[1];
            var nextSub = cur.sub ? ROMAN[ROMAN.indexOf(cur.sub) + 1] : "i";
            var nextPart = cur.part ? String.fromCharCode(cur.part.charCodeAt(0) + 1) : "a";
            if (cur.part && tok === nextSub && !(tok === "i" && nextPart === "i" && !cur.sub)) {   // after (h), "(i)" is part (i)
              cur.sub = tok;
            } else if (tok === nextPart) {
              cur.part = tok; cur.sub = null;
            } else { break; }
            t = t.slice(m[0].length);
            changed = true;
          }
        }
        if (cur.q === 0) { return; }   // still on the front page
        if (changed || !seg) { open(pageNo); }
        t = t.replace(/\[\d{1,2}\]/g, " ").replace(/[._]{4,}/g, " ").trim();
        if (!t) { return; }
        seg.text += " " + t;
        if (seg.pages[seg.pages.length - 1] !== pageNo) { seg.pages.push(pageNo); }
      });
    });
    var found = segs.filter(function (s) { return s.text.trim(); });
    if (found.length) { return found; }
    // No question numbers found: one entry per page, so page numbers can still be given
    return pages.map(function (page, p) {
      return { label: "", q: 0, pages: [p + 1], text: page.lines.map(function (l) { return l.text; }).join(" ") };
    }).filter(function (s) { return s.text.trim(); });
  }

  /* ---------- 4. Year and exam series ---------- */
  var SERIES = { m: "February/March", s: "May/June", w: "October/November" };
  var SERIES_ORDER = { m: 1, s: 2, w: 3 };
  function findSession(name, frontText) {
    var info = { year: null, order: 0, series: "", paper: "" };
    var m = /(?:^|[^a-z0-9])([msw])(\d{2})(?![0-9])/i.exec(name);
    if (m) {
      info.year = 2000 + +m[2];
      info.order = SERIES_ORDER[m[1].toLowerCase()];
      info.series = SERIES[m[1].toLowerCase()];
    }
    var pm = /qp[_\- ]?(\d{1,2})/i.exec(name);
    if (pm) { info.paper = pm[1]; }
    if (!info.year) {
      m = /(February\s*\/\s*March|May\s*\/\s*June|October\s*\/\s*November)\s+((?:19|20)\d{2})/i.exec(frontText);
      if (m) {
        var key = /^f/i.test(m[1]) ? "m" : /^ma/i.test(m[1]) ? "s" : "w";
        info.year = +m[2]; info.order = SERIES_ORDER[key]; info.series = SERIES[key];
      }
    }
    if (!info.year) {
      m = /\d{4}\/(\d{2})\/(F\/M|M\/J|O\/N)\/(\d{2})/.exec(frontText);
      if (m) {
        var k2 = m[2] === "F/M" ? "m" : m[2] === "M/J" ? "s" : "w";
        info.year = 2000 + +m[3]; info.order = SERIES_ORDER[k2]; info.series = SERIES[k2];
        if (!info.paper) { info.paper = m[1]; }
      }
    }
    if (!info.year) {
      m = /(?:^|[^0-9])((?:19|20)\d{2})(?![0-9])/.exec(name) || /(?:^|[^0-9])((?:19|20)\d{2})(?![0-9])/.exec(frontText);
      if (m) { info.year = +m[1]; }
    }
    return info;
  }
  function sessionText(info) {
    var parts = [];
    if (info.year) { parts.push((info.series ? info.series + " " : "") + info.year); } else { parts.push("Year not found"); }
    if (info.paper) { parts.push("Paper " + info.paper); }
    return parts.join(", ");
  }
  function byYear(a, b) {
    var ay = a.info.year || 99999, by = b.info.year || 99999;
    return ay - by || a.info.order - b.info.order || (+a.info.paper || 0) - (+b.info.paper || 0) || a.name.localeCompare(b.name);
  }

  /* ---------- 5. Matching ---------- */
  // A question is a match only if it holds real evidence of the topic. Each key word that appears in the question gives a "hit":
  //   phrase hit    4   a whole syllabus phrase ("serial access", "magnetic tape") - enough on its own
  //   acronym hit   4   RAM, SSD, HDD - enough on its own
  //   word hit      3   a specific single word ("router", "phishing") - enough on its own
  //   word hit      2   a single word the syllabus also uses inside longer phrases ("magnetic" in "magnetic tape"): too ambiguous alone
  //   apart hit     2   all the words of a phrase, but not next to each other
  //   phrase hit    3   a phrase made only of ordinary words ("memory card"): enough on its own, but not next to other words
  //   weak hit      1   an ordinary word (data, computer, company, media) - never starts a match, and all together adds at most 1.5
  // Overlapping hits count once: "magnetic tape" is one piece of evidence, not "magnetic" and "tape" and "magnetic tape".
  // Needed to match: loose 2, balanced 3, closer matches 4. A single word found in more than 15% of all the questions is treated as weak.
  function hasRun(arr, run) {
    outer: for (var i = 0; i + run.length <= arr.length; i++) {
      for (var j = 0; j < run.length; j++) { if (arr[i + j] !== run[j]) { continue outer; } }
      return true;
    }
    return false;
  }
  // How a key word appears in one question: 2 = the exact word or phrase, 1 = all the words of a phrase, but apart, 0 = not there
  function hit(term, seg) {
    if (term.stems.length === 1) { return seg.set[term.stems[0]] ? 2 : 0; }
    if (hasRun(seg.stems, term.stems)) { return 2; }
    return term.stems.every(function (s) { return seg.set[s]; }) ? 1 : 0;
  }
  function match(papers, terms, need) {
    var all = [];
    papers.forEach(function (paper) {
      paper.segs.forEach(function (seg) {
        if (!seg.stems) {
          seg.stems = tokens(seg.text).map(stem);
          seg.set = Object.create(null);
          seg.stems.forEach(function (s) { seg.set[s] = true; });
        }
        all.push(seg);
      });
    });
    var n = all.length;
    // For each key word: its kind, and the weight of an exact hit (base) and of an apart hit
    var info = terms.map(function (term) {
      var df = 0;
      all.forEach(function (seg) { if (hit(term, seg)) { df++; } });
      var f = n ? df / n : 1;
      var out = { base: 0, apart: 0, weak: false };
      if (f > 0.6) { return out; }   // in most questions: tells nothing
      if (term.stems.length > 1) {
        var allWeak = term.stems.every(function (st) { return WEAK[st]; });   // "memory card": a real phrase, but made of everyday words
        if (f > 0.3) { out.base = 1; out.weak = true; } else if (allWeak) { out.base = 3; } else { out.base = 4; out.apart = 2; }
        return out;
      }
      var st = term.stems[0];
      if (st.length < 4 && !term.acronym) { return out; }
      if (term.acronym) { if (f > 0.3) { out.base = 1; out.weak = true; } else { out.base = 4; } return out; }
      var typed = term.tf === null || term.tf === 0;   // typed in by the teacher, or no syllabus added: the teacher chose it
      if ((WEAK[st] && !typed && term.tf < 3) || f > 0.15) { out.base = 1; out.weak = true; return out; }
      var inPhrase = terms.some(function (t) { return t.stems.length > 1 && t.stems.indexOf(st) >= 0; });
      out.base = inPhrase ? 2 : 3;
      return out;
    });
    return papers.slice().sort(byYear).map(function (paper) {
      var rows = [];
      paper.segs.forEach(function (seg) {
        var hits = [];
        terms.forEach(function (term, k) {
          var h = hit(term, seg);
          if (!h || !info[k].base) { return; }
          var w = h === 2 ? info[k].base : info[k].apart;
          if (w) { hits.push({ text: term.text, stems: term.stems, w: w, weak: info[k].weak }); }
        });
        // Overlaps count once: drop a hit whose words are all inside another, longer hit
        hits = hits.filter(function (a) {
          return !hits.some(function (b) {
            return b !== a && b.stems.length > a.stems.length && a.stems.every(function (st) { return b.stems.indexOf(st) >= 0; });
          });
        });
        var strong = 0, weak = 0;
        hits.forEach(function (x) { if (x.weak) { weak += x.w; } else { strong += x.w; } });
        var score = strong ? strong + Math.min(weak, 1.5) : 0;   // no match without at least one real key word
        if (score >= need) {
          hits.sort(function (x, y) { return (x.weak ? 1 : 0) - (y.weak ? 1 : 0) || y.w - x.w; });
          rows.push({ seg: seg, score: score, words: hits.slice(0, 5).map(function (x) { return x.text; }) });
        }
      });
      return { paper: paper, rows: rows };
    });
  }

  /* ---------- 6. Screen ---------- */
  var $ = function (sel) { return root.querySelector(sel); };
  var el = {
    sylDrop: $('[data-drop="syllabus"]'), sylPick: $('[data-pick="syllabus"]'), sylInput: $('[data-input="syllabus"]'), sylName: $("[data-syllabus-name]"),
    terms: $("[data-terms]"), termCount: $("[data-term-count]"),
    papDrop: $('[data-drop="papers"]'), papPick: $('[data-pick="papers"]'), papInput: $('[data-input="papers"]'), papList: $("[data-papers]"),
    strict: $("[data-strict]"), run: $("[data-run]"), clear: $("[data-clear]"), status: $("[data-status]"),
    results: $("[data-results]"), summary: $("[data-summary]"), list: $("[data-list]"), copy: $("[data-copy]"), copyStatus: $("[data-copy-status]"),
    heading: $("#ppf-h5"),
    viewer: $("[data-viewer]"), vTitle: $("[data-viewer-title]"), vPage: $("[data-viewer-page]"), vPrev: $("[data-viewer-prev]"),
    vNext: $("[data-viewer-next]"), vClose: $("[data-viewer-close]"), vBody: $("[data-viewer-body]"), vCanvas: $("[data-viewer-canvas]"),
    vNote: $("[data-viewer-note]")
  };
  var view = { paper: null, doc: null, page: 1, total: 0, token: 0, opener: null };
  var sylTf = null;     // how many times each word (stem) is used in the syllabus extract; null when no syllabus was added
  var papers = [];     // { id, name, file, url, pages, segs, info, state: "reading" | "ready" | "error", note }
  var queue = Promise.resolve();
  var nextId = 1;
  var lastResults = null;

  function say(msg) { el.status.textContent = msg || ""; }
  function plural(n, one, many) { return n + " " + (n === 1 ? one : many || one + "s"); }
  function isPdf(file) { return /\.pdf$/i.test(file.name) || file.type === "application/pdf"; }
  function cleanName(name) { return name.replace(/\.pdf$/i, ""); }

  function readPdf(file, onPage) {
    return Promise.all([loadPdfJs(), file.arrayBuffer()]).then(function (r) {
      var lib = r[0];
      return lib.getDocument({ data: new Uint8Array(r[1]) }).promise.then(function (doc) {
        var pages = [], i = 0;
        function next() {
          if (i >= doc.numPages) { doc.loadingTask.destroy(); return pages; }
          i++;
          if (onPage) { onPage(i, doc.numPages); }
          return doc.getPage(i).then(function (page) {
            var width = page.view[2] - page.view[0];
            return page.getTextContent().then(function (content) {
              pages.push({ width: width, lines: pageLines(content) });
              page.cleanup();
              return next();
            });
          });
        }
        return next();
      });
    });
  }
  function readError(err) {
    var name = err && err.name;
    if (name === "PasswordException") { return "it is protected with a password"; }
    if (name === "InvalidPDFException") { return "it is not a PDF file or it is damaged"; }
    return "it could not be read";
  }

  // Syllabus
  function addSyllabus(file) {
    if (!file) { return; }
    if (!isPdf(file)) { say("The syllabus must be a PDF file."); return; }
    el.sylName.textContent = "Reading " + file.name + "…";
    queue = queue.then(function () {
      return readPdf(file, function (i, n) { el.sylName.textContent = "Reading " + file.name + ": page " + i + " of " + n; }).then(function (pages) {
        // Page headers and footers (exam board name, syllabus years, web address, "Back to contents") are not topic words
        var NOT_TOPIC = /cambridge|syllabus|www\.|\.org|\.com|back to contents|^\s*page\s*\d+\s*$|^\s*\d+\s*$/i;
        var text = pages.map(function (p) {
          return p.lines.filter(function (l) { return !NOT_TOPIC.test(l.text); }).map(function (l) { return l.text; }).join("\n");
        }).join("\n");
        var found = keyTerms(text);
        sylTf = Object.create(null);
        tokens(text).map(stem).forEach(function (st) { sylTf[st] = (sylTf[st] || 0) + 1; });
        if (!found.length) {
          el.sylName.textContent = file.name + ": no text found. It may be a scanned picture. Type the key words in step 2 instead.";
          return;
        }
        el.terms.value = found.join("\n");
        el.sylName.textContent = file.name + " (" + plural(pages.length, "page") + "): " + plural(found.length, "key word") + " found.";
        update();
      }).catch(function (err) {
        el.sylName.textContent = file.name + " was not added because " + readError(err) + ".";
      });
    });
  }

  // Past papers
  function addPapers(files) {
    var list = Array.prototype.slice.call(files || []);
    var skipped = 0;
    list.forEach(function (file) {
      if (!isPdf(file)) { skipped++; return; }
      if (papers.length >= MAX_PAPERS) { skipped++; return; }
      var paper = { id: nextId++, name: cleanName(file.name), file: file, segs: [], pages: 0, info: findSession(file.name, ""), state: "reading", note: "Waiting…" };
      papers.push(paper);
      queue = queue.then(function () {
        if (papers.indexOf(paper) < 0) { return; }   // removed before it was read
        return readPdf(file, function (i, n) { paper.note = "Reading page " + i + " of " + n; drawPapers(); }).then(function (pages) {
          var front = pages.slice(0, 2).map(function (p) { return p.lines.map(function (l) { return l.text; }).join(" "); }).join(" ");
          paper.pages = pages.length;
          paper.info = findSession(file.name, front);
          paper.segs = cutQuestions(pages);
          var numbered = paper.segs.filter(function (s) { return s.q > 0; });
          var lastQ = numbered.length ? numbered[numbered.length - 1].q : 0;
          if (!paper.segs.length) {
            paper.state = "error"; paper.note = "No text found. It may be a scanned picture of the paper.";
          } else {
            paper.state = "ready";
            paper.note = plural(pages.length, "page") + ", " + (lastQ ? plural(lastQ, "question") : "question numbers not found (page numbers only)");
          }
          drawPapers();
        }).catch(function (err) {
          paper.state = "error"; paper.note = "Not read because " + readError(err) + ".";
          drawPapers();
        });
      });
    });
    if (skipped) {
      say(papers.length >= MAX_PAPERS ? "Up to " + MAX_PAPERS + " papers can be added. " + plural(skipped, "file was", "files were") + " left out."
        : plural(skipped, "file was", "files were") + " left out because only PDF files can be added.");
    } else { say(""); }
    drawPapers();
  }

  function drawPapers() {
    el.papList.textContent = "";
    papers.slice().sort(byYear).forEach(function (paper) {
      var li = document.createElement("li");
      var name = document.createElement("span");
      name.className = "pdf-file-name";
      name.textContent = paper.name;
      var meta = document.createElement("span");
      meta.className = "pdf-file-meta";
      meta.textContent = sessionText(paper.info) + ". " + paper.note;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pdf-small";
      btn.textContent = "Remove";
      btn.setAttribute("aria-label", "Remove " + paper.name);
      btn.addEventListener("click", function () {
        papers = papers.filter(function (p) { return p !== paper; });
        if (view.paper === paper) { closeViewer(); }
        drawPapers();
      });
      li.appendChild(name); li.appendChild(meta); li.appendChild(btn);
      el.papList.appendChild(li);
    });
    update();
  }

  function update() {
    var terms = parseTerms(el.terms.value);
    el.termCount.textContent = terms.length ? plural(terms.length, "key word") : "";
    var ready = papers.filter(function (p) { return p.state === "ready"; }).length;
    var busy = papers.some(function (p) { return p.state === "reading"; });
    el.run.disabled = !terms.length || !ready || busy;
  }

  function pageText(pages) {
    return pages.length > 1 ? pages[0] + "–" + pages[pages.length - 1] : String(pages[0]);
  }
  // The page viewer: shows one page of a past paper inside the tool, drawn by PDF.js. The file is opened again when a paper is
  // first viewed (the reading step closes it), and kept open until another paper is viewed or the viewer is closed.
  function closeDoc() {
    if (view.doc) { try { view.doc.loadingTask.destroy(); } catch (e) { /* already closed */ } }
    view.doc = null; view.paper = null;
  }
  function openViewer(paper, pageNo, opener) {
    view.opener = opener || view.opener;
    el.vTitle.textContent = paper.name;
    el.vNote.textContent = "";
    el.viewer.hidden = false;
    document.body.classList.add("ppf-viewing");
    var show = function () { drawPage(pageNo); };
    if (view.paper === paper && view.doc) { show(); return; }
    closeDoc();
    el.vPage.textContent = "Loading…";
    var token = ++view.token;
    Promise.all([loadPdfJs(), paper.file.arrayBuffer()]).then(function (r) {
      return r[0].getDocument({ data: new Uint8Array(r[1]) }).promise;
    }).then(function (doc) {
      if (token !== view.token || el.viewer.hidden) { doc.loadingTask.destroy(); return; }
      view.doc = doc; view.paper = paper; view.total = doc.numPages;
      show();
    }).catch(function () {
      if (token === view.token) { el.vPage.textContent = ""; el.vNote.textContent = "This paper could not be opened."; }
    });
    el.vClose.focus();
  }
  function drawPage(n) {
    if (!view.doc) { return; }
    n = Math.max(1, Math.min(view.total, n));
    view.page = n;
    var token = ++view.token;
    el.vPage.textContent = "Page " + n + " of " + view.total;
    el.vPrev.disabled = n <= 1;
    el.vNext.disabled = n >= view.total;
    el.vNote.textContent = "";
    view.doc.getPage(n).then(function (page) {
      if (token !== view.token) { return; }
      var base = page.getViewport({ scale: 1 });
      var width = Math.max(240, Math.min(el.vBody.clientWidth - 24, 900));
      var ratio = Math.min(window.devicePixelRatio || 1, 2);
      var vp = page.getViewport({ scale: width / base.width * ratio });
      var canvas = el.vCanvas;
      canvas.width = Math.floor(vp.width);
      canvas.height = Math.floor(vp.height);
      canvas.style.width = width + "px";
      canvas.style.height = Math.round(base.height * width / base.width) + "px";
      return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
        page.cleanup();
        el.vBody.scrollTop = 0;
      });
    }).catch(function () {
      if (token === view.token) { el.vNote.textContent = "This page could not be drawn."; }
    });
  }
  function closeViewer() {
    el.viewer.hidden = true;
    document.body.classList.remove("ppf-viewing");
    view.token++;
    closeDoc();
    if (view.opener && document.contains(view.opener)) { view.opener.focus(); }
  }

  function cell(tr, tag, text) {
    var c = document.createElement(tag);
    if (text !== undefined) { c.textContent = text; }
    tr.appendChild(c);
    return c;
  }

  function find() {
    var terms = parseTerms(el.terms.value);
    var ready = papers.filter(function (p) { return p.state === "ready"; });
    if (!terms.length || !ready.length) { return; }
    var results = match(ready, terms, NEED[el.strict.value] || NEED.normal);
    lastResults = results;
    el.list.textContent = "";
    var total = 0, withHits = 0;
    results.forEach(function (r) {
      total += r.rows.length;
      if (r.rows.length) { withHits++; }
      var box = document.createElement("div");
      box.className = "ppf-paper";
      var h = document.createElement("h3");
      h.textContent = r.paper.name;
      var meta = document.createElement("p");
      meta.className = "ppf-meta";
      meta.textContent = sessionText(r.paper.info) + ". " + (r.rows.length ? plural(r.rows.length, "matching question") : "No matching questions.");
      box.appendChild(h); box.appendChild(meta);
      if (r.rows.length) {
        var wrap = document.createElement("div");
        wrap.className = "table-wrap";
        var table = document.createElement("table");
        table.className = "ppf-table";
        var head = document.createElement("thead"), hr = document.createElement("tr");
        cell(hr, "th", "Question"); cell(hr, "th", "Page"); cell(hr, "th", "Key words found");
        head.appendChild(hr); table.appendChild(head);
        var body = document.createElement("tbody");
        r.rows.forEach(function (row) {
          var tr = document.createElement("tr");
          cell(tr, "td", row.seg.label || "Not numbered");
          var td = cell(tr, "td");
          var a = document.createElement("a");
          a.href = "#";
          a.setAttribute("role", "button");
          a.textContent = pageText(row.seg.pages);
          a.setAttribute("aria-label", "View " + r.paper.name + " at page " + row.seg.pages[0]);
          a.addEventListener("click", (function (paper, pageNo) {
            return function (e) { e.preventDefault(); openViewer(paper, pageNo, e.currentTarget); };
          })(r.paper, row.seg.pages[0]));
          td.appendChild(a);
          cell(tr, "td", row.words.join(", "));
          body.appendChild(tr);
        });
        table.appendChild(body); wrap.appendChild(table); box.appendChild(wrap);
      }
      el.list.appendChild(box);
    });
    el.summary.textContent = total
      ? plural(total, "matching question") + " in " + withHits + " of " + plural(results.length, "paper") + ", oldest paper first."
      : "No questions matched. Try Show more questions, or add more key words.";
    el.copyStatus.textContent = "";
    el.results.hidden = false;
    say("");
    el.heading.focus({ preventScroll: true });
    el.results.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  function copyText() {
    if (!lastResults) { return ""; }
    return lastResults.map(function (r) {
      var lines = [r.paper.name + " (" + sessionText(r.paper.info) + ")"];
      if (!r.rows.length) { lines.push("  No matching questions"); }
      r.rows.forEach(function (row) {
        lines.push("  Question " + (row.seg.label || "not numbered") + ", page " + pageText(row.seg.pages) + ": " + row.words.join(", "));
      });
      return lines.join("\n");
    }).join("\n\n");
  }

  function clearAll() {
    closeViewer();
    papers = [];
    sylTf = null;
    lastResults = null;
    el.terms.value = "";
    el.sylName.textContent = "";
    el.results.hidden = true;
    el.list.textContent = "";
    say("");
    drawPapers();
  }

  function dropBox(drop, onFiles) {
    ["dragenter", "dragover"].forEach(function (type) {
      drop.addEventListener(type, function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (type) {
      drop.addEventListener(type, function () { drop.classList.remove("is-over"); });
    });
    drop.addEventListener("drop", function (e) { e.preventDefault(); onFiles(e.dataTransfer.files); });
  }

  el.sylPick.addEventListener("click", function () { el.sylInput.click(); });
  el.sylInput.addEventListener("change", function () { addSyllabus(el.sylInput.files[0]); el.sylInput.value = ""; });
  dropBox(el.sylDrop, function (files) { addSyllabus(files[0]); });
  el.papPick.addEventListener("click", function () { el.papInput.click(); });
  el.papInput.addEventListener("change", function () { addPapers(el.papInput.files); el.papInput.value = ""; });
  dropBox(el.papDrop, addPapers);
  el.terms.addEventListener("input", update);
  el.run.addEventListener("click", find);
  el.vPrev.addEventListener("click", function () { drawPage(view.page - 1); });
  el.vNext.addEventListener("click", function () { drawPage(view.page + 1); });
  el.vClose.addEventListener("click", closeViewer);
  el.viewer.addEventListener("click", function (e) { if (e.target === el.viewer) { closeViewer(); } });
  document.addEventListener("keydown", function (e) {
    if (el.viewer.hidden) { return; }
    if (e.key === "Escape") { closeViewer(); }
    else if (e.key === "ArrowLeft" && !el.vPrev.disabled) { drawPage(view.page - 1); }
    else if (e.key === "ArrowRight" && !el.vNext.disabled) { drawPage(view.page + 1); }
  });
  el.clear.addEventListener("click", clearAll);
  el.copy.addEventListener("click", function () {
    var text = copyText();
    var done = function () { el.copyStatus.textContent = "Results copied. Paste them into your document."; };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { el.copyStatus.textContent = "Copying was blocked by the browser."; });
    } else { el.copyStatus.textContent = "This browser cannot copy. Select the results and copy them yourself."; }
  });

  // Exposed for testing in the browser console only
  window.PastPaperFinder = { keyTerms: keyTerms, cutQuestions: cutQuestions, findSession: findSession };

  root.hidden = false;
  update();
})();
