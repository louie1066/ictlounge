/* Past Paper Question Builder (Tools menu, Teacher tools). tools/past-paper-finder.html.
   The teacher adds a syllabus extract (PDF), up to 5 past question papers and up to 5 mark schemes (PDF). The tool lists, paper by paper in
   year order, the questions whose text matches key words from the syllabus, with the question number, the page number and the page of
   the mark scheme that goes with it. The teacher marks the pages to keep (tick box in the table, or Keep this page in the viewer) and
   Create Past Paper joins the kept pages into one past paper PDF and one mark scheme PDF (pdf-lib, loaded when needed).
   Everything runs in the browser with PDF.js (js/vendor/pdfjs-6.5.438/). Nothing is uploaded.

   Parts of this file:
   1. Words: tidy text, split it into words, take plurals off (stem), common words to ignore
   2. Key words: pull key words and short phrases out of the syllabus text
   3. Papers: read each page's text lines, then cut the paper into questions by their numbers 1, (a), (i) in the left margin
   4. Year: the exam series and year from the file name (0417_s23_qp_12) or the front page (May/June 2023)
   5. Matching: score each question by the key words in it; rare words count more than words found in most questions
   5b. Mark schemes: find the page of each question number (1, 2(a), 2(b)(i)) in the mark scheme's Question column
   6. Screen: drop boxes, file lists, results, page viewer with Keep this page, Create Past Paper, Copy results */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;
  var MAX_PAPERS = 5;
  var MAX_SCHEMES = 5;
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
      var h = Math.max.apply(null, line.items.map(function (it) { return it.h; }));
      return { x: line.items[0].x, y: line.y, h: h, text: text.replace(/\s+/g, " ").trim() };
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

  /* ---------- 5b. Mark schemes ---------- */
  // Cambridge mark schemes are tables with the columns Question, Answer and Marks. Each row starts with the question number in the
  // left column (1, 2(a), 2(b)(i)). Only pages with that table heading are searched, so the numbered lists on the "generic marking
  // principles" pages at the front are not taken for questions. An older mark scheme with no such heading is searched on every page.
  var MS_NOISE = /mark\s*scheme|^page\s*\d|syllabus|ucles|^\d{4}\/\d{2}|published|^\s*\d+\s*$/i;
  function msIndex(pages) {
    // The table heading row: starts with "Question" and has "Answer" (capitals as printed, so answer text is not taken for it)
    var HEAD = function (t) { return /^Question\b/.test(t) && /\bAnswers?\b/.test(t); };
    var withHead = pages.map(function (p) {
      return p.lines.some(function (l) { return HEAD(l.text) && /\bMarks?\b/.test(l.text); });
    });
    var useAll = !withHead.some(Boolean);
    var at = Object.create(null), order = [], seq = [], body = [];
    pages.forEach(function (p, i) {
      body[i + 1] = false;
      if (!useAll && !withHead[i]) { return; }
      var started = useAll, above = 0;   // above: answer lines between the table heading and this line
      p.lines.forEach(function (line) {
        if (!started) { if (HEAD(line.text)) { started = true; } return; }
        if (MS_NOISE.test(line.text) || HEAD(line.text)) { return; }
        body[i + 1] = true;
        var m = line.x <= p.width * 0.25 && /^([1-9]\d?)\s*((?:\(\s*[a-z]{1,4}\s*\)\s*)*)(?=[\s,\u2013-]|$)/.exec(line.text);
        if (m && +m[1] <= 40) {
          var label = m[1] + m[2].replace(/\s+/g, "");
          if (!at[label]) { at[label] = []; order.push(label); }
          if (at[label].indexOf(i + 1) < 0) { at[label].push(i + 1); }
          seq.push({ label: label, page: i + 1, above: above });
        }
        above++;
      });
    });
    return { at: at, order: order, seq: seq, body: body, total: pages.length };
  }
  // The mark scheme pages for one question label: the pages of the label and its parts ("2" also takes 2(a), 2(b)(i)...).
  // A label not in the mark scheme falls back to its parent ("2(b)(i)" to "2(b)" to "2"). An answer can run on past its last page:
  // the pages up to the next question's row are added, and that row's page too when answer lines sit above the row
  // (at most 2 more pages). After the last question, following pages with answer lines are added (at most 2).
  function msPagesFor(ms, label) {
    var idx = ms && ms.index;
    if (!idx || !label) { return []; }
    var inFam = function (k, lab) { return k === lab || k.indexOf(lab + "(") === 0; };
    var lab = label, pages = [];
    while (lab) {
      pages = [];
      idx.seq.forEach(function (o) { if (inFam(o.label, lab) && pages.indexOf(o.page) < 0) { pages.push(o.page); } });
      if (pages.length) { break; }
      var up = lab.replace(/\([a-z]+\)$/, "");
      lab = up === lab ? "" : up;
    }
    if (!pages.length) { return []; }
    var lo = Math.min.apply(null, pages), hi = Math.max.apply(null, pages), cap = hi + 2;
    var last = -1;
    idx.seq.forEach(function (o, k) { if (inFam(o.label, lab)) { last = k; } });
    var next = null;
    for (var k = last + 1; k < idx.seq.length; k++) { if (!inFam(idx.seq[k].label, lab)) { next = idx.seq[k]; break; } }
    if (next) {
      if (next.page > hi) { hi = Math.min(cap, next.above > 0 ? next.page : next.page - 1); }
    } else {
      while (hi < Math.min(cap, idx.total) && idx.body[hi + 1]) { hi++; }
    }
    var list = [];
    for (var n = lo; n <= hi; n++) { list.push(n); }
    return list;
  }
  // Pairs a mark scheme with its paper by the Cambridge file name: 0417_s23_ms_12 goes with 0417_s23_qp_12
  function pairKey(name) {
    var m = /(\d{4})[_\- ]?([msw]\d{2})[_\- ]?(?:qp|ms)[_\- ]?(\d{1,2})/i.exec(name);
    if (m) { return (m[1] + "_" + m[2] + "_" + m[3]).toLowerCase(); }
    m = /([msw]\d{2})[_\- ]?(?:qp|ms)[_\- ]?(\d{1,2})/i.exec(name);
    return m ? (m[1] + "_" + m[2]).toLowerCase() : "";
  }
  // "ms" or "qp" from the file name, or "" when the name does not say
  function fileKind(name) {
    if (/mark\s*scheme|(^|[^a-z])ms([^a-z]|$)/i.test(name)) { return "ms"; }
    if (/question\s*paper|(^|[^a-z])qp([^a-z]|$)/i.test(name)) { return "qp"; }
    return "";
  }

  /* ---------- 6. Screen ---------- */
  var $ = function (sel) { return root.querySelector(sel); };
  var el = {
    sylDrop: $('[data-drop="syllabus"]'), sylPick: $('[data-pick="syllabus"]'), sylInput: $('[data-input="syllabus"]'), sylName: $("[data-syllabus-name]"),
    terms: $("[data-terms]"), termCount: $("[data-term-count]"),
    papDrop: $('[data-drop="papers"]'), papPick: $('[data-pick="papers"]'), papInput: $('[data-input="papers"]'), papList: $("[data-papers]"),
    msDrop: $('[data-drop="schemes"]'), msPick: $('[data-pick="schemes"]'), msInput: $('[data-input="schemes"]'), msList: $("[data-schemes]"),
    filesStatus: $("[data-files-status]"),
    keepSummary: $("[data-keep-summary]"), create: $("[data-create]"), createStatus: $("[data-create-status]"), dlBox: $("[data-downloads]"),
    dlPaper: $("[data-dl-paper]"), dlMs: $("[data-dl-ms]"), unkeepAll: $("[data-unkeep]"),
    nameQp: $("[data-name-qp]"), nameMs: $("[data-name-ms]"), pack: $("[data-pack]"), renumber: $("[data-renumber]"),
    progWrap: $("[data-progress]"), progBar: $("[data-progress] [data-bar]"), progTrack: $("[data-progress] .pdf-bar"),
    progText: $("[data-progress-text]"), madeFiles: $("[data-made-files]"), guide: $("[data-guide]"),
    stepSyllabus: $('[data-step="syllabus"]'), stepTerms: $('[data-step="terms"]'), stepSchemes: $('[data-step="schemes"]'),
    stepFind: $('[data-step="find"]'),
    strict: $("[data-strict]"), run: $("[data-run]"), clear: $("[data-clear]"), status: $("[data-status]"),
    results: $("[data-results]"), summary: $("[data-summary]"), list: $("[data-list]"), copy: $("[data-copy]"), copyStatus: $("[data-copy-status]"),
    heading: $("#ppf-h5"),
    viewer: $("[data-viewer]"), vTitle: $("[data-viewer-title]"), vPage: $("[data-viewer-page]"), vPrev: $("[data-viewer-prev]"),
    vNext: $("[data-viewer-next]"), vClose: $("[data-viewer-close]"), vBody: $("[data-viewer-body]"), vCanvas: $("[data-viewer-canvas]"),
    vNote: $("[data-viewer-note]"), vKeep: $("[data-viewer-keep]"),
    vStage: $("[data-viewer-stage]"), vBoxes: $("[data-viewer-boxes]"), vWhite: $("[data-viewer-whiteout]"),
    vWhiteUndo: $("[data-viewer-whiteout-undo]"), vWhiteClear: $("[data-viewer-whiteout-clear]")
  };
  var view = { paper: null, doc: null, page: 1, total: 0, token: 0, opener: null, white: false };
  var sylTf = null;     // how many times each word (stem) is used in the syllabus extract; null when no syllabus was added
  // Past papers and mark schemes share one shape: { id, kind: "qp" | "ms", name, file, pages, info, state: "reading" | "ready" | "error",
  // note, keep: { page number: true } }. Papers also have segs (the questions); mark schemes have index (5b) and pairId (the paper's id,
  // 0 for none) and userSet (true once the teacher chose the paper in the list).
  var papers = [];
  var schemes = [];
  var rowControls = [];   // the Keep tick box of each results row, with the pages it keeps
  var creating = false;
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
    goTo(el.stepTerms);   // on to step 2, where the key words appear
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

  // Past papers and mark schemes. A file whose name says it is the other kind (qp / ms) is put in the other list.
  function addFiles(files, want) {
    var list = Array.prototype.slice.call(files || []);
    var notPdf = 0, full = 0, moved = 0;
    list.forEach(function (file) {
      if (!isPdf(file)) { notPdf++; return; }
      var kind = fileKind(file.name) || want;
      var target = kind === "ms" ? schemes : papers;
      if (target.length >= (kind === "ms" ? MAX_SCHEMES : MAX_PAPERS)) { full++; return; }
      if (kind !== want) { moved++; }
      var item = { id: nextId++, kind: kind, name: cleanName(file.name), file: file, segs: [], index: null, pages: 0, keep: Object.create(null),
        info: findSession(file.name, ""), state: "reading", note: "Waiting…", pairId: 0, userSet: false };
      target.push(item);
      queue = queue.then(function () {
        if (papers.indexOf(item) < 0 && schemes.indexOf(item) < 0) { return; }   // removed before it was read
        return readPdf(file, function (i, n) { item.note = "Reading page " + i + " of " + n; drawLists(); }).then(function (pages) {
          var front = pages.slice(0, 2).map(function (p) { return p.lines.map(function (l) { return l.text; }).join(" "); }).join(" ");
          item.pages = pages.length;
          item.info = findSession(file.name, front);
          var hasText = pages.some(function (p) { return p.lines.length; });
          if (!hasText) {
            item.state = "error"; item.note = "No text found. It may be a scanned picture of the " + (kind === "ms" ? "mark scheme." : "paper.");
          } else if (kind === "ms") {
            item.index = msIndex(pages);
            var qs = Object.create(null);
            item.index.order.forEach(function (k) { qs[k.replace(/\(.*$/, "")] = true; });
            var nq = Object.keys(qs).length;
            item.state = "ready";
            item.note = plural(pages.length, "page") + ", " + (nq ? "answers for " + plural(nq, "question") + " found" : "question numbers not found");
          } else {
            item.segs = cutQuestions(pages);
            var numbered = item.segs.filter(function (sg) { return sg.q > 0; });
            var lastQ = numbered.length ? numbered[numbered.length - 1].q : 0;
            item.state = "ready";
            item.note = plural(pages.length, "page") + ", " + (lastQ ? plural(lastQ, "question") : "question numbers not found (page numbers only)");
          }
          drawLists();
          if (lastResults) { render(false); }
        }).catch(function (err) {
          item.state = "error"; item.note = "Not read because " + readError(err) + ".";
          drawLists();
        });
      });
    });
    if (list.length - notPdf - full > 0) { goTo(want === "qp" ? el.stepSchemes : el.stepFind); }   // on to the next step
    var msg = [];
    if (moved) { msg.push(plural(moved, "file was", "files were") + " put in the other list, because the file name says it is " + (want === "ms" ? "a past paper." : "a mark scheme.")); }
    if (full) { msg.push("Up to " + MAX_PAPERS + " past papers and " + MAX_SCHEMES + " mark schemes can be added. " + plural(full, "file was", "files were") + " left out."); }
    if (notPdf) { msg.push(plural(notPdf, "file was", "files were") + " left out because only PDF files can be added."); }
    el.filesStatus.textContent = msg.join(" ");
    drawLists();
  }

  // Each mark scheme the teacher has not paired by hand is paired by file name, one mark scheme to a paper
  function autoPair() {
    schemes.forEach(function (ms) { if (!ms.userSet) { ms.pairId = 0; } });
    schemes.forEach(function (ms) {
      if (ms.userSet) { return; }
      var key = pairKey(ms.name);
      if (!key) { return; }
      papers.some(function (p) {
        if (pairKey(p.name) !== key || schemes.some(function (o) { return o.pairId === p.id; })) { return false; }
        ms.pairId = p.id;
        return true;
      });
    });
  }
  function schemeFor(paper) {
    var found = null;
    schemes.some(function (ms) { if (ms.pairId === paper.id && ms.state === "ready") { found = ms; return true; } return false; });
    return found;
  }
  // Mark schemes in the order of their papers (oldest first), then any not paired, by year
  function orderedSchemes() {
    var out = [];
    papers.slice().sort(byYear).forEach(function (p) {
      schemes.forEach(function (ms) { if (ms.pairId === p.id) { out.push(ms); } });
    });
    schemes.slice().sort(byYear).forEach(function (ms) { if (out.indexOf(ms) < 0) { out.push(ms); } });
    return out;
  }

  function smallButton(text, label, onClick) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "pdf-small";
    btn.textContent = text;
    btn.setAttribute("aria-label", label);
    btn.addEventListener("click", onClick);
    return btn;
  }
  function removeItem(item) {
    papers = papers.filter(function (p) { return p !== item; });
    schemes = schemes.filter(function (p) { return p !== item; });
    schemes.forEach(function (ms) { if (ms.pairId === item.id) { ms.pairId = 0; ms.userSet = false; } });
    if (view.paper === item) { closeViewer(); }
    drawLists();
    if (lastResults) {
      lastResults = lastResults.filter(function (r) { return r.paper !== item; });
      render(false);
    }
    keepChanged();
  }
  function fileRow(item) {
    var li = document.createElement("li");
    var name = document.createElement("span");
    name.className = "pdf-file-name";
    name.textContent = item.name;
    var meta = document.createElement("span");
    meta.className = "pdf-file-meta";
    meta.textContent = sessionText(item.info) + ". " + item.note;
    var kept = document.createElement("span");
    kept.className = "ppf-kept";
    item.keptEl = kept;
    li.appendChild(name); li.appendChild(meta); li.appendChild(kept);
    if (item.kind === "ms") {
      var wrap = document.createElement("label");
      wrap.className = "ppf-pair";
      wrap.appendChild(document.createTextNode("Goes with "));
      var sel = document.createElement("select");
      sel.className = "pdf-text";
      var none = document.createElement("option");
      none.value = "0"; none.textContent = "No paper chosen";
      sel.appendChild(none);
      papers.slice().sort(byYear).forEach(function (p) {
        var o = document.createElement("option");
        o.value = String(p.id); o.textContent = p.name;
        sel.appendChild(o);
      });
      sel.value = String(item.pairId || 0);
      sel.addEventListener("change", function () {
        var id = +sel.value;
        schemes.forEach(function (o) { if (o !== item && id && o.pairId === id) { o.pairId = 0; o.userSet = true; } });   // one mark scheme to a paper
        item.pairId = id; item.userSet = true;
        drawLists();
        if (lastResults) { render(false); }
      });
      wrap.appendChild(sel);
      li.appendChild(wrap);
    }
    var btns = document.createElement("span");
    btns.className = "pdf-file-actions";
    if (item.state === "ready") {
      btns.appendChild(smallButton("View", "View " + item.name, function (e) { openViewer(item, 1, e.currentTarget); }));
    }
    btns.appendChild(smallButton("Remove", "Remove " + item.name, function () { removeItem(item); }));
    li.appendChild(btns);
    return li;
  }
  function drawLists() {
    autoPair();
    el.papList.textContent = "";
    papers.slice().sort(byYear).forEach(function (p) { el.papList.appendChild(fileRow(p)); });
    el.msList.textContent = "";
    orderedSchemes().forEach(function (ms) { el.msList.appendChild(fileRow(ms)); });
    update();
    refreshKeep();
  }

  function update() {
    var terms = parseTerms(el.terms.value);
    el.termCount.textContent = terms.length ? plural(terms.length, "key word") : "";
    var ready = papers.filter(function (p) { return p.state === "ready"; }).length;
    var busy = papers.concat(schemes).some(function (p) { return p.state === "reading"; });
    el.run.disabled = !terms.length || !ready || busy;
  }

  // Kept pages
  function keptList(item) {
    return Object.keys(item.keep).map(Number).filter(function (n) { return item.keep[n]; }).sort(function (a, b) { return a - b; });
  }
  function setKeep(item, pages, on) {
    pages.forEach(function (n) { if (on) { item.keep[n] = true; } else { delete item.keep[n]; } });
  }
  function refreshKeep() {
    rowControls.forEach(function (rc) {
      var total = 0, kept = 0;
      rc.parts.forEach(function (part) { part.pages.forEach(function (n) { total++; if (part.item.keep[n]) { kept++; } }); });
      rc.cb.checked = total > 0 && kept === total;
      rc.cb.indeterminate = kept > 0 && kept < total;
    });
    var qp = 0, ms = 0;
    papers.concat(schemes).forEach(function (item) {
      var n = keptList(item).length;
      if (item.kind === "ms") { ms += n; } else { qp += n; }
      if (item.keptEl) { item.keptEl.textContent = n ? plural(n, "page") + " kept" : ""; }
    });
    el.keepSummary.textContent = qp || ms
      ? "Pages kept: " + plural(qp, "past paper page") + " and " + plural(ms, "mark scheme page") + ". Every other page is left out."
      : "No pages kept yet. Tick Keep in the results table, or press Keep this page when you view a page.";
    el.create.disabled = creating || !(qp || ms);
    el.unkeepAll.hidden = !(qp || ms);
    if (!el.viewer.hidden && view.paper) { showKeepButton(); }
  }
  // After any change to the kept pages, PDFs made before no longer match: hide their links
  function keepChanged() {
    el.dlBox.hidden = true;
    el.createStatus.textContent = "";
    refreshKeep();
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
    el.vTitle.textContent = paper.name + (paper.kind === "ms" ? " (mark scheme)" : "");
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
    showKeepButton();
    drawBoxes();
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
  function showKeepButton() {
    var on = !!(view.paper && view.paper.keep[view.page]);
    el.vKeep.setAttribute("aria-pressed", on ? "true" : "false");
    el.vKeep.textContent = on ? "Kept \u2713" : "Keep this page";
    el.vKeep.disabled = !view.doc;
    el.vBody.classList.toggle("is-kept", on);
  }
  function toggleViewerKeep() {
    if (!view.paper || !view.doc) { return; }
    setKeep(view.paper, [view.page], !view.paper.keep[view.page]);
    keepChanged();
  }
  function closeViewer() {
    if (view.white) { toggleWhite(); }
    el.viewer.hidden = true;
    document.body.classList.remove("ppf-viewing");
    view.token++;
    closeDoc();
    if (view.opener && document.contains(view.opener)) { view.opener.focus(); }
  }

  // Whiteout: the teacher drags a white box over part of a page, such as a question that does not apply. Boxes belong to a page of a
  // file: they are stored per paper and page as fractions of the page size (0 to 1, from the top left), and painted white on the
  // page when the PDF files are made. A whited-out page is kept, because only kept pages are put in the new files.
  function boxesOn(paper, n) { return (paper && paper.whiteouts && paper.whiteouts[n]) || []; }
  function setRect(b, r) {
    b.style.left = (r.x * 100) + "%"; b.style.top = (r.y * 100) + "%";
    b.style.width = (r.w * 100) + "%"; b.style.height = (r.h * 100) + "%";
  }
  function drawBoxes() {
    el.vBoxes.textContent = "";
    var list = boxesOn(view.paper, view.page);
    list.forEach(function (r, i) {
      var b = document.createElement("div");
      b.className = "ppf-box";
      b.setAttribute("data-box", String(i));
      b.setAttribute("title", "Click to remove this white box");
      setRect(b, r);
      el.vBoxes.appendChild(b);
    });
    el.vWhiteUndo.disabled = !list.length;
    el.vWhiteClear.disabled = !list.length;
  }
  function fraction(e) {
    var r = el.vStage.getBoundingClientRect();
    return { x: Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)), y: Math.min(1, Math.max(0, (e.clientY - r.top) / r.height)) };
  }
  function toggleWhite() {
    view.white = !view.white;
    el.vWhite.setAttribute("aria-pressed", view.white ? "true" : "false");
    el.vWhite.textContent = view.white ? "Whiteout on" : "Whiteout";
    el.vStage.classList.toggle("is-whiting", view.white);
    el.vNote.textContent = view.white ? "Whiteout on: drag over an area of the page to hide it. Click a white box to remove it." : "";
  }
  function addBox(paper, n, r) {
    if (!paper.whiteouts) { paper.whiteouts = Object.create(null); }
    (paper.whiteouts[n] = paper.whiteouts[n] || []).push(r);
    var wasKept = !!paper.keep[n];
    setKeep(paper, [n], true);
    keepChanged();
    showKeepButton();
    drawBoxes();
    el.vNote.textContent = wasKept ? "" : "This page is now kept too, because a whited-out page is kept.";
  }
  function removeBox(paper, n, i) {
    var list = boxesOn(paper, n);
    if (i < 0 || i >= list.length) { return; }
    list.splice(i, 1);
    if (!list.length) { delete paper.whiteouts[n]; }
    drawBoxes();
  }
  function undoBox() {
    var list = boxesOn(view.paper, view.page);
    if (list.length) { removeBox(view.paper, view.page, list.length - 1); }
  }
  function clearBoxes() {
    if (view.paper && view.paper.whiteouts) { delete view.paper.whiteouts[view.page]; }
    drawBoxes();
  }
  // A drag on the page draws a box. A click on a box removes it.
  function startBox(e) {
    if (!view.white || !view.paper || !view.doc || e.button > 0) { return; }
    var paper = view.paper, n = view.page;
    var hit = e.target.getAttribute ? e.target.getAttribute("data-box") : null;
    if (hit !== null) { removeBox(paper, n, Number(hit)); return; }
    e.preventDefault();
    var start = fraction(e);
    var draft = document.createElement("div");
    draft.className = "ppf-box is-draft";
    el.vBoxes.appendChild(draft);
    var rectTo = function (p) {
      return { x: Math.min(start.x, p.x), y: Math.min(start.y, p.y), w: Math.abs(p.x - start.x), h: Math.abs(p.y - start.y) };
    };
    var move = function (ev) { setRect(draft, rectTo(fraction(ev))); };
    var end = function () {
      window.removeEventListener("pointermove", move);
      window.removeEventListener("pointerup", up);
      window.removeEventListener("pointercancel", end);
      draft.remove();
    };
    var up = function (ev) {
      var r = rectTo(fraction(ev));
      end();
      if (r.w >= 0.01 && r.h >= 0.01) { addBox(paper, n, r); }
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
    window.addEventListener("pointercancel", end);
  }
  // Paints the white boxes on one page of the new PDF. PDF pages can be rotated, so the box corners are turned into the
  // page's own coordinates (origin bottom left) for each rotation.
  function whiteOut(lib, pg, rects) {
    if (!rects || !rects.length) { return; }
    var size = pg.getSize(), W = size.width, H = size.height;
    var angle = ((pg.getRotation().angle % 360) + 360) % 360;
    var dispW = angle % 180 === 0 ? W : H, dispH = angle % 180 === 0 ? H : W;
    var toUser = function (px, py) {
      if (angle === 90) { return [py, px]; }
      if (angle === 180) { return [W - px, py]; }
      if (angle === 270) { return [W - py, H - px]; }
      return [px, H - py];
    };
    rects.forEach(function (r) {
      var corners = [[r.x, r.y], [r.x + r.w, r.y], [r.x, r.y + r.h], [r.x + r.w, r.y + r.h]].map(function (c) {
        return toUser(c[0] * dispW, c[1] * dispH);
      });
      var xs = corners.map(function (c) { return c[0]; }), ys = corners.map(function (c) { return c[1]; });
      var x0 = Math.min.apply(null, xs), y0 = Math.min.apply(null, ys);
      pg.drawRectangle({ x: x0, y: y0, width: Math.max.apply(null, xs) - x0, height: Math.max.apply(null, ys) - y0, color: lib.rgb(1, 1, 1) });
    });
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
    lastResults = match(ready, terms, NEED[el.strict.value] || NEED.normal);
    render(true);
  }
  function pageLink(item, pages, label) {
    var a = document.createElement("a");
    a.href = "#";
    a.setAttribute("role", "button");
    a.className = "ppf-pg-btn";
    a.textContent = pageText(pages);
    a.setAttribute("aria-label", label);
    a.addEventListener("click", function (e) { e.preventDefault(); openViewer(item, pages[0], e.currentTarget); });
    return a;
  }
  // Draws the results. moveTo: scroll to the results (after Find); false when only the mark scheme pairing or a file changed.
  function render(moveTo) {
    if (!lastResults) { return; }
    el.list.textContent = "";
    rowControls = [];
    var total = 0, withHits = 0;
    lastResults.forEach(function (r) {
      total += r.rows.length;
      if (r.rows.length) { withHits++; }
      var ms = schemeFor(r.paper);
      var box = document.createElement("div");
      box.className = "ppf-paper";
      var h = document.createElement("h3");
      h.textContent = r.paper.name;
      var meta = document.createElement("p");
      meta.className = "ppf-meta";
      meta.textContent = sessionText(r.paper.info) + ". " + (r.rows.length ? plural(r.rows.length, "matching question") + "." : "No matching questions.") +
        " " + (ms ? "Mark scheme: " + ms.name + "." : "No mark scheme added for this paper.");
      box.appendChild(h); box.appendChild(meta);
      if (r.rows.length) {
        var wrap = document.createElement("div");
        wrap.className = "table-wrap";
        var table = document.createElement("table");
        table.className = "ppf-table";
        var head = document.createElement("thead"), hr = document.createElement("tr");
        cell(hr, "th", "Keep").className = "ppf-c-keep";
        cell(hr, "th", "Question").className = "ppf-c-q";
        cell(hr, "th", "Paper page").className = "ppf-c-pg";
        cell(hr, "th", "Mark scheme page").className = "ppf-c-pg";
        cell(hr, "th", "Key words found").className = "ppf-c-words";
        head.appendChild(hr); table.appendChild(head);
        var body = document.createElement("tbody");
        r.rows.forEach(function (row) {
          var label = row.seg.label || "not numbered";
          row.ms = ms;
          row.msPages = ms ? msPagesFor(ms, row.seg.label) : [];
          var tr = document.createElement("tr");
          var keepTd = cell(tr, "td");
          keepTd.className = "ppf-c-keep";
          var cb = document.createElement("input");
          cb.type = "checkbox";
          cb.setAttribute("aria-label", "Keep the pages of question " + label + " in " + r.paper.name + (row.msPages.length ? " and its mark scheme" : ""));
          keepTd.appendChild(cb);
          var parts = [{ item: r.paper, pages: row.seg.pages }];
          if (row.msPages.length) { parts.push({ item: ms, pages: row.msPages }); }
          rowControls.push({ cb: cb, parts: parts });
          cb.addEventListener("change", function () {
            parts.forEach(function (part) { setKeep(part.item, part.pages, cb.checked); });
            keepChanged();
          });
          var qTd = cell(tr, "td", row.seg.label || "Not numbered");
          qTd.className = "ppf-c-q";
          var inline = document.createElement("span");   // the key words under the question number, shown on phones only
          inline.className = "ppf-words-inline";
          inline.textContent = row.words.join(", ");
          qTd.appendChild(inline);
          var pTd = cell(tr, "td");
          pTd.className = "ppf-c-pg";
          pTd.appendChild(pageLink(r.paper, row.seg.pages, "View " + r.paper.name + " at page " + row.seg.pages[0]));
          var mTd = cell(tr, "td");
          mTd.className = "ppf-c-pg";
          if (row.msPages.length) {
            mTd.appendChild(pageLink(ms, row.msPages, "View the mark scheme " + ms.name + " at page " + row.msPages[0]));
          } else {
            mTd.textContent = ms ? "Not found" : "None";
            mTd.classList.add("ppf-none");
          }
          cell(tr, "td", row.words.join(", ")).className = "ppf-c-words";
          body.appendChild(tr);
        });
        table.appendChild(body); wrap.appendChild(table); box.appendChild(wrap);
      }
      el.list.appendChild(box);
    });
    el.summary.textContent = total
      ? plural(total, "matching question") + " in " + withHits + " of " + plural(lastResults.length, "paper") + ", oldest paper first."
      : "No questions matched. Try Show more questions, or add more key words.";
    el.results.hidden = false;
    refreshKeep();
    if (!moveTo) { return; }
    el.copyStatus.textContent = "";
    say("");
    el.heading.focus({ preventScroll: true });
    el.results.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  // Create Past Paper: the kept pages of the papers (oldest first, pages in order) become one PDF, and the kept pages of the mark
  // schemes (in the order of their papers) another. pdf-lib copies the pages, so the text in them stays sharp and searchable.
  var pdfLibPromise = null;
  function loadPdfLib() {
    if (window.PDFLib) { return Promise.resolve(window.PDFLib); }
    if (!pdfLibPromise) {
      pdfLibPromise = new Promise(function (resolve, reject) {
        var sc = document.createElement("script");
        sc.src = new URL("vendor/pdf-lib.min.js", me ? me.src : location.href).href;
        sc.onload = function () { if (window.PDFLib) { resolve(window.PDFLib); } else { reject(new Error("pdf-lib")); } };
        sc.onerror = function () { pdfLibPromise = null; reject(new Error("pdf-lib")); };
        document.head.appendChild(sc);
      });
    }
    return pdfLibPromise;
  }
  // Renumbering. The question numbers printed in the left margin are found with their positions (PDF user space) and
  // covered by a white box with the new number. A number's new value comes from a map built in the order the questions
  // appear in the new file (oldest paper first), so 1, 2, 3... run on. The mark scheme uses the map of the paper it goes with.
  var NUM_QP = /^([1-9]\d?)(?=\s|$)/, NUM_MS = /^([1-9]\d?)(?=\(|\s|$)/;
  function stemSpots(content, view, vw, vh, ms) {
    var re = ms ? NUM_MS : NUM_QP, out = [];
    content.items.forEach(function (it) {
      var str = (it.str || "").replace(/^\s+/, "");
      if (!str || Math.abs(it.transform[1]) > 0.01 || Math.abs(it.transform[2]) > 0.01) { return; }
      if ((it.transform[4] - view[0]) / vw >= 0.3) { return; }   // the left margin only
      var m = re.exec(str);
      if (!m) { return; }
      var size = Math.abs(it.transform[3]) || 10, digits = m[1].length;
      var nw = Math.max((it.width || 0) * digits / str.length, size * 0.6 * digits);
      out.push({ num: m[1], x: it.transform[4], y: it.transform[5], size: size, nw: nw,
        fx: (it.transform[4] - view[0] + nw / 2) / vw, fy: (view[3] - it.transform[5] - size * 0.35) / vh });   // centre, as fractions of the page
    });
    return out;
  }
  // Reads the number positions of the kept pages of one file into item.spots (page number -> spots)
  function loadSpots(item, ms) {
    return item.file.arrayBuffer().then(function (buf) {
      return loadPdfJs().then(function (pdfjs) { return pdfjs.getDocument({ data: new Uint8Array(buf) }).promise; });
    }).then(function (doc) {
      item.spots = Object.create(null);
      var step = Promise.resolve();
      keptList(item).forEach(function (n) {
        step = step.then(function () {
          return doc.getPage(n).then(function (page) {
            var view = page.view, vw = view[2] - view[0], vh = view[3] - view[1];
            // A mark scheme's numbers are only read from its question table pages (not the marking principles)
            if (ms && item.index && !item.index.body[n]) { item.spots[n] = []; page.cleanup(); return; }
            return page.getTextContent().then(function (content) {
              item.spots[n] = stemSpots(content, view, vw, vh, ms);
              // A number under a white box belongs to a question that has been removed (turned pages are not checked)
              var boxes = (item.whiteouts && item.whiteouts[n]) || [];
              if (boxes.length && !(page.rotate % 360)) {
                item.spots[n].forEach(function (sp) {
                  sp.hidden = boxes.some(function (r) { return sp.fx >= r.x && sp.fx <= r.x + r.w && sp.fy >= r.y && sp.fy <= r.y + r.h; });
                });
              }
              page.cleanup();
            });
          });
        });
      });
      return step.then(function () { doc.loadingTask.destroy(); }, function (err) { doc.loadingTask.destroy(); throw err; });
    });
  }
  // The question numbers that are in the new paper, in order: numbers on the kept pages that are real question numbers of the
  // paper and are not under a white box
  function visibleStems(item) {
    var valid = Object.create(null), any = false, seen = Object.create(null), out = [];
    (item.segs || []).forEach(function (sg) { if (sg.q > 0) { valid[String(sg.q)] = true; any = true; } });
    keptList(item).forEach(function (n) {
      ((item.spots && item.spots[n]) || []).slice().sort(function (a, b) { return b.y - a.y || a.x - b.x; }).forEach(function (sp) {
        if (sp.hidden || seen[sp.num] || (any && !valid[sp.num])) { return; }
        seen[sp.num] = true; out.push(sp.num);
      });
    });
    return out;
  }
  // Builds item.renumber (old number -> new number) for each paper, numbering on across the papers in order
  function buildRenumber(qpItems) {
    var next = 1;
    qpItems.forEach(function (item) {
      item.renumber = Object.create(null);
      visibleStems(item).forEach(function (num) { item.renumber[num] = String(next++); });
    });
  }
  // The function that gives the new number for a file's items: a paper uses its own map, a mark scheme the map of its paper
  function rmapFor(item) {
    if (!item.spots) { return null; }
    if (item.renumber) { return function (num) { return item.renumber[num] || null; }; }
    var paper = papers.filter(function (p) { return p.id === item.pairId; })[0];
    if (paper && paper.renumber) { return function (num) { return paper.renumber[num] || null; }; }
    return null;
  }
  // Covers one printed number with a white box and draws the new number in its place (page coordinates)
  function coverNumber(lib, pg, font, sp, nu, dx, dy) {
    var x = sp.x + dx, y = sp.y + dy;
    pg.drawRectangle({ x: x - 1, y: y - 2, width: sp.nw + 2, height: sp.size + 3, color: lib.rgb(1, 1, 1) });
    pg.drawText(nu, { x: x, y: y, size: sp.size, font: font });
  }
  function overlayWhole(lib, pg, font, spots, rmap) {
    if (!rmap || !spots || ((pg.getRotation().angle % 360) + 360) % 360 !== 0) { return; }
    spots.forEach(function (sp) { var nu = rmap(sp.num); if (nu && nu !== sp.num && !sp.hidden) { coverNumber(lib, pg, font, sp, nu, 0, 0); } });
  }
  function changedList(item) {
    return Object.keys(item.renumber || {}).filter(function (k) { return item.renumber[k] !== k; })
      .map(function (k) { return k + " → " + item.renumber[k]; });
  }
  // Close up the gaps left by whiteout. Each kept page from the first whited-out one onwards is drawn by PDF.js (with its white
  // boxes painted on) and each row of pixels is checked for ink. Blank space that a white box covers is cut out, the page number
  // at the top is left off, and the rest is cut into pieces that start at each question or part number (1, (a), (ii)). The pieces
  // are then laid on new pages from the top down: a part that fits on one page is never split, a taller one is cut at a blank row.
  // pdf-lib copies each piece as a cut-out of the original page, so the text stays sharp and searchable. Positions use rows of
  // the drawn page (row 0 at the top); one row is vh / H points.
  var PACK = { width: 900, colL: 0.06, colR: 0.94, dark: 200, minInk: 12 };
  var PART = /^([1-9]\d?)(\s|\(|$)|^\(([a-z]|[ivx]{1,4})\)(\s|$)/;
  function scanPage(doc, n, rects) {
    return doc.getPage(n).then(function (page) {
      var view = page.view, vw = view[2] - view[0], vh = view[3] - view[1];
      if (((page.rotate || 0) % 360) !== 0) { page.cleanup(); return { n: n, rotated: true }; }
      var vp = page.getViewport({ scale: PACK.width / vw });
      var c = document.createElement("canvas");
      c.width = Math.ceil(vp.width); c.height = Math.ceil(vp.height);
      var ctx = c.getContext("2d", { willReadFrequently: true });
      ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, c.width, c.height);
      return page.render({ canvas: c, canvasContext: ctx, viewport: vp }).promise.then(function () {
        var H = c.height, x0 = Math.floor(c.width * PACK.colL), w = Math.ceil(c.width * PACK.colR) - x0;
        ctx.fillStyle = "#fff";
        (rects || []).forEach(function (r) { ctx.fillRect(r.x * c.width - 1, r.y * H - 1, r.w * c.width + 2, r.h * H + 2); });
        var data = ctx.getImageData(x0, 0, w, H).data, count = new Uint16Array(H);
        for (var y = 0; y < H; y++) {
          var k = 0, i = y * w * 4;
          for (var x = 0; x < w; x++, i += 4) { if (data[i] < PACK.dark || data[i + 1] < PACK.dark || data[i + 2] < PACK.dark) { k++; } }
          count[y] = k;
        }
        c.width = 0; c.height = 0;
        var cover = new Uint8Array(H);   // rows inside a white box
        (rects || []).forEach(function (r) {
          for (var y = Math.max(0, Math.floor(r.y * H)); y < Math.min(H, Math.ceil((r.y + r.h) * H)); y++) { cover[y] = 1; }
        });
        return page.getTextContent().then(function (content) {
          var starts = [], topLines = [];
          pageLines(content).forEach(function (l) {
            var row = Math.max(0, Math.floor((view[3] - l.y - l.h) / vh * H));
            if (row < H * 0.1) { topLines.push({ row: row, text: l.text }); }   // the printed page number is in the top rows
            if ((l.x - view[0]) / vw < 0.3 && PART.test(l.text)) {
              starts.push({ row: row, stem: /^[1-9]\d?(\s|$)/.test(l.text), text: l.text });
            }
          });
          page.cleanup();
          return measure({ n: n, view: view, vw: vw, vh: vh, H: H, w: w, count: count, cover: cover, starts: starts, rects: rects || [], topLines: topLines });
        });
      });
    });
  }
  function isBlank(s, y) { return y < 0 || y >= s.H || s.count[y] <= PACK.minInk; }
  // Finds the page number block at the top, the footer at the bottom, the space to cut out and the pieces that are left.
  function measure(s) {
    var H = s.H, gapRows = Math.max(2, Math.round(H * 0.01)), y, g;
    var first = 0; while (first < H && isBlank(s, first)) { first++; }
    var last = H - 1; while (last >= 0 && isBlank(s, last)) { last--; }
    s.headEnd = 0; s.footTop = H;
    // The printed page number at the top: a small block of any ink (a single digit has few dark pixels, so it is not
    // judged by the blank-row test above), followed by a clear gap of at least gapRows rows
    var y0 = 0; while (y0 < H * 0.08 && !s.count[y0]) { y0++; }
    if (y0 < H * 0.08) {
      var yEnd = y0, z = 0;
      for (y = y0; y < H && z < gapRows; y++) { if (s.count[y]) { yEnd = y + 1; z = 0; } else { z++; } }
      if (z >= gapRows && yEnd < H * 0.13) { s.headEnd = yEnd; }
    }
    if (last > H * 0.92) {    // the same at the bottom (the copyright line and Turn over)
      for (y = last, g = 0; y >= 0 && g < gapRows; y--) { g = isBlank(s, y) ? g + 1 : 0; }
      if (y + g + 1 > H * 0.85) { s.footTop = y + g + 1; }
    }
    var top = s.headEnd; while (top < s.footTop && isBlank(s, top)) { top++; }
    var bot = s.footTop; while (bot > top && isBlank(s, bot - 1)) { bot--; }
    s.cTop = top; s.cBot = bot;
    // The printed page number, from the top rows (the first number there); the page's own number if none is found
    var headText = (s.topLines || []).filter(function (t) { return t.row < s.headEnd; }).map(function (t) { return t.text; }).join(" ");
    var pn = s.headEnd ? /\d+/.exec(headText) : null;
    s.num = pn ? pn[0] : String(s.n);
    if (top >= bot) { s.pieces = []; return s; }
    var cuts = [], keepRows = Math.round(H * 0.015);
    for (y = top; y < bot; y++) {
      if (!isBlank(s, y)) { continue; }
      var a = y; while (y < bot && isBlank(s, y)) { y++; }
      var ov = 0; for (var k = a; k < y; k++) { ov += s.cover[k]; }
      if (ov >= H * 0.01) {
        var rule = function (r) { return r >= 0 && r < H && s.count[r] > s.w * 0.5; };   // a ruled line across the page
        if (rule(a - 1) && rule(y)) {
          // a whited-out table row: cut the gap and the ruled line under it, so the rows above and below meet on one line
          var e = y; while (e < bot && rule(e)) { e++; }
          cuts.push([a, e]);
          continue;
        }
        var keep = Math.max(keepRows, (y - a) - ov), remove = (y - a) - keep;
        if (remove > 0) { cuts.push([a + Math.floor(keep / 2), a + Math.floor(keep / 2) + remove]); }
      }
    }
    var pieces = [], from = top;
    cuts.forEach(function (c) { if (c[0] > from) { pieces.push({ s: s, r0: from, r1: c[0] }); } from = c[1]; });
    if (bot > from) { pieces.push({ s: s, r0: from, r1: bot }); }
    // Question and part numbers start a new piece, cut at the blank row just above the number
    s.starts.forEach(function (o) {
      var st = o.row, br = st; for (var yy = st; yy > st - H * 0.03; yy--) { if (isBlank(s, yy)) { br = yy; break; } }
      pieces.some(function (p, i) {
        if (st < p.r0 - H * 0.02 || st >= p.r1) { return false; }
        if (br <= p.r0 + 2) { p.start = true; p.stem = o.stem; }
        else if (br < p.r1 - 2) { pieces.splice(i + 1, 0, { s: s, r0: br, r1: p.r1, start: true, stem: o.stem }); p.r1 = br; }
        return true;
      });
    });
    s.pieces = pieces;
    return s;
  }
  // Lays the pieces of the flowing pages on new pages. Returns the plan: pages of { piece, y } (y in points from the top).
  function planPages(scans) {
    var f = scans[0], W = f.vw, Hp = f.vh;
    // Each new page has a label row at the top ("Pages 2, 4") above the questions
    var top = Hp * 0.07;
    var bottom = f.footTop < f.H ? f.footTop / f.H * Hp - Hp * 0.015 : Hp * 0.95;
    var spacer = Hp * 0.02, plan = [], P, cursor;
    var pts = function (p) { return (p.r1 - p.r0) * p.s.vh / p.s.H; };
    function newPage() { P = { items: [], foot: null, nums: [] }; plan.push(P); cursor = top; }
    function add(p, gap) { P.items.push({ piece: p, y: cursor + gap }); cursor += gap + pts(p); if (!P.foot && p.s.footTop < p.s.H) { P.foot = p.s; } if (p.s.num && P.nums.indexOf(p.s.num) < 0) { P.nums.push(p.s.num); } }
    function put(p, gap) {
      if (cursor <= top) { gap = 0; }
      if (cursor + gap + pts(p) <= bottom + 0.5) { add(p, gap); return; }
      var perRow = p.s.vh / p.s.H, room = Math.floor((bottom - cursor - gap) / perRow), cut = -1, y;
      for (y = p.r0 + room; room > p.s.H * 0.02 && y > p.r0 + room * 0.4; y--) { if (isBlank(p.s, y)) { cut = y; break; } }
      if (cut < 0) {
        if (cursor > top) { newPage(); put(p, 0); return; }
        cut = p.r0 + Math.max(1, room);   // nothing blank to cut at, even on an empty page: cut at the bottom of the page
      }
      add({ s: p.s, r0: p.r0, r1: cut }, gap);
      var next = cut; while (next < p.r1 && isBlank(p.s, next)) { next++; }
      newPage();
      if (next < p.r1) { put({ s: p.s, r0: next, r1: p.r1 }, 0); }
    }
    // Pieces are grouped into units: a unit starts at a question or part number and runs to the next one
    var units = [], prev = null;
    scans.forEach(function (s) {
      s.pieces.forEach(function (p) {
        p.gap = prev && prev.s !== s ? spacer : 0;
        var last = units[units.length - 1];
        // a new unit at each number, but a question's opening line (1, 2...) stays with the part after it
        if (!units.length || (p.start && !(last.stem && !last.joined))) { last = []; last.stem = !!p.stem; units.push(last); }
        else if (p.start) { last.joined = true; }
        last.push(p);
        prev = p;
      });
    });
    newPage();
    units.forEach(function (u) {
      var h = 0; u.forEach(function (p, i) { h += pts(p) + (i ? p.gap : 0); });
      if (cursor > top && cursor + u[0].gap + h > bottom && h <= bottom - top) { newPage(); }
      u.forEach(function (p) { put(p, p.gap); });
    });
    if (plan.length && !plan[plan.length - 1].items.length) { plan.pop(); }
    return { pages: plan, W: W, H: Hp };
  }
  function drawPlan(lib, out, src, plan, ctx) {
    var font = ctx.font, step = Promise.resolve();
    plan.pages.forEach(function (P) {
      step = step.then(function () {
        var page = out.addPage([plan.W, plan.H]);
        var pageNo = out.getPageCount();   // where each piece lands, for the mark scheme guide
        P.items.forEach(function (it) { ctx.item.placed.push({ n: it.piece.s.n, r0: it.piece.r0, r1: it.piece.r1, page: pageNo }); });
        var jobs = P.items.map(function (it) {
          var p = it.piece, s = p.s, k = s.vh / s.H, v = s.view;
          var l = v[0] + s.vw * PACK.colL, rt = v[0] + s.vw * PACK.colR;   // the margins (and any writing in them) are left off
          return out.embedPage(src.getPage(s.n - 1), { left: l, right: rt, top: v[3] - p.r0 * k, bottom: v[3] - p.r1 * k }).then(function (emb) {
            var x = (plan.W - s.vw) / 2, y = plan.H - it.y - (p.r1 - p.r0) * k;
            page.drawPage(emb, { x: x + s.vw * PACK.colL, y: y });
            if (ctx.rmap && s.spots) {   // the question numbers inside this piece, with their new numbers
              var xShift = x + s.vw * PACK.colL - l, yBottom = v[3] - p.r1 * k, yShift = y - yBottom;
              s.spots.forEach(function (sp) {
                var nu = ctx.rmap(sp.num);
                if (nu && nu !== sp.num && !sp.hidden && sp.y >= yBottom - 2 && sp.y <= v[3] - p.r0 * k) { coverNumber(lib, page, font, sp, nu, xShift, yShift); }
              });
            }
            s.rects.forEach(function (r) {   // the white boxes inside this piece
              var a = Math.max(r.y * s.H, p.r0), b = Math.min((r.y + r.h) * s.H, p.r1);
              if (b > a) { page.drawRectangle({ x: x + r.x * s.vw, y: plan.H - it.y - (b - p.r0) * k, width: r.w * s.vw, height: (b - a) * k, color: lib.rgb(1, 1, 1) }); }
            });
          });
        });
        if (P.nums.length) {   // the printed page numbers of the original pages this page's questions came from
          var label = (P.nums.length > 1 ? "Pages " : "Page ") + P.nums.join(", "), size = 9;
          page.drawText(label, { x: plan.W * 0.95 - font.widthOfTextAtSize(label, size), y: plan.H - plan.H * 0.035, size: size, font: font });
        }
        if (P.foot) {   // the footer of the page the first piece came from, in its own place at the bottom
          var s = P.foot, k = s.vh / s.H, v = s.view;
          jobs.push(out.embedPage(src.getPage(s.n - 1), { left: v[0], right: v[2], top: v[3] - s.footTop * k, bottom: v[1] }).then(function (emb) {
            page.drawPage(emb, { x: (plan.W - s.vw) / 2, y: 0 });
          }));
        }
        return Promise.all(jobs);
      });
    });
    return step;
  }
  // One file: kept pages before the first whited-out page are copied as they are; from there on the pages flow. A turned page,
  // or one that cannot be drawn, is copied whole and the flow starts again after it.
  function packItem(lib, out, src, item, ctx) {
    var nums = keptList(item), wo = item.whiteouts || {};
    var firstWo = -1;
    nums.some(function (n, i) { if (wo[n] && wo[n].length) { firstWo = i; return true; } return false; });
    var copyWhole = function (list) {
      if (!list.length) { return Promise.resolve(); }
      return out.copyPages(src, list.map(function (n) { return n - 1; })).then(function (pages) {
        pages.forEach(function (pg, k) {
          whiteOut(lib, pg, wo[list[k]]);
          overlayWhole(lib, pg, ctx.font, item.spots && item.spots[list[k]], ctx.rmap);
          out.addPage(pg);
          item.whole[list[k]] = out.getPageCount();
        });
      });
    };
    if (firstWo < 0) { return copyWhole(nums); }
    return copyWhole(nums.slice(0, firstWo)).then(function () { return item.file.arrayBuffer(); }).then(function (buf) {
      return loadPdfJs().then(function (pdfjs) { return pdfjs.getDocument({ data: new Uint8Array(buf) }).promise; });
    }).then(function (doc) {
      var flow = [], step = Promise.resolve();
      var flush = function () {
        var scans = flow; flow = [];
        if (!scans.length) { return Promise.resolve(); }
        return drawPlan(lib, out, src, planPages(scans), ctx);
      };
      nums.slice(firstWo).forEach(function (n) {
        step = step.then(function () { return scanPage(doc, n, wo[n]).catch(function () { return { n: n, rotated: true }; }); })
          .then(function (s) {
            if (!s.rotated) { s.spots = item.spots && item.spots[n]; item.scans[n] = s; flow.push(s); return null; }
            return flush().then(function () { return copyWhole([n]); });
          });
      });
      return step.then(flush).then(function () { doc.loadingTask.destroy(); }, function (err) { doc.loadingTask.destroy(); throw err; });
    });
  }

  // The mark scheme guide. For each question that is in the new past paper, the page and question number in the new mark scheme.
  // Each page of the new mark scheme is noted as it is made: item.whole (original page -> new page, for pages copied whole) and
  // item.placed (pieces of pages that were laid out again, with the rows they hold), so the guide is worked out from the real file.
  function outPagesOf(ms, n) {
    if (ms.whole && ms.whole[n]) { return [ms.whole[n]]; }
    var list = [];
    (ms.placed || []).forEach(function (p) { if (p.n === n && list.indexOf(p.page) < 0) { list.push(p.page); } });
    return list.sort(function (a, b) { return a - b; });
  }
  function labelFromText(text) {
    var m = /^([1-9]\d?)\s*((?:\(\s*[a-z]{1,4}\s*\)\s*)*)(?=[\s,–-]|$)/.exec(text);
    return m ? m[1] + m[2].replace(/\s+/g, "") : "";
  }
  // The new page where the row of a label starts. A page laid out again is searched by the row of the label; a page
  // copied whole is just its new page.
  function msPageOfLabel(ms, label, n) {
    var sc = ms.scans && ms.scans[n];
    if (sc) {
      var row = -1;
      sc.starts.some(function (st) { if (labelFromText(st.text) === label) { row = st.row; return true; } return false; });
      if (row >= 0) {
        var found = 0;
        (ms.placed || []).some(function (p) { if (p.n === n && row >= p.r0 && row < p.r1) { found = p.page; return true; } return false; });
        if (found) { return found; }
      }
    }
    var all = outPagesOf(ms, n);
    return all.length ? all[0] : 0;
  }
  function guideRow(ms, paper, num) {
    var stem = String(num);
    var fam = ms.index.order.filter(function (k) { return k.replace(/\(.*$/, "") === stem; });
    if (!fam.length) { return { why: "Not found in the mark scheme" }; }
    var pages = msPagesFor(ms, stem).filter(function (n) { return ms.keep[n]; });
    if (!pages.length) { return { why: "Its mark scheme page was not kept" }; }
    var first = pages[0], last = pages[pages.length - 1];
    var lo = msPageOfLabel(ms, fam[0], first);
    if (!lo) { return { why: "Not found in the mark scheme" }; }
    var hi = last === first ? lo : (outPagesOf(ms, last)[0] || lo);
    if (hi < lo) { hi = lo; }
    var shown = paper.renumber && paper.renumber[stem] ? paper.renumber[stem] : stem;
    return { pages: lo === hi ? "Page " + lo : "Pages " + lo + " to " + hi,
      labels: fam.map(function (k) { return shown + k.slice(stem.length); }).join(", ") };
  }
  function buildGuide(qpItems, msItems) {
    return qpItems.map(function (paper) {
      var g = { title: paper.name + " (" + sessionText(paper.info) + ")", rows: [], note: "" };
      var ms = schemeFor(paper), nums = visibleStems(paper);
      if (!nums.length) { g.note = "Question numbers were not found on the kept pages, so the questions cannot be listed."; return g; }
      if (!ms) { g.note = "No mark scheme was added for this paper."; return g; }
      if (msItems.indexOf(ms) < 0) { g.note = "No mark scheme pages were kept for this paper."; return g; }
      nums.forEach(function (num) {
        var r = guideRow(ms, paper, num);
        r.q = paper.renumber && paper.renumber[num] ? paper.renumber[num] : num;
        g.rows.push(r);
      });
      return g;
    });
  }
  // The standard PDF fonts hold Western letters only, so anything else (a file name in another script) becomes a question mark
  function safe(text) { return String(text == null ? "" : text).replace(/[^\x20-\x7e\xa0-\xff]/g, "?"); }
  function wrapText(font, text, size, width) {
    var lines = [], line = "";
    safe(text).split(/\s+/).forEach(function (w) {
      var t = line ? line + " " + w : w;
      if (line && font.widthOfTextAtSize(t, size) > width) { lines.push(line); line = w; } else { line = t; }
    });
    if (line) { lines.push(line); }
    return lines;
  }
  // Writes the guide pages at the front of the new past paper. Returns how many pages it added.
  function drawGuide(lib, out, font, bold, groups, msName) {
    var W = 595.28, H = 841.89, M = 50, added = 0, page, y;
    var colP = M + 150, colL = M + 290, ink = lib.rgb(0.1, 0.1, 0.1), grey = lib.rgb(0.45, 0.45, 0.45);
    function text(t, x, size, f) { page.drawText(safe(t), { x: x, y: y, size: size, font: f || font, color: ink }); }
    function newPage(first) {
      page = out.addPage([W, H]); added++; y = H - 64;
      text(first ? "Mark scheme guide" : "Mark scheme guide (continued)", M, 18, bold); y -= 24;
      if (first) {
        wrapText(font, "Use this guide to find the answers. For each question in this past paper it gives the page and question number in the mark scheme file " + msName + ". Page numbers count the pages of that file, starting at 1.", 10, W - 2 * M)
          .forEach(function (ln) { text(ln, M, 10); y -= 14; });
        y -= 8;
      }
    }
    newPage(true);
    groups.forEach(function (g) {
      if (y < 170) { newPage(false); }
      wrapText(bold, g.title, 11, W - 2 * M).forEach(function (ln) { text(ln, M, 11, bold); y -= 15; });
      if (g.note) { wrapText(font, g.note, 10, W - 2 * M).forEach(function (ln) { text(ln, M, 10); y -= 14; }); y -= 10; return; }
      text("Question in this paper", M, 9.5, bold); text("Mark scheme page", colP, 9.5, bold); text("Mark scheme question", colL, 9.5, bold);
      y -= 5;
      page.drawLine({ start: { x: M, y: y }, end: { x: W - M, y: y }, thickness: 0.6, color: grey });
      y -= 14;
      g.rows.forEach(function (r) {
        var lines = r.why ? wrapText(font, r.why, 10, W - M - colP) : wrapText(font, r.labels, 10, W - M - colL);
        if (y - lines.length * 13 < 60) { newPage(false); }
        text(r.q, M, 10);
        if (!r.why) { text(r.pages, colP, 10); }
        lines.forEach(function (ln, i) { if (i) { y -= 13; } text(ln, r.why ? colP : colL, 10); });
        y -= 16;
      });
      y -= 10;
    });
    return added;
  }
  function joinKept(lib, items, pack, front) {
    if (!items.length) { return Promise.resolve(null); }
    return lib.PDFDocument.create().then(function (out) {
      return Promise.all([out.embedFont(lib.StandardFonts.Helvetica), out.embedFont(lib.StandardFonts.HelveticaBold)]).then(function (fonts) {
        var font = fonts[0], extra = front ? front(out, font, fonts[1]) : 0, step = Promise.resolve();
        items.forEach(function (item) {
          item.whole = Object.create(null); item.placed = []; item.scans = Object.create(null);   // where its pages land (for the guide)
          var ctx = { font: font, rmap: rmapFor(item), item: item };
          step = step.then(function () { return item.file.arrayBuffer(); })
            .then(function (buf) { return lib.PDFDocument.load(buf, { ignoreEncryption: true }); })
            .then(function (src) {
              if (pack) { return packItem(lib, out, src, item, ctx); }
              return out.copyPages(src, keptList(item).map(function (n) { return n - 1; })).then(function (pages) {
                var nums = keptList(item);
                pages.forEach(function (pg, k) {
                  whiteOut(lib, pg, item.whiteouts && item.whiteouts[nums[k]]);
                  overlayWhole(lib, pg, font, item.spots && item.spots[nums[k]], ctx.rmap);
                  out.addPage(pg);
                  item.whole[nums[k]] = out.getPageCount();
                });
              });
            });
        });
        return step.then(function () { return out.save(); }).then(function (bytes) { return { bytes: bytes, pages: out.getPageCount(), extra: extra }; });
      });
    });
  }
  // The file name the teacher typed, without any .pdf ending and without characters that cannot be in a file name.
  function fileBase(typed, fallback) {
    var s = String(typed || "").replace(/\.pdf$/i, "").replace(/[\\\/:*?"<>|\x00-\x1f]/g, "").replace(/\s+/g, " ").trim().slice(0, 80).trim();
    return s || fallback;
  }
  function setDownload(a, result, fileName) {
    if (a.href && a.href.indexOf("blob:") === 0) { URL.revokeObjectURL(a.href); }
    if (!result) { a.hidden = true; a.removeAttribute("href"); return; }
    a.href = URL.createObjectURL(new Blob([result.bytes], { type: "application/pdf" }));
    a.download = fileName;
    a.hidden = false;
  }
  // The animated panel shown while the files are made: the same merge picture as the Merge PDF tool. It stays on screen for at
  // least MIN_SHOW ms, so a quick job can still be seen.
  var MIN_SHOW = 3500;
  function showProgress(label) {
    el.progWrap.setAttribute("data-kind", "merge");
    el.progWrap.removeAttribute("data-done");   // a new run starts the animation again
    el.madeFiles.textContent = "";
    el.progWrap.hidden = false;
    goTo(el.progWrap, "center");   // the panel scrolls into view so the animation can be seen
    el.progBar.style.transition = "none";
    el.progBar.style.width = "0%";
    void el.progBar.offsetWidth;
    el.progBar.style.transition = "";
    setProgress(0, label);
  }
  function setProgress(fraction, label) {
    var pct = Math.round(Math.max(0, Math.min(1, fraction)) * 100);
    el.progBar.style.width = pct + "%";
    el.progTrack.setAttribute("aria-valuenow", String(pct));
    if (label) { el.progText.textContent = label; }
  }
  // Fills the bar over the time left up to MIN_SHOW, then says Done. Resolves when that time is up.
  function finishProgress(started) {
    var remaining = Math.max(0, MIN_SHOW - (Date.now() - started));
    el.progBar.style.transitionDuration = remaining + "ms";
    setProgress(1, "Finishing…");
    return new Promise(function (resolve) {
      setTimeout(function () {
        el.progBar.style.transitionDuration = "";
        el.progText.textContent = "Done";
        resolve();
      }, remaining);
    });
  }
  function hideProgress() { el.progWrap.hidden = true; }
  // Smooth scroll to a step (straight there when the visitor asks for reduced motion). The block is where it lands on screen.
  function goTo(node, block) {
    if (!node || !node.scrollIntoView) { return; }
    var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    node.scrollIntoView({ behavior: still ? "auto" : "smooth", block: block || "start" });
  }
  function wait(ms) { return new Promise(function (resolve) { setTimeout(resolve, ms); }); }
  function spotsAll(items, ms) {
    var step = Promise.resolve();
    items.forEach(function (it) { step = step.then(function () { return loadSpots(it, ms); }); });
    return step;
  }
  function createPdfs() {
    var hasKept = function (item) { return item.state === "ready" && keptList(item).length; };
    var qpItems = papers.slice().sort(byYear).filter(hasKept);
    var msItems = orderedSchemes().filter(hasKept);
    if (!qpItems.length && !msItems.length) { return; }
    creating = true;
    el.create.disabled = true;
    el.dlBox.hidden = true;
    el.createStatus.textContent = "Creating the PDF files…";
    var started = Date.now();
    var renumberOn = el.renumber.checked, skippedMs = [];
    var guideOn = el.guide.checked && qpItems.length > 0 && msItems.length > 0;
    papers.concat(schemes).forEach(function (it) { it.spots = null; it.renumber = null; });   // the numbers are read afresh each time
    showProgress("Loading the PDF tools…");
    loadPdfLib().then(function (lib) {
      var pack = el.pack.checked;
      var prep = (renumberOn || guideOn) ? spotsAll(qpItems, false).then(function () { return spotsAll(msItems, true); })
        .then(function () {
          if (!renumberOn) { return; }
          buildRenumber(qpItems);
          msItems.forEach(function (ms) {
            var paper = papers.filter(function (p) { return p.id === ms.pairId; })[0];
            keptList(ms).forEach(function (n) {
              (ms.spots[n] || []).forEach(function (s) {
                if (s.hidden) { return; }
                if ((!paper || !paper.renumber || !paper.renumber[s.num]) && skippedMs.indexOf(s.num) < 0) { skippedMs.push(s.num); }
              });
            });
          });
        }) : Promise.resolve();
      return prep.then(function () {
        // The mark scheme is joined first: the guide at the front of the past paper needs to know where its pages ended up
        setProgress(0.25, "Joining the mark scheme pages…");
        return joinKept(lib, msItems, pack).then(function (ms) {
          setProgress(0.6, "Joining the past paper pages…");
          var front = guideOn ? function (out, font, bold) {
            return drawGuide(lib, out, font, bold, buildGuide(qpItems, msItems), fileBase(el.nameMs.value, "past-paper-mark-scheme") + ".pdf");
          } : null;
          return joinKept(lib, qpItems, pack, front).then(function (qp) { return [qp, ms]; });
        });
      });
    }).then(function (r) {
      var changes = renumberOn ? qpItems.map(changedList).filter(function (c) { return c.length; })
        .map(function (c) { return c.join(", "); }).join("; ") : "";
      var skipNote = renumberOn && skippedMs.length ? "Not renumbered in the mark scheme (no matching question on the kept pages): " + skippedMs.join(", ") + "." : "";
      setProgress(0.9, "Writing the files…");
      var qpName = fileBase(el.nameQp.value, "past-paper") + ".pdf", msName = fileBase(el.nameMs.value, "past-paper-mark-scheme") + ".pdf";
      // Printed under the animation in the same way as the syllabus file line: file name, then its pages
      var madeNames = [r[0] ? qpName + " (" + plural(r[0].pages, "page") + ")" : "", r[1] ? msName + " (" + plural(r[1].pages, "page") + ")" : ""].filter(Boolean);
      setDownload(el.dlPaper, r[0], qpName);
      setDownload(el.dlMs, r[1], msName);
      // The bar fills over about two seconds and says Done. Then the panel goes, the download buttons appear and the page scrolls to them.
      return finishProgress(started).then(function () { return wait(500); }).then(function () {
        el.progWrap.setAttribute("data-done", "");   // the panel stays on screen, frozen on the finished picture
        el.madeFiles.innerHTML = "";   // the final file names, one on each line, under the animation
        madeNames.forEach(function (t, i) { if (i) { el.madeFiles.appendChild(document.createElement("br")); } el.madeFiles.appendChild(document.createTextNode(t)); });
        el.dlBox.hidden = false;
        el.createStatus.textContent = "Done. " +
          (r[0] ? "The past paper has " + plural(r[0].pages, "page") + (r[0].extra ? " (including " + plural(r[0].extra, "guide page") + ")" : "") + ". " : "No past paper pages were kept. ") +
          (r[1] ? "The mark scheme has " + plural(r[1].pages, "page") + ". " : "No mark scheme pages were kept. ") +
          (el.guide.checked && qpItems.length && !msItems.length ? "No mark scheme guide was added because no mark scheme pages were kept. " : "") +
          (changes ? "Questions renumbered: " + changes + ". " : "") + skipNote;
        goTo(el.progWrap, "start");   // the finished panel at the top of the screen, the download buttons just below it
        var first = el.dlPaper.hidden ? el.dlMs : el.dlPaper;
        if (first && !first.hidden && first.focus) { first.focus({ preventScroll: true }); }
      });
    }).catch(function () {
      hideProgress();
      el.createStatus.textContent = "The PDF files could not be created. One of the files may be damaged or protected with a password.";
      goTo(el.createStatus, "center");
    }).then(function () {
      creating = false;
      refreshKeep();
    });
  }

  function copyText() {
    if (!lastResults) { return ""; }
    return lastResults.map(function (r) {
      var lines = [r.paper.name + " (" + sessionText(r.paper.info) + ")"];
      if (!r.rows.length) { lines.push("  No matching questions"); }
      r.rows.forEach(function (row) {
        lines.push("  Question " + (row.seg.label || "not numbered") + ", page " + pageText(row.seg.pages) +
          (row.msPages && row.msPages.length ? ", mark scheme page " + pageText(row.msPages) : "") + ": " + row.words.join(", "));
      });
      return lines.join("\n");
    }).join("\n\n");
  }

  function clearAll() {
    closeViewer();
    papers = [];
    schemes = [];
    rowControls = [];
    sylTf = null;
    lastResults = null;
    setDownload(el.dlPaper, null); setDownload(el.dlMs, null);
    el.dlBox.hidden = true;
    el.createStatus.textContent = "";
    el.filesStatus.textContent = "";
    el.terms.value = "";
    el.sylName.textContent = "";
    el.results.hidden = true;
    el.list.textContent = "";
    say("");
    drawLists();
    goTo(el.stepSyllabus);   // back to step 1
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
  el.papInput.addEventListener("change", function () { addFiles(el.papInput.files, "qp"); el.papInput.value = ""; });
  dropBox(el.papDrop, function (files) { addFiles(files, "qp"); });
  el.msPick.addEventListener("click", function () { el.msInput.click(); });
  el.msInput.addEventListener("change", function () { addFiles(el.msInput.files, "ms"); el.msInput.value = ""; });
  dropBox(el.msDrop, function (files) { addFiles(files, "ms"); });
  el.vKeep.addEventListener("click", toggleViewerKeep);
el.vWhite.addEventListener("click", toggleWhite);
el.vWhiteUndo.addEventListener("click", undoBox);
el.vWhiteClear.addEventListener("click", clearBoxes);
el.vStage.addEventListener("pointerdown", startBox);
  el.create.addEventListener("click", createPdfs);
  el.pack.addEventListener("change", keepChanged);
  el.renumber.addEventListener("change", keepChanged);
  el.guide.addEventListener("change", keepChanged);
  el.unkeepAll.addEventListener("click", function () {
    papers.concat(schemes).forEach(function (item) { item.keep = Object.create(null); });
    keepChanged();
  });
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
    else if ((e.key === "k" || e.key === "K") && !e.ctrlKey && !e.metaKey && !e.altKey) { toggleViewerKeep(); }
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
  window.PastPaperFinder = { keyTerms: keyTerms, cutQuestions: cutQuestions, findSession: findSession, msIndex: msIndex, pairKey: pairKey };

  root.hidden = false;
  update();
  refreshKeep();
})();
