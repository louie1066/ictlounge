/* PowerPoint Basic course (powerpoint-course/ pages, built by generate.py from content/powerpoint-course).
   Slides to work on that behave like PowerPoint's, used by the lesson player in js/py-course.js (window.PowerPointCourse).
   Load order: js/word-course.js, this file, js/py-course.js.

   How it works: the presentation is data, a list of slides. Buttons and keys change the data and the slides are drawn again. Checks read
   the data, never the HTML. The text in each box is a Word Basic page (WordCourse.buildPage) with its own window hidden, so typing, phone
   keyboards, selecting and copying work as they do there. Undo, Save and the slide keys are caught here first, before that page sees them,
   so there is one Undo for the whole presentation.

   Parts of this file:
   1. The presentation as data: slides, saved work, what changed
   1b. Formats: how text looks, and the bullets
   1c. Themes: colours, fonts and backgrounds
   1d. Pictures: place, size, crop and alt text
   1e. Shapes and text boxes, and what works on all objects: front and back, align, space out, group
   1f. Tables
   1g. Charts
   1h. Transitions and animations
   1i. Speaker notes, slide numbers, footers, reading order and the accessibility checker
   2. Checks for Submit: slides, layout, order, text, lines, titles, no_empty, current, show, saved, format, levels, min_size, contrast, few_words, spelling, theme, background, clean, picture, pictures, shape, shapes, row, group, table, chart, transition, animation, reveal, clicks, notes, number, footer, reading, access, presenter, rehearse, print, pdf
   3. Solutions as text
   4. Drawing a slide (thumbnails, slide show, phones and examples use the same HTML as ppt_slide_html() in generate.py)
   5. The editor: ribbon, thumbnails, slide, typing box for phones, Undo, layouts, moving slides, Slide Sorter, text buttons, spelling, Save box, keys
   6. The slide show, Presenter view and Rehearse Timings
   7. Task editor (Submit, Full screen, Reset, Undo reset) and examples on the page ([data-ppt-deck])

   Content format (content/powerpoint-course/section-N.json), for a code step or an example:
     "deck": { "slides": [{"layout": "title", "title": "Bees", "subtitle": "By Sam"}, {"layout": "content", "title": "Where they live", "body": ["In a hive", "In a tree"]}] }
   Layouts: title, content, section (title, body), two (title, body, body2: the box on the right) and only (title).
   A box that is left out is empty and shows "Click to add title" (or subtitle, or text). "lock": true locks a slide, "lock": ["title"] one box.
   A locked slide can be moved, copied and given another layout, but its words stay and it cannot be deleted.
   More options in "deck":
     "at": 2                  the slide that is open at the start (1 if left out)
     "tools": []              leaves out New Slide and the slide show buttons. "tools": ["new"] or ["show"] keeps one of them. Left out: these two
                              From Section 2 also: "layout", "duplicate", "delete", "move" and "sorter". "tools": "all" gives every tool
     "history": [[...slides], ...]   earlier versions, oldest first: Undo goes back to them
     "save": {"folders": ["Documents", "School"], "name": "Presentation1", "saved": {"name", "folder"}}   as in js/word-course.js
   A task's "solution" is the finished presentation as lines: "Slide 1", "Title: Bees", "Subtitle: By Sam", "- In a hive", then what was done:
     "Layout: Two Content" (needed when the layout changes or a slide is new), "Text: words" (the box of a Section Header), "Right box:" (the next points go there),
     "[Go to slide 3]", "[Run the slide show from slide 1]", "[Save as bee-talk in School]".
   Text inside a box: "\n" starts a new paragraph and "\v" is a line break (Shift + Enter).
   From Section 3, a line can have formats: {"t": "Bees", "look": "b s:40 c:darkblue", "f": "al:center"}, or "m": [[4, "b"], [6, ""]] for each part of the line.
   look: b, i, u, f:arial, s:40 (points, from SIZES), c:red (names as in js/word-course.js). f: al:left (center, right, justify), ls:1.5 (line spacing), lv:1 (a
   sub-bullet; 0 is a main point) and li:none (no bullet). What a line does not say, it has from its box. ppt_line() in generate.py reads the same words.
     "tools": "biu" bold, italic, underline; "font" font and size; "colour"; "align"; "line" line spacing; "list" bullets and list levels. "text" is all of these
     "spell": {"recieve": ["receive"]}   words to mark with a red line, with suggestions. A list for the lesson, not a real spelling checker
   Solution lines: "-- In a box" (a sub-bullet), "[Format slide 2, title: Bold, 40 pt, Dark Blue]" (also subtitle, text, right, everything, "text line 2",
     "text lines 1-3" and "text \"bees\"") and "[Ignore Zofia]". Lines that are also on the starting slides keep their formats.
   From Section 4, a slide can have a "skin": "th:harbour v:2 bg:darkblue fo:arial" (theme, variant 1 to 4, a background of its own, and theme fonts that are not
   the usual ones of the theme; see part 1c). What it does not say is the Plain theme, variant 1. PowerPoint can also have slides with different themes in one file.
     "tools": "theme", "variant", "fonts", "back" (Format Background), or "design" for these four; "reset" is the Reset button of the Home tab
   Solution lines: "[Theme: Harbour, variant 2]" (all slides), "[Fonts: Georgia and Arial]", "[Background of slide 2: Dark Blue]" (or "of all slides", or
     ": the theme" for Reset Background) and "[Reset slide 3]". They are done before the [Format ...] lines.
   From Section 5, a slide can have "pics": [{"pic": "frog", "x": 3, "y": 5, "w": 8, "h": 6, "crop": [left, top, right, bottom], "alt": "...", "deco": true, "box": "body"}].
   Places and sizes are in cm of a slide of 33.87 x 19.05 cm, crop is in percent of the whole picture, and "box" is the content box that the picture fills.
     "tools": "pic" Insert Pictures, "size" bigger, smaller, Height and Width, "place" the arrows, "crop", "alt". "picture" is all of these. Dragging works with any of them
     "pics": ["frog", "cat"]   the drawings to choose from (left out: all of them)
   Solution lines: "[Insert Frog on slide 2]", "[Delete Frog from slide 2]", "[Picture Frog, slide 2: Reset, 9 cm wide, 18 cm from the left, 5 cm from the top, Crop left 30%]"
     (also "level with Cat") and "[Alt text Frog, slide 2: A green frog]" (or ": decorative"). They are done after the [Format ...] lines, in order.
   From Section 6, "pics" also holds shapes and text boxes, in one list from back to front: {"shape": "rect", "x", "y", "w", "h", "text": "Post box", "fill": "teal", "line": "deep", "wt": 1.5,
   "ts": 18, "tc": "", "b": true, "grp": 1}. shape: a key of SHAPES. fill and line: a key of PAINTS or "" for none. wt: outline in points. ts, tc, b: size, colour ("" is automatic) and bold of
   the words. grp: objects with the same number are a group. What is left out has its usual value. The layout's own boxes are always behind the objects (in PowerPoint they can move too).
     "tools": "textbox", "shape", "fill", "outline", "look" (size, colour and bold of the words), "order", "lineup" (Align and Distribute), "group", "pane" (Selection Pane), "size", "place". "draw" is all of these
     "shapes": ["rect", "oval"]   the shapes to choose from (left out: all of them)
   Solution lines: "[Insert Rectangle on slide 1: Post box]" (it gets the next number: Rectangle 3), "[Words in Rectangle 3, slide 1: Post box]", "[Shape Rectangle 3, slide 1: 6 cm wide, 3 cm high,
     2 cm from the left, 7 cm from the top, Fill Yellow, No Outline, Outline Red, Weight 3 pt, Text Black, Text 24 pt, Bold]", "[Move Star 2, slide 1: 5 cm right, 2 cm down]" (its group moves too),
     "[Bring Frog to the front, slide 1]", "[Send Oval 1 to the back, slide 1]", "[Align Middle, slide 1: Oval 1 + Star 2]", "[Distribute Horizontally, slide 1: ...]", "[Group, slide 1: ...]", "[Ungroup, slide 1: Oval 1]"
   From Section 7, "pics" also holds tables: {"table": [["Club", "Day"], ["Chess", "Monday"]], "x", "y", "w", "rh": 1.03, "st": "medium", "hr": true, "al": "lr", "ts": 18, "box": "body"}. table: rows of cells, up to
   5 columns and 7 rows. rh: the smallest height of a row in cm (a row grows with its words). st: a key of TSTYLES. hr: Header Row is on. al: l, c or r for each column. ts: the size of all the words.
     "tools": "table" Insert Table, "rows" insert and delete rows and columns, "talign" left, center, right, "tsize" Font Size, "tstyle" Header Row and Table Styles, or "cells" typing only. "tables" is all of these. "size" and "place" work too
   Solution lines: "[Insert Table on slide 1: 3 columns, 4 rows]" (it gets the next number: Table 1), "[Fill in Table 1, slide 1: Club | Day / Chess | Monday]", "[Type in Table 1, row 2, column 1, slide 1: Chess]",
     "[Change Table 1, slide 1: Insert Below row 2, Insert Right of column 1, Delete row 3, Delete column 2, Header Row on, Style Light, Text 24 pt, Align column 2 Right, 20 cm wide, 5 cm from the top]"
   Charts too: {"chart": "column", "data": [["", "Votes"], ["Art", "8"]], "x", "y", "w", "h", "title": "Clubs", "lab": "value", "leg": true, "alt": "...", "deco": true, "box": "body"}. chart: a key of CHARTS. data: the grid, as text: the
   top row has the names of the series (up to 3), the first column the categories (up to 6). title: left out is the title that PowerPoint gives, "" is none. lab: data labels, "", "value" or "percent" (pie only). leg: the legend
     "tools": "chart" Insert Chart, "cdata" Edit Data, "ctype" Change Chart Type, "celems" Chart Title and Chart Elements. "charts" is all of these. "alt", "size" and "place" work too
   Solution lines: "[Insert Column Chart on slide 1]" (or Pie Chart; it gets the next number: Chart 1), "[Fill in Chart 1, slide 1: (empty) | Votes / Art | 8]" (other rows and columns go away), "[Type in Chart 1, row 2, column 1, slide 1: Art]",
     "[Change Chart 1, slide 1: Type Pie, Title Our clubs, Data Labels Percentage, Legend off, Delete row 5, Delete column D, 20 cm wide]" and "[Alt text Chart 1, slide 1: ...]". Rows and columns have the names of the grid: row 1 has the series
   From Section 8, a slide can have "mov": {"tr": "fade", "du": 0.7, "to": "left", "box": {"body": {"k": "appear", "n": 2, "by": true}}}. tr: its transition, a key of TRANS. du: Duration in seconds. to: the side it comes
   from, for the effects that have sides. box: the animations of its boxes. A thing in "pics" has its animation in "an": {"k": "fly", "n": 1, "to": "left"}. k: a key of ANIMS. n: its turn on the slide.
   by: By Paragraph, one main point for each click (its sub-bullets come with it). All animations start On Click. The objects of a group have one animation together.
     "tools": "trans" the transitions and Preview, "topt" Effect Options, "tdur" Duration, "tall" Apply To All; "transitions" is all of these. "anim" the animations and Preview, "aopt" Effect Options,
     "aorder" Animation Pane, Move Earlier and Move Later; "animations" is all of these
   Solution lines: "[Transition of slide 2: Fade, 0.7 seconds]" (or "of all slides", or ": None"), "[Transition of slide 2: Push, 1 second, From Left]", "[Animate text, slide 2: Fade, By Paragraph]" (or All at Once; also title,
     subtitle, right), "[Animate Text Box 1, slide 2: Appear]", "[Animate Frog, slide 2: Fly In, From Left]" (or ": None") and "[Move Earlier Frog, slide 2]" (or Later). They are done last, in order
   From Section 9, a slide can have "notes": "Say hello" (speaker notes, "\n" starts a new line), "number": true (it shows its slide number) and "footer": "Our Town". On the slide data they are s.ex, see part 1i.
     "tools": "notes" the Notes pane, "footer" Slide Number and Header & Footer, "reading" the Reading Order pane, "access" Check Accessibility. Each one is asked for by name
   Solution lines: "[Notes of slide 2: Say hello / Ask a question]" (" / " starts a new line), "[Slide numbers: on]" (or off), "[Footer: Our Town]" (or ": none"), both also with ", not on the title slide" at the end, and
     "[Reading order of slide 1: Frog + Text Box 1]" (these objects are read last, in this order). They are done after all the other lines
   Also from Section 9: "tools": "presenter" the slide show in Presenter view, "rehearse" Rehearse Timings, "print" the print preview, "pdf" Create PDF (it needs "save" too). What the learner did with them is st.did, see readDid().
   Solution lines: "[Run the slide show in Presenter view from slide 1]", "[Presenter view: black screen]", "[Presenter view: go to slide 4]", "[Rehearse the whole talk]", "[Print: 3 Slides]" (or Full Page Slides, Notes Pages) and
     "[Save as PDF bee-talk in School]" */
(function () {
  "use strict";

  var DOC = typeof document !== "undefined" ? document : null;
  var W = typeof window !== "undefined" && window.WordCourse ? window.WordCourse : typeof require === "function" ? require("./word-course.js") : null;
  var MORE = (typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}).PowerPointMore || null;   // js/powerpoint-igcse.js, on the pages of PowerPoint for IGCSE ICT, and js/powerpoint-advanced.js on those of PowerPoint Advanced

  /* ---------- 1. The presentation as data ---------- */

  // Each layout and its boxes, in reading order. generate.py has the same list (PPT_LAYOUTS); the places are in css/styles.css (.ppt-box-...)
  var LAYOUTS = { title: ["Title Slide", ["title", "subtitle"]], content: ["Title and Content", ["title", "body"]],
    section: ["Section Header", ["title", "body"]], two: ["Two Content", ["title", "body", "body2"]], only: ["Title Only", ["title"]] };
  var PROMPTS = { title: "Click to add title", subtitle: "Click to add subtitle", body: "Click to add text", body2: "Click to add text" };
  var BOX_NAMES = { title: "Title", subtitle: "Subtitle", body: "Text", body2: "Right" };
  var UNDO_MAX = 100, nextId = 1;

  function clean(t) { return String(t == null ? "" : t).replace(/\u00a0/g, " ").replace(/[\u200b\ufeff]/g, "").replace(/\r\n?/g, "\n"); }
  // The boxes of a slide: those of its layout, then a box with words that came from a layout with more boxes. PowerPoint keeps such a box too
  function boxesOf(s) { var own = LAYOUTS[s.lay][1]; return own.filter(function (b) { return b in s.text; }).concat(["body", "body2"].filter(function (b) { return b in s.text && own.indexOf(b) < 0; })); }   // a box with a picture in it has no text
  function hasRight(s) { return "body2" in s.text || s.pics.some(function (p) { return p.box === "body2"; }); }
  function placeOf(s, b) { return LAYOUTS[s.lay][1].indexOf(b) >= 0 ? s.lay : hasRight(s) ? "two" : "content"; }   // a box that stayed keeps its old place
  function boxName(s, b) { return b === "body" && hasRight(s) ? "Left" : BOX_NAMES[b]; }
  // A slide is never changed: a change makes a new one, so Undo can keep the old ones. from: its place in the starting presentation (-1: a new slide)
  // fmt: the formats of a box, {body: [[parts, line format], ...]} with one item for each line. Boxes with no formats of their own are left out
  // skin: its theme and background as text (part 1c), "" for a white slide
  // pics: its pictures (part 1d), the ones at the front last. A box that holds a picture is not in "text"
  // mov: its transition and the animations of its boxes (part 1h)
  // ex: its speaker notes, slide number and footer (part 1i), {} when it has none
  function makeSlide(lay, text, locks, from, id, fmt, skin, pics, mov, ex) {
    var own = LAYOUTS[lay][1], t = {}, held = {};
    pics = (pics || []).map(function (p) { return p.box && (text[p.box] || "").trim() ? picWith(p, { box: "" }) : p; });
    pics.forEach(function (p) { held[p.box] = true; });
    own.forEach(function (b) { if (!held[b]) { t[b] = text[b] || ""; } });
    Object.keys(text).forEach(function (b) { if (!held[b]) { t[b] = text[b]; } });
    if (MORE && MORE.tidyPics) { pics = MORE.tidyPics(pics); }   // js/powerpoint-advanced.js: connectors follow their shapes
    return tidyMoves({ id: id || nextId++, lay: lay, text: t, locks: locks || [], from: from === undefined ? -1 : from, fmt: fmt || {}, skin: skin || "", pics: pics, mov: mov || {}, ex: ex || {} });
  }
  function withPics(s, pics) { return makeSlide(s.lay, s.text, s.locks, s.from, s.id, s.fmt, s.skin, pics, s.mov, s.ex); }
  function readSlide(x, i) {
    var lay = LAYOUTS[x.layout] ? x.layout : "content", text = {}, fmt = {};
    LAYOUTS[lay][1].forEach(function (b) {
      var rows = readLines(x[b]);
      text[b] = rows.map(function (r) { return r.t; }).join("\n");
      fmt[b] = rows.map(function (r) { return [r.look ? [[r.t.length, r.look]] : r.m || 0, r.f || ""]; });
    });
    return makeSlide(lay, text, x.lock === true ? LAYOUTS[lay][1].slice() : x.lock || [], i, 0, tidyFmt(lay, text, fmt, x.skin), changeSkin(x.skin, {}), readPics(x.pics), readMov(x.mov), readExtra({ no: x.notes, nu: x.number, ft: x.footer, hd: x.hidden, ad: x.ad }));
  }
  function startSlides(deck) { var l = ((deck && deck.slides) || []).map(deck && deck.master ? function (x, i) { return readSlide(Object.assign({}, x, { skin: ((x.skin || "") + " ma:" + deck.master).trim() }), i); } : readSlide); l = l.length ? l : [readSlide({ layout: "title" }, 0)]; l._ad = deck && deck.ad; return l; }   // _ad: js/powerpoint-advanced.js
  function newSlide(like, lay, ex) { lay = lay || (like && like.lay !== "title" ? like.lay : "content"); return makeSlide(lay, blank(lay), [], -1, 0, null, like ? changeSkin(like.skin, { bg: "" }) : "", null, null, ex); }   // after a Title Slide comes Title and Content. It has the same theme
  function blank(lay) { var t = {}; LAYOUTS[lay][1].forEach(function (b) { t[b] = ""; }); return t; }
  function withText(s, box, t, rows) {   // rows: the formats of its lines, or nothing
    var text = {}, fmt = {};
    boxesOf(s).forEach(function (b) { text[b] = b === box ? t : s.text[b]; var f = b === box ? rows : s.fmt[b]; if (f) { fmt[b] = f; } });
    return makeSlide(s.lay, text, s.locks, s.from, s.id, fmt, s.skin, s.pics, s.mov, s.ex);
  }
  function withLayout(s, lay) {   // another layout: the title stays the title, the words of the first box go to the new first box, and so on. No words are lost
    var own = LAYOUTS[lay][1], text = blank(lay), fmt = {}, one = own.indexOf("subtitle") >= 0 ? "subtitle" : "body", put = { title: "title", subtitle: one, body: one, body2: "body2" };
    boxesOf(s).forEach(function (b) { if (own.indexOf(put[b]) >= 0 || s.text[b].trim() !== "") { text[put[b]] = s.text[b]; if (s.fmt[b]) { fmt[put[b]] = s.fmt[b]; } } });
    return makeSlide(lay, text, s.locks.map(function (b) { return put[b]; }).filter(function (b) { return b in text; }), s.from, s.id, fmt, s.skin, s.pics.map(function (p) { return picToLayout(p, lay); }), boxMoves(s.mov, function (b) { return put[b]; }), s.ex);
  }
  function withSkin(s, set) { return makeSlide(s.lay, s.text, s.locks, s.from, s.id, s.fmt, changeSkin(s.skin, set), s.pics, s.mov, s.ex); }
  function keepsLocks(s, now) { var e = withLayout(s, now.lay); return e.locks.every(function (b) { return now.text[b] === e.text[b]; }); }   // s: a starting slide, now: what it is now
  function moved(slides, i, to) { var l = slides.slice(); l.splice(to, 0, l.splice(i, 1)[0]); return l; }
  function sameSlide(a, b) { return a === b || a.lay === b.lay && a.skin === b.skin && JSON.stringify([a.mov, a.ex]) === JSON.stringify([b.mov, b.ex]) && JSON.stringify(a.pics) === JSON.stringify(b.pics) && boxesOf(a).join() === boxesOf(b).join() && boxesOf(a).every(function (x) { return sameBox(a, b, x); }); }
  function sameBox(a, b, x) { return a.text[x] === b.text[x] && JSON.stringify(a.fmt[x] || 0) === JSON.stringify(b.fmt[x] || 0); }
  function sameDeck(a, b) { return a.length === b.length && a.every(function (s, i) { return sameSlide(s, b[i]); }); }
  function deckText(slides) { return JSON.stringify(slides.map(function (s) { return [s.lay, s.text].concat(Object.keys(s.fmt).length ? [s.fmt] : [], s.skin ? [s.skin] : [], s.pics.length ? [s.pics] : [], hasMoves(s.mov) ? [s.mov] : [], hasMoves(s.ex) ? [{ ex: s.ex }] : []); })); }   // to see if anything changed after the last save
  function isLocked(s, box) { return s.locks.indexOf(box) >= 0; }
  function linesOf(t) { return t.split("\n").filter(function (x) { return x.trim() !== ""; }); }
  function isEmpty(s) { return !s.pics.length && boxesOf(s).every(function (b) { return s.text[b].trim() === ""; }); }

  function diff(old, now) {   // the part of a text that changed: {a: where it starts, x: its end in the old text, y: its end in the new text}
    var a = 0, x = old.length, y = now.length;
    while (a < x && a < y && old.charAt(a) === now.charAt(a)) { a++; }
    while (x > a && y > a && old.charAt(x - 1) === now.charAt(y - 1)) { x--; y--; }
    return { a: a, x: x, y: y };
  }
  function whereChanged(from, to) {   // Undo and Redo go to the slide that changes: {i: its place in "to", box, pos: the cursor}
    for (var i = 0; i < Math.max(from.length, to.length); i++) {
      var f = from[i], t = to[i];
      if (f && t && f.id === t.id) {
        if (sameSlide(f, t)) { continue; }
        if (f.lay !== t.lay) { return { i: i }; }
        var box = boxesOf(t).filter(function (b) { return !sameBox(f, t, b); })[0];
        return { i: i, box: box, pos: box ? diff(f.text[box], t.text[box]).y : 0 };
      }
      if (f && t && from.length === to.length && from[i + 1] && from[i + 1].id === t.id) { return { i: Math.max(0, to.map(function (x) { return x.id; }).indexOf(f.id)) }; }   // a slide moved down
      return { i: Math.max(0, Math.min(from.length > to.length ? i - 1 : i, to.length - 1)) };   // a slide came or went
    }
    return { i: 0 };
  }

  /* Work kept in the browser: {"v": 1, "s": [[layout, place in the starting presentation, {box: text}, {box: formats}, skin, pictures, movement, notes and footer]], "at", "sv": what was saved, "sh": slide shows,
     "ig": ignored spellings, "dn": st.did}.
     Old work whose locked boxes no longer match the lesson is left out. */
  function readEdits(code, start) {
    if (!code) { return null; }
    var e = code;
    if (typeof code === "string") { try { e = JSON.parse(code); } catch (err) { return null; } }
    if (!e || !Array.isArray(e.s) || !e.s.length) { return null; }
    var used = {}, slides = [];
    for (var i = 0; i < e.s.length; i++) {
      var x = e.s[i];
      if (!Array.isArray(x) || !LAYOUTS[x[0]] || !x[2] || typeof x[2] !== "object") { return null; }
      var from = start[x[1]] && !used[x[1]] ? x[1] : -1, text = {};
      if (from >= 0) { used[from] = true; }
      LAYOUTS[x[0]][1].concat(["body", "body2"].filter(function (b) { return b in x[2]; })).forEach(function (b) { text[b] = clean(x[2][b]); });
      slides.push(makeSlide(x[0], text, from >= 0 ? withLayout(start[from], x[0]).locks : [], from, 0, x[3] && typeof x[3] === "object" ? tidyFmt(x[0], text, x[3], x[4]) : {}, changeSkin(x[4], {}), readPics(x[5]), readMov(x[6]), readExtra(x[7])));
    }
    if (start.some(function (s, k) { return s.locks.length && !slides.some(function (y) { return y.from === k && keepsLocks(s, y); }); })) { return null; }
    var v = e.sv && typeof e.sv === "object" && e.sv.name ? { name: String(e.sv.name), folder: String(e.sv.folder || ""), text: String(e.sv.text || "") } : null;
    return { slides: slides, at: Math.max(0, Math.min(Number(e.at) || 0, slides.length - 1)), saved: v, shows: Array.isArray(e.sh) ? e.sh.filter(Array.isArray) : [], ignored: Array.isArray(e.ig) ? e.ig.map(String) : [], did: readDid(e.dn) };
  }
  function startSaved(deck) {   // "save": {"saved": {"name", "folder"}}: the presentation starts as a file that is already saved
    var s = deck && deck.save && deck.save.saved;
    return s ? { name: s.name, folder: s.folder, text: deckText(startSlides(deck)) } : null;
  }
  function startAt(deck, start) { return Math.max(0, Math.min((Number(deck && deck.at) || 1) - 1, start.length - 1)); }
  function writeEdits(st, start, first, at0) {   // st: {slides, at, saved, shows}. "" when nothing is different from the start
    if (sameDeck(st.slides, start) && st.at === at0 && !st.shows.length && !(st.ignored || []).length && !hasMoves(st.did || {}) && JSON.stringify(st.saved || null) === JSON.stringify(first || null)) { return ""; }
    var e = { v: 1, s: st.slides.map(function (s) { return [s.lay, s.from, s.text].concat(hasMoves(s.ex) ? [s.fmt, s.skin, s.pics, s.mov, s.ex] : hasMoves(s.mov) ? [s.fmt, s.skin, s.pics, s.mov] : [].concat(Object.keys(s.fmt).length || s.skin || s.pics.length ? [s.fmt] : [], s.skin || s.pics.length ? [s.skin] : [], s.pics.length ? [s.pics] : [])); }), at: st.at };
    if (st.saved) { e.sv = st.saved; }
    if (st.shows.length) { e.sh = st.shows; }
    if (st.ignored && st.ignored.length) { e.ig = st.ignored; }
    if (hasMoves(st.did || {})) { e.dn = st.did; }
    return JSON.stringify(e);
  }

  /* File names, with the same rules as in js/word-course.js */
  function bareName(name) { return String(name).trim().replace(/\.pptx$/i, "").trim(); }
  function isCloud(folder) { return /^OneDrive/i.test(folder || ""); }

  /* ---------- 1b. Formats: how text looks, and the bullets ---------- */

  /* A slide keeps only what is different from its box: a title is 44 pt and a line in the text box has a bullet without saying so. The text in a box is a Word
     page, and Word's own rules are different (12 pt, on the left, no bullet). toPage() and fromPage() turn one into the other. Word's list of sizes stops where
     slides begin, so each size here has a stand-in there: 40 pt is Word's 26, and css/styles.css draws it as 40 pt (.ppt-ed .wd-s-26). */
  var SIZES = [10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 44, 48, 54, 60], STAND_IN = [8, 9, 10, 11, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72], SPACING = [1, 1.5, 2, 2.5, 3];
  var FONTS = ["aptos", "arial", "calibri", "comic", "georgia", "impact", "times", "verdana"];
  var COLOURS = ["auto", "white", "darkred", "red", "orange", "yellow", "lightgreen", "green", "lightblue", "blue", "darkblue", "purple", "lightgrey"];
  function swapSize(l, from, to) { return String(l || "").replace(/(^| )s:(\d+)/, function (m, gap, n) { var k = from.indexOf(Number(n)); return k < 0 ? "" : gap + "s:" + to[k]; }).trim(); }
  function swapSizes(m, from, to) { return Array.isArray(m) ? m.map(function (x) { return [x[0], swapSize(x[1], from, to)]; }) : 0; }
  function isList(s, b) { return /^body/.test(b) && placeOf(s, b) !== "section"; }
  function isMid(s, b) { return placeOf(s, b) === "title"; }   // the boxes of a Title Slide are centred
  function readLine(f) { var o = { al: "", ls: 1, lv: 0, none: false }; String(f || "").split(" ").forEach(function (x) { var k = x.slice(0, 2), v = x.slice(3); if (k === "al") { o.al = v; } else if (k === "ls" || k === "lv") { o[k] = Number(v); } else if (x === "li:none") { o.none = true; } }); return o; }
  function toPage(s, b) {   // -> Word's paragraphs: [{t, m, f}]
    var rows = s.fmt[b] || [];
    return s.text[b].split("\n").map(function (t, i) {
      var x = rows[i] || [0, ""], o = readLine(x[1]), al = o.al || ownAl(s, b, o.lv).replace("left", "");
      return { t: t, m: swapSizes(x[0], SIZES, STAND_IN), f: W.changePara((al ? "al:" + al : "") + (o.ls !== 1 ? " ls:" + o.ls : "") + (isList(s, b) && !o.none ? " li:bullet" + (o.lv ? " lv:" + o.lv : "") : ""), {}) };
    });
  }
  function fromPage(paras, s, b) {   // -> the formats of the lines, or null when there are none
    var rows = paras.map(function (p) {
      var o = W.readPara(p.f), f = [];
      if (o.al !== ownAl(s, b, o.li ? o.lv : 0)) { f.push("al:" + o.al); }
      if (o.ls !== 1.15 && o.ls !== 1) { f.push("ls:" + o.ls); }
      if (isList(s, b)) { if (!o.li) { f.push("li:none"); } else if (o.lv) { f.push("lv:" + o.lv); } }
      return [swapSizes(p.m, STAND_IN, SIZES), f.join(" ")];
    });
    return rows.some(function (x) { return x[0] || x[1]; }) ? rows : null;
  }
  function tidyFmt(lay, text, fmt, skin) {   // formats from a lesson or from saved work, written the way fromPage() writes them
    var s = makeSlide(lay, text, [], -1, 0, fmt, skin), out = {};
    Object.keys(text).forEach(function (b) { var f = Array.isArray(fmt[b]) && fmt[b].some(function (x) { return x && (x[0] || x[1]); }) ? fromPage(W.startParas({ paras: toPage(s, b) }), s, b) : null; if (f) { out[b] = f; } });
    return out;
  }
  function readLines(v) {   // the words of a box in a lesson: text, a line with formats, or a list of them
    return (Array.isArray(v) ? v : [v]).reduce(function (l, x) { return l.concat(x && typeof x === "object" ? [{ t: clean(x.t), look: x.look, m: x.m, f: x.f }] : clean(x).split("\n").map(function (t) { return { t: t }; })); }, []);
  }
  function sizeOf(s, b, lv) { return Number(ownLook(s, b, lv).s) || (b === "title" ? /^(title|section)$/.test(placeOf(s, b)) ? 60 : 44 : isList(s, b) ? [28, 24, 20][lv || 0] : 24); }   // the size a box gives its text. css/styles.css has the same
  function partsOf(s, b, i) {   // line i in parts: [{t, look}]
    var t = s.text[b].split("\n")[i], m = ((s.fmt[b] || [])[i] || [])[0], at = 0;
    return m ? m.map(function (x) { var p = { t: t.slice(at, at + x[0]), look: x[1] }; at += x[0]; return p; }) : [{ t: t, look: "" }];
  }
  function formatsOf(s, b, c) {   // the formats of every part with letters: all of the box, or line c.line, or the words c.words
    var out = [], n = 0;
    s.text[b].split("\n").forEach(function (t, i) {
      if (!t.trim()) { return; }
      n++;
      if (c.line && c.line !== n) { return; }
      var o = readLine(((s.fmt[b] || [])[i] || [])[1]), a = c.words ? loose(t).indexOf(loose(c.words)) : 0, z = c.words ? a + c.words.length : t.length, at = 0;
      if (a < 0) { return; }
      partsOf(s, b, i).forEach(function (p) {
        var bit = p.t.slice(Math.max(0, a - at), Math.max(0, z - at)), size = /(?:^| )s:(\d+)/.exec(p.look);
        at += p.t.length;
        if (!bit.trim()) { return; }
        var f = W.formatOf(p.look), own = ownLook(s, b, o.lv);
        out.push({ t: t, bold: f.bold || !!own.b, italic: f.italic || !!own.i, underline: f.underline || !!own.u, font: /(^| )f:/.test(p.look) ? f.font : ownFont(s, b, o.lv), colour: /(^| )c:/.test(p.look) || !own.c ? f.colour : W.formatOf("c:" + own.c).colour, hex: /(^| )c:/.test(p.look) ? f.hex : ownHex(s, b, o.lv), size: size ? Number(size[1]) : sizeOf(s, b, o.lv), align: o.al || ownAl(s, b, o.lv), spacing: o.ls });
      });
    });
    return out;
  }

  /* ---------- 1c. Themes ---------- */

  /* Our own themes: name, theme fonts, and four variants, each with its name, background, text colour and title colour. The same colours are in css/styles.css
     (.ppt-th-...), where a theme also has its coloured edge. PAIRS: theme fonts, for titles and for the rest. BACKS: the colours for Format Background. */
  var THEMES = {
    plain: ["Plain", "aptos", [["White", "#ffffff", "#1f1f1f", "#1f1f1f"], ["Light grey", "#e7e6e6", "#1f1f1f", "#1f1f1f"], ["Dark grey", "#3b3b3b", "#ffffff", "#ffffff"], ["Black", "#000000", "#ffffff", "#ffffff"]]],
    harbour: ["Harbour", "georgia", [["White", "#ffffff", "#1f2937", "#0b4a7a"], ["Pale blue", "#dceefb", "#12263a", "#0b3b66"], ["Blue", "#0b3b66", "#ffffff", "#ffe08a"], ["Navy", "#12263a", "#ffffff", "#9bd3f7"]]],
    meadow: ["Meadow", "verdana", [["White", "#ffffff", "#1f2a1f", "#1f6b35"], ["Pale green", "#e6f4e1", "#1b2e1b", "#1c5a2c"], ["Green", "#1c5a2c", "#ffffff", "#fff3b0"], ["Dark green", "#10301a", "#ffffff", "#c5eeb0"]]],
    sunset: ["Sunset", "impact", [["White", "#ffffff", "#2b1b2e", "#9a3412"], ["Pale orange", "#fdebd8", "#3b1f14", "#8a2c0d"], ["Plum", "#5b2245", "#ffffff", "#ffd29a"], ["Dark purple", "#2b1033", "#ffffff", "#ffc38a"]]]
  };
  var PAIRS = { aptos: ["aptos", "aptos"], georgia: ["georgia", "arial"], verdana: ["verdana", "calibri"], impact: ["impact", "arial"], arial: ["arial", "arial"] };
  var BACKS = { white: ["White", "#ffffff"], paleyellow: ["Pale Yellow", "#fff6cc"], paleblue: ["Pale Blue", "#dbeafe"], palegreen: ["Pale Green", "#dcfce7"], grey: ["Grey", "#a6a6a6"], yellow: ["Yellow", "#ffff00"],
    red: ["Red", "#ff0000"], darkred: ["Dark Red", "#7f1d1d"], darkgreen: ["Dark Green", "#14532d"], darkblue: ["Dark Blue", "#002060"], purple: ["Purple", "#7030a0"], black: ["Black", "#000000"] };
  function readSkin(k) {   // "th:harbour v:2" -> {th, v, bg, fo}. bg "": the background of the theme. fo: always filled in
    var o = { th: "plain", v: 1, bg: "", fo: "", ma: "" };   // ma: the master slide, see js/powerpoint-igcse.js
    String(k || "").split(" ").forEach(function (x) {
      var i = x.indexOf(":"), n = x.slice(0, i), v = x.slice(i + 1);
      if (n === "th" && THEMES[v] || n === "bg" && BACKS[v] || n === "fo" && PAIRS[v]) { o[n] = v; } else if (n === "ma" && MORE) { o.ma = MORE.tidyMaster(v); } else if (n === "v" && /^[1-4]$/.test(v)) { o.v = Number(v); }
    });
    o.fo = o.fo || THEMES[o.th][1];
    return o;
  }
  function changeSkin(k, set) {   // always written in the same way. A new theme brings its own fonts and starts with variant 1
    var o = readSkin(k);
    if (set.th) { o.v = 1; o.fo = THEMES[set.th][1]; o.ma = ""; }
    Object.keys(set).forEach(function (n) { o[n] = set[n]; });
    return [o.th !== "plain" ? "th:" + o.th : "", o.v !== 1 ? "v:" + o.v : "", o.bg ? "bg:" + o.bg : "", o.fo !== THEMES[o.th][1] ? "fo:" + o.fo : "", o.ma ? "ma:" + o.ma : ""].filter(Boolean).join(" ");
  }
  function skinClass(k) { var o = readSkin(k); return k ? " is-themed ppt-th-" + o.th + "-" + o.v + (o.bg ? " ppt-bg-" + o.bg : "") + (o.fo !== THEMES[o.th][1] ? " ppt-fo-" + o.fo : "") + (o.ma ? MORE.masterClass(o.ma) : "") : ""; }   // for a .ppt-slide. ppt_skin_class() in generate.py is the same
  function variantOf(s) { var o = readSkin(s.skin); return THEMES[o.th][2][o.v - 1]; }
  function backKey(s) { var o = readSkin(s.skin); return o.bg || (o.ma ? MORE.masterBack(o.ma) : ""); }   // "": the background of the theme
  function backOf(s) { var k = backKey(s); return k ? BACKS[k][1] : variantOf(s)[1]; }
  function ownLook(s, b, lv) { var m = readSkin(s.skin).ma; return m ? MORE.masterLook(m, placeOf(s, b), b, lv || 0) : {}; }   // what the master says about a line: {f, s, c, al, k, b, i, u}
  function ownAl(s, b, lv) { return ownLook(s, b, lv).al || (isMid(s, b) ? "center" : "left"); }
  function ownHex(s, b, lv) { var c = ownLook(s, b, lv).c; return c ? W.formatOf("c:" + c).hex : variantOf(s)[b === "title" ? 3 : 2]; }   // the colour and the font that a box gives its text ("Automatic")
  function ownFont(s, b, lv) { return fontName(ownLook(s, b, lv).f || PAIRS[readSkin(s.skin).fo][b === "title" ? 0 : 1]); }
  function fontName(f) { return W.formatOf("f:" + f).font; }
  function pairName(k) { var p = PAIRS[k]; return fontName(p[0]) + (p[1] === p[0] ? "" : " and " + fontName(p[1])); }
  function keyFor(list, fn, name) { return Object.keys(list).filter(function (k) { return fn(k) === name; })[0]; }
  function resetSlide(s) {   // the Reset button: the boxes have their usual look again. Words, list levels and the background stay
    var fmt = {};
    Object.keys(s.fmt).forEach(function (b) { fmt[b] = s.fmt[b].map(function (x) { return [MORE ? MORE.onlyLinks(x[0]) : 0, (/lv:\d/.exec(x[1]) || [""])[0]]; }); });
    return makeSlide(s.lay, s.text, s.locks, s.from, s.id, tidyFmt(s.lay, s.text, fmt, s.skin), s.skin, s.pics.map(function (p) { return canHold(s.lay, p.box) ? fitObj(p, AREAS[s.lay][p.box]) : p; }), s.mov, s.ex);
  }

  /* ---------- 1d. Pictures ---------- */

  /* A picture is {pic, x, y, w, h, crop: [left, top, right, bottom], alt, deco, box}. It is never changed: picWith() makes a new one. x, y, w and h are what you see, in cm;
     crop is the percent of the whole picture that is hidden at each side. PICS: the name on the button, and the size of the drawing (cm). The first nine are drawings of
     Word Basic (images/word-pics), the others are in images/powerpoint-pics (scripts/make_powerpoint_pics.py). generate.py has the names too (PPT_PICS). */
  var SW = 33.87, SH = 19.05, OLD_PICS = 9;
  var PICS = { cat: ["Cat", 6, 6], frog: ["Frog", 8, 6], lighthouse: ["Lighthouse", 6, 8], tree: ["Tree", 6, 7], flower: ["Flower", 5, 6], kite: ["Kite", 6, 8], bicycle: ["Bicycle", 9, 6],
    apple: ["Apple", 5, 5], sun: ["Sun", 5, 5], octopus: ["Octopus", 10, 8], giraffe: ["Giraffe", 6, 9], penguin: ["Penguin", 6, 8], dog: ["Dog", 14, 8], owl: ["Owl", 12, 8], waves: ["Waves", 20, 2], sailboat: ["Sailing boat", 12, 8], tap: ["Tap", 8, 8] };
  var AREAS = { content: { title: [2.33, 1.01, 29.21, 3.68], body: [2.33, 5.07, 29.21, 12.09] }, two: { title: [2.33, 1.01, 29.21, 3.68], body: [2.33, 5.07, 14.39, 12.09], body2: [17.14, 5.07, 14.39, 12.09] },
    only: { title: [2.33, 1.01, 29.21, 3.68] }, title: { title: [4.23, 3.12, 25.4, 6.63], subtitle: [4.23, 10, 25.4, 4.6] }, section: { title: [2.31, 4.75, 29.21, 7.92], body: [2.31, 12.75, 29.21, 4.17] } };   // the boxes in cm, as in css/styles.css
  if (MORE) { Object.assign(PICS, MORE.CLIP_PICS); }   // video, sound and animated images
  function cm2(n) { return Math.round(n * 100) / 100; }
  function cm1(n) { return String(Math.round(n * 10) / 10); }
  function canHold(lay, b) { return !!b && (lay === "content" || lay === "two") && !!AREAS[lay][b]; }   // the boxes that a picture can fill
  function picWith(p, set) {   // the parts are always in the same order, so two pictures can be compared as text. A picture cannot leave the slide completely
    var o = {}, q = Object.assign({}, p, set);
    if (p.many) { q.x = Math.max(Math.min(0, SW - q.w), Math.min(Math.max(0, SW - q.w), q.x)); q.y = Math.max(Math.min(0, SH - q.h), Math.min(Math.max(0, SH - q.h), q.y)); return q; }   // the box around a few objects (part 1e)
    if (isLine(p)) { MORE.span(q); return shapeWith(q); }
    q.w = Math.max(1, Math.min(60, q.w));
    q.h = Math.max(1, Math.min(60, q.h));
    q.x = Math.max(1 - q.w, Math.min(SW - 1, q.x));
    q.y = Math.max(1 - q.h, Math.min(SH - 1, q.y));
    if (p.shape) { return shapeWith(q); }
    if (p.table) { return tableWith(q, "h" in set && Math.abs(set.h - p.h) > 0.02); }
    if (p.chart) { return chartWith(q); }
    ["pic", "x", "y", "w", "h", "crop", "alt", "deco", "box"].forEach(function (k) { o[k] = typeof q[k] === "number" ? cm2(q[k]) : k === "crop" ? q.crop.map(cm2) : q[k]; });
    if (q.grp) { o.grp = q.grp; }
    if (q.an) { o.an = q.an; }
    return MORE ? MORE.keep(o, q) : o;
  }
  function isLine(o) { return !!MORE && MORE.isLine(o); }   // a line or an arrow of js/powerpoint-igcse.js: it can be 0 cm high, and it has no words
  function readPics(l) {   // from a lesson or from saved work. What is not understood is left out
    var ids = {}, top = 0, num = function (v) { return Number.isInteger(v) && v > 0 && v < 10000; };
    l = (Array.isArray(l) ? l : []).filter(function (p) { return p && (PICS[p.pic] || SHAPES[p.shape] || isTable(p.table) || CHARTS[p.chart] && isTable(p.data)); });
    l.forEach(function (p) { if ((p.shape || p.table || p.chart) && num(p.id)) { top = Math.max(top, p.id); } });
    return tidyGroups(l.map(function (p) { var o = read1(p), a = readAn(p.an), x = MORE && MORE.extra(p); return a || x ? picWith(o, Object.assign({}, x, a ? { an: a } : {})) : o; }));
    function read1(p) {
      if (p.shape || p.table || p.chart) { var id = num(p.id) && !ids[p.id] ? p.id : ++top; ids[id] = true; return p.chart ? readChart(p, id, num(p.grp) ? p.grp : 0) : p.table ? readTable(p, id) : readShape(p, id, num(p.grp) ? p.grp : 0); }
      var c = Array.isArray(p.crop) && p.crop.length === 4 && p.crop.every(function (n) { return n >= 0 && n < 95; }) && p.crop[0] + p.crop[2] <= 95 && p.crop[1] + p.crop[3] <= 95 ? p.crop : [0, 0, 0, 0], n = function (k, v) { return isFinite(p[k]) && p[k] !== null ? Number(p[k]) : v; };
      return picWith({ pic: p.pic, x: n("x", 0), y: n("y", 0), w: n("w", PICS[p.pic][1]), h: n("h", PICS[p.pic][2]), crop: c, alt: clean(p.alt).slice(0, 250), deco: p.deco === true, box: /^body2?$/.test(p.box) ? p.box : "", grp: num(p.grp) ? p.grp : 0 }, {});
    }
  }
  function shape(p) { return [PICS[p.pic][1] * (1 - (p.crop[0] + p.crop[2]) / 100), PICS[p.pic][2] * (1 - (p.crop[1] + p.crop[3]) / 100)]; }   // the size of the part you see, when nothing is resized
  function wholePic(p) { var w = p.w / (1 - (p.crop[0] + p.crop[2]) / 100), h = p.h / (1 - (p.crop[1] + p.crop[3]) / 100); return { x: p.x - w * p.crop[0] / 100, y: p.y - h * p.crop[1] / 100, w: w, h: h }; }   // with nothing cropped
  function isStretched(p) { var d = shape(p), r = p.w / p.h / (d[0] / d[1]); return r > 1.05 || r < 0.95; }
  function fitPic(p, a) { var d = shape(p), k = Math.min(a[2] / d[0], a[3] / d[1]); return picWith(p, { w: d[0] * k, h: d[1] * k, x: a[0] + (a[2] - d[0] * k) / 2, y: a[1] + (a[3] - d[1] * k) / 2 }); }   // as big as the box allows, in its middle, never cropped
  function picToLayout(p, lay) {   // a picture in a content box goes to the place of that box in the new layout, unless somebody moved or resized it
    if (!p.box || !canHold(lay, p.box)) { return lay === "section" || lay === "title" ? picWith(p, { box: "" }) : p; }
    var asWas = ["content", "two"].some(function (l) { return AREAS[l][p.box] && sameBoxCm(p, fitObj(p, AREAS[l][p.box])); });
    return asWas ? fitObj(p, AREAS[lay][p.box]) : p;
  }
  function sameBoxCm(p, q) { return ["x", "y", "w", "h"].every(function (k) { return Math.abs(p[k] - q[k]) < 0.05; }); }
  function resized(p, w) { if (p.shape === "text") { return picWith(p, { w: w, x: p.x + (p.w - w) / 2 }); } var k = w / p.w; return picWith(p, { w: w, h: p.h * k, x: p.x + (p.w - w) / 2, y: p.y + (p.h - p.h * k) / 2 }); }   // from its middle
  function cropped(p, side, more) {   // side: 0 left, 1 top, 2 right, 3 bottom. more: percent of the whole picture
    var f = wholePic(p), c = p.crop.slice(), other = c[(side + 2) % 4], d;
    c[side] = Math.max(0, Math.min(90 - other, c[side] + more));
    d = c[side] - p.crop[side];
    return picWith(p, side === 0 ? { crop: c, x: p.x + f.w * d / 100, w: p.w - f.w * d / 100 } : side === 1 ? { crop: c, y: p.y + f.h * d / 100, h: p.h - f.h * d / 100 } : side === 2 ? { crop: c, w: p.w - f.w * d / 100 } : { crop: c, h: p.h - f.h * d / 100 });
  }
  function resetPic(p) { var d = PICS[p.pic]; return picWith(p, { crop: [0, 0, 0, 0], w: d[1], h: d[2], x: p.x + (p.w - d[1]) / 2, y: p.y + (p.h - d[2]) / 2 }); }
  function fitObj(p, a) { return p.chart ? picWith(p, { x: a[0], y: a[1], w: a[2], h: a[3] }) : p.table ? picWith(p, { x: a[0], y: a[1], w: a[2] }) : fitPic(p, a); }   // a table is as wide as the box, and starts at its top. A chart fills it
  function freeBox(s) { return LAYOUTS[s.lay][1].filter(function (x) { return canHold(s.lay, x) && x in s.text && s.text[x].trim() === "" && !isLocked(s, x); })[0]; }   // the first empty content box
  function insertPic(s, name) {   // into the first empty content box, or else in the middle of the slide
    var p = readPics([{ pic: name }])[0], b = MORE && MORE.MEDIA[name] && MORE.MEDIA[name][3] === "audio" ? "" : freeBox(s), n = s.pics.length;
    return withPics(s, s.pics.concat([b ? fitPic(picWith(p, { box: b }), AREAS[s.lay][b]) : picWith(p, { x: (SW - p.w) / 2 + (n ? 0.8 : 0), y: (SH - p.h) / 2 + (n ? 0.8 : 0) })]));
  }
  function picName(t) { return keyFor(PICS, function (k) { return PICS[k][0]; }, t); }
  function wordsArea(s, b) {   // about where the words of a box are: {x, y, w, h} in cm
    var a = AREAS[placeOf(s, b)][b], list = isList(s, b), wide = 0, high = 0, mid = isMid(s, b) || /al:(center|right|justify)/.test(JSON.stringify(s.fmt[b] || ""));
    s.text[b].split("\n").forEach(function (t, i) {
      var o = readLine(((s.fmt[b] || [])[i] || [])[1]), em = Math.max.apply(null, partsOf(s, b, i).map(function (p) { var m = /(?:^| )s:(\d+)/.exec(p.look); return m ? Number(m[1]) : sizeOf(s, b, o.lv); })) * 0.0353, w = t.length * em * 0.54 + (list ? em * (1 + o.lv) : 0) + 0.5;
      wide = Math.max(wide, Math.min(a[2], w));
      high += Math.ceil(w / a[2]) * em * 1.12 * o.ls + (list ? em * 0.36 : 0);
    });
    high = Math.min(a[3], high + 0.3);
    return { x: a[0], w: mid ? a[2] : wide, y: b !== "title" ? a[1] : s.lay === "title" || s.lay === "section" ? a[1] + a[3] - high : a[1] + (a[3] - high) / 2, h: high };
  }
  function touches(p, q, by) { return p.x + by < q.x + q.w && q.x + by < p.x + p.w && p.y + by < q.y + q.h && q.y + by < p.y + p.h; }
  function badPic(p, s, c) {   // what is wrong with a picture, or "". c: a picture or pictures check
    var lay = c.level && s.pics.filter(function (q) { return q.pic === c.level; })[0], mx = p.x + p.w / 2, n = p.alt.split(/\s+/).filter(Boolean).length, side = ["left", "top", "right", "bottom"], bad = "";
    if (c.whole && isStretched(p)) { return "is stretched"; }
    if (c.inside && (p.x < -0.05 || p.y < -0.05 || p.x + p.w > SW + 0.05 || p.y + p.h > SH + 0.05)) { return "goes over the edge of the slide"; }
    if (c.clear && boxesOf(s).some(function (b) { return s.text[b].trim() && touches(p, wordsArea(s, b), 0.4); })) { return "covers some words"; }
    if (c.clear && s.pics.some(function (q) { return q.pic && q !== p && touches(p, q, 0.2); })) { return "covers another picture"; }
    if ("min_w" in c && p.w < c.min_w || "max_w" in c && p.w > c.max_w) { return "is " + cm1(p.w) + " cm wide"; }
    if ("box" in c && p.box !== c.box) { return "is not in the " + (c.box === "body2" ? "right" : "content") + " box"; }
    if (c.side && (c.side === "left" ? mx > SW * 0.45 : c.side === "right" ? mx < SW * 0.55 : Math.abs(mx - SW / 2) > 0.5)) { return c.side === "middle" ? "is not in the middle yet" : "is not on the " + c.side + " side"; }
    if (c.level && (!lay || Math.abs(p.y - lay.y) > 0.35 && Math.abs(p.y + p.h - lay.y - lay.h) > 0.35 && Math.abs(p.y + p.h / 2 - lay.y - lay.h / 2) > 0.35)) { return "is not level with the other picture"; }
    if (c.crop) { side.some(function (k, i) { var r = c.crop[k]; bad = r && (p.crop[i] < r[0] || p.crop[i] > r[1]) ? "has " + (p.crop[i] < r[0] ? "too little" : "too much") + " cropped at the " + k : ""; return !!bad; }); if (bad) { return bad; } }
    if (c.deco) { return p.deco ? "" : "is not marked as decorative"; }
    if (c.alt || c.described) {
      if (p.deco) { return c.described ? "" : "is marked as decorative"; }
      if (!n) { return "has no alt text"; }
      if (c.alt && n < 3) { return "has very short alt text"; }
      if (/^(a |an |the )?(picture|image|photo) of /i.test(p.alt)) { return "has alt text that starts with \u201c" + p.alt.split(/\s+/).slice(0, 3).join(" ") + "\u201d"; }
      if (/\.(jpe?g|png|svg)\b/i.test(p.alt)) { return "has a file name as alt text"; }
      if (Array.isArray(c.alt) && !c.alt.some(function (w) { return loose(p.alt).indexOf(w) >= 0; })) { return "has alt text that does not say what the picture shows"; }
    }
    return "";
  }

  /* ---------- 1e. Shapes and text boxes ---------- */

  /* A shape is an object in the same list as the pictures (s.pics), so one order says what is in front. SHAPES: the name, the size it starts with (cm), and the part of it that holds the words
     (left, top, right, bottom, from 0 to 1), as in PowerPoint. PAINTS: the colours for fill, outline and words. A new shape has the colours of the Office theme. generate.py has PPT_SHAPES,
     PPT_PAINTS and ppt_shape_html(), which draws the same shape. All the words of a shape have one look: simpler than PowerPoint, where each letter can have its own. */
  var SHAPES = { text: ["Text Box", 8, 1.2, [0, 0, 1, 1]], rect: ["Rectangle", 7, 4, [0, 0, 1, 1]], round: ["Rounded Rectangle", 7, 4, [0.03, 0.03, 0.97, 0.97]], oval: ["Oval", 6, 6, [0.146, 0.146, 0.854, 0.854]], tri: ["Triangle", 6, 5, [0.25, 0.5, 0.75, 1]],
    right: ["Right Arrow", 5, 3, [0, 0.25, 0.85, 0.75]], down: ["Down Arrow", 3, 5, [0.25, 0, 0.75, 0.85]], star: ["Star", 6, 6, [0.31, 0.38, 0.69, 0.76]], bubble: ["Speech Bubble", 8, 5, [0.03, 0.03, 0.97, 0.97]] };
  var PAINTS = Object.assign({ teal: ["Dark Teal", "#156082"], deep: ["Deep Teal", "#0a3041"] }, BACKS, { orange: ["Orange", "#ffc000"], blue: ["Blue", "#0070c0"], green: ["Green", "#00b050"] });
  if (MORE) { Object.assign(SHAPES, MORE.SHAPES); }   // lines, arrows and callouts
  var WEIGHTS = [0.5, 1, 1.5, 2.25, 3, 4.5, 6], PT = 0.0353;   // PT: one point in cm
  function shapeWith(q) {   // called by picWith(). A text box is always as high as its words, as in PowerPoint
    var o = {};
    if (q.shape === "text") { q.h = wrapped(q, q.w).length * q.ts * PT * 1.2 + 0.26; }
    ["shape", "id", "x", "y", "w", "h", "text", "fill", "line", "wt", "ts", "tc", "b"].forEach(function (k) { o[k] = /^[xywh]$/.test(k) ? cm2(q[k]) : q[k]; });
    if (q.grp) { o.grp = q.grp; }
    if (q.an) { o.an = q.an; }
    return MORE ? MORE.keep(o, q) : o;
  }
  function readShape(p, id, grp) {
    var d = SHAPES[p.shape], text = p.shape === "text", n = function (k, v) { return isFinite(p[k]) && p[k] !== null && p[k] !== "" ? Number(p[k]) : v; }, paint = function (k, v) { return p[k] === "" || PAINTS[p[k]] ? p[k] : v; };
    var w = n("w", d[1]), h = n("h", d[2]);
    return picWith({ shape: p.shape, id: id, x: n("x", (SW - w) / 2), y: n("y", (SH - h) / 2), w: w, h: h, text: clean(p.text).slice(0, 400), fill: paint("fill", text ? "" : "teal"), line: paint("line", text ? "" : "deep"),
      wt: WEIGHTS.indexOf(p.wt) >= 0 ? p.wt : 1.5, ts: SIZES.indexOf(p.ts) >= 0 ? p.ts : 18, tc: paint("tc", ""), b: p.b === true, grp: grp }, {});
  }
  function textWide(t, em) { return t.split("").reduce(function (n, c) { return n + (/[iljtfrI.,:;'!|()\[\] ]/.test(c) ? 0.3 : /[mwMW@%]/.test(c) ? 0.86 : /[A-Z]/.test(c) ? 0.64 : 0.54); }, 0) * em; }   // about how wide words are, in cm
  function wrapped(o, w) {   // the lines that the words of a shape make. About right: every browser and font is a little different
    var room = Math.max(0.5, w * (SHAPES[o.shape][3][2] - SHAPES[o.shape][3][0]) - 0.5), em = o.ts * PT * (o.b ? 1.08 : 1.02), out = [];
    var wide = function (t) { return textWide(t, em); };
    o.text.split("\n").forEach(function (p) {
      var line = "";
      p.split(" ").forEach(function (x, i) { var next = i ? line + " " + x : x; if (i && wide(next) > room) { out.push(line); line = x; } else { line = next; } });
      out.push(line);
    });
    out.over = out.some(function (l) { return wide(l) > room; });
    return out;
  }
  function wordsFit(o) { var r = SHAPES[o.shape][3], l = wrapped(o, o.w); return !o.text.trim() || o.shape === "text" || !l.over && l.length * o.ts * PT * 1.2 <= o.h * (r[3] - r[1]) + 0.15; }
  function wordHex(o, s) { return o.tc ? PAINTS[o.tc][1] : o.shape === "text" ? ownHex(s, "body") : "#ffffff"; }
  function underHex(o, s) { return o.fill ? PAINTS[o.fill][1] : backOf(s); }
  function outlineOf(k, w, h, o) {   // the drawing of a shape, in cm. o: the object, for a callout
    if (MORE && MORE.SHAPES[k]) { return MORE.outline(k, w, h, o); }
    var n = function (v) { return Math.round(v * 100) / 100; }, r = Math.min(w, h) / 6, a = Math.min(w, h / 2), b = Math.min(h, w / 2), corner = function (x, y) { return "A" + n(r) + " " + n(r) + " 0 0 1 " + n(x) + " " + n(y); };
    if (k === "oval") { return "M0 " + n(h / 2) + "A" + n(w / 2) + " " + n(h / 2) + " 0 0 1 " + n(w) + " " + n(h / 2) + "A" + n(w / 2) + " " + n(h / 2) + " 0 0 1 0 " + n(h / 2) + "Z"; }
    if (k === "tri") { return "M" + n(w / 2) + " 0L" + n(w) + " " + n(h) + "L0 " + n(h) + "Z"; }
    if (k === "right") { return "M0 " + n(h / 4) + "L" + n(w - a) + " " + n(h / 4) + "L" + n(w - a) + " 0L" + n(w) + " " + n(h / 2) + "L" + n(w - a) + " " + n(h) + "L" + n(w - a) + " " + n(h * 0.75) + "L0 " + n(h * 0.75) + "Z"; }
    if (k === "down") { return "M" + n(w / 4) + " 0L" + n(w * 0.75) + " 0L" + n(w * 0.75) + " " + n(h - b) + "L" + n(w) + " " + n(h - b) + "L" + n(w / 2) + " " + n(h) + "L0 " + n(h - b) + "L" + n(w / 4) + " " + n(h - b) + "Z"; }
    if (k === "star") { return "M" + [[0.5, 0], [0.618, 0.382], [1, 0.382], [0.691, 0.618], [0.809, 1], [0.5, 0.764], [0.191, 1], [0.309, 0.618], [0, 0.382], [0.382, 0.382]].map(function (p) { return n(p[0] * w) + " " + n(p[1] * h); }).join("L") + "Z"; }
    if (k === "round" || k === "bubble") {
      return "M" + n(r) + " 0L" + n(w - r) + " 0" + corner(w, r) + "L" + n(w) + " " + n(h - r) + corner(w - r, h) + (k === "bubble" ? "L" + n(w * 0.417) + " " + n(h) + "L" + n(w * 0.292) + " " + n(h * 1.125) + "L" + n(w * 0.167) + " " + n(h) : "") + "L" + n(r) + " " + n(h) + corner(0, h - r) + "L0 " + n(r) + corner(r, 0) + "Z";
    }
    return "M0 0L" + n(w) + " 0L" + n(w) + " " + n(h) + "L0 " + n(h) + "Z";
  }
  function insertShape(s, k) {   // in the middle of the slide, a little to the side when there are more objects. A new object is in front
    var n = s.pics.filter(function (p) { return p.shape; }).length % 6, p = readPics(s.pics.concat([MORE ? Object.assign({ shape: k }, MORE.fresh({ shape: k })) : { shape: k }]))[s.pics.length];
    return withPics(s, s.pics.concat([picWith(p, { x: p.x + n * 0.8, y: p.y + n * 0.8 })]));
  }

  // Names, as in the Selection Pane: "Rectangle 2", or "Frog" for a picture. Lines of a solution use them too
  function objName(o) { return o.chart ? "Chart " + o.id : o.table ? "Table " + o.id : o.shape ? SHAPES[o.shape][0] + " " + o.id : PICS[o.pic][0]; }
  function objAt(s, name) { return s.pics.map(objName).indexOf(name); }
  function findObjs(s, q) {   // q: {kind, words, id, pic}, or a list of them. -> places in s.pics
    if (Array.isArray(q)) { return q.reduce(function (l, x) { return l.concat(findObjs(s, x).filter(function (i) { return l.indexOf(i) < 0; })); }, []); }
    return s.pics.map(function (o, i) { return i; }).filter(function (i) {
      var o = s.pics[i];
      return (!q.pic || o.pic === q.pic) && (!q.kind || [].concat(q.kind).indexOf(o.table ? "table" : o.chart ? "chart" : o.shape) >= 0) && (!q.id || o.shape && o.id === q.id) && (!q.words || o.shape && [].concat(q.words).some(function (w) { return endless(w) === endless(o.text.replace(/\n/g, " ")); }));
    });
  }

  // Changes to a few objects at once. l: the list, at: which ones. A group counts as one object. A group inside a group becomes one group: simpler than PowerPoint
  function tidyGroups(l) { return l.map(function (o) { return o.grp && l.filter(function (x) { return x.grp === o.grp; }).length < 2 ? picWith(o, { grp: 0 }) : o; }); }
  function withMates(l, at) { return l.map(function (o, i) { return i; }).filter(function (i) { return at.indexOf(i) >= 0 || l[i].grp && at.some(function (k) { return l[k].grp === l[i].grp; }); }); }
  function unitsOf(l, at) { var seen = {}, out = []; withMates(l, at).forEach(function (i) { var g = l[i].grp; if (!g) { out.push([i]); } else if (seen[g]) { seen[g].push(i); } else { out.push(seen[g] = [i]); } }); return out; }
  function aroundOf(l, at) { var x = Math.min.apply(null, at.map(function (i) { return l[i].x; })), y = Math.min.apply(null, at.map(function (i) { return l[i].y; })); return { many: true, x: x, y: y, w: Math.max.apply(null, at.map(function (i) { return l[i].x + l[i].w; })) - x, h: Math.max.apply(null, at.map(function (i) { return l[i].y + l[i].h; })) - y }; }
  function shifted(l, at, dx, dy) { return l.map(function (o, i) { return at.indexOf(i) < 0 ? o : picWith(o, { x: o.x + dx, y: o.y + dy }); }); }
  function moveObjs(l, at, dx, dy) { at = withMates(l, at); var a = aroundOf(l, at), b = at.length === 1 ? picWith(l[at[0]], { x: a.x + dx, y: a.y + dy }) : picWith(a, { x: a.x + dx, y: a.y + dy }); return shifted(l, at, b.x - a.x, b.y - a.y); }
  function alignObjs(l, at, how) {   // how: left, center, right, top, middle, bottom. One object lines up with the slide
    var us = unitsOf(l, at), a = us.length > 1 ? aroundOf(l, withMates(l, at)) : { x: 0, y: 0, w: SW, h: SH };
    us.forEach(function (u) {
      var b = aroundOf(l, u), dx = { left: a.x - b.x, center: a.x + a.w / 2 - b.x - b.w / 2, right: a.x + a.w - b.x - b.w }[how] || 0, dy = { top: a.y - b.y, middle: a.y + a.h / 2 - b.y - b.h / 2, bottom: a.y + a.h - b.y - b.h }[how] || 0;
      l = shifted(l, u, dx, dy);
    });
    return l;
  }
  function spaceObjs(l, at, down) {   // Distribute Horizontally or Vertically: the first and the last stay, the gaps become equal
    var p = down ? "y" : "x", q = down ? "h" : "w", us = unitsOf(l, at).map(function (u) { return { u: u, b: aroundOf(l, u) }; }).sort(function (a, b) { return a.b[p] + a.b[q] / 2 - b.b[p] - b.b[q] / 2; }), n = us.length, end = us[n - 1].b, pos = us[0].b[p], gap;
    gap = (end[p] + end[q] - pos - us.reduce(function (t, x) { return t + x.b[q]; }, 0)) / (n - 1);
    us.forEach(function (x) { l = shifted(l, x.u, down ? 0 : pos - x.b.x, down ? pos - x.b.y : 0); pos += x.b[q] + gap; });
    return l;
  }
  function orderObjs(l, at, front) { at = withMates(l, at); var mine = at.map(function (i) { return l[i]; }), rest = l.filter(function (o, i) { return at.indexOf(i) < 0; }); return front ? rest.concat(mine) : mine.concat(rest); }
  function groupObjs(l, at) {   // the group goes where its front object is
    at = withMates(l, at);
    var g = 1 + Math.max.apply(null, l.map(function (o) { return o.grp || 0; })), last = at[at.length - 1], mine = at.map(function (i) { return picWith(l[i], { grp: g, an: null }); });   // as in PowerPoint, grouping takes the animations away
    return l.slice(0, last + 1).filter(function (o, i) { return at.indexOf(i) < 0; }).concat(mine, l.slice(last + 1));
  }
  function ungroupObjs(l, at) { at = withMates(l, at); return l.map(function (o, i) { return at.indexOf(i) < 0 ? o : picWith(o, { grp: 0, an: null }); }); }
  function copyObjs(l, at) {   // Duplicate: the copies are in front, a little to the side
    var g = {}, top = Math.max.apply(null, [0].concat(l.map(function (o) { return o.id || 0; }))), high = Math.max.apply(null, [0].concat(l.map(function (o) { return o.grp || 0; })));
    return l.concat(withMates(l, at).map(function (i) { var o = l[i], set = { x: o.x + 0.8, y: o.y + 0.8 }; if (o.id) { set.id = ++top; } if (!o.shape) { set.box = ""; } if (o.grp) { g[o.grp] = g[o.grp] || ++high; set.grp = g[o.grp]; } if (o.an) { set.an = Object.assign({}, o.an, { n: o.an.n + 1000 }); } return picWith(o, set); }));
  }
  function badShape(i, s, c) {   // what is wrong with object i, or "". c: a shape or shapes check
    var o = s.pics[i], one = function (v, list) { return [].concat(list).indexOf(v) >= 0; }, name = function (k) { return k ? PAINTS[k][0] : ""; }, mx = o.x + o.w / 2, my = o.y + o.h / 2, bad = "";
    if (c.words && !o.text.trim()) { return "has no words yet"; }
    if (c.words && ![].concat(c.words).some(function (w) { return endless(w) === endless(o.text.replace(/\n/g, " ")); })) { return "says " + shown(o.text); }
    if ("fill" in c && !one(o.fill, c.fill)) { return o.fill ? "has the fill " + name(o.fill) : "has no fill"; }
    if ("line" in c && !one(o.line, c.line)) { return o.line ? "has the outline " + name(o.line) : "has no outline"; }
    if (c.wt && (!o.line || !between(o.wt, c.wt))) { return o.line ? "has an outline of " + o.wt + " pt" : "has no outline"; }
    if (c.min_size && o.ts < c.min_size) { return "has words of " + o.ts + " pt"; }
    if (c.contrast && W.contrast(wordHex(o, s), underHex(o, s)) < c.contrast) { return "has " + (o.tc ? name(o.tc) : o.shape === "text" ? "dark" : "white") + " words on " + (o.fill ? "a " + name(o.fill) + " fill" : "the background of the slide"); }
    if (c.fits && !wordsFit(o)) { return "is too small for its words"; }
    if (c.round && Math.abs(o.w / o.h - 1) > 0.05) { return "is " + cm1(o.w) + " cm wide and " + cm1(o.h) + " cm high"; }
    if (c.inside && (o.x < -0.05 || o.y < -0.05 || o.x + o.w > SW + 0.05 || o.y + o.h > SH + 0.05)) { return "goes over the edge of the slide"; }
    if (c.clear && boxesOf(s).some(function (b) { return s.text[b].trim() && touches(o, wordsArea(s, b), 0.3); })) { return "covers some words"; }
    if (c.apart && s.pics.some(function (q, k) { return k !== i && !(q.grp && q.grp === o.grp) && touches(o, q, 0.2); })) { return "touches another object"; }
    if ("min_w" in c && o.w < c.min_w || "max_w" in c && o.w > c.max_w) { return "is " + cm1(o.w) + " cm wide"; }
    if (c.side && (c.side === "left" ? mx > SW * 0.45 : c.side === "right" ? mx < SW * 0.55 : c.side === "top" ? my > SH * 0.5 : c.side === "bottom" ? my < SH * 0.6 : Math.abs(mx - SW / 2) > 0.5)) { return c.side === "middle" ? "is not in the middle yet" : "is not " + (/top|bottom/.test(c.side) ? "at the " + c.side : "on the " + c.side + " side"); }
    ["front_of", "behind"].forEach(function (k) { if (!bad && c[k] && findObjs(s, c[k]).some(function (j) { return j !== i && (k === "front_of" ? j > i : j < i); })) { bad = k === "behind" ? "is still in front" : "is still behind"; } });
    if (!bad && c.near && !findObjs(s, c.near).some(function (j) { var q = s.pics[j], gap = Math.max(q.x - o.x - o.w, o.x - q.x - q.w, q.y - o.y - o.h, o.y - q.y - q.h); return j !== i && gap < 1.5; })) { bad = "is too far away"; }
    if (!bad && c.on && !findObjs(s, c.on).some(function (j) { var q = s.pics[j]; return j !== i && mx > q.x && mx < q.x + q.w && my > q.y && my < q.y + q.h; })) { bad = "is not in its place yet"; }
    return bad;
  }
  function badRow(l, at, c) {   // do these objects line up ("how": left, center, right, top, middle, bottom), and are the gaps equal ("gaps": "across" or "down")? c: a row check
    var us = at.map(function (i) { return aroundOf(l, [i]); }), far = function (f) { var v = us.map(f); return Math.max.apply(null, v) - Math.min.apply(null, v) > 0.15; }, p = c.gaps === "down" ? "y" : "x", q = p === "y" ? "h" : "w", gaps;
    var F = { left: function (b) { return b.x; }, center: function (b) { return b.x + b.w / 2; }, right: function (b) { return b.x + b.w; }, top: function (b) { return b.y; }, middle: function (b) { return b.y + b.h / 2; }, bottom: function (b) { return b.y + b.h; } };
    if (c.how && [].concat(c.how).every(function (h) { return far(F[h]); })) { return "are not in a straight line yet"; }
    if (c.order && at.filter(function (i) { return l[i].text; }).sort(function (a, b) { return l[a][p] - l[b][p]; }).map(function (i) { return endless(l[i].text.replace(/\n/g, " ")); }).join("|") !== c.order.map(endless).join("|")) { return "are not in the right order"; }   // the words, from left to right or from top to bottom
    if (!c.gaps) { return ""; }
    us.sort(function (a, b) { return a[p] - b[p]; });
    gaps = us.slice(1).map(function (b, i) { return b[p] - us[i][p] - us[i][q]; });
    return Math.min.apply(null, gaps) < -0.05 ? "touch or cover each other" : Math.max.apply(null, gaps) - Math.min.apply(null, gaps) > 0.15 ? "have different gaps: from " + cm1(Math.min.apply(null, gaps)) + " to " + cm1(Math.max.apply(null, gaps)) + " cm" : "";
  }

  /* ---------- 1f. Tables ---------- */

  /* A table is an object in s.pics too (see the content format above). It is never changed: tableWith(), setCell() and editTable() make a new one. All its columns have the same width and all its words the same
     size, and there are no merged cells: simpler than PowerPoint. h follows from the rows. TSTYLES: our own table styles, in the colours of the theme; css/styles.css draws them (.ppt-ts-...). generate.py has
     ppt_table_html(), which draws the same table, and the names (PPT_TSTYLES). */
  var TSTYLES = { medium: "Medium", light: "Light", dark: "Dark", grid: "Table Grid" }, MAX_COLS = 5, MAX_ROWS = 7, ROW_CM = 1.03, CELL_MAX = 120;
  function isTable(t) { return Array.isArray(t) && t.length > 0 && t.every(function (r) { return Array.isArray(r) && r.length > 0; }); }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  function cellLines(t, r, c) { return wrapped({ shape: "rect", text: t.table[r][c], ts: t.ts, b: t.hr && !r }, t.w / t.table[r].length); }
  function rowHeights(t) { return t.table.map(function (row, r) { return Math.max(t.rh, Math.max.apply(null, row.map(function (x, c) { return cellLines(t, r, c).length; })) * t.ts * PT * 1.2 + 0.26); }); }
  function tableWith(q, newHeight) {   // called by picWith()
    var o = {}, n = q.table[0].length;
    if (newHeight) { q.rh = Math.max(0.5, q.h / q.table.length); }
    q.w = Math.max(2 * n, q.w);
    q.h = rowHeights(q).reduce(function (a, b) { return a + b; }, 0);
    q.al = (q.al + "lllll").slice(0, n);
    ["table", "id", "x", "y", "w", "h", "rh", "st", "hr", "al", "ts", "box"].forEach(function (k) { o[k] = typeof q[k] === "number" ? cm2(q[k]) : q[k]; });
    if (q.an) { o.an = q.an; }
    return MORE ? MORE.keep(o, q) : o;
  }
  function readTable(p, id) {
    var rows = p.table.slice(0, MAX_ROWS), wide = Math.min(MAX_COLS, Math.max.apply(null, rows.map(function (r) { return r.length; }))), n = function (k, v) { return isFinite(p[k]) && p[k] !== null && p[k] !== "" ? Number(p[k]) : v; };
    rows = rows.map(function (r) { return Array.apply(null, Array(wide)).map(function (x, i) { return clean(r[i]).slice(0, CELL_MAX); }); });
    return picWith({ table: rows, id: id, x: n("x", 5.64), y: n("y", 5.07), w: n("w", 22.58), h: 1, rh: Math.max(0.5, Math.min(10, n("rh", ROW_CM))), st: TSTYLES[p.st] ? p.st : "medium", hr: p.hr !== false, al: /^[lcr]+$/.test(p.al) ? p.al : "", ts: SIZES.indexOf(p.ts) >= 0 ? p.ts : 18, box: /^body2?$/.test(p.box) ? p.box : "" }, {});
  }
  function insertTable(s, cols, rows) {   // into the first empty content box, or else in the middle, under the title. PowerPoint puts it there higher, over the title
    var blank1 = Array.apply(null, Array(rows)).map(function () { return Array.apply(null, Array(cols)).map(function () { return ""; }); }), p = readPics(s.pics.concat([{ table: blank1 }]))[s.pics.length], b = freeBox(s);
    return withPics(s, s.pics.concat([b ? fitObj(picWith(p, { box: b }), AREAS[s.lay][b]) : p]));
  }
  function setCell(t, r, c, words) { return picWith(t, { table: t.table.map(function (row, i) { return i !== r ? row : row.map(function (x, k) { return k === c ? words : x; }); }) }); }
  function editTable(t, what, r, c) { var n = editRows(t, what, r, c); return typeof n !== "string" && (t.sh || t.va) ? picWith(MORE.movedCells(t, n, what, r, c), {}) : n; }
  function editRows(t, what, r, c) {   // what: above, below, left, right, delrow, delcol, for the cell in row r and column c (from 0). -> the new table, or a sentence that says why not
    var l = t.table.slice(), wide = l[0].length, at = what === "below" ? r + 1 : r, to = what === "right" ? c + 1 : c;
    if (/above|below/.test(what)) { if (l.length >= MAX_ROWS) { return "On these practice slides, a table can have up to " + MAX_ROWS + " rows. A longer table is hard to read on a slide."; } l.splice(at, 0, l[0].map(function () { return ""; })); return picWith(t, { table: l }); }
    if (/left|right/.test(what)) { if (wide >= MAX_COLS) { return "On these practice slides, a table can have up to " + MAX_COLS + " columns. A wider table is hard to read on a slide."; } return picWith(t, { table: l.map(function (x) { x = x.slice(); x.splice(to, 0, ""); return x; }), al: t.al.slice(0, to) + t.al.charAt(c) + t.al.slice(to) }); }
    if (what === "delrow") { if (l.length < 2) { return "This is the only row. To take the table away, use Delete Table."; } l.splice(r, 1); return picWith(t, { table: l }); }
    if (wide < 2) { return "This is the only column. To take the table away, use Delete Table."; }
    return picWith(t, { table: l.map(function (x) { return x.filter(function (y, k) { return k !== c; }); }), al: t.al.slice(0, c) + t.al.slice(c + 1) });
  }
  function tightCell(t) { return t.table.some(function (row, r) { return row.some(function (x, c) { return cellLines(t, r, c).over; }); }); }   // a word is wider than its column
  function badTable(o, c) {   // what is wrong with a table, or "". c: a table check. Its places and sizes are checked by badShape()
    var l = o.table, high = l.length, wide = l[0].length, bad = "", names = { l: "left", c: "center", r: "right" };
    if (c.cols && wide !== c.cols) { return "has " + plural(wide, "column"); }
    if (c.rows && high !== c.rows) { return "has " + plural(high, "row"); }
    if (c.max_cols && wide > c.max_cols) { return "has " + plural(wide, "column"); }
    if (c.max_rows && high > c.max_rows) { return "has " + plural(high, "row"); }
    if (c.cells && (high !== c.cells.length || wide !== c.cells[0].length)) { return "has " + plural(wide, "column") + " and " + plural(high, "row"); }
    if (c.cells && c.any) {   // the rows under the first one can be in any order
      var key = function (row) { return row.map(endless).join("|"); }, mine = l.slice(1).map(key), top = key(l[0]) !== key(c.cells[0]);
      if (top) { return "has " + l[0].map(shown).join(", ") + " in the top row"; }
      c.cells.slice(1).some(function (row) { var i = mine.indexOf(key(row)); if (i < 0) { bad = "has no row with " + row.map(shown).join(", "); } else { mine.splice(i, 1); } return !!bad; });
      if (bad) { return bad; }
    } else if (c.cells || c.filled) {
      l.some(function (row, r) { return row.some(function (x, k) { var wrong = c.cells ? endless(x) !== endless(c.cells[r][k]) : !x.trim(); bad = wrong ? "has " + (x.trim() ? shown(x) : "nothing") + " in row " + (r + 1) + ", column " + (k + 1) : ""; return wrong; }); });
      if (bad) { return bad; }
    }
    if ("header" in c && o.hr !== c.header) { return o.hr ? "still has Header Row on" : "does not have Header Row on"; }
    if (c.style && [].concat(c.style).indexOf(o.st) < 0) { return "has the style " + TSTYLES[o.st]; }
    if (c.min_size && o.ts < c.min_size) { return "has words of " + o.ts + " pt"; }
    if (c.align) { Object.keys(c.align).some(function (k) { var a = names[o.al.charAt(k - 1)]; bad = a !== c.align[k] ? "has column " + k + (a === "center" ? " in the center" : " on the " + a) : ""; return !!bad; }); if (bad) { return bad; } }
    return c.fits && tightCell(o) ? "has a word that is wider than its column" : "";
  }

  /* ---------- 1g. Charts ---------- */

  /* A chart is an object in s.pics too (see the content format above), drawn from its grid each time. The grid is text, as typed; numOf() reads the numbers. The column scale always starts at 0, and a pie uses the
     first series. All its words are 18 pt and its title 24 pt: simpler than PowerPoint, and big enough to read. The colours come from the theme (.ppt-c1 to .ppt-c6 in css/styles.css). generate.py has ppt_chart_html(),
     which draws the same chart. SAMPLES: the words and numbers of a new chart in PowerPoint. */
  var CHARTS = { column: "Column", pie: "Pie" }, MAX_CATS = 6, MAX_SERIES = 3, LETTERS = "ABCD", CHART_NAME = "Chart Title", CT = 18 * PT, CT_BIG = 24 * PT, TITLE_CM = 1.45, SAMPLES = {
    column: [["", "Series 1", "Series 2", "Series 3"], ["Category 1", "4.3", "2.4", "2"], ["Category 2", "2.5", "4.4", "2"], ["Category 3", "3.5", "1.8", "3"], ["Category 4", "4.5", "2.8", "5"]],
    pie: [["", "Sales"], ["1st Qtr", "8.2"], ["2nd Qtr", "3.2"], ["3rd Qtr", "1.4"], ["4th Qtr", "1.2"]] };
  if (MORE) { CHARTS = MORE.CHARTS; }   // bar and stacked charts
  function chartWith(q) {   // called by picWith()
    var o = {};
    q.w = Math.max(6, q.w);
    q.h = Math.max(5, q.h);
    if (q.chart !== "pie" && q.lab === "percent") { q.lab = "value"; }
    ["chart", "id", "x", "y", "w", "h", "data", "title", "lab", "leg", "alt", "deco", "box"].forEach(function (k) { o[k] = typeof q[k] === "number" ? cm2(q[k]) : q[k]; });
    if (q.grp) { o.grp = q.grp; }
    if (q.an) { o.an = q.an; }
    return MORE ? MORE.keepChart(o, q) : o;
  }
  function readChart(p, id, grp) {
    var rows = p.data.slice(0, MAX_CATS + 1), wide = Math.max(2, Math.min(MAX_SERIES + 1, Math.max.apply(null, rows.map(function (r) { return r.length; })))), n = function (k, v) { return isFinite(p[k]) && p[k] !== null && p[k] !== "" ? Number(p[k]) : v; };
    while (rows.length < 2) { rows.push([]); }
    rows = rows.map(function (r) { return Array.apply(null, Array(wide)).map(function (x, i) { return clean(r[i]).slice(0, 40); }); });
    return picWith({ chart: p.chart, id: id, x: n("x", 5.64), y: n("y", 5.07), w: n("w", 22.58), h: n("h", 12.09), data: rows, title: typeof p.title === "string" ? clean(p.title).slice(0, 80) : null, lab: p.lab === "value" || p.lab === "percent" ? p.lab : "", leg: p.leg !== false,
      alt: clean(p.alt).slice(0, 250), deco: p.deco === true, box: /^body2?$/.test(p.box) ? p.box : "", grp: grp }, {});
  }
  function insertChart(s, k) {   // into the first empty content box, or else in the middle, under the title
    var p = readPics(s.pics.concat([{ chart: k, data: SAMPLES[k] || SAMPLES.column }]))[s.pics.length], b = freeBox(s);
    return withPics(s, s.pics.concat([b ? fitObj(picWith(p, { box: b }), AREAS[s.lay][b]) : p]));
  }
  function numOf(t) { t = clean(t).trim(); if (/^\d{1,3}(,\d{3})+(\.\d+)?$/.test(t)) { t = t.replace(/,/g, ""); } return /^\d+(\.\d+)?$/.test(t) ? Number(t) : null; }   // null: not a number, so there is no bar
  function numText(n) { return String(Math.round(n * 100) / 100); }
  function chartTitle(o) { return o.title !== null ? o.title : (o.chart === "pie" || o.data[0].length === 2) && o.data[0][1].trim() || CHART_NAME; }   // one series: its name, until somebody types a title
  function seriesOf(o) { return o.data[0].slice(1, o.chart === "pie" ? 2 : 9).map(function (t, i) { return t.trim() || "Series " + (i + 1); }); }
  function setGrid(o, r, c, words) {   // a word in the grid. The next empty row or column becomes part of the chart, as in PowerPoint
    var high = Math.max(o.data.length, r + 1), wide = Math.max(o.data[0].length, c + 1);
    return picWith(o, { data: Array.apply(null, Array(high)).map(function (x, i) { return Array.apply(null, Array(wide)).map(function (y, k) { return i === r && k === c ? words : (o.data[i] || [])[k] || ""; }); }) });
  }
  function cutGrid(o, what, r, c) {   // Delete Row or Delete Column in the grid. -> the new chart, or a sentence that says why not
    if (what === "row") {
      if (!r) { return "Row 1 has the names of the series. Click a cell in the row that you want to delete."; }
      if (r >= o.data.length) { return "This row is empty already."; }
      return o.data.length < 3 ? "This is the only row with numbers. To take the chart away, use Delete." : picWith(o, { data: o.data.filter(function (x, i) { return i !== r; }) });
    }
    if (!c) { return "Column A has the names of the categories. Click a cell in the column that you want to delete."; }
    if (c >= o.data[0].length) { return "This column is empty already."; }
    return o.data[0].length < 3 ? "This is the only column with numbers. To take the chart away, use Delete." : picWith(o, { data: o.data.map(function (x) { return x.filter(function (y, i) { return i !== c; }); }) });
  }
  function chartWords(o) {   // for people who cannot see it: the alt text, or else the numbers
    var pie = o.chart === "pie", names = seriesOf(o), t = chartTitle(o);
    return o.alt || CHARTS[o.chart] + " chart" + (t ? ", " + t : "") + ": " + o.data.slice(1).map(function (r) { return (r[0].trim() || "no name") + " " + names.map(function (n, i) { return (names.length > 1 ? n + " " : "") + (r[i + 1].trim() || "nothing"); }).join(", "); }).join("; ") + (MORE ? MORE.axisWords(o) : "");
  }
  function cutTo(t, room, em) { if (textWide(t, em) <= room) { return t; } while (t.length > 1 && textWide(t + "\u2026", em) > room) { t = t.slice(0, -1); } return t.trim() + "\u2026"; }
  function chartInside(o) {   // the drawing, in cm. ppt_chart_html() in generate.py is the same
    var w = o.w, h = o.h, pie = o.chart === "pie", rows = o.data.slice(1), names = pie ? rows.map(function (r) { return r[0]; }) : seriesOf(o), title = chartTitle(o), out = [], top = 0.2, end = h - 0.15;
    var txt = function (x, y, t, at, em) { out.push('<text x="' + cm2(x) + '" y="' + cm2(y) + '" font-size="' + cm2(em || CT) + '" text-anchor="' + at + '">' + escHtml(t) + "</text>"); };
    var nums = rows.map(function (r) { return r.slice(1, pie ? 2 : 9).map(numOf); }), all = nums.reduce(function (l, r) { return l.concat(r); }, []).filter(function (n) { return n !== null; }), most = Math.max.apply(null, [0].concat(all));
    var catLines = function (band) {   // the categories, in one or two lines
      return rows.map(function (r) {
        var l = [""];
        r[0].trim().split(/\s+/).forEach(function (t) { var n = l.length - 1, next = l[n] ? l[n] + " " + t : t; if (l[n] && n < 1 && textWide(next, CT) > band - 0.15) { l.push(t); } else { l[n] = next; } });
        return l.map(function (t) { return cutTo(t, band - 0.1, CT); });
      });
    };
    if (title) { txt(w / 2, 1, cutTo(title, w - 0.4, CT_BIG), "middle", CT_BIG); top = TITLE_CM; }
    if (o.leg && MORE && o.lg) { var left = MORE.legend({ o: o, out: out, txt: txt, names: names, w: w, top: top, end: end, cut: cutTo, wide: textWide, em: CT }); w = left.w; top = left.top; }   // on the right or at the top: js/powerpoint-igcse.js
    else if (o.leg) {   // the legend is at the bottom, in the middle
      var lines = [[]], long = [0];
      names.forEach(function (t, i) { t = cutTo(t, w - 1.6, CT); var k = lines.length - 1, a = 1.1 + textWide(t, CT); if (lines[k].length && long[k] + a > w - 0.2) { lines.push([]); long.push(0); k++; } lines[k].push([t, i, a]); long[k] += a; });
      end -= lines.length * 0.85 + 0.1;
      lines.forEach(function (l, k) { var x = (w - long[k]) / 2, y = end + 0.7 + k * 0.85; l.forEach(function (e) { out.push('<rect class="ppt-c' + (e[1] + 1) + '" x="' + cm2(x) + '" y="' + cm2(y - 0.42) + '" width="0.42" height="0.42"/>'); txt(x + 0.58, y, e[0], "start"); x += e[2]; }); });
    }
    if (!most) { txt(w / 2, (top + end) / 2, "No numbers yet", "middle"); }
    else if (MORE && MORE.isPie(o)) { MORE.pie({ o: o, out: out, txt: txt, nums: nums, names: names, w: w, top: top, end: end, cut: cutTo, wide: textWide, em: CT }); }   // names on the labels, their place, a sector pulled out
    else if (pie) {
      var sum = all.reduce(function (a, b) { return a + b; }, 0), said = nums.map(function (r) { return !o.lab || !r[0] ? "" : o.lab === "percent" ? Math.round(r[0] / sum * 100) + "%" : numText(r[0]); }), side = o.lab ? Math.max.apply(null, said.map(function (t) { return textWide(t, CT); })) + 0.4 : 0.2;
      var R = Math.max(0.5, Math.min(w / 2 - side, (end - top) / 2 - (o.lab ? 0.85 : 0.1))), cx = w / 2, cy = (top + end) / 2, from = 0, spot = function (a, q) { return [cx + q * Math.sin(a), cy - q * Math.cos(a)]; };
      nums.forEach(function (r, i) {
        if (!r[0]) { return; }
        var to = from + r[0] / sum * 2 * Math.PI, a = spot(from, R), z = spot(to, R), mid = (from + to) / 2, m = spot(mid, R + 0.25);
        out.push(r[0] === sum ? '<circle class="ppt-c' + (i + 1) + '" cx="' + cm2(cx) + '" cy="' + cm2(cy) + '" r="' + cm2(R) + '"/>' :
          '<path class="ppt-slice ppt-c' + (i + 1) + '" d="M' + cm2(cx) + " " + cm2(cy) + "L" + cm2(a[0]) + " " + cm2(a[1]) + "A" + cm2(R) + " " + cm2(R) + " 0 " + (to - from > Math.PI ? 1 : 0) + " 1 " + cm2(z[0]) + " " + cm2(z[1]) + 'Z"/>');
        if (said[i]) { txt(m[0], m[1] + CT * 0.36 * (1 - Math.cos(mid)), said[i], Math.sin(mid) > 0.2 ? "start" : Math.sin(mid) < -0.2 ? "end" : "middle"); }
        from = to;
      });
    } else if (MORE && MORE.isPlot(o)) {   // bar and stacked charts, axis titles and a scale of your own: js/powerpoint-igcse.js draws the rest
      MORE.plot({ o: o, w: w, out: out, txt: txt, nums: nums, rows: rows, names: names, top: top, end: end, cut: cutTo, wide: textWide, em: CT, under: catLines });
    } else {
      var raw = most / 5, p = Math.pow(10, Math.floor(Math.log10(raw) + 1e-9)), f = raw / p, step = (f <= 1.0001 ? 1 : f <= 2.0001 ? 2 : f <= 5.0001 ? 5 : 10) * p, high = Math.ceil(most / step - 1e-9), marks = [], k;
      for (k = 0; k <= high; k++) { marks.push(numText(k * step)); }
      var x0 = 0.4 + Math.max.apply(null, marks.map(function (t) { return textWide(t, CT); })), x1 = w - 0.2, band = (x1 - x0) / rows.length, bar = band * 0.66 / names.length;
      var under = catLines(band);
      end -= Math.max.apply(null, under.map(function (l) { return l.length; })) * 0.76 + 0.1;
      top += o.lab ? 0.85 : 0.35;
      var up = function (n) { return end - n / (high * step) * (end - top); };
      marks.forEach(function (t, i) { var y = up(i * step); out.push('<path class="ppt-gridline' + (i ? "" : " is-axis") + '" d="M' + cm2(x0) + " " + cm2(y) + "H" + cm2(x1) + '"/>'); txt(x0 - 0.15, y + CT * 0.36, t, "end"); });
      nums.forEach(function (r, i) {
        r.forEach(function (n, j) {
          if (n === null) { return; }
          var x = x0 + band * (i + 0.17) + bar * j;
          out.push('<rect class="ppt-c' + (j + 1) + '" x="' + cm2(x) + '" y="' + cm2(up(n)) + '" width="' + cm2(bar * (names.length > 1 ? 0.92 : 1)) + '" height="' + cm2(end - up(n)) + '"/>');
          if (o.lab) { txt(x + bar / 2, up(n) - 0.2, numText(n), "middle"); }
        });
        under[i].forEach(function (t, j) { txt(x0 + band * (i + 0.5), end + 0.72 + j * 0.76, t, "middle"); });
      });
    }
    return '<svg viewBox="0 0 ' + o.w + " " + h + '"' + (o.deco ? ' aria-hidden="true"' : ' role="img" aria-label="' + escHtml(chartWords(o)) + '"') + ">" + out.join("") + "</svg>";
  }
  function badChart(o, s, c) {   // what is wrong with a chart, or "". c: a chart check. Its place is checked by badShape()
    var l = o.data, high = l.length, wide = l[0].length, bad = "", t = chartTitle(o), W2 = { "": "no data labels", value: "data labels with the numbers", percent: "data labels with percentages" };
    if (c.kind && o.chart !== c.kind) { return "is a " + CHARTS[o.chart].toLowerCase() + " chart"; }
    if (c.cells) {
      if (high !== c.cells.length) { return high > c.cells.length && l[high - 1].every(function (x) { return !x.trim(); }) ? "has an empty row at the end of its grid" : "has " + (high - 1) + (high === 2 ? " category" : " categories") + " in its grid, and there should be " + (c.cells.length - 1); }
      if (wide !== c.cells[0].length) { return "has " + (wide - 1) + " series in its grid, and there should be " + (c.cells[0].length - 1); }
      l.some(function (row, r) { return row.some(function (x, k) { var y = c.cells[r][k], same = numOf(y) !== null ? numOf(x) === numOf(y) : endless(x) === endless(y); if (!r && !k || same) { return false; } bad = "has " + (x.trim() ? shown(x) : "nothing") + " in cell " + LETTERS.charAt(k) + (r + 1) + " of its grid"; return true; }); });
      if (bad) { return bad; }
    }
    if (c.max_cats && high - 1 > c.max_cats) { return "has " + (high - 1) + (o.chart === "pie" ? " slices" : " categories"); }
    if (c.title) {
      if (!t.trim()) { return "has no title"; }
      if (t.trim() === CHART_NAME || Array.isArray(c.title) && !c.title.some(function (w) { return loose(t).indexOf(loose(w)) >= 0; })) { return "has the title " + shown(t); }
    }
    if (c.labels && [].concat(c.labels).indexOf(o.lab) < 0) { return "has " + W2[o.lab]; }
    return c.alt ? badPic(o, s, { alt: c.alt }).replace("the picture shows", "the chart shows") : "";
  }

  /* ---------- 1h. Transitions and animations ---------- */

  /* s.mov is {tr, du, to, box: {body: animation}}, or {} when nothing moves. An animation is {k, n, to, by}, and an object has it in "an" (see the content format above). n is its turn: tidyMoves() keeps
     the turns of a slide 1, 2, 3 without gaps. TRANS and ANIMS: the name on the button, the usual Duration of a transition in seconds, and the sides it can come from (the usual one first). */
  var TRANS = { fade: ["Fade", 0.7, []], push: ["Push", 1, ["bottom", "left", "right", "top"]], wipe: ["Wipe", 1, ["right", "left", "top", "bottom"]], checker: ["Checkerboard", 2.5, []] };
  var ANIMS = { appear: ["Appear", 0, []], fade: ["Fade", 0.5, []], fly: ["Fly In", 0.5, ["bottom", "left", "right", "top"]], bounce: ["Bounce", 1.6, []] };
  if (MORE) { ANIMS.play = ["Play", 0, []]; }   // a video or a sound has its turn between the animations
  function sideOf(list, to) { return list.indexOf(to) >= 0 ? to : list[0]; }
  function sideName(to) { return "From " + to.charAt(0).toUpperCase() + to.slice(1); }
  function readAn(a) {   // an animation from a lesson, from saved work or from a button, always written in the same way. null: none
    if (!a || !ANIMS[a.k]) { return null; }
    var o = { k: a.k, n: a.n > 0 ? Number(a.n) : 9999 }, sides = ANIMS[a.k][2];
    if (sides.length) { o.to = sideOf(sides, a.to); }
    if (a.by === true) { o.by = true; }
    return o;
  }
  function readMov(m) {
    var o = {}, box = {};
    if (!m || typeof m !== "object") { return o; }
    if (TRANS[m.tr]) {
      o.tr = m.tr;
      o.du = m.du >= 0.1 && m.du <= 59 ? cm2(Number(m.du)) : TRANS[m.tr][1];
      if (TRANS[m.tr][2].length) { o.to = sideOf(TRANS[m.tr][2], m.to); }
    }
    ["title", "subtitle", "body", "body2"].forEach(function (b) { var a = readAn(m.box && m.box[b]); if (a) { box[b] = a; } });
    if (Object.keys(box).length) { o.box = box; }
    return MORE ? MORE.keepTiming(o, m) : o;   // On Mouse Click and After
  }
  function hasMoves(m) { return Object.keys(m).length > 0; }
  function boxMoves(m, name) { var box = {}; Object.keys(m.box || {}).forEach(function (b) { box[name(b)] = m.box[b]; }); return readMov(Object.assign({}, m, { box: box })); }   // the boxes have other names in another layout
  function movesOf(s) {   // everything on the slide that is animated, in order: [{box} or {at: places in s.pics}, each with "an"]
    var l = [], seen = {};
    boxesOf(s).forEach(function (b) { if (s.mov.box && s.mov.box[b]) { l.push({ box: b, at: [], an: s.mov.box[b] }); } });
    s.pics.forEach(function (o, i) {
      if (!o.an) { return; }
      if (o.grp && seen[o.grp]) { seen[o.grp].at.push(i); return; }
      l.push({ box: "", at: [i], an: o.an });
      if (o.grp) { seen[o.grp] = l[l.length - 1]; }
    });
    return l.map(function (m, i) { return [m, i]; }).sort(function (a, b) { return a[0].an.n - b[0].an.n || a[1] - b[1]; }).map(function (x) { return x[0]; });
  }
  function tidyMoves(s) {   // for makeSlide(): the turns become 1, 2, 3, and a box that is not there any more has no animation
    if (!s.mov.box && !s.pics.some(function (p) { return p.an; })) { return s; }
    var box = {};
    movesOf(s).forEach(function (m, i) {
      var an = m.an.n === i + 1 ? m.an : readAn(Object.assign({}, m.an, { n: i + 1 }));
      if (m.box) { box[m.box] = an; } else { s.pics = s.pics.map(function (p, k) { return m.at.indexOf(k) < 0 || p.an === an ? p : picWith(p, { an: an }); }); }
    });
    s.mov = readMov(Object.assign({}, s.mov, { box: box }));
    return s;
  }
  function withMov(s, set) { return makeSlide(s.lay, s.text, s.locks, s.from, s.id, s.fmt, s.skin, s.pics, readMov(Object.assign({}, s.mov, set)), s.ex); }
  function withTrans(s, m) { return withMov(s, { tr: m.tr, du: m.du, to: m.to }); }
  function anOf(s, who) { return who.box ? s.mov.box && s.mov.box[who.box] || null : s.pics[who.at[0]].an || null; }
  function withAn(s, who, set) {   // who: {box} or {at}. set: {k, to, by}, or null to take the animation away. A new animation comes last
    var was = anOf(s, who), box = Object.assign({}, s.mov.box), an = set && readAn(Object.assign({ by: !was && !!who.box && isList(s, who.box) }, was, set));
    if (who.box) { box[who.box] = an; return withMov(s, { box: box }); }
    return withPics(s, s.pics.map(function (p, i) { return who.at.indexOf(i) < 0 ? p : picWith(p, { an: an }); }));
  }
  function sameWho(a, b) { return a.box === b.box && a.at.join() === b.at.join(); }
  function turned(s, who, d) {   // Move Earlier (d is -1) or Move Later (1). null: it is the first or the last already
    var l = movesOf(s), i = l.map(function (m) { return sameWho(m, who); }).indexOf(true), other = l[i + d];
    if (i < 0 || !other) { return null; }
    return withAn(s, who, { n: i + 1 + d * 1.5 });
  }
  function pointsOf(s, b) {   // the lines that come together with By Paragraph: a main point with its sub-bullets. Empty lines are left out
    var out = [];
    s.text[b].split("\n").forEach(function (t, i) { if (!t.trim()) { return; } if (out.length && isList(s, b) && readLine(((s.fmt[b] || [])[i] || [])[1]).lv) { out[out.length - 1].push(i); } else { out.push([i]); } });
    return out;
  }
  function clicksOf(s) {   // what each click in the slide show brings: [{m: from movesOf(), lines: line numbers or null}]
    return movesOf(s).reduce(function (l, m) { return l.concat(MORE && !MORE.waits(s, m) || m.box && !s.text[m.box].trim() ? [] : m.box && m.an.by ? pointsOf(s, m.box).map(function (p) { return { m: m, lines: p }; }) : [{ m: m, lines: null }]); }, []);
  }
  function clickWords(s, c) {   // for people who cannot see it, and for the messages
    var t = c.m.box ? c.lines ? c.lines.map(function (i) { return s.text[c.m.box].split("\n")[i]; }).join(", ") : s.text[c.m.box].replace(/\n/g, ", ") : c.m.at.map(function (i) { var o = s.pics[i]; return o.shape ? o.text.replace(/\n/g, " ").trim() || objName(o) : o.pic ? o.alt || objName(o) : objName(o); }).join(", ");
    return short(t);
  }
  function whoName(s, m) { return m.box ? (boxName(s, m.box) === "Text" ? "Content" : boxName(s, m.box)) + " box" : m.at.length > 1 ? "Group of " + m.at.length + " objects" : objName(s.pics[m.at[0]]); }
  function transName(m) { return m.tr ? TRANS[m.tr][0] : "no transition"; }
  function whoIs(s, of) {   // of: the name of a box, or {kind, words, id, pic} for an object -> {box, at}, or null
    if (typeof of === "string") { return of in s.text ? { box: of, at: [] } : null; }
    var i = findObjs(s, of)[0];
    return i === undefined ? null : { box: "", at: withMates(s.pics, [i]) };
  }
  function badTrans(m, c) {   // what is wrong with the transition of a slide, or "". c: a transition check
    if (c.none) { return m.tr ? "has the transition " + transName(m) : ""; }
    if (!m.tr) { return "has no transition yet"; }
    if (c.is && [].concat(c.is).indexOf(m.tr) < 0) { return "has the transition " + transName(m); }
    if ("max" in c && m.du > c.max || "min" in c && m.du < c.min) { return "has a transition of " + m.du + (m.du === 1 ? " second" : " seconds"); }
    if (c.to && m.to !== c.to) { return "has a transition with the wrong side: " + (m.to ? sideName(m.to) : "it has no sides"); }
    return "";
  }
  function badAn(s, c) {   // the same for an animation check. c.of: see whoIs()
    var who = whoIs(s, c.of), a = who && anOf(s, who);
    if (!who) { return "is not on the slide"; }
    if (c.none) { return a ? "still has the animation " + ANIMS[a.k][0] : ""; }
    if (!a) { return "has no animation yet"; }
    if (c.is && [].concat(c.is).indexOf(a.k) < 0) { return "has the animation " + ANIMS[a.k][0]; }
    if (c.by && !a.by) { return "comes all at once"; }
    if (c.to && a.to !== c.to) { return "comes from the wrong side"; }
    return "";
  }

  /* ---------- 1i. Speaker notes, slide numbers, footers, reading order and the accessibility checker ---------- */

  /* s.ex is {no, nu, ft}: its speaker notes, true when the slide shows its number, and the words of its footer. What it does not have is left out. The number itself is never kept:
     slideHtml() gets it from the place of the slide, so it is right after a slide moves. */
  function readExtra(x) {
    var o = {};
    x = x && typeof x === "object" ? x : {};
    if (typeof x.no === "string" && x.no.trim()) { o.no = clean(x.no).slice(0, NOTES_MAX); }
    if (x.nu === true) { o.nu = true; }
    if (x.hd === true && MORE) { o.hd = true; }   // a hidden slide
    if (MORE && MORE.keepSlide) { MORE.keepSlide(o, x); }   // js/powerpoint-advanced.js: more settings of a slide
    if (typeof x.ft === "string" && x.ft.trim()) { o.ft = clean(x.ft).replace(/\s+/g, " ").trim().slice(0, 60); }
    return o;
  }
  var NOTES_MAX = 1500;
  function withExtra(s, set) { return makeSlide(s.lay, s.text, s.locks, s.from, s.id, s.fmt, s.skin, s.pics, s.mov, readExtra(Object.assign({}, s.ex, set))); }
  function footAll(slides, set, hide, only) {   // Apply to All, or Apply (only: one slide). hide: Don't show on title slide
    return slides.map(function (s, i) { return only !== undefined && only !== i ? s : withExtra(s, hide && s.lay === "title" ? Object.keys(set).reduce(function (o, k) { o[k] = null; return o; }, {}) : set); });
  }
  function footForNew(slides) {   // a new slide has the number and the footer that all the other slides have, apart from title slides
    var l = slides.filter(function (s) { return s.lay !== "title"; }), a = (l[0] || { ex: {} }).ex;
    return readExtra({ nu: l.length > 0 && l.every(function (s) { return s.ex.nu; }), ft: l.every(function (s) { return s.ex.ft === a.ft; }) ? a.ft : "" });
  }
  function footHtml(s, n) { return (s.ex.ft ? '<span class="ppt-foot">' + escHtml(s.ex.ft) + "</span>" : "") + (s.ex.nu && n ? '<span class="ppt-foot is-number">' + n + "</span>" : ""); }   // n: the number of the slide. ppt_foot_html() in generate.py is the same
  function wordCount(t) { return String(t || "").split(/\s+/).filter(function (w) { return /[^\W_]/.test(w); }).length; }

  // Reading order: the boxes of the layout first, then the objects from back to front. A group is read together
  function readLater(s, i, d) {   // the object i (with its group) is read one place earlier (d is -1) or later (1). null: it is first or last already
    var us = unitsOf(s.pics, s.pics.map(function (o, k) { return k; })), at = us.map(function (u) { return u.indexOf(i) >= 0; }).indexOf(true), mine = us[at];
    if (at < 0 || !us[at + d]) { return null; }
    us.splice(at, 1);
    us.splice(at + d, 0, mine);
    return withPics(s, us.reduce(function (l, u) { return l.concat(u.map(function (k) { return s.pics[k]; })); }, []));
  }
  function readsOddly(s) {   // the first object that comes after one that is clearly under it, or beside it on the right. -1: the order looks fine
    var l = s.pics, bad = -1;
    l.some(function (o, i) {
      var odd = l.slice(0, i).some(function (q) { var level = Math.min(o.y + o.h, q.y + q.h) - Math.max(o.y, q.y) > 0.3 * Math.min(o.h, q.h); return level ? o.x + o.w <= q.x + 0.5 : o.y + o.h <= q.y + 0.5; });
      if (odd) { bad = i; }
      return odd;
    });
    return bad;
  }
  function issuesOf(slides) {   // Check Accessibility: [{kind, slide, what, pic: the object, or -1}]
    var out = [], seen = {};
    slides.forEach(function (s, i) {
      var t = loose(s.text.title || ""), odd = readsOddly(s);
      if (!t) { out.push({ kind: "Missing slide title", slide: i, what: "Slide " + (i + 1), pic: -1 }); }
      else if (seen[t]) { out.push({ kind: "Same title on two slides", slide: i, what: "Slides " + seen[t] + " and " + (i + 1), pic: -1 }); }
      seen[t] = seen[t] || i + 1;
      s.pics.forEach(function (p, k) { if ((p.pic || p.chart) && !p.deco && !p.alt.trim()) { out.push({ kind: "Missing alt text", slide: i, what: objName(p) + ", slide " + (i + 1), pic: k }); } });
      if (odd >= 0) { out.push({ kind: "Check reading order", slide: i, what: "Slide " + (i + 1), pic: -1 }); }
    });
    return out;
  }
  function badFoot(s, c, n) {   // a number or footer check for one slide: what is wrong, or "". "title": false means not on title slides, and true means there too
    var want = s.lay === "title" && !c.slide ? c.title : c.is !== false, has = c.type === "number" ? !!s.ex.nu : !!s.ex.ft, word = c.type === "number" ? "slide number" : "footer";
    if (want === undefined) { return ""; }
    if (has !== want) { return "Slide " + n + (has ? " still has a " : " has no ") + word; }
    return has && c.has && ![].concat(c.has).some(function (w) { return loose(s.ex.ft).indexOf(loose(w)) >= 0; }) ? "Slide " + n + " has the footer " + shown(s.ex.ft) : "";
  }

  /* What the learner did with the finished talk, for the checks: {pv: the runs in Presenter view, as in st.shows, re: the runs of Rehearse Timings, bl: true when the black screen was used, ju: the slides that they jumped to,
     pr: the print layouts, pdf: {name, folder, text}}. What was not done is left out */
  var PRINTS = { full: ["Full Page Slides", 1], three: ["3 Slides", 3], notes: ["Notes Pages", 1] };   // the name, and how many slides are on a page
  function readDid(x) {
    var o = {}, list = function (l, fits) { return Array.isArray(l) ? l.filter(fits).slice(-12) : []; }, f;
    x = x && typeof x === "object" ? x : {};
    f = { pv: list(x.pv, Array.isArray), re: list(x.re, Array.isArray), ju: list(x.ju, function (n) { return typeof n === "number"; }), pr: list(x.pr, function (k) { return !!PRINTS[k]; }) };
    Object.keys(f).forEach(function (k) { if (f[k].length) { o[k] = f[k]; } });
    if (x.bl === true) { o.bl = true; }
    if (MORE) { MORE.keepDid(o, x); }   // the links that were clicked
    if (x.pdf && x.pdf.name) { o.pdf = { name: String(x.pdf.name), folder: String(x.pdf.folder || ""), text: String(x.pdf.text || "") }; }
    return o;
  }
  function addRun(l, run) { return (l || []).filter(function (x) { return x.join() !== run.join(); }).concat([run]).slice(-12); }   // run: [first slide, last slide seen, how many slides there were]

  /* ---------- 2. Checks for Submit ---------- */

  // Capital letters, curly quotes, long dashes and extra spaces do not matter, unless a check has "exact": true
  function plain(s) { return clean(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u2013\u2014]/g, "-"); }
  function loose(s) { return plain(s).toLowerCase().replace(/\s+/g, " ").replace(/ ([.,!?;:])/g, "$1").trim(); }
  function strict(s) { return plain(s).trim(); }
  function endless(s) { return loose(s).replace(/[.!]+$/, ""); }   // a full stop at the end does not matter
  function nameKey(s) { return loose(bareName(s)).replace(/[-_ ]+/g, " "); }
  function short(t) { t = t.replace(/\s+/g, " ").trim(); return t.length > 60 ? t.slice(0, 57) + "..." : t; }
  function shown(t) { return t.trim() ? "\u201c" + short(t) + "\u201d" : "empty"; }
  function between(n, c) { return ("is" in c ? n === c.is : true) && ("min" in c ? n >= c.min : true) && ("max" in c ? n <= c.max : true); }

  /* st: {slides, at, saved, shows}. {got} in a fail message is replaced with what was found. Slide and line numbers start at 1. */
  function runChecks(checks, st) {
    return checks.map(function (c) {
      var ok = false, got = "", s = c.slide ? st.slides[c.slide - 1] : null, n;
      if (c.slide && !s && c.type !== "current") { return { ok: false, message: "There is no slide " + c.slide + " yet. Your presentation has " + st.slides.length + (st.slides.length === 1 ? " slide." : " slides.") }; }
      if (c.type === "slides") {
        n = st.slides.length;
        ok = between(n, c);
        got = String(n);
      } else if (c.type === "layout") {   // "is": one layout, or a list of layouts that are all right
        ok = [].concat(c.is).indexOf(s.lay) >= 0;
        got = LAYOUTS[s.lay][0];
      } else if (c.type === "order") {   // the titles of all the slides, in order. "or": another order that is right too
        var want = [c.is].concat(c.or ? [c.or] : []), wrong = want.map(function (w) {
          for (var k = 0; k < Math.max(w.length, st.slides.length); k++) { if (!w[k] || !st.slides[k] || endless(st.slides[k].text.title) !== endless(w[k])) { return k; } }
          return -1;
        });
        ok = wrong.indexOf(-1) >= 0;
        n = Math.max.apply(null, wrong);
        got = ok ? "" : st.slides.length !== c.is.length ? "There are " + st.slides.length + " slides, and there should be " + c.is.length : "Slides 1 to " + n + " are right, but slide " + (n + 1) + " (" + shown(st.slides[n].text.title) + ") is not in its place";
        if (!ok && !n && st.slides.length === c.is.length) { got = "Slide 1 (" + shown(st.slides[0].text.title) + ") is not in its place"; }
      } else if (c.type === "text") {   // one box, or line "line" of it, or (with no "slide") the whole presentation. "is" can be a list: any one of them
        var t = s ? s.text[c.box] || "" : st.slides.map(function (x) { return boxesOf(x).map(function (b) { return x.text[b]; }).join("\n"); }).join("\n");
        if (c.line) { t = linesOf(t)[c.line - 1] || ""; }
        var f = c.exact ? strict : loose;
        ok = "is" in c ? [].concat(c.is).some(function (w) { return c.exact ? f(t) === f(w) : endless(t) === endless(w); }) : "has" in c ? f(t).indexOf(f(c.has)) >= 0 : f(t).indexOf(f(c.lacks)) < 0;
        got = shown(t);
      } else if (c.type === "lines") {   // how many lines with words a box has
        n = linesOf(s.text[c.box] || "").length;
        ok = between(n, c);
        got = String(n);
      } else if (c.type === "titles") {   // every slide has a title, and no two are the same
        var seen = {};
        st.slides.some(function (x, i) {
          var k = loose(x.text.title || "");
          got = !k ? "Slide " + (i + 1) + " has no title" : seen[k] ? "Slides " + seen[k] + " and " + (i + 1) + " have the same title" : "";
          seen[k] = i + 1;
          return !!got;
        });
        ok = !got;
      } else if (c.type === "no_empty") {
        n = st.slides.map(function (x, i) { return isEmpty(x) ? i + 1 : 0; }).filter(Boolean);
        ok = !n.length;
        got = n.join(", ");
      } else if (c.type === "current") {   // the slide that is open
        ok = st.at === c.slide - 1;
        got = String(st.at + 1);
      } else if (c.type === "show") {   // the slide show ran from slide "from" to the last slide. shows: [first slide, last slide seen, how many slides there were]
        n = st.slides.length;
        var mine = st.shows.filter(function (x) { return x[0] === (c.from || 1); });
        ok = mine.some(function (x) { return x[1] === n && x[2] === n; });
        got = !st.shows.length ? "has not started yet" : !mine.length ? "started from slide " + st.shows[st.shows.length - 1][0] : "ended before the last slide";
      } else if (c.type === "saved") {
        var v = st.saved;
        if (!v) { got = "is not saved yet"; }
        else if ("folder" in c && loose(v.folder) !== loose(c.folder)) { got = "is in the folder " + v.folder; }
        else if ("name" in c && nameKey(v.name) !== nameKey(c.name)) { got = "is called " + v.name + ".pptx"; }
        else if (v.text !== deckText(st.slides)) { got = "has changes you made after the last save"; }
        else { ok = true; }
      } else if (c.type === "format") {   // every letter of a box, of line "line" of it or of the words "words" has these formats
        var parts = formatsOf(s, c.box, c), size = "size" in c ? typeof c.size === "number" ? { is: c.size } : c.size : null, not = "";
        got = parts.length ? "" : "not there";
        parts.some(function (f) {
          ["bold", "italic", "underline"].forEach(function (k) { if (!not && k in c && f[k] !== c[k]) { not = f[k] ? k : "not " + k; } });
          if (!not && size && !between(f.size, size)) { not = f.size + " pt"; }
          ["font", "colour", "align"].forEach(function (k) { if (!not && k in c && [].concat(c[k]).indexOf(f[k]) < 0) { not = k === "align" ? { left: "on the left", center: "in the center", right: "on the right", justify: "justified" }[f[k]] : f[k]; } });
          if (!not && "spacing" in c && !between(f.spacing, c.spacing)) { not = f.spacing.toFixed(1); }
          return not;
        });
        got = got || not;
        ok = !got;
      } else if (c.type === "levels") {   // the level of each line: 1 is a main point, 2 a sub-bullet, 0 no bullet
        var lv = [];
        (s.text[c.box] || "").split("\n").forEach(function (t, i) { if (t.trim()) { var o = readLine(((s.fmt[c.box] || [])[i] || [])[1]); lv.push(o.none ? 0 : o.lv + 1); } });
        ok = lv.join() === c.is.join();
        n = c.is.map(function (x, i) { return x !== lv[i]; }).indexOf(true);
        got = lv.length !== c.is.length ? "There are " + lv.length + " lines, and there should be " + c.is.length : n < 0 ? "" : shown(linesOf(s.text[c.box])[n]) + " is " + (lv[n] ? "at level " + lv[n] : "not a bullet point");
      } else if (c.type === "min_size" || c.type === "contrast") {   // all the text of slide "slide", or of the whole presentation
        st.slides.some(function (x, i) {
          return (!c.slide || c.slide === i + 1) && boxesOf(x).some(function (b) {
            return formatsOf(x, b, {}).some(function (f) {
              var r = c.type === "contrast" ? W.contrast(f.hex, backOf(x)) : f.size;
              got = r < c.min ? shown(f.t) + " on slide " + (i + 1) + " is " + (c.type !== "contrast" ? r + " pt" : x.skin ? weak(f, x) : f.colour) : "";
              return !!got;
            });
          });
        });
        ok = !got;
      } else if (c.type === "few_words") {   // no more than "max" words in a box, or in line "line" of it
        n = (c.line ? linesOf(s.text[c.box] || "")[c.line - 1] || "" : s.text[c.box] || "").split(/\s+/).filter(function (w) { return /[^\W_]/.test(w); }).length;
        ok = n > 0 && n <= c.max;
        got = String(n);
      } else if (c.type === "theme") {   // slide "slide", or every slide: the theme "is" (or a list), not the theme "not", the "variant" (or a list), the theme "fonts". Without "slide", all the slides must match slide 1
        st.slides.some(function (x, i) {
          if (c.slide && c.slide !== i + 1) { return false; }
          var o = readSkin(x.skin), a = readSkin(st.slides[0].skin);
          got = "is" in c && [].concat(c.is).indexOf(o.th) < 0 || c.not === o.th ? "the theme " + THEMES[o.th][0] : "variant" in c && [].concat(c.variant).indexOf(o.v) < 0 ? "variant " + o.v : "fonts" in c && o.fo !== c.fonts ? "the fonts " + pairName(o.fo) :
            !c.slide && (o.th !== a.th || o.v !== a.v || o.fo !== a.fo) ? "a different theme, variant or fonts from slide 1" : "";
          got = got && "Slide " + (i + 1) + " has " + got;
          return !!got;
        });
        ok = !got;
      } else if (c.type === "background") {   // "is": a colour from BACKS (or a list), or "theme". "slide": one slide, or else every slide
        st.slides.some(function (x, i) {
          var o = readSkin(x.skin);
          got = (!c.slide || c.slide === i + 1) && [].concat(c.is).indexOf(o.bg || "theme") < 0 ? "Slide " + (i + 1) + " has " + (o.bg ? "the colour " + BACKS[o.bg][0] : "the background of the theme") : "";
          return !!got;
        });
        ok = !got;
      } else if (c.type === "clean") {   // no text has a font, size or colour of its own, so that the theme chooses them
        st.slides.some(function (x, i) {
          return (!c.slide || c.slide === i + 1) && boxesOf(x).some(function (b) {
            return x.text[b].split("\n").some(function (t, k) {
              return partsOf(x, b, k).some(function (p) { var m = /(?:^| )([fsc]):/.exec(p.look); got = m && p.t.trim() ? shown(p.t) + " on slide " + (i + 1) + " has a " + { f: "font", s: "size", c: "colour" }[m[1]] + " of its own" : ""; return !!got; });
            });
          });
        });
        ok = !got;
      } else if (c.type === "spelling") {   // none of "words" is left, unless the learner chose Ignore All for it
        slipsIn(st.slides, c.words.filter(function (w) { return (st.ignored || []).indexOf(w) < 0; })).slice(0, 1).forEach(function (h) { got = shown(h.word) + " on slide " + (h.i + 1); });
        ok = !got;
      } else if (c.type === "picture") {   // the picture "pic" is on slide "slide" and is as asked (the keys of badPic), or "gone": true
        var all = s.pics.filter(function (p) { return p.pic === c.pic; });
        got = c.gone ? all.length ? "is still there" : "" : !all.length ? "is not on slide " + c.slide : all.length > 1 ? "is on the slide more than once" : badPic(all[0], s, c);
        ok = !got;
      } else if (c.type === "pictures") {   // how many ("is", "min", "max"), and what is true for every picture of slide "slide", or of the whole presentation
        n = st.slides.reduce(function (k, x, i) { return k + (!c.slide || c.slide === i + 1 ? x.pics.filter(function (p) { return p.pic; }).length : 0); }, 0);
        got = between(n, c) ? "" : "There " + (n === 1 ? "is 1 picture" : "are " + n + " pictures");
        st.slides.some(function (x, i) { return !got && (!c.slide || c.slide === i + 1) && x.pics.some(function (p) { var b = p.pic ? badPic(p, x, c) : ""; got = b ? "The picture " + PICS[p.pic][0] + " on slide " + (i + 1) + " " + b : ""; return !!b; }); });
        ok = !got;
      } else if (c.type === "shape") {   // Section 6: one of the objects "of" (see findObjs) is as asked (the keys of badShape), or "gone": true
        var objs = findObjs(s, c.of);
        got = c.gone ? objs.length ? "is still there" : "" : !objs.length ? "is not on slide " + c.slide : objs.map(function (i) { return badShape(i, s, c); }).sort(function (a, b) { return a.length && !b.length ? 1 : b.length && !a.length ? -1 : 0; })[0];
        ok = !got;
      } else if (c.type === "shapes") {   // how many objects "of" there are, and what is true for each of them
        var many = findObjs(s, c.of);
        got = between(many.length, c) ? "" : "There " + (many.length === 1 ? "is 1" : "are " + (many.length || "none"));
        many.some(function (i) { var b = got ? "" : badShape(i, s, c); got = got || (b ? objName(s.pics[i]) + (s.pics[i].text ? " (" + shown(s.pics[i].text) + ")" : "") + " " + b : ""); return !!got; });
        ok = !got;
      } else if (c.type === "table") {   // Section 7: one of the tables of the slide is as asked (the keys of badTable, and the places and widths of badShape), or "gone": true
        var tabs = findObjs(s, { kind: "table" });
        got = c.gone ? tabs.length ? "is still there" : "" : !tabs.length ? "is not on slide " + c.slide + " yet" : tabs.map(function (i) { return badTable(s.pics[i], c) || badShape(i, s, { inside: c.inside, clear: c.clear, apart: c.apart }); }).sort(function (a, b) { return a.length && !b.length ? 1 : b.length && !a.length ? -1 : 0; })[0];
        ok = !got;
      } else if (c.type === "chart") {   // Section 7: the same for charts (the keys of badChart)
        var charts = findObjs(s, { kind: "chart" });
        got = c.gone ? charts.length ? "is still there" : "" : !charts.length ? "is not on slide " + c.slide + " yet" : charts.map(function (i) { return badChart(s.pics[i], s, c) || badShape(i, s, { inside: c.inside, clear: c.clear, apart: c.apart }); }).sort(function (a, b) { return a.length && !b.length ? 1 : b.length && !a.length ? -1 : 0; })[0];
        ok = !got;
      } else if (c.type === "row" || c.type === "group") {   // the objects "of" (a list) are in a line with equal gaps, or in one group ("is": false: in no group)
        var part = [].concat(c.of).map(function (q) { return findObjs(s, q); }), set = part.reduce(function (l, x) { return l.concat(x); }, []);
        got = part.some(function (x) { return !x.length; }) || set.length < (c.min || 1) ? "are not all on the slide" : c.type === "row" ? badRow(s.pics, set, c) :
          c.is === false ? set.some(function (i) { return s.pics[i].grp; }) ? "are still in a group" : "" : set.every(function (i) { return s.pics[i].grp && s.pics[i].grp === s.pics[set[0]].grp; }) ? "" : "are not in one group yet";
        ok = !got;
      } else if (c.type === "transition") {   // Section 8: slide "slide", or every slide: "is" (a list of keys of TRANS), "min" and "max" seconds, "to", "none", or "same": all slides have the same one
        st.slides.some(function (x, i) { var b = c.slide && c.slide !== i + 1 ? "" : badTrans(x.mov, c) || (c.same && badTrans(st.slides[0].mov, { is: x.mov.tr }) ? "has " + transName(x.mov) + ", but slide 1 has " + transName(st.slides[0].mov) : ""); got = b && "Slide " + (i + 1) + " " + b; return !!b; });
        ok = !got;
      } else if (c.type === "animation") {   // the box or object "of" on slide "slide" is as asked: "is" (keys of ANIMS), "by": true, "to", or "none"
        got = badAn(s, c);
        ok = !got;
      } else if (c.type === "reveal") {   // the things in "order" on slide "slide" appear in that order. With "all": true every one of them needs an animation
        var turns = c.order.map(function (q) { var w = whoIs(s, q), a = w && anOf(s, w); return a ? a.n : 0; });
        got = !turns[turns.length - 1] || c.all && turns.indexOf(0) >= 0 ? "Something that should wait for a click has no animation yet" : turns.some(function (x, i) { return i && x < turns[i - 1]; }) ? "The numbers are not in the right order yet" : "";   // no animation: it is there from the start, so before the others
        ok = !got;
      } else if (c.type === "clicks") {   // how many clicks slide "slide" needs in the show, before the next slide comes
        n = clicksOf(s).length;
        ok = between(n, c);
        got = String(n);
      } else if (c.type === "notes") {   // Section 9: slide "slide" has speaker notes with at least "min" (or 1) and at most "max" words, and one of the words "has"
        n = wordCount(s.ex.no);
        got = !n ? "has no notes yet" : !between(n, c) ? "has " + n + (n === 1 ? " word" : " words") + " in its notes" : c.has && ![].concat(c.has).some(function (w) { return loose(s.ex.no).indexOf(loose(w)) >= 0; }) ? "has notes about something else" : "";
        ok = !got;
      } else if (c.type === "number" || c.type === "footer") {   // slide "slide", or every slide (see badFoot)
        st.slides.some(function (x, i) { got = c.slide && c.slide !== i + 1 ? "" : badFoot(x, c, i + 1); return !!got; });
        ok = !got;
      } else if (c.type === "reading") {   // the objects in "order" are read in that order on slide "slide"
        var turn = c.order.map(function (q) { var f = findObjs(s, q)[0]; return f === undefined ? -1 : f; });
        got = turn.indexOf(-1) >= 0 ? "Something is not on the slide any more" : turn.some(function (x, i) { return i && x < turn[i - 1]; }) ? "The order is not right yet" : "";
        ok = !got;
      } else if (c.type === "access") {   // the checker finds nothing, on slide "slide" or on every slide
        issuesOf(st.slides).filter(function (x) { return !c.slide || x.slide === c.slide - 1; }).slice(0, 1).forEach(function (x) { got = x.kind + ": " + x.what; });
        ok = !got;
      } else if (c.type === "presenter" || c.type === "rehearse") {   // Presenter view, or Rehearse Timings, ran from slide 1 to the last slide. Or "black": the black screen was used, or "jump": they went straight to this slide
        var done = st.did || {}, runs = done[c.type === "presenter" ? "pv" : "re"] || [];
        n = st.slides.length;
        if (c.black) { got = done.bl ? "" : "was not used yet"; }
        else if (c.jump) { got = (done.ju || []).indexOf(c.jump) >= 0 ? "" : done.ju ? "You went to slide " + done.ju[done.ju.length - 1] : "You did not jump to a slide yet"; }
        else if (!runs.some(function (x) { return x[0] === 1 && x[1] === n && x[2] === n; })) { got = !runs.length ? "has not started yet" : runs.every(function (x) { return x[2] !== n; }) ? "ran before the number of slides changed" : runs.every(function (x) { return x[0] !== 1; }) ? "did not start from slide 1" : "ended before the last slide"; }
        ok = !got;
      } else if (c.type === "print") {   // Print was clicked with the layout "is" (a key of PRINTS)
        n = (st.did || {}).pr || [];
        ok = n.indexOf(c.is) >= 0;
        got = n.length ? "You printed " + n.map(function (k) { return PRINTS[k][0]; }).join(" and ") : "Nothing is printed yet";
      } else if (c.type === "pdf") {   // a PDF with the slides as they are now: "name", "folder"
        var file = (st.did || {}).pdf;
        got = !file ? "is not there yet" : "folder" in c && loose(file.folder) !== loose(c.folder) ? "is in the folder " + file.folder : "name" in c && nameKey(file.name) !== nameKey(c.name) ? "is called " + file.name + ".pdf" : file.text !== deckText(st.slides) ? "is older than your last changes" : "";
        ok = !got;
      } else if (MORE && MORE.checks[c.type]) {   // the checks of js/powerpoint-igcse.js
        got = MORE.checks[c.type](c, st, { strict: strict, shown: shown, boxes: boxesOf, area: wordsArea, find: findObjs, chart: badChart });
        ok = !got;
      }
      return { ok: ok, message: ok ? "" : String(c.fail || "").split("{got}").join(got) };
    });
  }

  function weak(f, s) {   // "dark text on a Dark Blue background"
    var o = readSkin(s.skin);
    return (f.colour !== "Automatic" ? f.colour : W.contrast(f.hex, "#ffffff") > 4.5 ? "dark" : "light") + " text on a " + (backKey(s) ? BACKS[backKey(s)][0] : variantOf(s)[0].toLowerCase()) + " background";
  }
  function slipsIn(slides, words) {   // the marked words, in order: [{i: slide, box, a, b, word}]. Locked boxes are left out
    var out = [];
    slides.forEach(function (s, i) {
      boxesOf(s).forEach(function (b) {
        if (isLocked(s, b)) { return; }
        words.reduce(function (l, w) { return l.concat(W.findAll(W.startParas({ paras: s.text[b].split("\n") }), w, { whole: true }).map(function (h) { return { i: i, box: b, a: h.a, b: h.b, word: w }; })); }, [])
          .sort(function (x, y) { return x.a - y.a; }).forEach(function (h) { out.push(h); });
      });
    });
    return out;
  }

  /* ---------- 3. Solutions as text ---------- */

  function setFormat(s, box, part, words) {   // part: {from, to: line numbers, words}. words: "Bold, 40 pt, Dark Blue, Center"
    var look = {}, para = {}, paras = W.startParas({ paras: toPage(s, box) }), base = 0, n = 0;
    words.split(", ").forEach(function (w) {
      var m = /^(\d+) pt$/.exec(w), f = FONTS.filter(function (k) { return W.formatOf("f:" + k).font === w; })[0], c = COLOURS.filter(function (k) { return W.formatOf("c:" + k).colour === w; })[0];
      if (/^(Not )?(bold|italic|underline)$/i.test(w)) { look[/(b|i|u)[a-z]+$/i.exec(w)[1].toLowerCase()] = !/^Not/.test(w); }
      else if (m && SIZES.indexOf(Number(m[1])) >= 0) { look.s = STAND_IN[SIZES.indexOf(Number(m[1]))]; }
      else if (f) { look.f = f; }
      else if (c) { look.c = c; }
      else if (/^(Align Left|Center|Align Right)$/.test(w)) { para.al = w.replace("Align ", "").toLowerCase(); }
      else if ((m = /^([\d.]+) lines$/.exec(w))) { para.ls = Number(m[1]); }
      else if (w === "No bullet") { para.li = ""; para.lv = 0; }
      else { throw new Error("A format that is not understood: " + w); }
    });
    paras.slice().forEach(function (p, i) {
      if (p.t.trim()) { n++; }
      var a = part.words ? p.t.indexOf(part.words) : 0;
      if (p.t.trim() && (!part.from || n >= part.from && n <= part.to) && a >= 0) {
        if (Object.keys(look).length) { paras = W.reshape(paras, base + a, base + a + (part.words || p.t).length, function (l) { return W.changeLook(l, look); }); }
        if (Object.keys(para).length) { paras[i].f = W.changePara(paras[i].f, para); }
      }
      base += p.t.length + 1;
    });
    return withText(s, box, s.text[box], fromPage(paras, s, box));
  }

  function withLook(s, box, a, b, set) {   // the letters from a to b of a box get this look, such as {ln: "s3"}
    return withText(s, box, s.text[box], fromPage(W.reshape(W.startParas({ paras: toPage(s, box) }), a, b, function (l) { return W.changeLook(l, set); }), s, box));
  }
  function setPicture(p, words, s) {   // words: "Reset, 9 cm wide, 18 cm from the left, Crop left 30%"
    words.split(", ").forEach(function (w) {
      var m = /^([\d.]+) cm (wide|high|from the left|from the top)$/.exec(w), c = /^Crop (left|top|right|bottom) (\d+)%$/.exec(w), o = /^level with (.+)$/.exec(w), q;
      if (m) { p = m[2] === "wide" ? resized(p, Number(m[1])) : m[2] === "high" ? resized(p, p.w * m[1] / p.h) : picWith(p, m[2] === "from the left" ? { x: Number(m[1]) } : { y: Number(m[1]) }); }
      else if (c) { p = cropped(p, ["left", "top", "right", "bottom"].indexOf(c[1]), Number(c[2]) - p.crop[["left", "top", "right", "bottom"].indexOf(c[1])]); }
      else if (o && (q = s.pics.filter(function (x) { return x.pic === picName(o[1]); })[0])) { p = picWith(p, { y: q.y + (q.h - p.h) / 2 }); }
      else if (w === "Reset") { p = resetPic(p); }
      else { throw new Error("A picture change that is not understood: " + w); }
    });
    return p;
  }

  function setShape(o, words) {   // words: "6 cm wide, Fill Yellow, No Outline, Weight 3 pt, Text 24 pt, Bold"
    words.split(", ").forEach(function (w) {
      var m = /^(-?[\d.]+) cm (wide|high|from the left|from the top)$/.exec(w), c = /^(Fill|Outline|Text) (.+)$/.exec(w), k = c && keyFor(PAINTS, function (x) { return PAINTS[x][0]; }, c[2]), z = /^(Weight|Text) ([\d.]+) pt$/.exec(w);
      var set = m ? { wide: { w: Number(m[1]) }, high: { h: Number(m[1]) }, "from the left": { x: Number(m[1]) }, "from the top": { y: Number(m[1]) } }[m[2]] : z ? z[1] === "Weight" ? { wt: Number(z[2]) } : { ts: Number(z[2]) } : k ? { Fill: { fill: k }, Outline: { line: k }, Text: { tc: k } }[c[1]] : { "No Fill": { fill: "" }, "No Outline": { line: "" }, Bold: { b: true } }[w] || MORE && MORE.shapeWord(o, w);
      if (!set || z && (z[1] === "Weight" ? WEIGHTS : SIZES).indexOf(Number(z[2])) < 0) { throw new Error("A shape change that is not understood: " + w); }
      o = picWith(o, set);
    });
    return o;
  }
  function changeTable(t, words) {   // words: "Insert Below row 2, Header Row on, Align column 2 Right"
    words.split(", ").forEach(function (w) {
      var m = /^(Insert Above|Insert Below|Delete) row (\d)$/.exec(w), c = /^(Insert Left of|Insert Right of|Delete) column (\d)$/.exec(w), a = /^Align column (\d) (Left|Center|Right)$/.exec(w), z = /^Text (\d+) pt$/.exec(w), p = /^([\d.]+) cm (wide|from the left|from the top)$/.exec(w), st = /^Style (.+)$/.exec(w), k = st && keyFor(TSTYLES, function (x) { return TSTYLES[x]; }, st[1]);
      var x = MORE && MORE.tableWord(t, w), n = x ? picWith(t, x) : m ? editTable(t, { "Insert Above": "above", "Insert Below": "below", Delete: "delrow" }[m[1]], m[2] - 1, 0) : c ? editTable(t, { "Insert Left of": "left", "Insert Right of": "right", Delete: "delcol" }[c[1]], 0, c[2] - 1) : a ? alignColumn(t, a[1] - 1, a[2].charAt(0).toLowerCase()) :
        z && SIZES.indexOf(Number(z[1])) >= 0 ? picWith(t, { ts: Number(z[1]) }) : k ? picWith(t, { st: k }) : /^Header Row (on|off)$/.test(w) ? picWith(t, { hr: /on$/.test(w) }) : p ? picWith(t, p[2] === "wide" ? { w: Number(p[1]) } : p[2] === "from the left" ? { x: Number(p[1]) } : { y: Number(p[1]) }) : null;
      if (!n || typeof n === "string") { throw new Error("A table change that is not understood: " + w + (n ? ". " + n : "")); }
      t = n;
    });
    return t;
  }
  function changeChart(o, words) {   // words: "Type Pie, Title Our clubs, Delete row 5, Delete column D"
    words.split(", ").forEach(function (w) {
      var d = /^Delete (row|column) ([2-7]|[B-D])$/.exec(w), t = /^Title (.+)$/.exec(w), k = /^Type (Column|Pie)$/.exec(w), l = /^Data Labels (Value|Percentage|off)$/.exec(w), p = /^([\d.]+) cm (wide|high|from the left|from the top)$/.exec(w);
      var x = MORE && MORE.chartWord(o, w), n = x ? picWith(o, x) : d ? cutGrid(o, d[1], d[2] - 1, LETTERS.indexOf(d[2])) : k ? picWith(o, { chart: k[1].toLowerCase() }) : t ? picWith(o, { title: t[1] }) : l ? picWith(o, { lab: { Value: "value", Percentage: "percent", off: "" }[l[1]] }) :
        /^Legend (on|off)$/.test(w) ? picWith(o, { leg: /on$/.test(w) }) : p ? picWith(o, p[2] === "wide" ? { w: Number(p[1]) } : p[2] === "high" ? { h: Number(p[1]) } : p[2] === "from the left" ? { x: Number(p[1]) } : { y: Number(p[1]) }) : null;
      if (!n || typeof n === "string") { throw new Error("A chart change that is not understood: " + w + (n ? ". " + n : "")); }
      o = n;
    });
    return o;
  }
  function alignColumn(t, c, k) { return picWith(t, { al: t.al.slice(0, c) + k + t.al.slice(c + 1) }); }
  function drawJob(s, j) {   // a solution line about shapes, for slide s. j: {line, what, names, words}
    var l = s.pics, at = j.names.map(function (n) { var i = objAt(s, n); if (i < 0) { throw new Error("An object that is not there: " + j.line); } return i; }), m, d;
    if (j.what === "Words in") { return withPics(s, l.map(function (o, i) { return i === at[0] ? picWith(o, { text: j.words }) : o; })); }
    if (j.what === "Shape") { return withPics(s, l.map(function (o, i) { return i === at[0] ? setShape(o, j.words) : o; })); }
    if (/^(Fill in|Type in|Change)$/.test(j.what) && l[at[0]].chart) {
      return withPics(s, l.map(function (o, i) { return i !== at[0] ? o : j.what === "Type in" ? setGrid(o, j.cell[0], j.cell[1], j.words) : j.what === "Change" ? changeChart(o, j.words) : picWith(o, { data: j.words.split(" / ").map(function (row) { return row.split("|").map(function (x) { return x.trim().replace(/^\(empty\)$/, ""); }); }) }); }));
    }
    if (/^(Fill in|Type in|Change)$/.test(j.what)) {
      return withPics(s, l.map(function (o, i) { return i !== at[0] ? o : j.what === "Type in" ? setCell(o, j.cell[0], j.cell[1], j.words) : j.what === "Change" ? changeTable(o, j.words) : j.words.split(" / ").reduce(function (t, row, r) { return row.split("|").reduce(function (u, x, c) { return setCell(u, r, c, x.trim()); }, t); }, o); }));
    }
    if (j.what === "Move") { d = [0, 0]; j.words.split(", ").forEach(function (w) { m = /^([\d.]+) cm (left|right|up|down)$/.exec(w); d[/left|right/.test(m[2]) ? 0 : 1] = Number(m[1]) * (/left|up/.test(m[2]) ? -1 : 1); }); return withPics(s, moveObjs(l, at, d[0], d[1])); }
    if (/^Align/.test(j.what)) { return withPics(s, alignObjs(l, at, j.what.slice(6).toLowerCase())); }
    if (/^Distribute/.test(j.what)) { return withPics(s, spaceObjs(l, at, /V/.test(j.what))); }
    return withPics(s, j.what === "Group" ? groupObjs(l, at) : j.what === "Ungroup" ? ungroupObjs(l, at) : orderObjs(l, at, j.what === "Bring"));
  }

  function transFrom(j) {   // "Push, 1 second, From Left" -> {tr, du, to}
    var o = {}, m;
    if (j.words === "None") { return o; }
    j.words.split(", ").forEach(function (w, i) {
      if (!i) { o.tr = keyFor(TRANS, function (k) { return TRANS[k][0]; }, w); }
      else if ((m = /^([\d.]+) seconds?$/.exec(w))) { o.du = Number(m[1]); }
      else if ((m = /^From (Left|Right|Top|Bottom)$/.exec(w))) { o.to = m[1].toLowerCase(); }
      else { throw new Error("A solution line that is not understood: " + j.line); }
    });
    if (!o.tr) { throw new Error("No such transition: " + j.line); }
    return o;
  }
  function moveJob(s, j) {   // a solution line about an animation
    var b = { text: "body", right: "body2", title: "title", subtitle: "subtitle" }[j.who], who = b ? whoIs(s, b) : objAt(s, j.who) >= 0 ? { box: "", at: withMates(s.pics, [objAt(s, j.who)]) } : null, set = {}, m;
    if (!who) { throw new Error("Something that is not on the slide: " + j.line); }
    if (j.turn) { s = turned(s, who, j.turn); if (!s) { throw new Error("It cannot move: " + j.line); } return s; }
    if (j.words === "None") { return withAn(s, who, null); }
    j.words.split(", ").forEach(function (w, i) {
      if (!i) { set.k = keyFor(ANIMS, function (k) { return ANIMS[k][0]; }, w); }
      else if (w === "By Paragraph" || w === "All at Once") { set.by = w === "By Paragraph"; }
      else if ((m = /^From (Left|Right|Top|Bottom)$/.exec(w))) { set.to = m[1].toLowerCase(); }
      else { throw new Error("A solution line that is not understood: " + j.line); }
    });
    if (!set.k) { throw new Error("No such animation: " + j.line); }
    return withAn(s, who, set);
  }

  function parseSolution(lines, start) {   // -> {slides, at, shows, save: {name, folder} or null, ignored}
    var raw = [], at = 0, shows = [], save = null, jobs = [], skins = [], masters = [], ignored = [], pics = [], moves = [], extras = [], after = [], ends = [], did = {}, m;
    (Array.isArray(lines) ? lines : String(lines).split("\n")).forEach(function (l) {
      var cur = raw[raw.length - 1];
      if (/^Slide \d+$/.test(l)) { raw.push({}); }
      else if ((m = /^Layout: (.+)$/.exec(l)) && cur) { cur.lay = Object.keys(LAYOUTS).filter(function (k) { return LAYOUTS[k][0] === m[1]; })[0]; if (!cur.lay) { throw new Error("No such layout: " + m[1]); } }
      else if ((m = /^Text: ?(.*)$/.exec(l)) && cur) { cur.body = m[1]; }
      else if (l === "Right box:" && cur) { cur.right = true; }
      else if ((m = /^(Title|Subtitle): ?(.*)$/.exec(l)) && cur) { cur[m[1].toLowerCase()] = m[2]; }
      else if ((m = /^(-{1,3}) (.*)$/.exec(l)) && cur) { var side = cur.right ? "body2" : "body"; cur[side] = (cur[side] ? cur[side] + "\n" : "") + m[2]; cur.lv = cur.lv || { body: [], body2: [] }; cur.lv[side].push(m[1].length - 1); }
      else if ((m = /^\[Go to slide (\d+)\]$/.exec(l))) { at = Number(m[1]) - 1; }
      else if ((m = /^\[Run the slide show from slide (\d+)\]$/.exec(l))) { shows.push(Number(m[1])); at = raw.length - 1; }
      else if ((m = /^\[Save as PDF (.+) in (.+)\]$/.exec(l))) { did.pdf = { name: m[1], folder: m[2] }; }
      else if (l === "[Run the slide show in Presenter view from slide 1]" || l === "[Rehearse the whole talk]") { did[l.charAt(2) === "u" ? "pv" : "re"] = [1]; shows.push(1); at = raw.length - 1; }
      else if (l === "[Presenter view: black screen]") { did.bl = true; }
      else if ((m = /^\[Presenter view: go to slide (\d+)\]$/.exec(l))) { did.ju = (did.ju || []).concat([Number(m[1])]); }
      else if ((m = /^\[Print: (.+)\]$/.exec(l)) && keyFor(PRINTS, function (k) { return PRINTS[k][0]; }, m[1])) { did.pr = (did.pr || []).concat([keyFor(PRINTS, function (k) { return PRINTS[k][0]; }, m[1])]); }
      else if ((m = /^\[Save as (.+) in (.+)\]$/.exec(l))) { save = { name: m[1], folder: m[2] }; }
      else if ((m = /^\[Ignore (.+)\]$/.exec(l))) { ignored.push(m[1].toLowerCase()); }   // the words in "spell" have small letters
      else if ((m = /^\[(Theme|Fonts|Background of (?:slide \d+|all slides)|Reset slide \d+)(?:: (.+?)(?:, variant ([1-4]))?)?\]$/.exec(l))) { skins.push(m); }
      else if ((m = /^\[Format slide (\d+), (title|subtitle|text|right|everything)(?: lines? (\d+)(?:-(\d+))?)?(?: "(.+)")?: (.+)\]$/.exec(l))) { jobs.push(m); }
      else if ((m = /^\[(Insert) (.+?) on slide (\d+)(?:: (.+))?\]$/.exec(l) || /^\[(Delete) (.+) from slide (\d+)\]$/.exec(l) || /^\[(Picture|Alt text) (.+?), slide (\d+): (.+)\]$/.exec(l))) { pics.push(m); }
      else if ((m = /^\[(Words in|Shape|Move) (.+?), slide (\d+): (.+)\]$/.exec(l))) { pics.push({ line: l, what: m[1], names: [m[2]], slide: Number(m[3]), words: m[4] }); }
      else if ((m = /^\[(Fill in|Change) ((?:Table|Chart) \d+), slide (\d+): (.+)\]$/.exec(l))) { pics.push({ line: l, what: m[1], names: [m[2]], slide: Number(m[3]), words: m[4] }); }
      else if ((m = /^\[Type in ((?:Table|Chart) \d+), row (\d), column (\d), slide (\d+): (.+)\]$/.exec(l))) { pics.push({ line: l, what: "Type in", names: [m[1]], cell: [m[2] - 1, m[3] - 1], slide: Number(m[4]), words: m[5] }); }
      else if ((m = /^\[Transition of (?:slide (\d+)|all slides): (.+)\]$/.exec(l))) { moves.push({ line: l, slide: Number(m[1]) || 0, words: m[2] }); }
      else if ((m = /^\[Animate (.+?), slide (\d+): (.+)\]$/.exec(l))) { moves.push({ line: l, who: m[1], slide: Number(m[2]), words: m[3] }); }
      else if ((m = /^\[Move (Earlier|Later) (.+?), slide (\d+)\]$/.exec(l))) { moves.push({ line: l, who: m[2], slide: Number(m[3]), turn: m[1] === "Later" ? 1 : -1 }); }
      else if ((m = /^\[(Bring|Send) (.+) to the (?:front|back), slide (\d+)\]$/.exec(l))) { pics.push({ line: l, what: m[1], names: [m[2]], slide: Number(m[3]) }); }
      else if ((m = /^\[(Align (?:Left|Center|Right|Top|Middle|Bottom)|Distribute (?:Horizontally|Vertically)|Group|Ungroup), slide (\d+): (.+)\]$/.exec(l))) { pics.push({ line: l, what: m[1], names: m[3].split(" + "), slide: Number(m[2]) }); }
      else if ((m = /^\[(Notes) of slide (\d+): (.+)\]$/.exec(l) || /^\[(Slide numbers|Footer)(: .+?)(, not on the title slide)?\]$/.exec(l) || /^\[(Reading order) of slide (\d+): (.+)\]$/.exec(l))) { extras.push(m); }
      else if (MORE && MORE.isStep(l)) { return; }   // it only tells the learner what to do
      else if (MORE && (m = MORE.masterStep(l))) { masters.push(m); }
      else if (MORE && (m = MORE.slideStep(l))) { after.push(m); if (m.did) { ends.push(m.did); } }   // clips, hidden slides and links
      else if (MORE && (m = MORE.didStep(l))) { ends.push(m); }
      else if (l.trim()) { throw new Error("A solution line that is not understood: " + l); }
    });
    var used = {}, find = function (r, i) {   // the slide it was at the start: the one with the same title, or the one in the same place
      var hit = -1, at1 = function (k, q) { return !!start[k] && !!start[k].text.title && loose(start[k].text.title) === loose(q.title || ""); };   // at1: two slides can have the same title (Section 9), so its own place comes first
      if (!used[i] && at1(i, r)) { hit = i; }
      start.forEach(function (s, k) { if (hit < 0 && !used[k] && s.text.title && loose(s.text.title) === loose(r.title || "")) { hit = k; } });
      if (hit < 0 && start[i] && !used[i] && !isLocked(start[i], "title") && !raw.some(function (q, k) { return at1(i, q) && !at1(k, q); })) { hit = i; }
      if (hit >= 0) { used[hit] = true; }
      return hit;
    };
    var before = null, slides = raw.map(function (r, i) {
      var k = find(r, i), lay = r.lay || (k >= 0 ? start[k].lay : "subtitle" in r ? "title" : "content"), text = {};
      var old = k >= 0 ? withLayout(start[k], lay) : null, fmt = {};
      LAYOUTS[lay][1].forEach(function (b) {
        text[b] = r[b] || "";
        var had = old && old.fmt[b] ? old.text[b].split("\n") : [], lv = r.lv && r.lv[b] || [];
        fmt[b] = text[b].split("\n").map(function (t, n) { var x = had.indexOf(t) >= 0 ? old.fmt[b][had.indexOf(t)] : [0, ""]; return [x[0], x[1].replace(/ ?lv:\d/, "") + (lv[n] ? " lv:" + lv[n] : "")]; });
      });
      before = makeSlide(lay, text, old ? old.locks : [], k, k >= 0 ? start[k].id : 0, tidyFmt(lay, text, fmt, old && old.skin), old ? old.skin : before ? changeSkin(before.skin, { bg: "" }) : "", old ? old.pics : [], old ? old.mov : {}, old ? old.ex : {});   // a new slide has the theme of the slide before it
      return before;
    });
    skins.forEach(function (j) {
      var n = Number((/\d+$/.exec(j[1]) || [0])[0]), what = j[1].split(" ")[0], set = what === "Theme" ? { th: keyFor(THEMES, function (k) { return THEMES[k][0]; }, j[2]), v: Number(j[3]) || 1 } :
        what === "Fonts" ? { fo: keyFor(PAIRS, pairName, j[2]) } : what === "Background" ? { bg: j[2] === "the theme" ? "" : keyFor(BACKS, function (k) { return BACKS[k][0]; }, j[2]) } : null;
      if (n > slides.length || set && Object.keys(set).some(function (k) { return set[k] === undefined; })) { throw new Error("A solution line that is not understood: " + j[0]); }
      slides = slides.map(function (s, i) { return n && n !== i + 1 ? s : set ? withSkin(s, set) : resetSlide(s); });
    });
    masters.forEach(function (f) { slides = slides.map(function (s) { return withSkin(s, { ma: f(readSkin(s.skin).ma) }); }); });
    jobs.forEach(function (j) {
      var i = Number(j[1]) - 1, one = { text: "body", right: "body2" }[j[2]] || j[2];
      if (!slides[i] || one !== "everything" && !(one in slides[i].text)) { throw new Error("No such box: " + j[0]); }
      (one === "everything" ? boxesOf(slides[i]) : [one]).forEach(function (b) { slides[i] = setFormat(slides[i], b, { from: Number(j[3]) || 0, to: Number(j[4] || j[3]) || 0, words: j[5] }, j[6]); });
    });
    pics.forEach(function (j) {
      if (j.what) { if (!slides[j.slide - 1]) { throw new Error("No such slide: " + j.line); } slides[j.slide - 1] = drawJob(slides[j.slide - 1], j); return; }
      var kind = keyFor(SHAPES, function (k) { return SHAPES[k][0]; }, j[2]), old = slides[Number(j[3]) - 1];
      if (old && j[1] === "Insert" && kind) { old = insertShape(old, kind); slides[Number(j[3]) - 1] = withPics(old, old.pics.map(function (o, n) { return n === old.pics.length - 1 && j[4] ? picWith(o, { text: j[4] }) : o; })); return; }
      var size = j[2] === "Table" && /^(\d) columns?, (\d) rows?$/.exec(j[4] || "");
      if (old && j[1] === "Insert" && size) { slides[Number(j[3]) - 1] = insertTable(old, Number(size[1]), Number(size[2])); return; }
      var plot = /^(Column|Pie) Chart$/.exec(j[2]), plot2 = plot ? plot[1].toLowerCase() : keyFor(CHARTS, function (k) { return CHARTS[k] + " Chart"; }, j[2]);
      if (old && j[1] === "Insert" && plot2) { slides[Number(j[3]) - 1] = insertChart(old, plot2); return; }
      if (old && j[1] === "Alt text" && (MORE ? / \d+$/ : /^Chart \d+$/).test(j[2]) && objAt(old, j[2]) >= 0) { slides[Number(j[3]) - 1] = withPics(old, old.pics.map(function (o) { return objName(o) !== j[2] ? o : picWith(o, j[4] === "decorative" ? { alt: "", deco: true } : { alt: j[4], deco: false }); })); return; }
      if (old && j[1] === "Delete" && /\d$/.test(j[2]) && objAt(old, j[2]) >= 0) { slides[Number(j[3]) - 1] = withPics(old, tidyGroups(old.pics.filter(function (o) { return objName(o) !== j[2]; }))); return; }
      var i = Number(j[3]) - 1, name = picName(j[2]), s = slides[i], k = s ? s.pics.map(function (p) { return p.pic; }).indexOf(name) : -1;
      if (!s || !name || j[1] !== "Insert" && k < 0) { throw new Error("A picture that is not there: " + j[0]); }
      slides[i] = j[1] === "Insert" ? insertPic(s, name) : withPics(s, s.pics.map(function (p, n) { return n !== k ? p : j[1] === "Delete" ? null : j[1] === "Alt text" ? picWith(p, j[4] === "decorative" ? { alt: "", deco: true } : { alt: j[4], deco: false }) : setPicture(p, j[4], s); }).filter(Boolean));
    });
    moves.forEach(function (j) {
      if (j.slide > slides.length) { throw new Error("No such slide: " + j.line); }
      slides = slides.map(function (s, i) { return j.slide && j.slide !== i + 1 ? s : j.who ? moveJob(s, j) : withTrans(s, transFrom(j)); });
    });
    extras.forEach(function (j) {
      var i = Number(j[2]) - 1, v = j[2].slice(2);
      if (j[1] === "Slide numbers") { slides = footAll(slides, { nu: v === "on" }, !!j[3]); return; }
      if (j[1] === "Footer") { slides = footAll(slides, { ft: v === "none" ? "" : v }, !!j[3]); return; }
      if (!slides[i]) { throw new Error("No such slide: " + j[0]); }
      if (j[1] === "Notes") { slides[i] = withExtra(slides[i], { no: j[3].replace(/ \/ /g, "\n") }); return; }
      j[3].split(" + ").forEach(function (name) { var k = objAt(slides[i], name); if (k < 0) { throw new Error("Something that is not on the slide: " + j[0]); } slides[i] = withPics(slides[i], orderObjs(slides[i].pics, [k], true)); });
    });
    after.forEach(function (f) { slides = f(slides, start._ad); });
    ends.forEach(function (f) { Object.assign(did, f(slides, did, start._ad)); });
    ["pv", "re"].forEach(function (k) { if (did[k]) { did[k] = [[1, slides.length, slides.length]]; } });
    if (did.pdf) { did.pdf.text = deckText(slides); }
    return { slides: slides, at: at, save: save, ignored: ignored, did: readDid(did), shows: shows.map(function (f) { return [f, slides.length, slides.length]; }),
      lost: start.filter(function (s, k) { return s.locks.length && !slides.some(function (x) { return x.from === k && keepsLocks(s, x); }); }).length };
  }

  /* ---------- 4. Drawing a slide ---------- */

  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function lineClass(s, b, f) {   // the classes in css/styles.css for the format of a line
    var o = readLine(f), list = isList(s, b);
    return (list && o.none ? " ppt-plain" : list && o.lv ? " ppt-lv-" + o.lv : "") + (o.al ? " wd-al-" + o.al : "") + (o.ls !== 1 ? " ppt-ls-" + String(o.ls).replace(".", "-") : "");
  }
  function lookClass(l) { return l.split(" ").map(function (x) { return x.slice(0, 3) === "ln:" ? "wd-ln" : (x.slice(0, 2) === "s:" ? "ppt-" : "wd-") + x.replace(":", "-"); }).join(" "); }
  function linesHtml(s, b) {
    return s.text[b].split("\n").map(function (l, i) {
      var h = partsOf(s, b, i).map(function (p) { var t = escHtml(p.t).replace(/\u000b/g, "<br>"); return p.look ? '<span class="' + lookClass(p.look) + '"' + (MORE && MORE.lookLink(p.look) ? MORE.linkAttr(MORE.lookLink(p.look)) : "") + ">" + t + "</span>" : t; }).join("");
      return '<span class="ppt-line' + (l.trim() ? "" : " is-empty") + lineClass(s, b, ((s.fmt[b] || [])[i] || [])[1]) + '">' + (h || "<br>") + "</span>";
    }).join("");
  }
  var IMAGES = (function () { var x = DOC && DOC.querySelector('script[src*="powerpoint-course.js"]'); return x ? x.getAttribute("src").replace(/js\/powerpoint-course\.js.*$/, "images/") : ""; }());
  function picSrc(name) { return IMAGES + (MORE && MORE.clipFile(name) || (Object.keys(PICS).indexOf(name) < OLD_PICS ? "word-pics/" : "powerpoint-pics/") + name + ".svg"); }
  function spotStyle(p) { return "left:" + cm2(p.x / SW * 100) + "%;top:" + cm2(p.y / SH * 100) + "%;width:" + cm2(p.w / SW * 100) + "%;height:" + cm2(p.h / SH * 100) + "%"; }
  function insideStyle(p) { var f = wholePic(p); return "left:" + cm2((f.x - p.x) / p.w * 100) + "%;top:" + cm2((f.y - p.y) / p.h * 100) + "%;width:" + cm2(f.w / p.w * 100) + "%;height:" + cm2(f.h / p.h * 100) + "%"; }   // the whole picture inside the part you see
  function shapeInside(o) {   // the drawing and the words of a shape. ppt_shape_html() in generate.py is the same
    var r = SHAPES[o.shape][3], t = o.text.trim() !== "";
    if (isLine(o)) { return MORE.inside(o); }
    return (o.fill || o.line ? '<svg viewBox="0 0 ' + o.w + " " + o.h + '"' + (MORE ? MORE.said(o, t, SHAPES[o.shape][0]) : t ? ' aria-hidden="true"' : ' role="img" aria-label="' + SHAPES[o.shape][0] + '"') + '><path d="' + outlineOf(o.shape, o.w, o.h, o) + '" fill="' + (o.fill ? PAINTS[o.fill][1] : "none") + '" stroke="' + (o.line ? PAINTS[o.line][1] : "none") + '" stroke-width="' + cm2(o.wt * PT) + '" stroke-linejoin="round"/></svg>' : "") +
      '<span class="ppt-otext" style="' + insetStyle(r) + ";" + wordStyle(o) + '"><span>' + escHtml(o.text).replace(/\n/g, "<br>") + "</span></span>";
  }
  function insetStyle(r) { return "left:" + cm2(r[0] * 100) + "%;top:" + cm2(r[1] * 100) + "%;width:" + cm2((r[2] - r[0]) * 100) + "%;height:" + cm2((r[3] - r[1]) * 100) + "%"; }
  function wordStyle(o) { return "font-size:" + cm2(o.ts / 9.6) + "cqw;font-weight:" + (o.b ? 700 : 400) + ";color:" + (o.tc ? PAINTS[o.tc][1] : o.shape === "text" ? "inherit" : "#ffffff"); }
  function tableInside(o) {   // the cells of a table. ppt_table_html() in generate.py is the same
    return '<span class="ppt-tgrid ppt-ts-' + o.st + '" role="table" aria-label="' + escHtml(o.alt || objName(o)) + '" style="font-size:' + cm2(o.ts / 9.6) + 'cqw">' + rowHeights(o).map(function (h, r, all) {
      var head = o.hr && !r;
      return '<span role="row" class="ppt-tr' + (head ? " is-head" : (r - (o.hr ? 1 : 0)) % 2 ? "" : " is-band") + '" style="height:' + cm2(h / all.reduce(function (a, b) { return a + b; }, 0) * 100) + '%">' + o.table[r].map(function (t, c) {
        return '<span role="' + (head ? "columnheader" : "cell") + '" class="ppt-td is-' + o.al.charAt(c) + '"' + (MORE ? MORE.cellStyle(o, r, c) : "") + '>' + escHtml(t).replace(/\n/g, "<br>") + "</span>";
      }).join("") + "</span>";
    }).join("") + "</span>";
  }
  function picHtml(p) { return MORE ? MORE.linkedPic(plainPic(p), p) : plainPic(p); }
  function plainPic(p) { if (p.chart) { return '<span class="ppt-pic ppt-chart" style="' + spotStyle(p) + '">' + chartInside(p) + "</span>"; } if (p.table) { return '<span class="ppt-pic ppt-table" style="' + spotStyle(p) + '">' + tableInside(p) + "</span>"; } if (p.shape) { return '<span class="ppt-pic ppt-shape ppt-sh-' + p.shape + '" style="' + spotStyle(p) + '">' + shapeInside(p) + "</span>"; } return '<span class="ppt-pic' + (MORE ? MORE.clipClass(p) : "") + '" style="' + spotStyle(p) + '"><img src="' + picSrc(p.pic) + '" alt="' + escHtml(p.deco ? "" : p.alt || PICS[p.pic][0] + " (this picture has no alt text)") + '" style="' + insideStyle(p) + '"></span>'; }   // ppt_pic_html() in generate.py is the same
  function slideHtml(s, prompts, n) {   // the boxes of a slide. prompts: empty boxes say "Click to add title". In a slide show they do not. n: its number, for slides that show it
    return boxesOf(s).map(function (b) {
      var empty = s.text[b].trim() === "";
      return '<span class="ppt-box ppt-box-' + b + " ppt-in-" + placeOf(s, b) + (empty ? " is-empty" : "") + '">' + (empty ? prompts ? '<span class="ppt-prompt">' + PROMPTS[b] + "</span>" : "" : '<span class="ppt-text">' + linesHtml(s, b) + "</span>") + "</span>";
    }).join("") + s.pics.map(picHtml).join("") + footHtml(s, n) + (MORE && MORE.slideMark ? MORE.slideMark(s) : "");
  }
  function slideName(s, i) { return "Slide " + (i + 1) + (s.text.title.trim() ? ": " + short(s.text.title) : ", no title yet"); }

  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function button(cls, text, fn) { var b = elx("button", cls, text); b.type = "button"; b.addEventListener("click", fn); return b; }

  /* ---------- 5. The editor ---------- */

  var MAC = typeof navigator !== "undefined" && /Mac|iPhone|iPad/.test(navigator.platform || "");
  var line = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var ICON = {
    textbox: line("M3 5h18v14H3zM8 9h8M12 9v7"), shape: line("M3 3h10v10H3zM21 15.5a5.5 5.5 0 1 1-11 0a5.5 5.5 0 0 1 11 0z"), pane: line("M3 4h18v16H3zM14 4v16M16.5 8h2M16.5 12h2M16.5 16h2"),
    table: line("M3 5h18v14H3zM3 10h18M3 14.5h18M9 5v14M15 5v14"), chart: line("M4 4v16h17M8 20v-7M13 20V7M18 20v-10"),
    picture: line("M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 5M15.5 9.5h.01"),
    save: line("M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"), undo: line("M9 7L4 12l5 5M4 12h10a5 5 0 0 1 0 10h-2"), redo: line("M15 7l5 5-5 5M20 12H10a5 5 0 0 0 0 10h2"),
    add: line("M3 6h18v12H3zM12 9v6M9 12h6"), show: line("M3 4h18v12H3zM12 16v4M8 20h8M10 7.5l5 2.5-5 2.5z"), here: line("M3 4h18v12H3zM12 16v4M8 20h8M8 10h7M12 7l3 3-3 3"),
    speaker: line("M3 4h12v9H3zM17 4h4v4h-4zM17 11h4M17 14h4M3 17h18M3 20h12"), clock: line("M12 7v6l4 2M12 4a9 9 0 1 1-.01 0M10 1.5h4"), print: line("M7 8V3h10v5M7 17H4V8h16v9h-3M7 14h10v7H7z"), pdf: line("M6 3h9l4 4v14H6zM15 3v5h4M9 17v-5h1.5a1.5 1.5 0 0 1 0 3H9M13.5 12v5M13.5 12H16M13.5 14.5h2"),
    number: line("M3 5h18v14H3zM15 16h3M16.5 16v-4l-1.5 1"), foot: line("M3 5h18v14H3zM7 16h10"), access: line("M12 5.5h.01M5 9l7 1.5L19 9M12 10.5V14l-3 6M12 14l3 6"), reading: line("M4 5h1v5M4 14h2l-2 4h2M10 7h10M10 16h10"),
    layout: line("M3 4h18v16H3zM6 7h12M6 11h5v6H6zM13 11h5v6h-5z"), copy: line("M8 8h13v9H8zM5 14H3V5h13v2"), bin: line("M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5"),
    left: line("M4 6h16M4 10h10M4 14h16M4 18h10"), center: line("M4 6h16M7 10h10M4 14h16M7 18h10"), right: line("M4 6h16M10 10h10M4 14h16M10 18h10"), spacing: line("M11 6h9M11 12h9M11 18h9M6 5v14M3 8l3-3 3 3M3 16l3 3 3-3"),
    bullet: line("M10 6h10M10 12h10M10 18h10M4.5 6h1M4.5 12h1M4.5 18h1"), out: line("M11 6h9M11 12h9M11 18h9M8 9l-4 3 4 3"), in: line("M11 6h9M11 12h9M11 18h9M4 9l4 3-4 3"), spell: line("M4 14L8 4l4 10M5.5 10.5h5M12 18l3 3 6-8"),
    theme: line("M3 4h18v12H3zM3 8h18M7 20h10M12 16v4"), variant: line("M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"), fonts: line("M3 19l6-14 6 14M5.4 14h7.2M16 19v-7M21 19v-5a2.5 2.5 0 0 0-5 0"),
    back: line("M4 20h16M6 12l7-8 6 6-7 7H9zM10 7l6 6"), reset: line("M4 4v6h6M4.5 10a8 8 0 1 1-.5 4"),
    up: line("M12 20V5M6 11l6-6 6 6"), down: line("M12 4v15M6 13l6 6 6-6"), sorter: line("M3 5h7v5H3zM14 5h7v5h-7zM3 14h7v5H3zM14 14h7v5h-7z"), normal: line("M3 4h4v4H3zM3 10h4v4H3zM3 16h4v4H3zM10 4h11v16H10z")
  };
  var SMALL = 600, WIDE = 800;   // widths of the lesson box: under SMALL, text is typed in a box under the slide. From WIDE, the thumbnails are beside the slide

  /* Builds one presentation in mount. o: { deck, edits (saved work), task, onChange(code), noHelp }. */
  function buildDeck(mount, o) {
    var cfg = o.deck || {}, start = startSlides(cfg), first = startSaved(cfg), at0 = startAt(cfg, start);
    var st = { slides: start, at: at0, saved: first, shows: [], ignored: [], did: {} }, undo = [], redo = [], last = null;   // last: the last typing, so that a word is one step for Undo
    var has = function (t) { return cfg.tools === "all" || (cfg.tools || ["new", "show"]).indexOf(t) >= 0; };
    var hasText = function (t) { return Array.isArray(cfg.tools) && (cfg.tools.indexOf(t) >= 0 || cfg.tools.indexOf("text") >= 0); };   // "all" is every slide tool. The text tools are asked for by name
    var hasTool = function (t) { return Array.isArray(cfg.tools) && (cfg.tools.indexOf(t) >= 0 || t !== "reset" && cfg.tools.indexOf("design") >= 0); };   // Section 4: asked for by name too
    var PIC_SET = ["pic", "size", "place", "crop", "alt"], DRAW_SET = ["textbox", "shape", "fill", "outline", "look", "order", "lineup", "group", "pane", "size", "place"], TABLE_SET = ["table", "rows", "talign", "tsize", "tstyle", "cells"], CHART_SET = ["chart", "cdata", "ctype", "celems"];
    var hasPic = function (t) { return Array.isArray(cfg.tools) && (cfg.tools.indexOf(t) >= 0 || cfg.tools.indexOf("picture") >= 0 && PIC_SET.indexOf(t) >= 0 || cfg.tools.indexOf("draw") >= 0 && DRAW_SET.indexOf(t) >= 0 || cfg.tools.indexOf("tables") >= 0 && TABLE_SET.indexOf(t) >= 0 || cfg.tools.indexOf("charts") >= 0 && CHART_SET.indexOf(t) >= 0); }, MORE_SET = MORE ? MORE.TOOLS : [], P;   // Sections 5 to 7. P: the tools for pictures, shapes, tables and charts
    var TRANS_SET = ["trans", "topt", "tdur", "tall"], ANIM_SET = ["anim", "aopt", "aorder"];
    var hasMove = function (t) { return Array.isArray(cfg.tools) && (cfg.tools.indexOf(t) >= 0 || cfg.tools.indexOf("transitions") >= 0 && TRANS_SET.indexOf(t) >= 0 || cfg.tools.indexOf("animations") >= 0 && ANIM_SET.indexOf(t) >= 0); }, M;   // Section 8. M: the tools for transitions and animations
    var hasEnd = function (t) { return Array.isArray(cfg.tools) && cfg.tools.indexOf(t) >= 0; }, E;   // Section 9. E: the Notes pane, the Header & Footer box, the Reading Order pane and the checker
    var transOn = TRANS_SET.some(hasMove) || MORE && hasEnd("ttime"), animOn = ANIM_SET.some(hasMove);
    var textTools = ["font", "biu", "colour", "align", "line", "list"].filter(hasText), words = {};   // words: the spellings that are marked now
    var rich = textTools.length > 0 || !!(cfg.ad && cfg.ad.dgi) || !!cfg.spell || !!cfg.files || !!cfg.master || Array.isArray(cfg.tools) && cfg.tools.indexOf("link") >= 0 || Array.isArray(cfg.tools) && cfg.tools.indexOf("master") >= 0 || start.concat((cfg.history || []).reduce(function (l, h) { return l.concat(h.map(readSlide)); }, [])).some(function (s) { return Object.keys(s.fmt).length; });   // false: words only, as in Sections 1 and 2
    var cur = null, T = {}, menuOpen = "", pressing = false;   // cur: the box that had the cursor last. T: the text buttons. menuOpen: the text menu that is open. pressing: a text button is at work
    var sorting = false, drag = null, menu = null;   // sorting: Slide Sorter is open. drag: the thumbnail that the mouse is moving. menu: the right-click menu
    var editors = {}, small = null, open = "", putting = false;   // open: the box that is in the typing box (small screens). putting: text goes into a box from here, not from the learner

    var root = elx("div", "wd ppt" + (o.task ? " ppt--task" : "")), app = elx("div", "wd-app ppt-app");
    var titleBar = elx("div", "wd-title"), fileName = elx("span", "wd-file"), saveState = elx("span", "wd-savestate");
    titleBar.appendChild(fileName);
    titleBar.appendChild(saveState);
    var ribbon = elx("div", "wd-ribbon");
    ribbon.setAttribute("role", "group");
    ribbon.setAttribute("aria-label", "Presentation buttons");
    function ribbonButton(cls, label, icon, title, fn) {
      var b = button("wd-rb " + cls, null, fn);
      b.innerHTML = (icon || "") + "<span>" + label + "</span>";
      b.title = title;
      b.setAttribute("aria-label", title);
      b.addEventListener("mousedown", function (e) { e.preventDefault(); });   // the cursor stays in its box (and a phone's keyboard stays open)
      ribbon.appendChild(b);
      return b;
    }
    if (cfg.save) {
      ribbonButton("ppt-rb-save", "Save", ICON.save, "Save (Ctrl + S)", doSave);
      ribbonButton("ppt-rb-saveas", "Save As", "", "Save As: choose a new name or folder", openSave);
    }
    var undoBtn = ribbonButton("ppt-rb-undo", "Undo", ICON.undo, "Undo (Ctrl + Z)", function () { step(undo, redo, "undo"); });
    var redoBtn = ribbonButton("ppt-rb-redo", "Redo", ICON.redo, "Redo (Ctrl + Y)", function () { step(redo, undo, "redo"); });
    var MV = MORE && Array.isArray(cfg.tools) && cfg.tools.indexOf("master") >= 0 ? MORE.masterView({ elx: elx, button: button, sizes: SIZES, backs: BACKS, hex: function (c) { return W.formatOf("c:" + c); }, app: app, slide: here0, html: slideHtml, cls: skinClass, now: function () { return readSkin(here().skin).ma; }, set: function (ma, words) { setSlides(st.slides.map(function (s) { return withSkin(s, { ma: ma }); }), st.at); say(words); }, open: function () { settle(); closeGallery(); closeText(); draw(); }, close: function () { onShow = ""; draw(); toSlide(); say("Normal view. Every slide follows the master now."); }, say: say, logo: cfg.logo || "lighthouse", foot: function () { return footForNew(st.slides).ft; }, has: function (t) { return cfg.tools.indexOf(t) >= 0; } }) : null;
    if (MV) { ribbonButton("ppt-rb-master", "Slide Master", "", "Slide Master view", function () { MV.toggle(); }).setAttribute("aria-pressed", "false"); }
    if (has("new")) { ribbonButton("ppt-rb-new", "New Slide", ICON.add, "New Slide (Ctrl + M)", function () { addSlide(); }); }
    if (has("new") && has("layout")) { ribbonButton("ppt-rb-newas wd-rb-up wd-rb-menu", "", "", "New Slide: choose a layout", function () { openGallery("new"); }).setAttribute("aria-expanded", "false"); }
    if (has("layout")) { ribbonButton("ppt-rb-layout wd-rb-menu", "Layout", ICON.layout, "Layout: change the layout of this slide", function () { openGallery("layout"); }).setAttribute("aria-expanded", "false"); }
    if (hasPic("table")) { ribbonButton("ppt-rb-table wd-rb-menu", "Table", ICON.table, "Insert Table: choose how many columns and rows", function (e) { P.tableBox(e); }).setAttribute("aria-expanded", "false"); }
    if (hasPic("chart")) { ribbonButton("ppt-rb-chart wd-rb-menu", "Chart", ICON.chart, MORE ? "Insert Chart: choose the kind of chart" : "Insert Chart: choose a column chart or a pie chart", function () { P.charts(); }).setAttribute("aria-expanded", "false"); }
    if (hasPic("pic")) { ribbonButton("ppt-rb-pic wd-rb-menu", "Pictures", ICON.picture, "Insert Pictures: choose a picture", function () { P.choose(); }).setAttribute("aria-expanded", "false"); }
    if (MORE && hasPic("video")) { ribbonButton("ppt-rb-video wd-rb-menu", "Video", "", "Insert Video: This Device", function () { P.choose("video"); }).setAttribute("aria-expanded", "false"); }
    if (MORE && hasPic("audio")) { ribbonButton("ppt-rb-audio wd-rb-menu", "Audio", "", "Insert Audio: Audio on My PC", function () { P.choose("audio"); }).setAttribute("aria-expanded", "false"); }
    if (MORE && hasPic("link")) {
      ribbonButton("ppt-rb-link wd-rb-menu", "Link", "", "Insert Link (Ctrl + K): link the selected words or object", function () { openLink(); }).setAttribute("aria-expanded", "false");
      ribbonButton("ppt-rb-unlink", "Remove Link", "", "Remove Link: take the link away. The words stay", unlink);
    }
    if (MORE && hasPic("action")) { ribbonButton("ppt-rb-action wd-rb-menu", "Action", "", "Insert Action: Action Settings for the selected words or object", function () { openLink(true); }).setAttribute("aria-expanded", "false"); }
    if (hasPic("textbox")) { ribbonButton("ppt-rb-textbox", "Text Box", ICON.textbox, "Insert Text Box", function () { P.insert("text"); }); }
    if (hasPic("shape")) { ribbonButton("ppt-rb-shape wd-rb-menu", "Shapes", ICON.shape, "Insert Shapes: choose a shape", function () { P.shapes(); }).setAttribute("aria-expanded", "false"); }
    if (MORE && hasPic("symbol")) { ribbonButton("ppt-rb-symbol wd-rb-menu", "Symbol", "", "Insert Symbol: choose a sign such as \u00a9 or \u00b0", function () { openSymbol(); }).setAttribute("aria-expanded", "false"); }
    if (hasPic("pane")) { ribbonButton("ppt-rb-pane", "Selection Pane", ICON.pane, "Selection Pane (Alt + F10)", function () { P.togglePane(); }).setAttribute("aria-pressed", "false"); }
    if (hasEnd("footer")) {
      ribbonButton("ppt-rb-number wd-rb-menu", "Slide Number", ICON.number, "Insert Slide Number: opens the Header & Footer box", function () { E.foot("ppt-rb-number"); }).setAttribute("aria-expanded", "false");
      ribbonButton("ppt-rb-foot wd-rb-menu", "Header &amp; Footer", ICON.foot, "Insert Header & Footer", function () { E.foot("ppt-rb-foot"); }).setAttribute("aria-expanded", "false");
    }
    if (hasEnd("access")) { ribbonButton("ppt-rb-access", "Check Accessibility", ICON.access, "Check Accessibility: find things that make slides hard for some people to use", function () { E.toggle("access"); }).setAttribute("aria-pressed", "false"); }
    if (hasEnd("reading")) { ribbonButton("ppt-rb-reading", "Reading Order", ICON.reading, "Reading Order pane: the order in which a screen reader reads this slide", function () { E.toggle("reading"); }).setAttribute("aria-pressed", "false"); }
    if (has("show")) {
      ribbonButton("ppt-rb-show", "From Beginning", ICON.show, "Slide show, From Beginning (F5)", function () { runShow(0); });
      ribbonButton("ppt-rb-here", "From Current Slide", ICON.here, "Slide show, From Current Slide (Shift + F5)", function () { runShow(st.at); });
    }
    if (hasEnd("presenter")) { ribbonButton("ppt-rb-pv", "Presenter View", ICON.speaker, "Slide show in Presenter view, from the beginning (Alt + F5)", function () { runShow(0, "presenter"); }); }
    if (hasEnd("rehearse")) { ribbonButton("ppt-rb-rehearse", "Rehearse Timings", ICON.clock, "Rehearse Timings: practise the talk with a timer", function () { runShow(0, "rehearse"); }); }
    if (MORE && hasEnd("setup")) { ribbonButton("ppt-rb-setup wd-rb-menu", "Set Up Slide Show", "", "Set Up Slide Show: choose how the show runs", function () { openSetup(); }).setAttribute("aria-expanded", "false"); }
    if (hasEnd("print")) { ribbonButton("ppt-rb-print", "Print", ICON.print, "Print: choose a layout and look at the pages (Ctrl + P)", function () { E.toggle("print"); }).setAttribute("aria-pressed", "false"); }
    if (hasEnd("pdf")) { ribbonButton("ppt-rb-pdf", "Create PDF", ICON.pdf, "Create a PDF of the slides", function () { openSave(true); }); }
    // js/powerpoint-advanced.js: more boxes with settings
    if (MORE && MORE.advanced) {
      MORE.advanced({ elx: elx, button: button, ribbonButton: ribbonButton, cfg: cfg, root: root, st: function () { return st; }, full: function () { return Object.assign({ adv: cfg.ad }, st); }, here: function () { return here(); }, at: function () { return P && P.at(); }, leave: function () { P.leave(); }, get box() { return textBox; }, openBox: openBox, closeText: closeText, say: say,
        did: did, redraw: function () { onShow = ""; draw(); }, setSlides: function (l) { setSlides(l, Math.min(st.at, l.length - 1)); }, goTo: function (i) { goTo(i, false); }, after: function (f) { f(); }, phone: function () { return small; }, runShow: runShow });
    }
    // The slide row: buttons for what a right-click or dragging does, for phones, tablets and keyboards. Then the two views
    var topRow = ribbon, slideRow = elx("div", "wd-ribbon ppt-sliderow"), upBtn, downBtn, delBtn, normalBtn, sorterBtn;
    slideRow.setAttribute("role", "group");
    slideRow.setAttribute("aria-label", "Buttons for the slide that is open");
    ribbon = slideRow;
    if (has("move")) {
      upBtn = ribbonButton("ppt-rb-up", "Move up", ICON.up, "Move this slide up (Ctrl + Up arrow)", function () { moveBy(-1); });
      downBtn = ribbonButton("ppt-rb-down", "Move down", ICON.down, "Move this slide down (Ctrl + Down arrow)", function () { moveBy(1); });
    }
    if (has("duplicate")) { ribbonButton("ppt-rb-copy", "Duplicate", ICON.copy, "Duplicate this slide", duplicate); }
    if (has("delete")) { delBtn = ribbonButton("ppt-rb-del", "Delete", ICON.bin, "Delete this slide", remove); }
    var hideBtn = MORE && hasEnd("hide") ? ribbonButton("ppt-rb-hide", "Hide Slide", "", "Hide this slide in the slide show", hideSlide) : null;
    if (hasTool("reset")) { ribbonButton("ppt-rb-reset", "Reset", ICON.reset, "Reset: give the boxes on this slide their usual look", reset); }
    if (has("sorter")) {
      normalBtn = ribbonButton("ppt-rb-normal", "Normal", ICON.normal, "Normal view: one big slide", function () { setView(false); });
      sorterBtn = ribbonButton("ppt-rb-sorter", "Slide Sorter", ICON.sorter, "Slide Sorter view: all the slides at once", function () { setView(true); });
    }
    var textRow = elx("div", "wd-ribbon ppt-textrow");
    textRow.setAttribute("role", "group");
    textRow.setAttribute("aria-label", "Text buttons");
    ribbon = textRow;
    textButtons();
    var designRow = elx("div", "wd-ribbon ppt-designrow");
    designRow.setAttribute("role", "group");
    designRow.setAttribute("aria-label", "Design buttons");
    ribbon = designRow;
    [["theme", "Themes", "Themes: choose a look for all the slides"], ["variant", "Variants", "Variants: other colours of this theme"], ["fonts", "Fonts", "Theme fonts: other fonts for all the slides"], ["back", "Format Background", "Format Background: a colour behind the text"]].forEach(function (x) {
      if (hasTool(x[0])) { ribbonButton("ppt-rb-" + x[0] + " ppt-rb-design wd-rb-menu", x[1], ICON[x[0]], x[2], function () { openDesign(x[0]); }).setAttribute("aria-expanded", "false"); }
    });
    var picRow = elx("div", "ppt-picrow"), transRow = elx("div", "wd-ribbon wd-picbar ppt-moverow"), animRow = elx("div", "wd-ribbon wd-picbar ppt-moverow");
    ribbon = topRow;
    var saveBox = elx("div", "wd-savebox"), gallery = elx("div", "ppt-gallery"), textBox = elx("div", "wd-savebox wd-toolbox ppt-textbox");   // textBox: the choices of a text menu, or a spelling suggestion
    saveBox.hidden = gallery.hidden = textBox.hidden = true;
    var work = elx("div", "ppt-work"), thumbs = elx("div", "ppt-thumbs"), desk = elx("div", "ppt-desk"), slideEl = elx("div", "ppt-slide is-live");
    thumbs.setAttribute("role", "group");
    thumbs.setAttribute("aria-label", "Thumbnails");
    slideEl.setAttribute("role", "group");
    slideEl.tabIndex = -1;
    desk.appendChild(slideEl);
    var panel = elx("div", "ppt-panel");   // small screens: the typing box under the slide
    desk.appendChild(panel);
    var notesBox = elx("div", "ppt-notes"), cpane = elx("div", "ppt-pane ppt-cpane"), rpane = elx("div", "ppt-pane ppt-rpane"), ppane = elx("div", "ppt-pane ppt-ppane");   // Section 9: the Notes pane, the checker, the Reading Order pane and the print preview
    cpane.hidden = rpane.hidden = ppane.hidden = true;
    if (hasEnd("notes")) { desk.appendChild(notesBox); }
    var pane = elx("div", "ppt-pane");   // the Selection Pane (Section 6)
    pane.hidden = true;
    desk.appendChild(pane);
    var sheet = elx("div", "ppt-sheet");   // the grid with the numbers of a chart (Section 7)
    sheet.hidden = true;
    desk.appendChild(sheet);
    var apane = elx("div", "ppt-pane ppt-apane"), nums = elx("div", "ppt-nums");   // the Animation Pane and the animation numbers (Section 8)
    apane.hidden = true;
    nums.setAttribute("aria-hidden", "true");
    desk.appendChild(apane);
    if (animOn) { desk.appendChild(nums); }
    desk.appendChild(cpane);
    desk.appendChild(rpane);
    desk.appendChild(ppane);
    work.appendChild(thumbs);
    work.appendChild(desk);
    if (MV) { work.appendChild(MV.el); }
    var bar = elx("div", "wd-statusbar"), where = elx("span"), full = elx("span", "ppt-toomuch");
    bar.appendChild(where);
    bar.appendChild(full);
    [titleBar, ribbon].concat(slideRow.children.length ? [slideRow] : [], textRow.children.length ? [textRow] : [], designRow.children.length ? [designRow] : [], PIC_SET.concat(DRAW_SET, TABLE_SET, CHART_SET, MORE_SET).some(hasPic) ? [picRow] : [], transOn ? [transRow] : [], animOn ? [animRow] : [], [gallery, textBox, saveBox, work, bar]).forEach(function (x) { app.appendChild(x); });
    root.appendChild(app);
    if (!o.noHelp) { root.appendChild(elx("p", "wd-keynote")); }
    var status = elx("p", "pc-status wd-status"), tools = elx("div", "pc-toolbar wd-tools");
    status.setAttribute("role", "status");
    root.appendChild(tools);
    root.appendChild(status);
    mount.appendChild(root);
    function did(set) { st.did = readDid(Object.assign({}, st.did, set)); tell(); }   // Section 9: see readDid()
    function say(t, bad) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!bad); }

    function here0(lay, text, fmt, ma) { return makeSlide(lay, text, [], -1, 1, fmt, changeSkin(here().skin, { bg: "", ma: ma })); }   // a sample slide for Slide Master view
    function here() { return st.slides[st.at]; }
    function keyOf(s, box) { return s.id + " " + box; }
    function tell() { if (o.onChange) { o.onChange(writeEdits(st, start, first, at0)); } }

    P = pictureTools();
    M = moveTools();
    E = endTools();

    // --- The text boxes. Each one is made the first time it is needed and then kept, so its cursor and keyboard are not disturbed
    function editorFor(s, box) {
      var k = keyOf(s, box), e = editors[k];
      if (e) { return e; }
      e = editors[k] = { id: s.id, box: box, holder: elx("div", "ppt-ed ppt-ed-" + box) };
      e.pg = W.buildPage(e.holder, { noHelp: true, doc: rich ? { paras: toPage(s, box), tools: pageTools(s, box), spell: cfg.spell ? words : null } : { paras: s.text[box].split("\n") }, onChange: function () { if (!putting) { typed(e); } } });
      e.page = e.holder.querySelector(".wd-page");
      e.root = e.holder.querySelector(".wd-status");
      e.page.addEventListener("focus", function () { cur = { id: s.id, box: box }; P.leave(); soon(showText); if (e.holder.parentNode) { e.holder.parentNode.classList.add("is-on"); } });
      e.page.addEventListener("blur", function () { if (e.holder.parentNode) { e.holder.parentNode.classList.remove("is-on"); } });
      return e;
    }
    function named(s, b) {   // the name of a box, and whether its lines are points, depend on the layout
      var e = editorFor(s, b);
      e.page.setAttribute("aria-label", boxName(s, b) + " box. " + PROMPTS[b] + ".");
      e.holder.classList.toggle("is-plain", b === "body" && s.lay === "section");
      e.holder.classList.toggle("is-rich", rich);
      return e;
    }
    function textIn(e) { return W.textOf(e.pg.paras()); }
    function fmtIn(e, s) { return rich ? fromPage(e.pg.paras(), s, e.box) : null; }
    function fill(e, s, force) {   // the data goes into its box, if it is different there
      if (!force && textIn(e) === s.text[e.box] && JSON.stringify(fmtIn(e, s)) === JSON.stringify(s.fmt[e.box] || null)) { return; }
      putting = true;
      e.pg.setEdits(JSON.stringify({ p: rich ? toPage(s, e.box).map(function (p) { return [p.t, 0, p.m, p.f]; }) : s.text[e.box].split("\n") }));
      putting = false;
    }
    function setCaret(e, pos, to) {   // to: the other end of a selection
      var a = spot(e, pos), b = to === undefined ? a : spot(e, to);
      if (a && b) { window.getSelection().setBaseAndExtent(a[0], a[1], b[0], b[1]); }
    }
    function spot(e, pos) {   // a position in the text -> a place in the page's HTML
      var before = textIn(e).slice(0, pos), i = before.split("\n").length - 1, left = pos - (before.lastIndexOf("\n") + 1), p = e.page.childNodes[i];
      if (!p) { return null; }
      var walk = DOC.createTreeWalker(p, 4), n, node = p, off = 0;
      while ((n = walk.nextNode())) { node = n; off = Math.min(left, n.data.length); if (left <= n.data.length) { break; } left -= n.data.length; }
      return [node, off];
    }
    function toSlide() { (sorting ? thumbs.children[st.at] : slideEl).focus({ preventScroll: true }); }   // the next key comes to the slide, or to its picture in Slide Sorter
    function enter(box, pos) {   // the cursor goes into a box of the slide that is open
      var s = here(), e;
      if (sorting) { toSlide(); return; }
      if (!box || isLocked(s, box)) { slideEl.focus({ preventScroll: true }); return; }
      if (small) { openPanel(box); }
      e = editorFor(s, box);
      e.page.focus({ preventScroll: true });
      setCaret(e, pos === undefined ? s.text[box].length : pos);
    }

    // --- Changes. Every change makes new slides and keeps the old ones for Undo
    function keepOld() { undo.push(st.slides); if (undo.length > UNDO_MAX) { undo.shift(); } redo = []; }
    function typed(e) {
      var i = st.slides.map(function (s) { return s.id; }).indexOf(e.id), now = textIn(e);
      if (i < 0) { return; }
      var old = st.slides[i].text[e.box], rows = fmtIn(e, st.slides[i]);
      if (old === undefined) { return; }
      if (old === now) {   // only the formats changed: one step for Undo
        if (JSON.stringify(rows) !== JSON.stringify(st.slides[i].fmt[e.box] || null)) { keepOld(); last = null; put(rows); if (!pressing) { soon(function () { echo(e); }); } }
        return;
      }
      // Undo takes back one word at a time, or one run of Backspace or Delete, as in Word Basic
      function put(f) { st.slides = st.slides.map(function (s, k) { return k === i ? withText(s, e.box, now, f) : s; }); changed(); }
      var d = diff(old, now), bit = now.slice(d.a, d.y), kind = bit === "\n" ? "" : d.x === d.a ? "type" : bit ? "fix" : "cut";
      var goesOn = last && last.key === keyOf(e, e.box) && !redo.length && undo.length && (
        kind === "type" ? last.kind === "type" && d.a === last.end && !(/\S/.test(bit) && /[\s\u000b]$/.test(old.slice(0, d.a))) :
          kind === "fix" ? last.kind === "type" && d.x === last.end :   // a phone keyboard corrects the word it is writing
            kind === "cut" ? last.kind === "cut" && (d.x === last.end || d.a === last.end) : false);
      if (!goesOn) { keepOld(); }
      last = kind ? { key: keyOf(e, e.box), kind: kind === "fix" ? "type" : kind, end: d.y } : null;
      put(rows);
    }
    function changed() {
      if (st.saved && isCloud(st.saved.folder)) { st.saved = { name: st.saved.name, folder: st.saved.folder, text: deckText(st.slides) }; }   // AutoSave
      if (status.classList.contains("ce-bad")) { say(""); }
      draw();
      tell();
    }
    function setSlides(list, at) {   // a change to the slides themselves: new, copied, moved, deleted, another layout
      settle();
      if (MORE) { list = MORE.relink(st.slides, list); }
      keepOld();
      last = null;
      open = "";
      closeGallery();
      closeText();
      st.slides = list;
      st.at = at;
      changed();
    }
    function insert(s) { settle(); var l = st.slides.slice(); l.splice(st.at + 1, 0, s()); setSlides(l, st.at + 1); }
    function addSlide(lay) {
      insert(function () { return newSlide(here(), lay, footForNew(st.slides)); });
      if (sorting || !small) { enter("title"); }
      say("Slide " + (st.at + 1) + " is new. " + (small ? "Tap a box on it to type." : "Type its title, or click another box."));
    }
    function duplicate() {
      insert(function () { var s = here(), t = {}; boxesOf(s).forEach(function (b) { t[b] = s.text[b]; }); return makeSlide(s.lay, t, [], -1, 0, s.fmt, s.skin, s.pics, s.mov, s.ex); });
      toMoved(true);
      say("Slide " + (st.at + 1) + " is a copy of slide " + st.at + ".");
    }
    function remove() {
      settle();
      var i = st.at;
      if (here().locks.length) { say("Slide " + (i + 1) + " is part of the question, so you cannot delete it.", true); return; }
      if (st.slides.length === 1) { say("This is the only slide, so it stays here.", true); return; }
      setSlides(st.slides.filter(function (s, k) { return k !== i; }), Math.min(i, st.slides.length - 2));
      toMoved(true);
      say("Slide " + (i + 1) + " is deleted. Undo brings it back.");
    }
    function hideSlide() {   // Hide Slide and Unhide Slide (js/powerpoint-igcse.js, part 5)
      settle();
      var i = st.at, off = !here().ex.hd;
      setSlides(st.slides.map(function (s, k) { return k === i ? withExtra(s, { hd: off }) : s; }), i);
      toMoved(true);
      say("Slide " + (i + 1) + (off ? " is hidden. It stays in the file, but the slide show skips it." : " is not hidden any more."));
    }
    function moveTo(i, to) {
      settle();
      to = Math.max(0, Math.min(to, st.slides.length - 1));
      if (i === to) { say(i ? "It is already the last slide." : "It is already the first slide."); return; }
      setSlides(moved(st.slides, i, to), to);
      say("Slide " + (i + 1) + " is now slide " + (to + 1) + ".");
    }
    function moveBy(d) { moveTo(st.at, st.at + d); }
    function setLayout(lay) {
      settle();
      var i = st.at, now = withLayout(here(), lay), extra = boxesOf(now).length - LAYOUTS[lay][1].length;
      if (now.lay === here().lay) { closeGallery(); toSlide(); say("The slide already has the layout " + LAYOUTS[lay][0] + "."); return; }
      setSlides(st.slides.map(function (s, k) { return k === i ? now : s; }), i);
      toSlide();
      say("The layout is now " + LAYOUTS[lay][0] + "." + (extra ? " This layout has fewer boxes, so a box with words stayed on the slide." : ""));
    }
    function reset() {   // Home > Reset
      settle();
      var i = st.at, now = resetSlide(here());
      if (sameSlide(now, here())) { toSlide(); say("This slide has its usual look already."); return; }
      setSlides(st.slides.map(function (s, k) { return k === i ? now : s; }), i);
      toSlide();
      say("Slide " + (i + 1) + (readSkin(now.skin).ma ? " follows the slide master again." : " has the look of its theme again."));
    }
    function setView(on) {   // Slide Sorter or Normal view
      if (on === sorting) { return; }
      settle();
      sorting = on;
      open = "";
      onShow = "";
      closeGallery();
      draw();
      toSlide();
      say(on ? "Slide Sorter shows all your slides. " + (small ? "Double-tap" : "Double-click") + " one to open it in Normal view." : "Normal view.");
    }

    // --- The text buttons (Section 3). The box that has the cursor is a Word page with these tools, so a button here presses the same one there: selecting,
    // typing with Bold switched on and phone keyboards work as in Word Basic. Then typed() puts the new formats on the slide
    function soon(fn) { setTimeout(fn, 0); }
    function pageTools(s, b) { return textTools.concat(textTools.length ? ["select"] : [], hasText("colour") ? ["white"] : [], hasText("list") && isList(s, b) ? ["indent"] : []).filter(function (t) { return t !== "list" || isList(s, b); }); }
    function boxNow() {   // the box that a text button works on, or null
      var s = here(), b = small ? open : cur && cur.id === s.id ? cur.box : "";
      return b && !sorting && boxesOf(s).indexOf(b) >= 0 && !isLocked(s, b) ? editorFor(s, b) : null;
    }
    function boxFirst() {
      var e = boxNow();
      if (!e) { say(small ? "Tap a box on the slide first. Then select the words in the typing box." : "Click a box on the slide first, then select the words you want to change.", true); }
      return e;
    }
    function inside(e, cls) { return e.holder.querySelector(".wd-ribbon ." + cls); }
    function isPressed(e, cls) { var b = inside(e, cls); return !!b && b.getAttribute("aria-pressed") === "true"; }
    function lineOf(e) {   // the line the cursor is in, or the first one that is selected
      var g = window.getSelection(), at = g.rangeCount && e.page.contains(g.anchorNode) ? g.getRangeAt(0).startContainer : null, i = 0;
      while (at && at.parentNode !== e.page && at !== e.page) { at = at.parentNode; }
      if (at && at !== e.page) { i = Array.prototype.indexOf.call(e.page.childNodes, at); e.line = i; }
      return Math.min(at ? i : e.line || 0, e.page.childNodes.length - 1);
    }
    function levelNow(e) { return readLine(((here().fmt[e.box] || [])[lineOf(e)] || [])[1]).lv; }
    function sizeNow(e) {   // 0 when the selected words have more than one size
      var t = inside(e, "wd-rb-size").textContent.trim(), k = STAND_IN.indexOf(Number(t));
      return !t ? 0 : k < 0 ? sizeOf(here(), e.box, levelNow(e)) : SIZES[k];
    }
    function echo(e, words) {   // what the box says about the change. It speaks of Word's sizes and lists
      var note = e.root.textContent;
      if (!note && !words) { return; }
      say(words || note.replace(/(\d+)( pt)/, function (m, n, pt) { var k = STAND_IN.indexOf(Number(n)); return (k < 0 ? n : SIZES[k]) + pt; }), e.root.classList.contains("ce-bad"));
      showText();
    }
    function press(cls, words) {   // presses a button of the box. words(e): what to say
      var e = boxFirst();
      if (!e) { return; }
      closeText();
      e.pg.finish();
      pressing = true;
      inside(e, cls).click();
      pressing = false;
      echo(e, words && words(e));
    }
    function choose(cls, label) {   // chooses from a menu of the box
      var e = boxFirst(), hit;
      if (!e) { return; }
      e.pg.finish();
      closeText();
      pressing = true;
      inside(e, cls).click();
      hit = Array.prototype.filter.call(e.holder.querySelectorAll(".wd-toolbox .wd-opt"), function (b) { return b.textContent === label; })[0];
      if (hit) { hit.click(); }
      pressing = false;
      echo(e);
    }
    function setSize(n) { choose("wd-rb-size", String(STAND_IN[SIZES.indexOf(n)])); }
    function stepSize(d) {
      var e = boxFirst(), now = e && (sizeNow(e) || sizeOf(here(), e.box, levelNow(e))), list = SIZES.filter(function (n) { return d > 0 ? n > now : n < now; });
      if (!e) { return; }
      if (list.length) { setSize(d > 0 ? list[0] : list[list.length - 1]); } else { say("This is the " + (d > 0 ? "biggest" : "smallest") + " size here."); }
    }
    function alignTo(k) {
      var e = boxFirst();
      if (e && isPressed(e, "wd-rb-" + k)) { say("The text is there already."); e.page.focus({ preventScroll: true }); return; }
      if (e) { press("wd-rb-" + k, function () { return "The text is " + { left: "on the left", center: "in the center", right: "on the right", justify: "justified" }[k] + "."; }); }
    }
    function toLevel(d) {   // Increase or Decrease List Level
      var e = boxFirst(), was = st.slides;
      if (!e) { return; }
      if (!isPressed(e, "wd-rb-bullet")) { say(isList(here(), e.box) ? "Turn on Bullets first. Then you can change the level." : "Only the points in a text box have levels.", true); return; }
      press(d > 0 ? "wd-rb-indent" : "wd-rb-outdent", function () { return levelSaid(e, was, d); });
    }
    function levelSaid(e, was, d) {
      var lv = levelNow(e);
      return was === st.slides ? d < 0 ? "This is a main point already." : lineOf(e) ? "This point cannot move further in. It is already under the point above it." : "The first point stays a main point. Move a point below it." : lv ? "This is now a sub-bullet, at level " + (lv + 1) + "." : "This is a main point, at level 1.";
    }
    function toBullets() {
      var e = boxFirst();
      if (e && !inside(e, "wd-rb-bullet")) { say("Bullets are for the text box, not for a title.", true); return; }
      press("wd-rb-bullet", function () { return isPressed(e, "wd-rb-bullet") ? "Bullets are on." : "Bullets are off."; });
    }
    function textButtons() {
      var add = function (k, cls, label, icon, title, fn) { T[k] = ribbonButton(cls, label, icon, title, fn); return T[k]; };
      var menu = function (k, cls, label, icon, title, items) { add(k, cls + " wd-rb-menu", label, icon, title, function (ev) { openText(k, title, items(), ev.detail === 0); }).setAttribute("aria-expanded", "false"); };
      if (hasText("font")) {
        menu("font", "ppt-rb-font", "Font", "", "Font", function () { return FONTS.map(function (f) { var e = boxNow(), n = fontName(f), t = f === "aptos" && e ? themeFont(e) : n; return { label: t, cls: t === n ? "wd-f-" + f : "", on: T.font.firstChild.textContent === t, go: function () { choose("wd-rb-font", n); if (t !== n) { say("The text has the font of the theme."); } } }; }); });
        menu("size", "ppt-rb-size", "Size", "", "Font Size", function () { return SIZES.map(function (n) { return { label: String(n), on: T.size.firstChild.textContent === String(n), go: function () { setSize(n); } }; }); });
        add("bigger", "ppt-rb-bigger", "A\u25b2", "", "Increase Font Size (Ctrl + Shift + >)", function () { stepSize(1); });
        add("smaller", "ppt-rb-smaller", "A\u25bc", "", "Decrease Font Size (Ctrl + Shift + <)", function () { stepSize(-1); });
      }
      if (hasText("biu")) { [["b", "bold", "Bold"], ["i", "italic", "Italic"], ["u", "underline", "Underline"]].forEach(function (x) { add(x[0], "wd-rb-" + x[1], x[0].toUpperCase(), "", x[2] + " (Ctrl + " + x[0].toUpperCase() + ")", function () { press("wd-rb-" + x[1]); }); }); }
      if (hasText("colour")) {
        menu("colour", "ppt-rb-colour", "A", "", "Font Color", function () { var e = boxNow(); return COLOURS.map(function (c) { var f = W.formatOf("c:" + c); return { label: f.colour, hex: c === "auto" && e ? ownHex(here(), e.box) : f.hex, on: T.colour._now === f.colour, go: function () { choose("wd-rb-colour", f.colour); } }; }); });
        T.colour.firstChild.className = "wd-colour-a";
      }
      if (hasText("align")) { [["left", "Align Left", "L"], ["center", "Center", "E"], ["right", "Align Right", "R"]].forEach(function (x) { add(x[0], "ppt-rb-" + x[0], "", ICON[x[0]], x[1] + " (Ctrl + " + x[2] + ")", function () { alignTo(x[0]); }); }); }
      if (hasText("line")) { menu("line", "ppt-rb-line", "", ICON.spacing, "Line Spacing", function () { var e = boxNow(), now = e ? readLine(((here().fmt[e.box] || [])[lineOf(e)] || [])[1]).ls : 0; return SPACING.map(function (n) { return { label: n.toFixed(1), on: now === n, go: function () { choose("wd-rb-line", n.toFixed(1)); } }; }); }); }
      if (hasText("list")) {
        add("bullet", "ppt-rb-bullet", "", ICON.bullet, "Bullets", toBullets);
        add("out", "ppt-rb-out", "", ICON.out, "Decrease List Level (Shift + Tab)", function () { toLevel(-1); });
        add("in", "ppt-rb-in", "", ICON.in, "Increase List Level (Tab)", function () { toLevel(1); });
      }
      if (textTools.length) { add("all", "ppt-rb-all", "Select All", "", "Select All (Ctrl + A)", function () { press("wd-rb-all", function () { return "Everything in the box is selected."; }); }); }
      if (cfg.spell) { add("spell", "ppt-rb-spell", "Spelling", ICON.spell, "Spelling (F7)", function () { nextSlip(null); }); }
      showText();
    }
    function themeFont(e) { var n = ownFont(here(), e.box); return n === "Aptos" ? n : n + " (theme)"; }   // the first font in the list. A Word page calls it Aptos
    function showText() {   // the buttons show the formats at the cursor
      if (!textTools.length || !desk) { return; }
      var e = boxNow(), on = function (k, yes) { if (T[k]) { T[k].setAttribute("aria-pressed", String(!!yes)); } };
      ["b", "i", "u"].forEach(function (k) { on(k, e && isPressed(e, "wd-rb-" + { b: "bold", i: "italic", u: "underline" }[k])); });
      ["left", "center", "right"].forEach(function (k) { on(k, e && isPressed(e, "wd-rb-" + k)); });
      on("bullet", e && isPressed(e, "wd-rb-bullet"));
      if (T.font) {
        var f = e ? inside(e, "wd-rb-font").textContent.trim() : "Font", n = e ? sizeNow(e) || "" : "Size";
        f = e && f === "Aptos" ? themeFont(e) : f;
        T.font.firstChild.textContent = f || "\u00a0";
        T.font.setAttribute("aria-label", "Font: " + (!e ? "no box chosen" : f || "more than one"));
        T.size.firstChild.textContent = n || "\u00a0";
        T.size.setAttribute("aria-label", "Font Size: " + (!e ? "no box chosen" : n || "more than one"));
      }
      if (T.colour) {
        var hex = e ? inside(e, "wd-rb-colour").firstChild.style.borderBottomColor : "";
        T.colour.firstChild.style.borderBottomColor = hex;
        T.colour._now = COLOURS.map(function (c) { return W.formatOf("c:" + c); }).filter(function (c) { var d = elx("i"); d.style.color = c.hex; return e && d.style.color === hex; }).map(function (c) { return c.colour; })[0];
        if (T.colour._now === "Automatic") { T.colour.firstChild.style.borderBottomColor = ownHex(here(), e.box); }
      }
    }
    function closeText() {
      textBox.hidden = true;
      textBox.textContent = "";
      if (menuOpen) { T[menuOpen].setAttribute("aria-expanded", "false"); }
      [picRow, transRow, animRow].forEach(function (r) { Array.prototype.forEach.call(r.querySelectorAll('[aria-expanded="true"]'), function (b) { b.setAttribute("aria-expanded", "false"); }); });
      menuOpen = "";
      if (hasPic("table")) { app.querySelector(".ppt-rb-table").setAttribute("aria-expanded", "false"); }
      if (MORE) { Array.prototype.forEach.call(app.querySelectorAll(".ppt-rb-link, .ppt-rb-action, .ppt-rb-setup"), function (b) { b.setAttribute("aria-expanded", "false"); }); }
      if (app.querySelector(".ppt-rb-symbol")) { app.querySelector(".ppt-rb-symbol").setAttribute("aria-expanded", "false"); }
      if (hasEnd("footer")) { app.querySelector(".ppt-rb-number").setAttribute("aria-expanded", "false"); app.querySelector(".ppt-rb-foot").setAttribute("aria-expanded", "false"); }
    }
    function openBox(title) {
      closeText();
      closeGallery();
      saveBox.hidden = true;
      textBox.setAttribute("role", "group");
      textBox.setAttribute("aria-label", title);
      textBox.appendChild(elx("p", "wd-savebox-title", title));
      textBox.hidden = false;
    }
    function openSymbol() {   // Insert > Symbol, for js/powerpoint-igcse.js. The symbol goes where the cursor was when the box opened, and the next one goes after it
      if (textBox.getAttribute("aria-label") === "Symbol" && !textBox.hidden) { closeText(); return; }
      function where() {
        var a = DOC.activeElement, e, g = window.getSelection(), r;
        if (a && app.contains(a) && a.matches(".ppt-type, .ppt-tcell")) {
          var from = a.selectionStart, to = a.selectionEnd;
          return { put: function (ch) { if (!a.isConnected) { return false; } a.focus({ preventScroll: true }); a.setRangeText(ch, from, to, "end"); from = to = a.selectionEnd; a.dispatchEvent(new Event("input", { bubbles: true })); a.setSelectionRange(from, to); return true; }, back: function () { if (a.isConnected) { a.focus({ preventScroll: true }); a.setSelectionRange(from, to); } } };
        }
        e = boxNow();
        if (!e || !g.rangeCount || !e.page.contains(g.anchorNode)) { return null; }
        r = g.getRangeAt(0).cloneRange();
        var back = function () { if (!e.page.isConnected) { return false; } e.page.focus({ preventScroll: true }); if (r.startContainer.isConnected) { g.removeAllRanges(); g.addRange(r); } return true; };
        return { put: function (ch) { if (!back()) { return false; } e.page.dispatchEvent(new InputEvent("beforeinput", { inputType: "insertReplacementText", data: ch, bubbles: true, cancelable: true })); r = g.getRangeAt(0).cloneRange(); return true; }, back: back };
      }
      MORE.symbolBox({ elx: elx, button: button, say: say, box: textBox, open: function (t) { openBox(t); app.querySelector(".ppt-rb-symbol").setAttribute("aria-expanded", "true"); }, close: closeText, where: where });
    }
    // --- Links (js/powerpoint-igcse.js, part 6). They work on the selected object, on the selected words, or on the link that has the cursor
    function placeIn(e, node, off) {   // a place in the HTML of a box -> its place in the text
      var p = node, r = DOC.createRange();
      if (p === e.page) { return textIn(e).split("\n").slice(0, off).join("\n").length + (off ? 1 : 0); }
      while (p.parentNode !== e.page) { p = p.parentNode; }
      r.setStart(p, 0);
      r.setEnd(node, off);
      return textIn(e).split("\n").slice(0, Array.prototype.indexOf.call(e.page.childNodes, p)).concat([""]).join("\n").length + clean(r.toString()).length;
    }
    function linkSpot() {   // {name, ln, words, put(ln, message), back()}, or a sentence that says why not
      settle();
      var p = P.at(), e, g = window.getSelection(), a, b, t, s = here(), i = st.at, ln, box;
      if (p && !(P.one() && DOC.activeElement === P.type)) {
        return p.many || p.table || isLine(p) ? "Select one picture or one shape." : { name: objName(p), ln: p.ln || "", put: function (l, words) { P.put(picWith(P.at() || p, { ln: l, lt: false }), words); }, back: function () { P.focus(); } };
      }
      e = boxNow();
      if (!e || !g.rangeCount || !e.page.contains(g.anchorNode) || !e.page.contains(g.focusNode)) { return "Select the words for the link first, or click a picture or a shape."; }
      t = textIn(e);
      a = placeIn(e, g.anchorNode, g.anchorOffset);
      b = placeIn(e, g.focusNode, g.focusOffset);
      if (a > b) { var c = a; a = b; b = c; }
      while (a < b && /\s/.test(t.charAt(a))) { a++; }
      while (b > a && /\s/.test(t.charAt(b - 1))) { b--; }
      if (/\n/.test(t.slice(a, b))) { return "Select words in one line only."; }
      box = e.box;
      MORE.linksOf([s]).forEach(function (x) {   // the cursor is in a link, or the selection is inside one: the whole link
        var from = t.split("\n").slice(0, x.line).concat([""]).join("\n").length, line = t.split("\n")[x.line], k = -1, at = 0;
        if (x.o || x.box !== box) { return; }
        partsOf(s, box, x.line).forEach(function (q) { if (k < 0 && MORE.lookLink(q.look) === x.ln && line.slice(at, at + x.t.length) === x.t) { k = at; } at += q.t.length; });
        if (k >= 0 && a >= from + k && b <= from + k + x.t.length) { a = from + k; b = a + x.t.length; ln = x.ln; }
      });
      if (a === b) { return "Select the words for the link first."; }
      return { name: t.slice(a, b), ln: ln || "", words: true, put: function (l, words) {
        keepOld();
        last = null;
        st.slides = st.slides.map(function (x, k) { return k === i ? withLook(x, box, a, b, { ln: l }) : x; });
        changed();
        say(words);
      }, back: function () { if (small) { openPanel(box); } e.page.focus({ preventScroll: true }); setCaret(e, a, b); } };
    }
    function openLink(action, first1) {   // first1: what a new action button suggests
      var was = !textBox.hidden && /Hyperlink|Action Settings/.test(textBox.getAttribute("aria-label")), spot1;
      if (was) { closeText(); return; }
      spot1 = linkSpot();
      if (typeof spot1 === "string") { say(spot1, true); return; }
      MORE.linkBox({ elx: elx, button: button, say: say, box: textBox, close: closeText, spot: spot1, first: first1, docs: cfg.docs || [], slides: st.slides.map(slideName), open: function (t) { openBox(t); app.querySelector(action ? ".ppt-rb-action" : ".ppt-rb-link").setAttribute("aria-expanded", "true"); } }, action);
    }
    function unlink() {
      var spot1 = linkSpot();
      if (typeof spot1 === "string" || !spot1.ln) { say(typeof spot1 === "string" ? "Click in a link first, or click an object with a link." : "This has no link.", true); return; }
      closeText();
      spot1.put("", "The link is gone. The " + (spot1.words ? "words stay." : "object stays."));
      spot1.back();
    }
    function openText(k, title, items, byKey) {   // the choices of a menu open under the buttons, so the words stay selected
      var was = menuOpen === k, row = elx("div", "wd-menu wd-menu-" + k);
      if (was) { closeText(); return; }
      if (!boxFirst()) { closeText(); return; }
      openBox(title);
      menuOpen = k;
      T[k].setAttribute("aria-expanded", "true");
      items.forEach(function (x) {
        var b = button("wd-opt" + (x.cls ? " " + x.cls : ""), null, x.go), dot;
        if (x.hex) { dot = elx("span", "wd-dot"); dot.style.background = x.hex; b.appendChild(dot); }
        b.appendChild(elx("span", null, x.label));
        b.setAttribute("aria-pressed", String(!!x.on));
        b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
        row.appendChild(b);
      });
      textBox.appendChild(row);
      if (byKey) { (row.querySelector('[aria-pressed="true"]') || row.firstChild).focus({ preventScroll: true }); }
    }
    if (rich) { DOC.addEventListener("selectionchange", function () { if (app.contains(DOC.activeElement)) { soon(showText); } }); }

    // --- Spelling: the marked words, one at a time, on all the slides
    function listWords() { Object.keys(words).forEach(function (w) { delete words[w]; }); Object.keys(cfg.spell || {}).forEach(function (w) { if (st.ignored.indexOf(w) < 0) { words[w] = cfg.spell[w]; } }); }
    function nextSlip(after) {   // after: the word that was looked at last
      settle();
      var list = slipsIn(st.slides, Object.keys(words)), h = (after && list.filter(function (x) { return x.i > after.i || x.i === after.i && (x.box !== after.box ? boxesOf(here()).indexOf(x.box) > boxesOf(here()).indexOf(after.box) : x.a >= after.a); })[0]) || list[0];
      if (!h) { closeText(); toSlide(); say(after ? "The spelling check is finished. Now read your slides yourself." : "There are no red lines on your slides. Now read them yourself."); return; }
      openSlip(h);
    }
    function openSlip(h) {
      if (sorting) { setView(false); }
      if (st.at !== h.i) { goTo(h.i); }
      var s = here(), was = s.text[h.box].slice(h.a, h.b), p = elx("p", "wd-slip"), row = elx("p", "wd-savebox-buttons");
      if (small) { openPanel(h.box); } else { enter(h.box); setCaret(editorFor(s, h.box), h.a, h.b); }
      openBox("Spelling");
      p.appendChild(DOC.createTextNode("Not in the word list, slide " + (h.i + 1) + ": "));
      p.appendChild(elx("strong", null, was));
      textBox.appendChild(p);
      words[h.word].forEach(function (w) {
        w = was.charAt(0) !== was.charAt(0).toLowerCase() ? w.charAt(0).toUpperCase() + w.slice(1) : w;
        row.appendChild(button("quiz-button wd-fix", w, function () {
          var now = here(), next = W.replace(W.startParas({ paras: toPage(now, h.box) }), h.a, h.b, w), i = st.at;
          keepOld();
          last = null;
          st.slides = st.slides.map(function (x, k) { return k === i ? withText(now, h.box, W.textOf(next), fromPage(next, now, h.box)) : x; });
          changed();
          nextSlip({ i: i, box: h.box, a: h.a + w.length });
        }));
      });
      row.appendChild(button("quiz-button pdf-secondary", "Ignore All", function () {
        st.ignored = st.ignored.concat([h.word]);
        listWords();
        st.slides.forEach(function (x) { boxesOf(x).forEach(function (b) { var e = editors[keyOf(x, b)]; if (e) { fill(e, x, true); } }); });   // the red lines are drawn again
        tell();
        nextSlip({ i: h.i, box: h.box, a: h.b });
      }));
      row.appendChild(button("quiz-button pdf-secondary", "Close", function () { closeText(); toSlide(); }));
      textBox.appendChild(row);
      row.firstChild.focus({ preventScroll: true });
      say("");
    }
    function slipAt(e) {   // the marked word under the mouse or finger
      var el = cfg.spell && e.target.closest && e.target.closest(".wd-err"), box = el && el.closest(".ppt-ed"), r = DOC.createRange(), k, ed, at;
      if (!el) { return null; }
      ed = Object.keys(editors).map(function (x) { return editors[x]; }).filter(function (x) { return x.holder === box; })[0];
      k = el;
      while (k.parentNode !== ed.page) { k = k.parentNode; }
      r.setStart(k, 0);
      r.setEnd(el, 0);
      at = linesBefore(ed, k) + r.toString().length;
      return slipsIn(st.slides, Object.keys(words)).filter(function (h) { return h.i === st.at && h.box === ed.box && at >= h.a && at < h.b; })[0] || null;
    }
    function linesBefore(ed, p) { return textIn(ed).split("\n").slice(0, Array.prototype.indexOf.call(ed.page.childNodes, p)).join("\n").length + (p.previousSibling ? 1 : 0); }
    app.addEventListener("contextmenu", function (e) { var h = slipAt(e); if (h) { e.preventDefault(); e.stopPropagation(); openSlip(h); } }, true);
    app.addEventListener("click", function (e) { var h = window.matchMedia && window.matchMedia("(pointer: coarse)").matches && slipAt(e); if (h) { e.stopPropagation(); settle(); openSlip(h); } }, true);

    // --- The Layout list: small pictures of the layouts. what: "layout" for this slide, "new" for a new slide
    function closeGallery() {
      gallery.hidden = true;
      Array.prototype.forEach.call(app.querySelectorAll(".ppt-rb-layout, .ppt-rb-newas, .ppt-rb-design, .ppt-rb-pic, .ppt-rb-shape, .ppt-rb-chart"), function (b) { b.setAttribute("aria-expanded", "false"); });
    }
    function openGallery(what) {
      var was = !gallery.hidden && gallery.getAttribute("data-what") === what;
      closeGallery();
      if (was) { return; }
      closeText();
      settle();
      gallery.textContent = "";
      gallery.setAttribute("data-what", what);
      gallery.setAttribute("role", "group");
      gallery.setAttribute("aria-label", what === "new" ? "New Slide: choose a layout" : "Layout");
      gallery.appendChild(elx("p", "ppt-gallery-title", what === "new" ? "Choose a layout for the new slide" : "Choose a layout for slide " + (st.at + 1)));
      Object.keys(LAYOUTS).forEach(function (k) {
        var b = button("ppt-lay", null, function () { if (what === "new") { addSlide(k); } else { setLayout(k); } });
        b.setAttribute("data-lay", k);
        b.innerHTML = '<span class="ppt-slide" aria-hidden="true">' + slideHtml(newSlide(null, k), false) + "</span><span>" + LAYOUTS[k][0] + "</span>";
        if (what === "layout") { b.setAttribute("aria-pressed", here().lay === k ? "true" : "false"); }
        gallery.appendChild(b);
      });
      if (what === "new" && MORE && cfg.files) { gallery.appendChild(button("wd-opt ppt-fromoutline", "Slides from Outline\u2026", openOutline)); }
      gallery.hidden = false;
      app.querySelector(what === "new" ? ".ppt-rb-newas" : ".ppt-rb-layout").setAttribute("aria-expanded", "true");
      (gallery.querySelector("[aria-pressed=true]") || gallery.querySelector(".ppt-lay")).focus({ preventScroll: true });
    }

    function openOutline() {   // PowerPoint for IGCSE ICT: slides from a text file (js/powerpoint-igcse.js)
      closeGallery();
      closeText();
      MORE.openOutline({ files: cfg.files, box: saveBox, button: button, elx: elx, close: function () { saveBox.hidden = true; toSlide(); }, add: function (l, words) {
        settle();
        var at = st.at, skin = changeSkin(here().skin, { bg: "" }), foot = footForNew(st.slides);
        setSlides(st.slides.slice(0, at + 1).concat(l.map(function (x) { var s = readSlide(x, -1); return makeSlide(s.lay, s.text, [], -1, 0, s.fmt, skin, null, null, foot); }), st.slides.slice(at + 1)), at + 1);
        toSlide();
        say(words + " They are after slide " + (at + 1) + ".");
      } });
    }

    // --- The Design buttons (Section 4). A theme changes every slide. A variant or other fonts change every slide that has the same theme as the open one
    function dress(set, words) {   // set: for changeSkin
      var th = readSkin(here().skin).th, i = st.at, next = st.slides.map(function (s) { return set.th || readSkin(s.skin).th === th ? withSkin(s, set) : s; });
      if (sameDeck(next, st.slides)) { closeGallery(); toSlide(); say("Your slides have that already."); return; }
      setSlides(next, i);
      toSlide();
      say(words);
    }
    function paint(set, every, words) {   // a background: on the open slide, or on every slide. The list stays open, as the pane in PowerPoint does
      var i = st.at, next = st.slides.map(function (s, k) { return every || k === i ? withSkin(s, set) : s; }), focus = DOC.activeElement && DOC.activeElement.getAttribute("data-pick");
      if (sameDeck(next, st.slides)) { say(every ? "Every slide has this background already." : "This slide has that background already."); return; }
      setSlides(next, i);
      openDesign("back");
      (gallery.querySelector('[data-pick="' + focus + '"]') || gallery.querySelector("button")).focus({ preventScroll: true });
      say(words);
    }
    function openDesign(what) {
      var was = !gallery.hidden && gallery.getAttribute("data-what") === what, now = readSkin(here().skin), name = { theme: "Themes", variant: "Variants of " + THEMES[now.th][0], fonts: "Theme fonts", back: "Format Background: slide " + (st.at + 1) }[what];
      closeGallery();
      if (was) { return; }
      closeText();
      settle();
      gallery.textContent = "";
      gallery.setAttribute("data-what", what);
      gallery.setAttribute("role", "group");
      gallery.setAttribute("aria-label", name);
      gallery.appendChild(elx("p", "ppt-gallery-title", name));
      function pick(key, set, label, on, words) {   // a small picture of the open slide with the new look
        var b = button("ppt-lay ppt-look", null, function () { dress(set, words); });
        b.setAttribute("data-pick", key);
        b.setAttribute("aria-pressed", String(on));
        b.innerHTML = '<span class="ppt-slide' + skinClass(changeSkin(here().skin, Object.assign({ bg: "" }, set))) + '" aria-hidden="true">' + slideHtml(here(), false, st.at + 1) + "</span><span>" + label + "</span>";
        gallery.appendChild(b);
      }
      if (what === "theme") { Object.keys(THEMES).forEach(function (k) { pick(k, { th: k }, THEMES[k][0], now.th === k, "Every slide has the theme " + THEMES[k][0] + " now."); }); }
      if (what === "variant") { THEMES[now.th][2].forEach(function (v, n) { pick(String(n + 1), { v: n + 1 }, (n + 1) + ": " + v[0], now.v === n + 1, "The slides have variant " + (n + 1) + " of " + THEMES[now.th][0] + " now."); }); }
      if (what === "fonts") { Object.keys(PAIRS).forEach(function (k) { pick(k, { fo: k }, pairName(k), now.fo === k, "The theme fonts are " + pairName(k) + " now."); }); }
      if (what === "back") {
        var row = elx("div", "wd-menu ppt-backs"), end = elx("p", "wd-savebox-buttons ppt-backs-end");
        row.setAttribute("role", "group");
        row.setAttribute("aria-label", "Solid fill");
        Object.keys(BACKS).forEach(function (k) {
          var b = button("wd-opt", null, function () { paint({ bg: k }, false, "Slide " + (st.at + 1) + " has the background " + BACKS[k][0] + " now."); }), dot = elx("span", "wd-dot");
          dot.style.background = BACKS[k][1];
          b.appendChild(dot);
          b.appendChild(elx("span", null, BACKS[k][0]));
          b.setAttribute("data-pick", k);
          b.setAttribute("aria-pressed", String(now.bg === k));
          row.appendChild(b);
        });
        [["all", "Apply to All", function () { paint({ bg: readSkin(here().skin).bg }, true, "Every slide has the same background now."); }], ["none", "Reset Background", function () { paint({ bg: "" }, false, "Slide " + (st.at + 1) + " has the background of the theme again."); }],
          ["close", "Close", function () { closeGallery(); toSlide(); }]].forEach(function (x) { var b = button("quiz-button pdf-secondary ppt-back-" + x[0], x[1], x[2]); b.setAttribute("data-pick", x[0]); end.appendChild(b); });
        gallery.appendChild(elx("p", "ppt-gallery-note", "Solid fill"));
        gallery.appendChild(row);
        gallery.appendChild(end);
      }
      gallery.hidden = false;
      app.querySelector(".ppt-rb-" + what).setAttribute("aria-expanded", "true");
      (gallery.querySelector("[aria-pressed=true]") || gallery.querySelector("button")).focus({ preventScroll: true });
    }

    // --- The menu of a right-click on a thumbnail (a long press on some phones)
    function closeMenu(back) {
      if (!menu) { return; }
      var forObj = menu._obj, words1 = menu._words;
      app.removeChild(menu);
      menu = null;
      DOC.removeEventListener("pointerdown", outside, true);
      if (back && words1) { cur = cur || null; var g1 = window.getSelection(); words1.startContainer.parentNode.closest(".wd-page").focus({ preventScroll: true }); g1.removeAllRanges(); g1.addRange(words1); return; }   // the menu of selected words
      if (back) { if (forObj) { P.focus(); } else { thumbs.children[st.at].focus({ preventScroll: true }); } }
    }
    function outside(e) { if (menu && !menu.contains(e.target)) { closeMenu(false); } }
    function openMenu(x, y, mine) {   // mine: the menu of an object on the slide (Section 6)
      closeMenu(false);
      var items = mine || [has("new") && ["New Slide", ICON.add, function () { addSlide(); }], has("duplicate") && ["Duplicate Slide", ICON.copy, duplicate], has("delete") && ["Delete Slide", ICON.bin, remove], has("layout") && ["Layout", ICON.layout, function () { openGallery("layout"); }], hideBtn && [here().ex.hd ? "Unhide Slide" : "Hide Slide", "", hideSlide]].filter(Boolean);
      menu = elx("div", "ppt-menu");
      menu.setAttribute("role", "menu");
      menu.setAttribute("aria-label", mine ? "Selected object" : "Slide " + (st.at + 1));
      menu._obj = !!mine;
      items.forEach(function (it) {
        var b = button("ppt-menu-item", null, function () { closeMenu(true); it[2](); });
        b.innerHTML = it[1] + "<span>" + it[0] + "</span>";
        b.setAttribute("role", "menuitem");
        menu.appendChild(b);
      });
      menu.addEventListener("keydown", function (e) {
        var l = Array.prototype.slice.call(menu.children), i = l.indexOf(DOC.activeElement);
        if (e.key === "Escape" || e.key === "Tab") { closeMenu(true); }
        else if (e.key === "ArrowDown") { l[(i + 1) % l.length].focus(); }
        else if (e.key === "ArrowUp") { l[(i + l.length - 1) % l.length].focus(); }
        else { return; }
        e.preventDefault();
        e.stopPropagation();
      });
      app.appendChild(menu);
      var r = app.getBoundingClientRect();
      menu.style.left = Math.max(4, Math.min(x - r.left, r.width - menu.offsetWidth - 4)) + "px";
      menu.style.top = Math.max(4, Math.min(y - r.top, r.height - menu.offsetHeight - 4)) + "px";
      DOC.addEventListener("pointerdown", outside, true);
      menu.firstChild.focus({ preventScroll: true });
    }
    thumbs.addEventListener("contextmenu", function (e) {
      var b = e.target.closest(".ppt-thumb");
      if (!b || !(has("duplicate") || has("delete") || has("layout") || hideBtn)) { return; }
      e.preventDefault();
      goTo(Array.prototype.indexOf.call(thumbs.children, b));
      var r = b.getBoundingClientRect(), byKey = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;   // the menu key gives no place
      openMenu(byKey ? r.left + 30 : e.clientX, byKey ? r.top + 20 : e.clientY);
    });

    // --- Pictures (Section 5). A click selects a picture: a frame with handles lies over it, and the Picture Format buttons show. Every drag has buttons too, for
    // phones and keyboards. The picture on the slide moves with the mouse, and the data changes when the mouse button is let go: one step for Undo
    // Section 6: shapes and text boxes work in the same way, with a Shape Format tab. More than one object can be selected; then the frame goes around all of them. Words are typed in one
    // text area (type), which lies over the shape, or is in the panel under the slide on a phone
    // Section 7: tables too, with a Table Layout and Table Design tab. The same text area lies over the cell that you type in. On a phone all the cells are boxes in the panel under the slide
    function pictureTools() {
      var on = PIC_SET.concat(DRAW_SET, TABLE_SET, CHART_SET, MORE_SET).some(hasPic) || animOn, sel = null, cropping = false, B = {}, hold = null, typing = false, lastTouch = "";   // sel: {id: slide, k: the keys of the selected objects}. hold: the drag that is going on
      var draws = ["textbox", "shape", "fill", "outline", "look"].some(hasPic) || start.some(function (s) { return s.pics.some(function (p) { return p.shape; }); }), tabled = TABLE_SET.some(hasPic), charted = CHART_SET.some(hasPic), photos = ["pic", "crop"].concat(charted ? [] : ["alt"]).some(hasPic) || !draws && !tabled && !charted || start.some(function (s) { return s.pics.some(function (p) { return p.pic; }); });
      var frame = elx("div", "ppt-frame"), ghost = elx("img", "ppt-ghost"), lines = [elx("span", "ppt-guide ppt-guide-x"), elx("span", "ppt-guide ppt-guide-y")];
      var tab = elx("div", "wd-ribbon wd-picbar ppt-pictab"), hint = elx("p", "ppt-pichint", charted && !tabled && !draws && !photos ? "Click " + (hasPic("chart") ? "a chart" : "the chart") + " to see the Chart Design buttons." : charted && !draws && !photos ? "Click a table or a chart to see its buttons." : tabled && !draws && !photos ? "Click " + (hasPic("table") ? "in a table" : "in the table") + " to work in it." : draws ? "Click " + (photos ? "a picture, a shape or a text box" : "a shape or a text box") + " to see its Format buttons." : "Click a picture to see the Picture Format buttons."), hBox = [], wBox = [];
      var tab2 = elx("div", "wd-ribbon wd-picbar ppt-pictab ppt-shapetab"), type = elx("textarea", "ppt-type"), typeBox = elx("span", "ppt-typebox");
      var tab3 = elx("div", "wd-ribbon wd-picbar ppt-pictab ppt-tabletab"), cell = [0, 0], cellMark = elx("span", "ppt-tcur"), tab4 = elx("div", "wd-ribbon wd-picbar ppt-pictab ppt-charttab"), spot4 = [1, 0], sheetOn = false;   // cell: the row and column of the table that you work in, from 0. spot4: the same for the grid of a chart. sheetOn: that grid is open
      frame.tabIndex = 0;
      frame.setAttribute("role", "group");
      ghost.alt = "";
      frame.appendChild(ghost);
      ["nw", "n", "ne", "e", "se", "s", "sw", "w"].forEach(function (d) { var h = elx("span", "ppt-h ppt-h-" + d); h.setAttribute("data-h", d); frame.appendChild(h); });
      if (MORE) { var tipH = elx("span", "ppt-h ppt-h-tip"); tipH.setAttribute("data-h", "tip"); tipH.setAttribute("role", "button"); tipH.tabIndex = 0; tipH.hidden = true; frame.appendChild(tipH); }   // the yellow handle of a callout
      var scope = "cell", FP = null;   // scope: the cells that Shading and Align work on: cell, row, col or all. FP: the Format pane
      tab.setAttribute("role", "group");
      tab.setAttribute("aria-label", "Picture Format");
      tab.appendChild(elx("span", "wd-picbar-name", "Picture Format"));
      tab2.setAttribute("role", "group");
      tab2.setAttribute("aria-label", "Shape Format");
      tab2.appendChild(elx("span", "wd-picbar-name", "Shape Format"));
      tab3.setAttribute("role", "group");
      tab3.setAttribute("aria-label", "Table Layout and Table Design");
      tab4.setAttribute("role", "group");
      tab4.setAttribute("aria-label", "Chart Design");
      if (charted) { type.setAttribute("data-charts", ""); }
      type.maxLength = 400;
      if (tabled) { type.setAttribute("data-tables", ""); }
      if (draws) { type.setAttribute("data-draws", ""); }
      type.rows = 1;
      typeBox.appendChild(type);
      picRow.appendChild(hint);
      if (photos) { picRow.appendChild(tab); }
      if (draws) { picRow.appendChild(tab2); }
      if (tabled) { picRow.appendChild(tab3); }
      if (charted) { picRow.appendChild(tab4); }

      // The selected objects are remembered by a key, not by their place in the list, because Bring to Front changes the places
      function keysOf(l) { var n = {}; return l.map(function (o) { var k = o.id ? "s" + o.id : o.pic; n[k] = (n[k] || 0) + 1; return k + (n[k] > 1 ? "#" + n[k] : ""); }); }
      function chosen() { var s = here(), k; if (!on || !sel || sorting || sel.id !== s.id) { return []; } k = keysOf(s.pics); return k.map(function (x, i) { return i; }).filter(function (i) { return sel.k.indexOf(k[i]) >= 0; }); }
      function at() { var c = chosen(), l = here().pics; return !c.length ? null : c.length === 1 ? l[c[0]] : aroundOf(l, c); }   // one object, or the box around a few
      function one() { var p = at(); return p && p.shape && !isLine(p) ? p : null; }
      function tbl() { var p = at(); return p && p.table ? p : null; }
      function cht() { var p = at(); return p && p.chart ? p : null; }
      function wordsIn(p) { return p.table ? p.table[cell[0]][cell[1]] : p.text; }
      function isUnit() { return unitsOf(here().pics, chosen()).length === 1; }
      function els() { return slideEl.querySelectorAll(".ppt-pic"); }
      function leave() { if (sel) { sel = null; endCrop(); endType(); show(); } }
      function endCrop() { if (cropping) { cropping = false; if (textBox.getAttribute("aria-label") === "Crop") { closeText(); } } }
      function select(i, alone) {   // alone: one object of a group, without the others
        var l = here().pics; choose1(alone ? [i] : withMates(l, [i]));
      }
      function choose1(want, stay) {   // stay: the focus stays where it is (in the Selection Pane)
        var s = here(), p = s.pics[want[0]], had = chosen();
        if (had.length && had.join() === want.join()) { if (!stay) { frame.focus({ preventScroll: true }); } return; }
        settle();
        closeText();
        closeGallery();
        endCrop();
        endType();
        if (!want.length) { leave(); if (small) { drawPanel(); } return; }
        sel = { id: s.id, k: keysOf(s.pics).filter(function (k, i) { return want.indexOf(i) >= 0; }) };
        if (small && open) { open = ""; onShow = ""; draw(); } else { show(); if (small) { drawPanel(); } }
        if (!stay) { frame.focus({ preventScroll: true }); }
        say(want.length === 1 ? (p.pic ? "The picture is selected: " + PICS[p.pic][0] : objName(p) + " is selected") + "." : s.pics[want[0]].grp && isUnit() ? "The group is selected." : want.length + " objects are selected.");
      }
      function toggle(i) {   // Shift + click: one more object, or one fewer
        var l = here().pics, mates = withMates(l, [i]), c = chosen(), out = c.indexOf(i) >= 0;
        choose1(out ? c.filter(function (x) { return mates.indexOf(x) < 0; }) : withMates(l, c.concat([i])), true);
        if (at()) { frame.focus({ preventScroll: true }); }
      }
      function spread(p) {   // the selected objects when the box around them becomes p: [object, ...]
        var l = here().pics, c = chosen(), a;
        if (c.length === 1) { return [p]; }
        a = aroundOf(l, c);
        return c.map(function (i) { var o = l[i], kx = p.w / (a.w || 1), ky = p.h / (a.h || 1); return picWith(o, { x: p.x + (o.x - a.x) * kx, y: p.y + (o.y - a.y) * ky, w: o.w * kx, h: o.h * ky }); });
      }
      function put(next, words) {   // next: the selected picture with a change (or the box around a few objects), or null to take it away
        var p = at(), c = chosen(), l = here().pics, now;
        if (!p) { say(draws ? "Click an object first." : "Click a picture first.", true); return; }
        now = next && spread(next);
        putAll(next ? l.map(function (q, k) { return c.indexOf(k) < 0 ? q : now[c.indexOf(k)]; }) : tidyGroups(l.filter(function (q, k) { return c.indexOf(k) < 0; })), words, !next);
      }
      function putAll(l, words, gone) {   // l: all the objects of the slide, after a change
        var i = st.at, s = here();
        if (!gone && JSON.stringify(l) === JSON.stringify(s.pics)) { show(); if (draws) { say("Nothing changed. It is like that already."); } return; }
        settle();
        keepOld();
        last = null;
        s = withPics(s, l);
        var next = !gone;
        if (!next) { sel = null; endCrop(); endType(); }
        st.slides = st.slides.map(function (x, k) { return k === i ? s : x; });
        changed();
        if (!next) { toSlide(); }
        say(words);
      }
      function size(p) { return isLine(p) ? objName(p) + " is " + cm1(Math.sqrt(p.w * p.w + p.h * p.h)) + " cm long." : p.many ? "The objects have a new size." : (p.pic ? "The picture" : objName(p)) + " is " + cm1(p.w) + " cm wide and " + cm1(p.h) + " cm high."; }
      function show() {   // the frame, the handles and the buttons
        var p = at(), had = DOC.activeElement === frame, c = chosen(), asTable = !!tbl(), asChart = !!cht(), asShape = !!p && !asTable && !asChart && draws && (!photos || c.some(function (i) { return here().pics[i].shape; }));
        hint.classList.toggle("is-off", !!p && (!asTable || tab3.children.length > 0) && (!asChart || charted));
        tab.classList.toggle("is-off", !p || asShape || asTable || asChart);
        tab4.classList.toggle("is-off", !asChart);
        syncSheet();
        tab3.classList.toggle("is-off", !asTable || !tab3.children.length);
        tab2.classList.toggle("is-off", !asShape);
        Array.prototype.forEach.call(els(), function (x, i) { x.classList.toggle("is-ghosted", !!p && cropping && i === c[0]); x.classList.toggle("is-picked", c.length > 1 && c.indexOf(i) >= 0); x.classList.toggle("is-typing", typing && !small && i === c[0]); });
        if (typing && !one() && !asTable) { endType(); }
        shapeButtons(p, c);
        if (!pane.hidden) { drawPane(); }
        if (FP) { FP.sync(); }
        if (CT) { CT.sync(p); }
        if (B.crop) { B.crop.setAttribute("aria-pressed", String(!!p && cropping)); }
        if (!p) { if (frame.parentNode) { slideEl.removeChild(frame); } return; }
        place(p);
        frame.className = "ppt-frame" + (cropping ? " is-crop" : "") + (p.many && !isUnit() ? " is-many" : "") + (p.shape === "text" ? " is-textbox" : "") + (p.table ? " is-table" : p.chart ? " is-chart" : "");
        frame.setAttribute("aria-label", p.pic ? PICS[p.pic][0] + ", selected picture. The arrow keys move it, Delete takes it away." : p.many ? (isUnit() ? "Group" : c.length + " objects") + ", selected. The arrow keys move them, Delete takes them away." : p.table ? objName(p) + ", selected. Press Enter to type in a cell. The arrow keys move the table, Delete takes it away." : p.chart ? objName(p) + ", selected. " + (hasPic("cdata") ? "Press Enter to edit the data. " : "") + "The arrow keys move the chart, Delete takes it away." : objName(p) + (isLine(p) ? ", selected." : ", selected. Type to add words.") + " The arrow keys move it, Delete takes it away.");
        if (MORE) { MORE.dress(frame, p); }
        syncType(p);
        if (frame.parentNode !== slideEl || frame.nextSibling) { slideEl.appendChild(frame); if (had) { frame.focus({ preventScroll: true }); } }
        hBox.forEach(function (x) { x.value = cm1(p.h); x.disabled = p.shape === "text"; });
        wBox.forEach(function (x) { x.value = cm1(p.w); });
      }
      function place(p) {   // draws a picture and the frame where p says, also while the mouse moves
        var c = chosen(), all = els();
        spread(p).forEach(function (o, n) { var x = all[c[n]]; x.style.cssText = spotStyle(o); if (o.table) { x.innerHTML = tableInside(o); } else if (o.chart) { x.innerHTML = chartInside(o); } else if (o.shape) { x.innerHTML = shapeInside(o); } else { x.firstChild.style.cssText = insideStyle(o); } });
        frame.style.cssText = spotStyle(p);
        if (MORE) { MORE.dress(frame, p); if (PIE) { PIE.mark(); } }
        if (!p.pic) { return; }
        ghost.style.cssText = insideStyle(p);
        if (ghost.getAttribute("src") !== picSrc(p.pic)) { ghost.src = picSrc(p.pic); }
      }
      function draw1() {   // after every change of the slide
        var s = here(), old = slideEl.querySelectorAll(".ppt-pic"), had = DOC.activeElement === frame, box = elx("div");
        Array.prototype.forEach.call(old, function (x) { slideEl.removeChild(x); });
        box.innerHTML = s.pics.map(picHtml).join("");
        s.pics.forEach(function (p, i) {
          var x = box.firstChild;
          x.setAttribute("data-pic", i);
          if (p.pic) { x.firstChild.draggable = false; } else if (p.shape && !p.text && !p.fill && !p.line) { x.classList.add("is-blank"); }
          if (on) { x.classList.add("is-live"); x.tabIndex = 0; x.setAttribute("role", "button"); x.setAttribute("aria-label", p.chart ? objName(p) + ", " + chartWords(p) + ". Press Enter to select it." : p.table ? objName(p) + ", " + plural(p.table[0].length, "column") + " and " + plural(p.table.length, "row") + ". " + p.table.map(function (r) { return r.join(", "); }).join("; ") + ". Press Enter to select it." : p.shape ? objName(p) + (p.text.trim() ? ": " + p.text : isLine(p) ? "" : ", no words") + (p.alt ? ", alt text: " + p.alt : "") + ". Press Enter to select it." : "Picture: " + (p.deco ? "decorative" : p.alt || PICS[p.pic][0] + ", no alt text") + ". Press Enter to select it."); }
          slideEl.insertBefore(x, frame.parentNode === slideEl ? frame : null);   // the frame stays where it is, so that the cursor in it is not disturbed
        });
        if (sel && !at()) { sel = null; endCrop(); endType(); }
        show();
        if (had && at()) { frame.focus({ preventScroll: true }); }
      }

      // Smart guides: the edges and the middles of the slide, of the boxes and of the other pictures. Closer than 0.35 cm, the picture jumps to the line
      function guide(p, near) {
        var s = here(), X = [0, SW / 2, SW], Y = [0, SH / 2, SH], out = {};
        var c = chosen();
        s.pics.forEach(function (q, i) { if (c.indexOf(i) < 0) { X.push(q.x, q.x + q.w / 2, q.x + q.w); Y.push(q.y, q.y + q.h / 2, q.y + q.h); } });
        LAYOUTS[s.lay][1].forEach(function (b) { var a = AREAS[s.lay][b]; X.push(a[0], a[0] + a[2] / 2, a[0] + a[2]); if (b !== "title") { Y.push(a[1], a[1] + a[3] / 2, a[1] + a[3]); } });
        function best(list, from, len) { var hit = null; list.forEach(function (v) { [0, len / 2, len].forEach(function (d) { var gap = v - from - d; if (Math.abs(gap) <= near && (!hit || Math.abs(gap) < Math.abs(hit.gap))) { hit = { gap: gap, line: v }; } }); }); return hit; }
        var a = best(X, p.x, p.w), b = best(Y, p.y, p.h);
        if (a) { out.x = p.x + a.gap; }
        if (b) { out.y = p.y + b.gap; }
        return { p: picWith(p, out), x: a && a.line, y: b && b.line };
      }
      function showGuides(g) {
        [["x", "left", SW], ["y", "top", SH]].forEach(function (k, i) {
          var v = g && g[k[0]], yes = v !== null && v !== undefined && g;
          if (yes) { lines[i].style[k[1]] = v / k[2] * 100 + "%"; if (!lines[i].parentNode) { slideEl.appendChild(lines[i]); } } else if (lines[i].parentNode) { slideEl.removeChild(lines[i]); }
        });
      }
      function pulled(o, d, dx, dy, keep) {   // the picture o after its handle d was dragged. A corner keeps the proportions. With a shape it does that only while Shift is down (keep)
        var west = /w/.test(d), north = /n/.test(d), w = o.w + (west ? -dx : /e/.test(d) ? dx : 0), h = o.h + (north ? -dy : /s/.test(d) ? dy : 0), k;
        if (MORE && (d === "tip" || d === "sector" || isLine(o))) { return picWith(o, MORE.pulled(o, d, dx, dy, keep)); }
        if (d.length === 2 && ((MORE ? MORE.lockOf(o) : o.pic) || keep)) { k = Math.max(1 / Math.min(o.w, o.h), Math.min(60 / Math.max(o.w, o.h), (w * o.w + h * o.h) / (o.w * o.w + o.h * o.h))); w = o.w * k; h = o.h * k; }
        w = Math.max(1, w);
        h = Math.max(1, h);
        if (o.table) { k = picWith(o, { w: w, h: h }); w = k.w; h = k.h; }   // a table cannot be smaller than its words
        return picWith(o, { w: w, h: h, x: west ? o.x + o.w - w : o.x, y: north ? o.y + o.h - h : o.y });
      }
      function trimmed(o, d, dx, dy) {   // the same for a crop handle
        var f = wholePic(o), p = o;
        if (/w/.test(d)) { p = cropped(p, 0, dx / f.w * 100); }
        if (/e/.test(d)) { p = cropped(p, 2, -dx / f.w * 100); }
        if (/n/.test(d)) { p = cropped(p, 1, dy / f.h * 100); }
        if (/s/.test(d)) { p = cropped(p, 3, -dy / f.h * 100); }
        return p;
      }
      function start1(e, d) { hold = { id: e.pointerId, d: d, x: e.clientX, y: e.clientY, o: at(), now: at(), on: false }; frame.setPointerCapture(e.pointerId); }
      frame.addEventListener("pointermove", function (e) {
        if (!hold || hold.id !== e.pointerId) { return; }
        var k = SW / slideEl.clientWidth, dx = (e.clientX - hold.x) * k, dy = (e.clientY - hold.y) * k, g = null;
        if (!hold.on && Math.abs(e.clientX - hold.x) + Math.abs(e.clientY - hold.y) < 4) { return; }
        hold.on = true;
        if (hold.d) { hold.now = (cropping ? trimmed : pulled)(hold.o, hold.d, dx, dy, e.shiftKey); }
        else if (!cropping) { g = guide(picWith(hold.o, { x: hold.o.x + dx, y: hold.o.y + dy }), e.altKey ? 0 : 0.35); hold.now = g.p; }
        place(hold.now);
        showGuides(g);
      });
      function drop(yes) {
        var h = hold;
        hold = null;
        showGuides(null);
        if (!h || !at()) { return; }
        if (!h.on && yes && !h.d && tbl()) { cellAt(h.x, h.y); typeIn(); return; }   // a click in a table: the cursor goes into that cell
        if (!h.on && yes && !h.d && h.again >= 0 && hasPic("celems") && cht() && chartTitle(cht()) && (h.y - frame.getBoundingClientRect().top) / frame.clientHeight * cht().h < TITLE_CM) { titleBox(); return; }   // a click on the title of the selected chart
        if (!h.on && yes && h.again >= 0 && PIE && (!h.d || h.d === "sector") && PIE.tap(h)) { return; }   // a click on a sector of the selected pie
        if (!h.on) { if (yes && h.again >= 0) { again(h.again); } return; }
        if (!yes) { place(h.o); return; }
        put(h.now, h.d === "tip" ? "The tip has moved." : h.d === "sector" ? PIE.words(h.now) : h.d ? cropping ? "Cropped. Click Crop again when you are ready." : size(h.now) : h.now.pic ? "The picture has moved." : h.now.many ? "The objects have moved." : objName(h.now) + " has moved.");
      }
      function again(i) {   // a click on an object that was selected already: the cursor goes into a shape, one object of a group is selected, or the others are let go
        var c = chosen();
        if (c.length === 1) { if (one()) { typeIn(); } } else if (here().pics[i].grp && isUnit()) { select(i, true); } else { select(i); }
      }
      function under(e) {   // the object under the mouse, also when the frame lies over it
        var x = DOC.elementsFromPoint(e.clientX, e.clientY).map(function (q) { return slideEl.contains(q) && q.closest(".ppt-pic"); }).filter(Boolean)[0];
        return x ? Number(x.getAttribute("data-pic")) : -1;
      }
      frame.addEventListener("pointerup", function () { drop(true); });
      frame.addEventListener("pointercancel", function () { drop(false); });

      // The buttons
      var bar1 = ribbon;
      ribbon = tab;
      function add(k, cls, label, title, fn) { B[k] = ribbonButton("ppt-pb " + cls, label, "", title, fn); return B[k]; }
      function scale(k) { return function () { var p = at(), n; if (p) { n = resized(p, Math.min(60, p.w * k)); if (n.h < 1.01 || n.w < 1.01) { say("The picture cannot be smaller."); return; } put(n, size(n)); } }; }
      function step1(x, y) { return function () { var p = at(); if (p) { p = guide(picWith(p, { x: p.x + x, y: p.y + y }), 0.24).p; put(p, p.pic ? "The picture has moved." : p.many ? "The objects have moved." : objName(p) + " has moved."); } }; }
      function sizeButtons(word) {   // for each of the two tabs
        if (on && MORE && hasPic("exact")) {
          var b1 = add("exact-" + word, "ppt-pb-exact", "Size &amp; Position", "Format pane: type the exact size and position", function () { FP.toggle(); });
          b1.setAttribute("aria-pressed", "false");
          if (!FP) { FP = MORE.formatPane({ elx: elx, button: button, say: say, at: at, put: put, "with": picWith, name: objName, desk: desk, app: app, back: function () { if (at()) { frame.focus({ preventScroll: true }); } } }); desk.insertBefore(FP.el, panel); }
        }
        if (!on || !hasPic("size")) { return; }
        var tab = ribbon;
        add("big", "ppt-pb-big", "Bigger", "Make the " + word + " bigger", scale(1.1));
        add("little", "ppt-pb-small", "Smaller", "Make the " + word + " smaller", scale(1 / 1.1));
        var box1 = function (label, key) {   // the Height and Width boxes. The other side follows, as in PowerPoint
          var l = elx("label", "wd-cmbox"), i = elx("input");
          i.type = "number"; i.min = "1"; i.max = "60"; i.step = "0.1"; i.inputMode = "decimal";
          [elx("span", null, label), i, elx("span", null, "cm")].forEach(function (x) { l.appendChild(x); });
          tab.appendChild(l);
          i.addEventListener("change", function () {
            var p = at(), v = Number(i.value);
            if (!p) { return; }
            if (!(v >= 1 && v <= 60)) { show(); say("Type a size from 1 to 60 cm.", true); return; }
            p = p.pic ? resized(p, key === "w" ? v : p.w * v / p.h) : key === "w" ? picWith(p, { w: v }) : picWith(p, { h: v });   // a shape: only this side changes, as in PowerPoint
            put(p, size(p));
          });
          i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); i.blur(); } });
          return i;
        };
        hBox.push(box1("Height", "h"));
        wBox.push(box1("Width", "w"));
      }
      function placeButtons(word) { if (on && hasPic("place")) { [["left", "\u25c0", -0.5, 0], ["up", "\u25b2", 0, -0.5], ["down", "\u25bc", 0, 0.5], ["right", "\u25b6", 0.5, 0]].forEach(function (x) { add(x[0], "ppt-pb-" + x[0], x[1], "Move the " + word + " " + x[0], step1(x[2], x[3])); }); } }
      sizeButtons("picture");
      placeButtons("picture");
      if (on && hasPic("crop")) { add("crop", "ppt-pb-crop", "Crop", "Crop", function () { if (!at()) { return; } if (cropping) { stopCrop(); } else { startCrop(); } }).setAttribute("aria-pressed", "false"); }
      if (on && hasPic("alt")) { add("alt", "ppt-pb-alt", "Alt Text", "Alt Text", altBox); }
      if (on && (hasPic("size") || hasPic("crop") || hasPic("exact"))) { add("reset", "ppt-pb-reset", "Reset Picture &amp; Size", "Reset Picture & Size", function () { var p = at(); if (p) { endCrop(); p = resetPic(p); put(p, "The picture has its first size and shape again."); show(); } }); }
      var CT = on && MORE && hasPic("playback") ? MORE.clipTools({ add: add, menuButton: menuButton, at: at, put: put, "with": picWith, bar: tab }) : null;
      arrangeButtons();
      if (on) { add("del", "ppt-pb-del", "Delete", "Delete the picture (Delete key)", function () { put(null, "The picture is gone. Undo brings it back."); }); }
      ribbon = tab2;
      if (on && draws) {
        add("edit", "ppt-pb-edit", "Edit Text", "Edit Text: put the cursor in the shape", function () { if (one()) { typeIn(); } else { say("Click one shape first.", true); } });
        if (hasPic("fill")) { menuButton("fill", "Shape Fill", function () { return [["Colour", paints("fill", "Fill")], ["", [{ label: "No Fill", on: function (o) { return !o.fill; }, set: { fill: "" } }]]]; }); }
        if (hasPic("outline")) { menuButton("outline", "Shape Outline", function () { return [["Colour", paints("line", "Outline")], ["", [{ label: "No Outline", on: function (o) { return !o.line; }, set: { line: "" } }]], ["Weight", WEIGHTS.map(function (n) { return { label: n + " pt", on: function (o) { return !!o.line && o.wt === n; }, set: { wt: n } }; })]]; }); }
        if (hasPic("look")) { menuButton("look", "Text", function () { return [["Font Size", SIZES.filter(function (n) { return n >= 12; }).map(function (n) { return { label: String(n), on: function (o) { return o.ts === n; }, set: { ts: n } }; })], ["Font Color", paints("tc", "Text")], ["", [{ label: "Bold", on: function (o) { return o.b; }, flip: "b" }]]]; }); }
        if (MORE && hasPic("arrows")) {
          menuButton("arrows", "Arrows", function () { return [["Arrowhead", Object.keys(MORE.HEADS).map(function (k) { return { label: MORE.HEADS[k], on: function (o) { return isLine(o) && MORE.headOf(o) === k; }, go: function () { var p = at(); if (!isLine(p)) { say("Click one line or arrow first.", true); return; } put(picWith(p, { hd: k }), MORE.HEADS[k] + "."); } }; })]]; });
          menuButton("flip", "Flip", function () { return [["", ["Horizontal", "Vertical"].map(function (k) { return { label: "Flip " + k, go: function () { var p = at(); if (!isLine(p) && !MORE.isCall(p)) { say("Click one line, arrow or callout first.", true); return; } put(picWith(p, MORE.flipped(p, k === "Vertical")), "Flip " + k + "."); } }; })]]; });
        }
        sizeButtons("shape");
        if (MORE && hasPic("alt")) { add("alt2", "ppt-pb-alt", "Alt Text", "Alt Text", altBox); }
        placeButtons("shape");
        arrangeButtons();
        if (hasPic("shape")) { add("copy", "ppt-pb-copy", "Duplicate", "Duplicate (Ctrl + D)", copy1); }
        add("del2", "ppt-pb-del", "Delete", "Delete (Delete key)", function () { put(null, "It is gone. Undo brings it back."); });
      }
      ribbon = tab3;
      if (tabled) {
        if (hasPic("rows")) {
          tab3.appendChild(elx("span", "wd-picbar-name", "Table Layout"));
          [["above", "Insert Above", "Insert Above: a new row above this one"], ["below", "Insert Below", "Insert Below: a new row below this one"], ["left", "Insert Left", "Insert Left: a new column to the left of this one"], ["right", "Insert Right", "Insert Right: a new column to the right of this one"]].forEach(function (x) { add("t" + x[0], "ppt-pb-t" + x[0], x[1], x[2], function () { change(x[0]); }); });
          menuButton("tdel", "Delete", function () { return [["", [{ label: "Delete Rows", go: function () { change("delrow"); } }, { label: "Delete Columns", go: function () { change("delcol"); } }, { label: "Delete Table", go: function () { put(null, "The table is gone. Undo brings it back."); } }]]]; });
        }
        if (hasPic("talign")) { [["l", "Align Left"], ["c", "Center"], ["r", "Align Right"]].forEach(function (x) { add("t" + x[0], "ppt-pb-t" + x[0], x[1], x[1] + ": the column you are in", function () { var t = tbl(); if (t) { put(scope === "all" ? picWith(t, { al: t.al.replace(/./g, x[0]) }) : alignColumn(t, cell[1], x[0]), x[1] + (scope === "all" ? ": the whole table." : ": column " + (cell[1] + 1) + ".")); again1(); } }); }); }
        if (MORE && (hasPic("tshade") || hasPic("tvalign"))) {
          menuButton("tpick", "Select", function () { return [["", [["cell", "Select Cell"], ["col", "Select Column"], ["row", "Select Row"], ["all", "Select Table"]].map(function (x) { return { label: x[1], on: function () { return scope === x[0]; }, go: function () { scope = x[0]; endType(); show(); say(x[1].replace("Select ", "") + (scope === "all" ? "" : scope === "row" ? " " + (cell[0] + 1) : scope === "col" ? " " + (cell[1] + 1) : "") + " is selected."); } }; })]]; });
          if (hasPic("tvalign")) { [["", "Align Top"], ["m", "Align Middle"], ["b", "Align Bottom"]].forEach(function (x) { add("tv" + x[0], "ppt-pb-tv", x[1], x[1] + ": the selected cells", function () { var t = tbl(); if (t) { put(picWith(t, MORE.setCells(t, "va", x[0], scope, cell)), x[1] + "."); again1(); } }); }); }
        }
        if (hasPic("tsize")) { menuButton("tsize", "Font Size", function () { return [["", SIZES.filter(function (n) { return n >= 12 && n <= 40; }).map(function (n) { return { label: String(n), on: function (o) { return o.ts === n; }, go: function () { put(picWith(tbl(), { ts: n }), "All the words in the table are " + n + " pt."); } }; })]]; }); }
        if (hasPic("tstyle")) {
          tab3.appendChild(elx("span", "wd-picbar-name", "Table Design"));
          add("thead", "ppt-pb-thead", "Header Row", "Header Row: give the top row its own look", function () { var t = tbl(); if (t) { put(picWith(t, { hr: !t.hr }), "Header Row is " + (t.hr ? "off." : "on.")); again1(); } });
          menuButton("tstyle", "Table Styles", function () { return [["", Object.keys(TSTYLES).map(function (k) { return { label: TSTYLES[k], look: k, on: function (o) { return o.st === k; }, go: function () { put(picWith(tbl(), { st: k }), "Table style: " + TSTYLES[k] + "."); } }; })]]; });
        }
        if (MORE && hasPic("tshade")) { menuButton("tshade", "Shading", function () { var one1 = function (k, label, hex) { return { label: label, hex: hex, go: function () { put(picWith(tbl(), MORE.setCells(tbl(), "sh", k, scope, cell)), "Shading: " + label + "."); }, on: function (o) { return ((o.sh || [])[cell[0]] || [])[cell[1]] === k; } }; }; return [["Colour", Object.keys(PAINTS).map(function (k) { return one1(k, PAINTS[k][0], PAINTS[k][1]); })], ["", [one1("", "No Fill")]]]; }); }
        sizeButtons("table");
        if (MORE && hasPic("alt")) { add("alt3", "ppt-pb-alt", "Alt Text", "Alt Text", altBox); }
        placeButtons("table");
        if (tab3.children.length && !hasPic("rows")) { add("del3", "ppt-pb-del", "Delete Table", "Delete the table", function () { put(null, "The table is gone. Undo brings it back."); }); }
      }
      ribbon = tab4;
      if (charted) {
        tab4.appendChild(elx("span", "wd-picbar-name", "Chart Design"));
        if (hasPic("cdata")) { add("cdata", "ppt-pb-cdata", "Edit Data", "Edit Data: open the grid with the words and numbers", function () { if (sheetOn) { sheetOn = false; show(); } else { openSheet(); } }).setAttribute("aria-expanded", "false"); }
        if (hasPic("ctype")) { menuButton("ctype", "Change Chart Type", function () { return [["", Object.keys(CHARTS).map(function (k) { return { label: CHARTS[k], on: function (o) { return o.chart === k; }, go: function () { put(picWith(cht(), { chart: k }), "It is a " + CHARTS[k].toLowerCase() + " chart now, with the same words and numbers."); } }; })]]; }); }
        if (hasPic("celems")) {
          add("ctitle", "ppt-pb-ctitle", "Chart Title", "Chart Title: type the heading of the chart", titleBox);
          menuButton("celems", "Chart Elements", function () {
            var c = cht(), set = function (label, on, change, words) { return { label: label, on: on, go: function () { put(picWith(cht(), change), words); } }; };
            return [["", [set("Chart Title", function (o) { return !!chartTitle(o); }, { title: chartTitle(c) ? "" : null }, "The chart title is " + (chartTitle(c) ? "off." : "on.")), set("Legend", function (o) { return o.leg; }, { leg: !c.leg }, "The legend is " + (c.leg ? "off." : "on."))]]
            ].concat(MORE && hasPic("clabels") ? [] : [["Data Labels", [["", "None"], ["value", "Value"]].concat(c.chart === "pie" ? [["percent", "Percentage"]] : []).map(function (x) { return set(x[1], function (o) { return o.lab === x[0]; }, { lab: x[0] }, "Data labels: " + x[1] + "."); })]]);
          });
        }
        if (MORE) { var PIE = MORE.chartTools({ where: function () { return here().id; }, el: function () { return els()[chosen()[0]]; }, has: hasPic, add: add, chart: cht, put: put, "with": picWith, elx: elx, button: button, open: openBox, close: closeText, box: textBox, say: say, small: function () { return small; }, back: function () { if (at()) { frame.focus({ preventScroll: true }); } } }); }
        if (hasPic("alt")) { add("alt4", "ppt-pb-alt", "Alt Text", "Alt Text", altBox); }
        sizeButtons("chart");
        placeButtons("chart");
        add("del4", "ppt-pb-del", "Delete", "Delete the chart (Delete key)", function () { put(null, "The chart is gone. Undo brings it back."); });
      }
      ribbon = bar1;

      // Section 6: front and back, align, group
      function arrangeButtons() {
        if (!on) { return; }
        if (hasPic("order")) { add("front", "ppt-pb-front", "Bring to Front", "Bring to Front", function () { order(true); }); add("back", "ppt-pb-back", "Send to Back", "Send to Back", function () { order(false); }); }
        if (hasPic("lineup")) { menuButton("align", "Align", function () { return [["Align", ["Left", "Center", "Right", "Top", "Middle", "Bottom"].map(function (k) { return { label: "Align " + k, go: function () { lineUp(k); } }; })], ["Space out", ["Horizontally", "Vertically"].map(function (k) { return { label: "Distribute " + k, go: function () { spaceOut(k); } }; })]]; }); }
        if (hasPic("group")) { add("group", "ppt-pb-group", "Group", "Group (Ctrl + G)", function () { join(true); }); add("ungroup", "ppt-pb-ungroup", "Ungroup", "Ungroup (Ctrl + Shift + G)", function () { join(false); }); }
      }
      function order(front) { putAll(orderObjs(here().pics, chosen(), front), front ? "It is in front of the other objects now." : "It is behind the other objects now."); }
      function lineUp(k) { var n = unitsOf(here().pics, chosen()).length; putAll(alignObjs(here().pics, chosen(), k.toLowerCase()), n > 1 ? "Align " + k + ": the objects are in a line." : "Align " + k + ": it lines up with the slide. Select more than one object to line them up with each other."); }
      function spaceOut(k) { if (unitsOf(here().pics, chosen()).length < 3) { say("Select three or more objects first. With two objects there is only one gap.", true); return; } putAll(spaceObjs(here().pics, chosen(), k === "Vertically"), "The gaps between the objects are equal now."); }
      function join(yes) {
        var l = here().pics, c = chosen();
        if (yes && c.some(function (i) { return l[i].table; })) { say("A table cannot be in a group. PowerPoint has the same rule.", true); return; }
        if (yes && unitsOf(l, c).length < 2) { say(isUnit() && c.length > 1 ? "These objects are in one group already." : "Select two or more objects first. Hold Shift and click each one, or use the Selection Pane.", true); return; }
        if (!yes && !c.some(function (i) { return l[i].grp; })) { say("This is not a group.", true); return; }
        var k = sel.k;
        putAll(yes ? groupObjs(l, c) : ungroupObjs(l, c), yes ? "The objects are one group now. Drag one of them, and they all move." : "The objects are separate again.");
        sel = { id: here().id, k: k };
        show();
      }
      function copy1() {
        var l = here().pics, c = chosen(), n = l.length, i = st.at, next;
        if (!c.length) { return; }
        next = withPics(here(), copyObjs(l, c));
        setSlides(st.slides.map(function (x, k) { return k === i ? next : x; }), i);
        choose1(next.pics.map(function (o, k) { return k; }).slice(n));
        say("The copy is selected. Drag it to its place.");
      }
      function paints(key, word) { return Object.keys(PAINTS).map(function (k) { return { label: PAINTS[k][0], hex: PAINTS[k][1], word: word, on: function (o) { return o[key] === k; }, set: key === "fill" ? { fill: k } : key === "line" ? { line: k } : { tc: k } }; }); }
      function menuButton(k, label, groups) {   // a button that opens its choices under the buttons. A choice with "set" changes the selected shapes, one with "go" does its own work
        var b = add(k, "ppt-pb-menu wd-rb-menu ppt-pb-" + k, label, label, function (ev) {
          var was = b.getAttribute("aria-expanded") === "true";
          closeText();
          if (was || !at()) { return; }
          openBox(label);
          b.setAttribute("aria-expanded", "true");
          groups().forEach(function (g) {
            var row = elx("div", "wd-menu ppt-choices"), l = here().pics, mine = chosen().filter(function (i) { return l[i].shape || l[i].table || l[i].chart || k === "start"; });
            if (g[0]) { textBox.appendChild(elx("p", "ppt-choices-name", g[0])); }
            g[1].forEach(function (x) {
              var c = button("wd-opt", null, function () { closeText(); if (x.go) { x.go(); } else { dress1(x, label); } frame.focus({ preventScroll: true }); }), dot;
              if (x.look) { dot = elx("span", "ppt-tlook" + skinClass(here().skin)); dot.innerHTML = tableInside(readPics([{ table: [["", "", ""], ["", "", ""], ["", "", ""]], st: x.look, hr: tbl().hr }])[0]); dot.setAttribute("aria-hidden", "true"); c.appendChild(dot); }
              if (x.hex) { dot = elx("span", "wd-dot"); dot.style.background = x.hex; c.appendChild(dot); }
              c.appendChild(elx("span", null, x.label));
              if (x.on) { c.setAttribute("aria-pressed", String(mine.length > 0 && mine.every(function (i) { return x.on(l[i]); }))); }
              c.addEventListener("mousedown", function (e) { e.preventDefault(); });
              row.appendChild(c);
            });
            textBox.appendChild(row);
          });
          if (ev.detail === 0) { (textBox.querySelector('[aria-pressed="true"]') || textBox.querySelector(".wd-opt")).focus({ preventScroll: true }); }
        });
        b.setAttribute("aria-expanded", "false");
      }
      function dress1(x, label) {   // a weight needs an outline, so a shape without one gets it back
        var c = chosen(), yes = !c.every(function (i) { return !here().pics[i].shape || here().pics[i].b; });
        putAll(here().pics.map(function (o, i) { return c.indexOf(i) < 0 || !o.shape ? o : picWith(o, x.flip ? { b: yes } : x.set.wt && !o.line ? { wt: x.set.wt, line: "deep" } : x.set); }), x.flip ? "Bold is " + (yes ? "on." : "off.") : label + ": " + x.label + ".");
      }
      function shapeButtons(p, c) {
        if (!draws || !on || !p) { return; }
        B.edit.disabled = !p.shape || isLine(p);
        ["fill", "look"].forEach(function (k) { if (B[k]) { B[k].disabled = isLine(p); } });
        if (B.group) { [tab, tab2].forEach(function (t) { var u = t.querySelector(".ppt-pb-ungroup"); if (u) { u.disabled = !c.some(function (i) { return here().pics[i].grp; }); } }); }
      }

      // Typing in a shape. The words go into the data at every letter, and one word is one step for Undo, as in the text boxes of the layout
      function typeIn(all) {   // all: the words that are there already are selected
        var p = one() || tbl();
        if (!p) { return; }
        closeText();
        if (small && p.table) { show(); drawPanel(); all = panel.querySelectorAll(".ppt-tcell")[cell[0] * p.table[0].length + cell[1]]; all.focus({ preventScroll: true }); all.setSelectionRange(all.value.length, all.value.length); return; }
        typing = true;
        if (!small) { frame.appendChild(typeBox); } else { drawPanel(); }
        show();
        type.focus({ preventScroll: true });
        type.setSelectionRange(all === true ? 0 : wordsIn(p).length, wordsIn(p).length);
        if (p.table) { say("Row " + (cell[0] + 1) + ", column " + (cell[1] + 1) + ". Press Tab for the next cell."); }
        else if (!small) { say("Type the words. Press Esc when you are ready."); }
      }
      function endType() { if (typing) { typing = false; if (typeBox.parentNode === frame) { frame.removeChild(typeBox); } } }
      function syncType(p) {
        if (p.table) { syncCell(p); return; }
        if (cellMark.parentNode) { cellMark.parentNode.removeChild(cellMark); }
        type.maxLength = 400;
        if (!p.shape) { return; }
        type.setAttribute("aria-label", "Words in " + objName(p));
        if (type.value !== p.text) { type.value = p.text; }
        if (small) { typeBox.style.cssText = type.style.cssText = ""; return; }
        typeBox.style.cssText = insetStyle(SHAPES[p.shape][3]);
        type.style.cssText = wordStyle(p);
        type.style.height = "0";
        type.style.height = type.scrollHeight + "px";
      }
      type.addEventListener("input", function () {
        var p = one() || tbl(); if (p) { typedIn(p, clean(type.value)); }
      });
      function typedIn(p, now) {   // the words of a shape, or of the cell of a table, are now "now"
        var was = wordsIn(p), key = here().id + " " + objName(p) + (p.table ? " " + cell.join() : ""), i = st.at, c = chosen();
        if (now === was) { return; }
        var d = diff(was, now), bit = now.slice(d.a, d.y), kind = d.x === d.a ? "type" : bit ? "fix" : "cut";
        var goesOn = last && last.key === key && !redo.length && undo.length && (kind === "type" ? last.kind === "type" && !(/\S/.test(bit) && /\s$/.test(was.slice(0, d.a))) : kind === "fix" ? last.kind === "type" : last.kind === "cut");
        if (!goesOn) { keepOld(); }
        last = { key: key, kind: kind === "fix" ? "type" : kind };
        st.slides = st.slides.map(function (s, k) { return k === i ? withPics(s, s.pics.map(function (o, n) { return n !== c[0] ? o : o.table ? setCell(o, cell[0], cell[1], now) : picWith(o, { text: now }); })) : s; });
        changed();
      }

      // Section 7: tables
      function tableBox(e) {   // Insert > Table: point at the squares, or type the numbers (phones and keyboards)
        if (textBox.getAttribute("aria-label") === "Insert Table" && !textBox.hidden) { closeText(); return; }
        settle();
        leave();
        openBox("Insert Table");
        app.querySelector(".ppt-rb-table").setAttribute("aria-expanded", "true");
        var name = elx("p", "wd-tgrid-name", "Point at the squares, then click."), grid = elx("div", "wd-tgrid ppt-tsquares"), row = elx("p", "wd-savebox-buttons"), ok, cols, rows;
        var spot1 = function (ev) { var n = Array.prototype.indexOf.call(grid.children, ev.target); return n < 0 ? null : [n % MAX_COLS + 1, Math.floor(n / MAX_COLS) + 1]; };
        var num = function (label, most, v) {
          var l = elx("label", "wd-cmbox"), i = elx("input");
          i.type = "number"; i.min = "1"; i.max = String(most); i.value = String(v); i.inputMode = "numeric";
          l.appendChild(elx("span", null, label));
          l.appendChild(i);
          i.addEventListener("keydown", function (ev) { if (ev.key === "Enter") { ev.preventDefault(); ok.click(); } });
          row.appendChild(l);
          return i;
        };
        grid.setAttribute("aria-hidden", "true");   // the number boxes do the same job
        for (var k = 0; k < MAX_COLS * MAX_ROWS; k++) { grid.appendChild(elx("span", "wd-tsq")); }
        grid.addEventListener("mouseover", function (ev) {
          var x = spot1(ev);
          if (!x) { return; }
          Array.prototype.forEach.call(grid.children, function (q, n) { q.classList.toggle("is-on", n % MAX_COLS < x[0] && Math.floor(n / MAX_COLS) < x[1]); });
          name.textContent = x[0] + "x" + x[1] + " Table (" + plural(x[0], "column") + ", " + plural(x[1], "row") + ")";
        });
        grid.addEventListener("click", function (ev) { var x = spot1(ev); if (x) { insertTab(x[0], x[1]); } });
        textBox.appendChild(name);
        textBox.appendChild(grid);
        cols = num("Number of columns", MAX_COLS, 3);
        rows = num("Number of rows", MAX_ROWS, 3);
        ok = button("quiz-button ppt-table-ok", "OK", function () {
          var c = Math.round(Number(cols.value)), n = Math.round(Number(rows.value));
          if (!(c >= 1 && c <= MAX_COLS && n >= 1 && n <= MAX_ROWS)) { say("On these practice slides, a table can have 1 to " + MAX_COLS + " columns and 1 to " + MAX_ROWS + " rows.", true); return; }
          insertTab(c, n);
        });
        row.appendChild(ok);
        row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { closeText(); toSlide(); }));
        textBox.appendChild(row);
        if (e && e.detail === 0) { cols.focus({ preventScroll: true }); cols.select(); }
      }
      function insertTab(c, n) {
        var i = st.at, s = insertTable(here(), c, n);
        if (sorting) { setView(false); }
        setSlides(st.slides.map(function (x, k) { return k === i ? s : x; }), i);
        select(s.pics.length - 1);
        cell = [0, 0];
        typeIn();
        say("The table has " + plural(c, "column") + " and " + plural(n, "row") + ". The cursor is in the first cell.");
      }
      function cellBox(t) {   // the place of the cell in the table: left, top, right, bottom, from 0 to 1
        var h = rowHeights(t), top = h.slice(0, cell[0]).reduce(function (a, b) { return a + b; }, 0), n = t.table[0].length;
        return [cell[1] / n, top / t.h, (cell[1] + 1) / n, (top + h[cell[0]]) / t.h];
      }
      function cellAt(x, y) {   // the cell under the mouse or finger
        var t = tbl(), r = frame.getBoundingClientRect(), down = (y - r.top) / r.height * t.h, n = 0;
        rowHeights(t).slice(0, -1).some(function (h) { down -= h; if (down < 0) { return true; } n++; return false; });
        scope = "cell";
        cell = [n, Math.max(0, Math.min(t.table[0].length - 1, Math.floor((x - r.left) / r.width * t.table[0].length)))];
        last = null;
      }
      function cellNote(t, r, c) { return "Row " + (r + 1) + ", column " + (c + 1) + (t.hr && r && t.table[0][c].trim() ? ", " + t.table[0][c] : ""); }
      function syncCell(t) {   // called by show(): the mark around the cell, and the typing box over it
        cell = [Math.min(cell[0], t.table.length - 1), Math.min(cell[1], t.table[0].length - 1)];
        var r = insetStyle(cellBox(t)), el = els()[chosen()[0]].querySelectorAll(".ppt-td")[cell[0] * t.table[0].length + cell[1]], look = getComputedStyle(el);
        cellMark.style.cssText = scope === "cell" ? r : insetStyle(scope === "all" ? [0, 0, 1, 1] : scope === "row" ? [0, cellBox(t)[1], 1, cellBox(t)[3]] : [cellBox(t)[0], 0, cellBox(t)[2], 1]);
        if (cellMark.parentNode !== frame) { frame.insertBefore(cellMark, frame.firstChild); }
        ["l", "c", "r"].forEach(function (k) { if (B["t" + k]) { B["t" + k].setAttribute("aria-pressed", String(t.al.charAt(cell[1]) === k)); } });
        if (B.thead) { B.thead.setAttribute("aria-pressed", String(t.hr)); }
        if (small) { Array.prototype.forEach.call(panel.querySelectorAll(".ppt-tcell"), function (x, i) { var v = t.table[Math.floor(i / t.table[0].length)][i % t.table[0].length].replace(/\n/g, " "); if (x.value !== v) { x.value = v; } }); return; }
        type.maxLength = CELL_MAX;
        type.setAttribute("aria-label", cellNote(t, cell[0], cell[1]) + " of " + objName(t));
        if (type.value !== wordsIn(t)) { type.value = wordsIn(t); }
        if (!typing) { return; }
        typeBox.style.cssText = r;
        type.style.cssText = "font-size:" + cm2(t.ts / 9.6) + "cqw;font-weight:" + look.fontWeight + ";color:" + look.color + ";text-align:" + look.textAlign;
        type.style.height = "0";
        type.style.height = type.scrollHeight + "px";
        el.classList.add("is-typing");
      }
      function again1() { if (typing) { type.focus({ preventScroll: true }); } }   // after a button, the cursor is still in its cell
      function change(what) {   // Table Layout: insert or delete at the cell with the cursor
        var t = tbl(), was = typing || small && panel.contains(DOC.activeElement), n = t && editTable(t, what, cell[0], cell[1]);
        if (!t) { say("Click a cell in the table first.", true); return; }
        if (typeof n === "string") { say(n, true); return; }
        if (what === "below") { cell = [cell[0] + 1, cell[1]]; } else if (what === "right") { cell = [cell[0], cell[1] + 1]; }
        put(n, { above: "There is a new row above.", below: "There is a new row below.", left: "There is a new column on the left.", right: "There is a new column on the right.", delrow: "The row is gone. Undo brings it back.", delcol: "The column is gone. Undo brings it back." }[what]);
        if (small) { drawPanel(); }
        if (was) { n = status.textContent; typeIn(); say(n); }
      }
      function nextCell(back) {   // Tab and Shift + Tab
        var t = tbl(), wide = t.table[0].length, n = cell[0] * wide + cell[1] + (back ? -1 : 1);
        if (n < 0) { return; }
        if (n >= t.table.length * wide) {
          if (t.table.length >= MAX_ROWS) { say(editTable(t, "below", 0, 0), true); return; }
          cell = [t.table.length - 1, 0];
          change("below");
          say("That was the last cell, so Tab made a new row.");
          return;
        }
        cell = [Math.floor(n / wide), n % wide];
        last = null;
        typeIn(true);
      }
      function cellKey(k, shift) {   // a key while the cursor is in a cell. true: it went to another cell
        var t = tbl(), a = type.selectionStart, z = type.selectionEnd, to = null;
        if (!t) { return false; }
        if (k === "tab") { nextCell(shift); return true; }
        if (small || shift || a !== z) { return false; }
        if (/^arrow(up|down)$/.test(k) && cellLines(t, cell[0], cell[1]).length < 2) { to = [cell[0] + (k === "arrowup" ? -1 : 1), cell[1]]; }
        else if (k === "arrowleft" && a === 0) { to = [cell[0], cell[1] - 1]; }
        else if (k === "arrowright" && a === type.value.length) { to = [cell[0], cell[1] + 1]; }
        if (!to || !t.table[to[0]] || t.table[to[0]][to[1]] === undefined) { return false; }
        cell = to;
        last = null;
        typeIn();
        return true;
      }
      function tablePanel() {   // phones: all the cells as boxes under the slide, at a size that you can read and tap
        var t = tbl(), head = elx("p", "ppt-panel-head"), keys = elx("span", "ppt-panel-keys"), grid = elx("div", "ppt-tcells"), b;
        head.appendChild(elx("span", null, "Cells of " + objName(t)));
        b = button("ppt-panel-done ppt-panel-tab", "Tab", function () { nextCell(false); });
        b.setAttribute("aria-label", "Tab: go to the next cell");
        b.addEventListener("mousedown", function (e) { e.preventDefault(); });   // the keyboard stays open
        keys.appendChild(b);
        keys.appendChild(button("ppt-panel-done", "Done", function () { if (DOC.activeElement) { DOC.activeElement.blur(); } leave(); drawPanel(); }));
        head.appendChild(keys);
        grid.style.gridTemplateColumns = "repeat(" + t.table[0].length + ", minmax(5rem, 1fr))";
        t.table.forEach(function (row, r) {
          row.forEach(function (x, c) {
            var i = elx("input", "ppt-tcell" + (t.hr && !r ? " is-head" : ""));
            i.type = "text"; i.maxLength = CELL_MAX; i.autocomplete = "off"; i.value = x.replace(/\n/g, " ");
            i.setAttribute("aria-label", cellNote(t, r, c));
            i.addEventListener("focus", function () { if (cell.join() !== r + "," + c) { cell = [r, c]; last = null; } if (tbl()) { show(); } });
            i.addEventListener("input", function () { var now = tbl(); if (now) { cell = [r, c]; typedIn(now, clean(i.value)); } });
            grid.appendChild(i);
          });
        });
        panel.appendChild(head);
        panel.appendChild(grid);
      }

      // Section 7: charts. The grid with the numbers is under the slide, like the small Excel window of PowerPoint. Its boxes are made once and never drawn again, so the cursor (and the keyboard of a phone) stays
      function chartsBox() {   // Insert > Chart
        var was = !gallery.hidden && gallery.getAttribute("data-what") === "chart";
        closeGallery();
        if (was) { return; }
        closeText();
        settle();
        leave();
        gallery.textContent = "";
        gallery.setAttribute("data-what", "chart");
        gallery.setAttribute("role", "group");
        gallery.setAttribute("aria-label", "Insert Chart");
        gallery.appendChild(elx("p", "ppt-gallery-title", "Choose a chart for slide " + (st.at + 1)));
        Object.keys(CHARTS).forEach(function (k) {
          var b = button("ppt-lay ppt-pick-chart", null, function () { insert4(k); });
          b.innerHTML = '<svg viewBox="0 0 40 24" aria-hidden="true">' + (MORE && MORE.CHART_PICS[k] ? MORE.CHART_PICS[k] : k === "pie" ? '<circle class="ppt-c1" cx="20" cy="12" r="11"/><path class="ppt-c2" d="M20 12V1A11 11 0 0 1 28 19.6Z"/><path class="ppt-c3" d="M20 12V1A11 11 0 0 0 9.8 8Z"/>' : '<path class="ppt-gridline is-axis" d="M4 23H36"/><rect class="ppt-c1" x="7" y="9" width="6" height="14"/><rect class="ppt-c1" x="17" y="3" width="6" height="20"/><rect class="ppt-c1" x="27" y="13" width="6" height="10"/>') + "</svg><span>" + CHARTS[k] + "</span>";
          b.setAttribute("data-pick", k);
          gallery.appendChild(b);
        });
        gallery.hidden = false;
        app.querySelector(".ppt-rb-chart").setAttribute("aria-expanded", "true");
        gallery.querySelector("button").focus({ preventScroll: true });
      }
      function insert4(k) {
        var i = st.at, s = insertChart(here(), k);
        if (sorting) { setView(false); }
        setSlides(st.slides.map(function (x, n) { return n === i ? s : x; }), i);
        select(s.pics.length - 1);
        openSheet();
        say("The chart is on the slide with sample words and numbers. Type your own in the grid under the slide.");
      }
      function openSheet() {
        if (!cht()) { say("Click the chart first.", true); return; }
        closeText();
        sheetOn = true;
        spot4 = [1, 0];
        last = null;
        show();
        sheet.scrollIntoView({ block: "nearest" });
        if (!small) { cellBox4(1, 0).focus({ preventScroll: true }); }   // on a phone, a tap opens the keyboard
      }
      function cellBox4(r, c) { return sheet.querySelectorAll(".ppt-dcell")[r * (MAX_SERIES + 1) + c]; }
      function makeSheet() {
        var head = elx("p", "ppt-panel-head"), grid = elx("div", "ppt-dgrid"), row = elx("p", "wd-savebox-buttons"), keep = function (b) { b.addEventListener("mousedown", function (e) { e.preventDefault(); }); return b; };
        sheet.setAttribute("role", "group");
        head.appendChild(elx("span", "ppt-sheet-name"));
        head.appendChild(button("ppt-panel-done ppt-sheet-close", "Close", function () { sheetOn = false; show(); if (at()) { frame.focus({ preventScroll: true }); } }));
        grid.appendChild(elx("span", "ppt-dhead"));
        LETTERS.split("").forEach(function (x) { grid.appendChild(elx("span", "ppt-dhead", x)); });
        for (var r = 0; r <= MAX_CATS; r++) {
          grid.appendChild(elx("span", "ppt-dhead", String(r + 1)));
          for (var c = 0; c <= MAX_SERIES; c++) { grid.appendChild(dataCell(r, c)); }
        }
        row.appendChild(keep(button("quiz-button pdf-secondary ppt-delrow", "Delete Row", function () { cut4("row"); })));
        row.appendChild(keep(button("quiz-button pdf-secondary ppt-delcol", "Delete Column", function () { cut4("column"); })));
        [head, grid, row].forEach(function (x) { sheet.appendChild(x); });
        if (MORE && cfg.sheets) { var DF = MORE.dataFile({ elx: elx, button: button, say: say, files: cfg.sheets, chart: cht, put: put, "with": picWith }); row.appendChild(DF.open); row.appendChild(DF.paste); sheet.appendChild(DF.el); }   // a data file to copy from
      }
      function dataCell(r, c) {
        var i = elx("input", "ppt-dcell"), fresh = false;
        i.type = "text"; i.maxLength = 40; i.autocomplete = "off";
        if (r && c) { i.inputMode = "decimal"; }
        i.addEventListener("focus", function () { if (spot4.join() !== r + "," + c) { last = null; } spot4 = [r, c]; fresh = true; i.select(); });
        i.addEventListener("click", function () { if (fresh && i.selectionStart === i.selectionEnd) { i.select(); } fresh = false; });   // typing in a cell that you just clicked replaces what was there, as in PowerPoint
        i.addEventListener("input", function () { fresh = false; typed4(r, c, clean(i.value)); });
        return i;
      }
      function typed4(r, c, now) {   // one cell is one step for Undo
        var o = cht(), key = o && here().id + " " + objName(o) + " " + r + "," + c, n = st.at, k = chosen()[0], next;
        if (!o) { return; }
        if (!(last && last.key === key && !redo.length && undo.length)) { keepOld(); }
        last = { key: key, kind: "type" };
        next = setGrid(o, r, c, now);
        st.slides = st.slides.map(function (s, i) { return i === n ? withPics(s, s.pics.map(function (q, j) { return j === k ? next : q; })) : s; });
        changed();
        if (r && c && now.trim() && numOf(now) === null) { say("Type only the number in this cell, such as 12.", true); }
      }
      function cut4(what) {
        var o = cht(), n = o && cutGrid(o, what, spot4[0], spot4[1]);
        if (!o) { return; }
        if (typeof n === "string") { say(n, true); return; }
        put(n, what === "row" ? "Row " + (spot4[0] + 1) + " is gone. Undo brings it back." : "Column " + LETTERS.charAt(spot4[1]) + " is gone. Undo brings it back.");
      }
      function syncSheet() {   // called by show(): the grid of the selected chart, with one empty row and column to type in
        var o = cht(), i;
        if (!o) { sheetOn = false; }
        if (B.cdata) { B.cdata.setAttribute("aria-expanded", String(sheetOn)); }
        if (!sheetOn) { if (!sheet.hidden) { i = sheet.contains(DOC.activeElement); sheet.hidden = true; if (i) { slideEl.focus({ preventScroll: true }); } } return; }
        if (!sheet.firstChild) { makeSheet(); }
        sheet.hidden = false;
        sheet.setAttribute("aria-label", "Grid with the data of " + objName(o));
        sheet.querySelector(".ppt-sheet-name").textContent = "Data of " + objName(o);
        var high = o.data.length, wide = o.data[0].length, cols = Math.min(MAX_SERIES + 1, wide + 1), grid = sheet.querySelector(".ppt-dgrid");
        grid.style.gridTemplateColumns = "1.7rem minmax(6.2rem, 1.5fr) repeat(" + (cols - 1) + ", minmax(3.6rem, 1fr))";
        Array.prototype.forEach.call(grid.children, function (x, n) { var r = Math.floor(n / (MAX_SERIES + 2)) - 1, c = n % (MAX_SERIES + 2) - 1; x.hidden = r > high || c >= cols; });
        Array.prototype.forEach.call(sheet.querySelectorAll(".ppt-dcell"), function (x, n) {
          var r = Math.floor(n / (MAX_SERIES + 1)), c = n % (MAX_SERIES + 1), v = (o.data[r] || [])[c] || "", inside = r < high && c < wide;
          if (x.value !== v) { x.value = v; }
          x.className = "ppt-dcell" + (inside ? " is-in" : "") + (r && c ? " is-num" : " is-head") + (r && c && v.trim() && numOf(v) === null ? " is-bad" : "") + (inside && o.chart === "pie" && c > 1 ? " is-spare" : "");
          x.setAttribute("aria-label", "Cell " + LETTERS.charAt(c) + (r + 1) + (r && c && inside ? ", " + (o.data[r][0].trim() || "no category") + ", " + (o.data[0][c].trim() || "no series name") : ""));
        });
      }
      function key4(e, k) {   // a key in the grid. true: it went to another cell
        var n = Array.prototype.indexOf.call(sheet.querySelectorAll(".ppt-dcell"), e.target), r = Math.floor(n / (MAX_SERIES + 1)) + (k === "arrowup" || k === "enter" && e.shiftKey ? -1 : 1), to = n >= 0 && /^(enter|arrowup|arrowdown)$/.test(k) && r >= 0 && r <= MAX_CATS && cellBox4(r, n % (MAX_SERIES + 1));
        if (k === "escape") { sheetOn = false; show(); if (at()) { frame.focus({ preventScroll: true }); } return true; }
        if (to && !to.hidden) { to.focus(); return true; }
        return k === "enter" && n >= 0;
      }
      function titleBox() {
        var o = cht(), l = elx("label", "wd-field ppt-titlefield"), t = elx("input"), row = elx("p", "wd-savebox-buttons"), ok;
        if (!o) { return; }
        openBox("Chart Title");
        l.appendChild(elx("span", null, "Say what the chart shows"));
        t.type = "text"; t.maxLength = 80; t.value = chartTitle(o); t.autocomplete = "off";
        l.appendChild(t);
        ok = button("quiz-button ppt-title-ok", "OK", function () {
          var v = clean(t.value).replace(/\s+/g, " ").trim();
          closeText();
          if (v !== chartTitle(o)) { put(picWith(cht() || o, { title: v }), v ? "The chart has a new title." : "The chart has no title now."); } else { say("The title is the same as before."); }
          if (at()) { frame.focus({ preventScroll: true }); }
        });
        t.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok.click(); } });
        row.appendChild(ok);
        row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { closeText(); if (at()) { frame.focus({ preventScroll: true }); } }));
        textBox.appendChild(l);
        textBox.appendChild(row);
        t.focus({ preventScroll: !small });
        t.select();
      }

      // The Selection Pane: the object in front is at the top of the list, as in PowerPoint. The button beside a name adds the object to the selection, for phones and keyboards
      function togglePane() { pane.hidden = !pane.hidden; pane._html = ""; app.querySelector(".ppt-rb-pane").setAttribute("aria-pressed", String(!pane.hidden)); if (!pane.hidden) { drawPane(); say("The Selection Pane is open under the slide."); } }
      function drawPane() {
        var l = here().pics, c = chosen(), focus = pane.contains(DOC.activeElement) && DOC.activeElement.getAttribute("data-row"), html = JSON.stringify([l, c]);
        if (pane._html === html) { return; }
        pane._html = html;
        pane.textContent = "";
        pane.setAttribute("role", "group");
        pane.setAttribute("aria-label", "Selection Pane");
        pane.appendChild(elx("p", "ppt-pane-title", "Selection Pane"));
        if (!l.length) { pane.appendChild(elx("p", "ppt-pane-note", "There are no objects on this slide yet.")); return; }
        l.map(function (o, i) { return i; }).reverse().forEach(function (i) {
          var o = l[i], row = elx("div", "ppt-pane-row"), picked = c.indexOf(i) >= 0, name = objName(o), a, b;
          a = button("ppt-pane-name", null, function (e) { if (e.shiftKey || e.ctrlKey || e.metaKey) { more(i); } else { choose1(withMates(here().pics, [i]), true); } });
          a.appendChild(elx("strong", null, name));
          a.appendChild(DOC.createTextNode((o.shape && o.text.trim() ? " \u201c" + short(o.text) + "\u201d" : "") + (o.grp ? " (in a group)" : "")));
          b = button("ppt-pane-add", picked ? "\u2713" : "+", function () { more(i); });
          b.setAttribute("aria-label", (picked ? "Take away from the selection: " : "Add to the selection: ") + name);
          b.title = picked ? "Take away from the selection" : "Add to the selection";
          a.setAttribute("aria-pressed", String(picked));
          a.setAttribute("data-row", "a" + i);
          b.setAttribute("data-row", "b" + i);
          row.appendChild(a);
          row.appendChild(b);
          pane.appendChild(row);
        });
        pane.appendChild(elx("p", "ppt-pane-note", "Front at the top, back at the bottom. Click + to select one more."));
        if (focus && pane.querySelector('[data-row="' + focus + '"]')) { pane.querySelector('[data-row="' + focus + '"]').focus({ preventScroll: true }); }
      }
      function more(i) { var l = here().pics, c = chosen(), mates = withMates(l, [i]); choose1(c.indexOf(i) >= 0 ? c.filter(function (x) { return mates.indexOf(x) < 0; }) : withMates(l, c.concat([i])), true); }
      function shapesBox() {   // Insert > Shapes
        var was = !gallery.hidden && gallery.getAttribute("data-what") === "shape";
        closeGallery();
        if (was) { return; }
        closeText();
        settle();
        leave();
        gallery.textContent = "";
        gallery.setAttribute("data-what", "shape");
        gallery.setAttribute("role", "group");
        gallery.setAttribute("aria-label", "Shapes");
        gallery.appendChild(elx("p", "ppt-gallery-title", "Choose a shape for slide " + (st.at + 1)));
        (cfg.shapes || Object.keys(SHAPES).slice(1).filter(function (k) { return !/^ab/.test(k) || hasPic("action"); })).forEach(function (k) {
          var b = button("ppt-lay ppt-pick-shape", null, function () { insertObj(k); }), d = SHAPES[k];
          b.innerHTML = '<svg viewBox="-0.3 -0.3 ' + (d[1] + 0.6) + " " + (d[2] * (k === "bubble" ? 1.13 : 1) + 0.6) + '" aria-hidden="true"><path d="' + outlineOf(k, d[1], d[2]) + '"/></svg><span>' + d[0] + "</span>";
          b.setAttribute("data-pick", k);
          gallery.appendChild(b);
        });
        gallery.hidden = false;
        app.querySelector(".ppt-rb-shape").setAttribute("aria-expanded", "true");
        gallery.querySelector("button").focus({ preventScroll: true });
      }
      function insertObj(k) {
        var i = st.at, s = insertShape(here(), k);
        if (sorting) { setView(false); }
        setSlides(st.slides.map(function (x, n) { return n === i ? s : x; }), i);
        select(s.pics.length - 1);
        if (k === "text") { typeIn(); }
        if (/^ab/.test(k)) { say(SHAPES[k][0] + " is on the slide. Choose what it does."); openLink(true, MORE.AB_START[k]); return; }   // PowerPoint opens Action Settings too
        say(SHAPES[k][0] + (k === "text" ? ": type your words." : ": the shape is on the slide, and it is selected." + (MORE && MORE.isLine({ shape: k }) ? " Drag an end to change it." : " Type to add words.")));
      }

      function startCrop() {
        openBox("Crop");
        var row = elx("p", "wd-savebox-buttons");
        textBox.appendChild(elx("p", "ppt-cropnote", "Drag the black handles inwards, or use these buttons."));
        ["left", "top", "right", "bottom"].forEach(function (k, i) { var b = button("quiz-button pdf-secondary ppt-crop-" + k, "Crop " + k, function () { var p = at(); if (p) { put(cropped(p, i, 5), "A little more is hidden at the " + k + "."); } }); b.addEventListener("mousedown", function (e) { e.preventDefault(); }); row.appendChild(b); });
        row.appendChild(button("quiz-button ppt-crop-done", "Done", stopCrop));
        textBox.appendChild(row);
        cropping = true;
        show();
        say("Crop is on.");
      }
      function stopCrop() { endCrop(); show(); if (at()) { frame.focus({ preventScroll: true }); } say("Cropping has finished. The hidden parts are still in the file."); }
      function altBox() {
        var p = at();
        if (!p) { return; }
        endCrop();
        show();
        openBox("Alt Text");
        var thing = p.chart ? "chart" : p.table ? "table" : isLine(p) ? "line" : p.shape ? "shape" : "picture", l = elx("label", "wd-field wd-altfield"), t = elx("textarea"), d = elx("label", "wd-tick"), c = elx("input"), row = elx("p", "wd-savebox-buttons");
        l.appendChild(elx("span", null, "Describe the " + thing + " for someone who cannot see it"));
        t.rows = 2; t.maxLength = 250; t.value = p.alt || ""; t.disabled = !!p.deco;
        c.type = "checkbox"; c.checked = !!p.deco;
        d.hidden = !!p.table;
        l.appendChild(t);
        d.appendChild(c);
        d.appendChild(elx("span", null, "Mark as decorative"));
        c.addEventListener("change", function () { t.disabled = c.checked; });
        row.appendChild(button("quiz-button ppt-alt-ok", "Done", function () {
          var a = clean(t.value).replace(/\s+/g, " ").trim(), n = picWith(at() || p, { alt: c.checked ? "" : a, deco: c.checked });
          closeText();
          put(n, n.deco ? "The " + thing + " is marked as decorative." : a ? "The alt text is saved." : "The " + thing + " has no alt text.");
          if (at()) { frame.focus({ preventScroll: true }); }
        }));
        row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { closeText(); if (at()) { frame.focus({ preventScroll: true }); } }));
        [l, d, row].forEach(function (x) { textBox.appendChild(x); });
        if (!t.disabled) { t.focus({ preventScroll: small ? false : true }); }
      }
      function choose(kind) {   // Insert > Pictures. kind: "video" or "audio", for Insert > Video and Insert > Audio
        kind = kind || "pic";
        var was = !gallery.hidden && gallery.getAttribute("data-what") === kind;
        closeGallery();
        if (was) { return; }
        closeText();
        settle();
        leave();
        gallery.textContent = "";
        gallery.setAttribute("data-what", kind);
        gallery.setAttribute("role", "group");
        gallery.setAttribute("aria-label", kind === "pic" ? "Pictures" : kind === "video" ? "Videos" : "Sounds");
        gallery.appendChild(elx("p", "ppt-gallery-title", kind === "pic" ? "Choose a picture for slide " + (st.at + 1) : (kind === "video" ? "This Device: choose a video for slide " : "Audio on My PC: choose a sound for slide ") + (st.at + 1)));
        (kind === "pic" ? cfg.pics || Object.keys(PICS).filter(function (k) { return !MORE || !MORE.MEDIA[k]; }) : (cfg.media || Object.keys(MORE.MEDIA)).filter(function (k) { return MORE.MEDIA[k][3] === kind; })).forEach(function (k) {
          var b = button("ppt-lay ppt-pick-pic", null, function () { insert1(k); }), i = elx("img");
          i.src = picSrc(k);
          i.alt = "";
          b.setAttribute("data-pick", k);
          b.appendChild(i);
          b.appendChild(elx("span", null, PICS[k][0]));
          gallery.appendChild(b);
        });
        gallery.hidden = false;
        app.querySelector(".ppt-rb-" + kind).setAttribute("aria-expanded", "true");
        gallery.querySelector("button").focus({ preventScroll: true });
      }
      function insert1(k) {
        var i = st.at, s = insertPic(here(), k), p = s.pics[s.pics.length - 1];
        setSlides(st.slides.map(function (x, n) { return n === i ? s : x; }), i);
        select(s.pics.length - 1);
        say(PICS[k][0] + (MORE && MORE.isClip(p) ? ": the clip is " : ": the picture is ") + (p.box ? "in the empty box" : "in the middle of the slide") + ", and it is selected.");
      }

      return {
        chosen: chosen, isUnit: isUnit, select: select, at: at, tbl: tbl, tablePanel: tablePanel, tableBox: tableBox, leave: leave, draw: draw1, choose: choose, insert: insertObj, shapes: shapesBox, charts: chartsBox, togglePane: togglePane, type: type, one: one, typeIn: typeIn,
        put: put,
        focus: function () { if (at() && !typing) { frame.focus({ preventScroll: true }); } },
        menu: function (e) {   // a right-click on an object. true: there is a menu for it
          var i = on && (draws || tabled || charted) ? under(e) : -1, its;
          if (i < 0 || e.target === type) { return false; }
          if (chosen().indexOf(i) < 0) { select(i); }
          if (tbl()) { cellAt(e.clientX, e.clientY); show(); }
          its = [one() && ["Edit Text", "", function () { typeIn(); }], hasPic("link") && at() && !at().many && !at().table && !isLine(at()) && [at().ln ? "Edit Link" : "Link", "", function () { openLink(); }], hasPic("link") && at() && at().ln && ["Remove Link", "", unlink], MORE && hasPic("alt") && !cht() && at() && !at().many && ["View Alt Text", "", altBox], hasPic("exact") && FP && FP.el.hidden && ["Size and Position", "", FP.toggle]].concat(tbl() && hasPic("rows") ? [["Insert Above", "above"], ["Insert Below", "below"], ["Insert Left", "left"], ["Insert Right", "right"], ["Delete Rows", "delrow"], ["Delete Columns", "delcol"]].map(function (x) { return [x[0], "", function () { change(x[1]); }]; }) : [], cht() ? [hasPic("cdata") && ["Edit Data", "", openSheet], hasPic("ctype") && ["Change Chart Type", "", function () { B.ctype.click(); }], hasPic("alt") && ["Edit Alt Text", "", altBox]] : [], [ hasPic("order") && ["Bring to Front", "", function () { order(true); }], hasPic("order") && ["Send to Back", "", function () { order(false); }], hasPic("group") && chosen().length > 1 && ["Group", "", function () { join(true); }],
            hasPic("group") && chosen().length > 1 && ["Ungroup", "", function () { join(false); }], [tbl() ? "Delete Table" : "Delete", "", function () { put(null, "It is gone. Undo brings it back."); }]]).filter(Boolean);
          openMenu(e.clientX, e.clientY, its);
          return true;
        },
        down: function (e) {   // the mouse or a finger on the slide
          var x = on && e.button === 0 && e.target.closest(".ppt-pic"), h = e.target.closest(".ppt-frame"), i, d, more1 = e.shiftKey || e.ctrlKey || e.metaKey;
          lastTouch = e.pointerType;
          if (e.target === type) { return; }
          if (e.button !== 0 && (h || e.target.closest(".ppt-pic"))) { return; }
          d = e.target.getAttribute("data-h") || "";
          i = (draws || tabled || charted) && !cropping && !d && (h || x) ? under(e) : -1;
          if (i >= 0 && more1) { e.preventDefault(); toggle(i); }
          else if (h && at() && (i < 0 || chosen().indexOf(i) >= 0)) { e.preventDefault(); if (typing) { endType(); show(); i = -1; } frame.focus({ preventScroll: true }); start1(e, d || PIE && PIE.grab(e) || ""); hold.again = i; }
          else if (h && i >= 0) { e.preventDefault(); select(i); start1(e, ""); }
          else if (x && e.pointerType !== "touch") { e.preventDefault(); select(Number(x.getAttribute("data-pic"))); start1(e, ""); }   // a finger may be scrolling the page, so it selects with a tap first
          else if (!x) { leave(); if (small) { drawPanel(); } }
        },
        click: function (e) { var x = on && e.target.closest(".ppt-pic"); if (x && (lastTouch !== "mouse" || !draws && !tabled && !charted)) { select(Number(x.getAttribute("data-pic"))); if (tbl()) { cellAt(e.clientX, e.clientY); if (small) { show(); } else { typeIn(); } } } return !!x || !!e.target.closest(".ppt-frame"); },
        key: function (e, k) {   // true: the key was for a picture
          var x = e.target.closest(".ppt-pic"), p = at(), by = e.ctrlKey || e.metaKey ? 0.05 : 0.2, go = { arrowleft: [-by, 0], arrowright: [by, 0], arrowup: [0, -by], arrowdown: [0, by] }[k];
          if (e.target.classList.contains("ppt-tcell") && (k === "tab" || k === "enter")) { nextCell(k === "tab" && e.shiftKey); return true; }
          if (e.target.classList.contains("ppt-tcell")) { return false; }
          if (sheet.contains(e.target)) { return key4(e, k); }
          if (e.target === type && !e.ctrlKey && !e.metaKey && !e.altKey && cellKey(k, e.shiftKey)) { return true; }
          if (e.target === type) { if (k === "escape") { endType(); show(); if (small) { type.blur(); } frame.focus({ preventScroll: true }); return true; } return false; }
          if (on && x && (k === "enter" || k === " ")) { if (e.shiftKey && draws) { toggle(Number(x.getAttribute("data-pic"))); } else { select(Number(x.getAttribute("data-pic"))); } return true; }
          if (hasPic("pane") && e.altKey && k === "f10") { togglePane(); return true; }
          if (draws && (e.ctrlKey || e.metaKey) && e.code === "KeyG" && hasPic("group") && !e.target.closest(".wd-page")) { if (p) { join(!e.shiftKey); } else { say("Select two or more objects first.", true); } return true; }
          if (k === "escape" && hold) { drop(false); return true; }
          if (k === "escape" && cropping) { stopCrop(); return true; }
          if (p && go && e.target.classList.contains("ppt-h-tip")) { put(picWith(p, MORE.pulled(p, "tip", go[0], go[1])), "The tip has moved."); frame.querySelector(".ppt-h-tip").focus({ preventScroll: true }); return true; }
          if (!p || e.target !== frame && e.target !== slideEl) { return false; }
          if (go && !cropping) { put(picWith(p, { x: p.x + go[0], y: p.y + go[1] }), p.pic ? "The picture has moved." : p.many ? "The objects have moved." : objName(p) + " has moved."); return true; }
          if (k === "delete" || k === "backspace") { put(null, (p.pic ? "The picture is" : p.many ? "The objects are" : objName(p) + " is") + " gone. Undo brings " + (p.many ? "them" : "it") + " back."); return true; }
          if (draws && (e.ctrlKey || e.metaKey) && !e.altKey && k === "a") { choose1(here().pics.map(function (o, i) { return i; })); return true; }
          if (draws && (e.ctrlKey || e.metaKey) && !e.altKey && k === "d" && hasPic("shape")) { copy1(); return true; }
          if (p.chart && hasPic("cdata") && k === "enter") { openSheet(); return true; }
          if ((p.shape || p.table) && (k === "enter" || k === "f2")) { typeIn(); return true; }
          if (p.shape && e.key.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) { typeIn(); return false; }   // the letter goes into the shape
          if (k === "escape") { leave(); if (small) { drawPanel(); } toSlide(); return true; }
          return false;
        }
      };
    }

    // --- Transitions and animations (Section 8). A transition belongs to the open slide. An animation belongs to the box with the cursor, or to the selected object or group. After each choice the
    // slide plays it once (peek), as in PowerPoint. The numbers lie over the slide (nums), and the Animation Pane is a list under it, with buttons in place of dragging
    function moveTools() {
      var B = {}, dur = null, late = null, film = null, timer = 0, bar1 = ribbon, brush = null;   // brush: the animation that the Animation Painter copies
      function row(el, name) { el.setAttribute("role", "group"); el.setAttribute("aria-label", name); el.appendChild(elx("span", "wd-picbar-name", name)); ribbon = el; }
      function add(k, label, title, fn, menu) { B[k] = ribbonButton("ppt-pb ppt-mb-" + k + (menu ? " wd-rb-menu" : ""), label, "", title, fn); if (menu) { B[k].setAttribute("aria-expanded", "false"); } }
      if (transOn) {
        row(transRow, "Transitions");
        if (hasMove("trans")) { add("trans", "Transition", "Choose a transition for this slide", transBox, true); }
        if (hasMove("topt")) { add("topt", "Effect Options", "Effect Options: the side that the slide comes from", sidesOfSlide, true); }
        if (hasMove("tdur")) {
          var l = elx("label", "wd-cmbox");
          dur = elx("input");
          dur.type = "number"; dur.min = "0.1"; dur.max = "59"; dur.step = "any"; dur.inputMode = "decimal";
          [elx("span", null, "Duration"), dur, elx("span", null, "s")].forEach(function (x) { l.appendChild(x); });
          transRow.appendChild(l);
          dur.addEventListener("change", function () {
            var m = here().mov, v = Number(String(dur.value).replace(",", "."));
            if (!m.tr) { showDur(); say("Choose a transition for this slide first.", true); return; }
            if (!(v >= 0.1 && v <= 59)) { showDur(); say("Type a number of seconds from 0.1 to 59.", true); return; }
            slideTo({ tr: m.tr, du: v, to: m.to }, "The transition takes " + v + (v === 1 ? " second" : " seconds") + " now.");
          });
          dur.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); dur.blur(); } });
        }
        if (hasMove("tall")) { add("tall", "Apply To All", "Apply To All: every slide gets the transition of this slide", toAll); }
        if (MORE && hasEnd("ttime")) { late = MORE.timeTools({ elx: elx, row: transRow, now: function () { return here().mov; }, say: say, set: function (m, words) { settle(); keepBoth(st.slides.map(function (s, i) { return i === st.at ? withMov(s, { af: m.af, nc: m.nc }) : s; }), "Slide " + (st.at + 1) + ": " + words); } }); }
        if (hasMove("trans")) { add("tpeek", "Preview", "Preview: play the transition of this slide", function () { if (here().mov.tr) { peekSlide(transWords(here())); } else { say("This slide has no transition yet."); } }); }
      }
      if (animOn) {
        row(animRow, "Animations");
        if (hasMove("anim")) { add("anim", "Animation", "Choose an animation for the selected box or object", animBox, true); }
        if (hasMove("aopt")) { add("aopt", "Effect Options", "Effect Options: one point at a time, or the side it comes from", optionsBox, true); }
        if (hasMove("anim")) { animRow.appendChild(elx("span", "ppt-start", "Start: On Click")); }
        if (MORE && hasEnd("anpaint")) {   // Animation Painter: the next box or object that is chosen gets the same animation
          add("anpaint", "Animation Painter", "Animation Painter: copy this animation to another box or object", function () {
            var w = brush ? null : first1(), a = w && anOf(here(), w);
            if (brush) { brush = null; draw2(); say("The Animation Painter is off."); return; }
            if (!w) { return; }
            if (!a) { say("This has no animation to copy. Click something that has one.", true); return; }
            brush = { id: here().id, w: w, set: { k: a.k, to: a.to, by: !!a.by } };
            draw2();
            say("Now " + (small ? "tap" : "click") + " the box or the object that gets the same animation. It can be on another slide.");
          });
          B.anpaint.setAttribute("aria-pressed", "false");
        }
        if (hasMove("aorder")) {
          add("apane", "Animation Pane", "Animation Pane: the list of animations on this slide", function () { apane.hidden = !apane.hidden; draw2(); say(apane.hidden ? "The Animation Pane is closed." : "The Animation Pane is open under the slide."); });
          B.apane.setAttribute("aria-pressed", "false");
          add("early", "Move Earlier", "Move Earlier: it appears before the one in front of it", function () { turn(-1); });
          add("late", "Move Later", "Move Later: it appears after the next one", function () { turn(1); });
        }
        if (hasMove("anim")) { add("apeek", "Preview", "Preview: play the animations of this slide", function () { if (clicksOf(here()).length) { peekThings(null, "Preview: all the animations of this slide, one after the other. In the slide show, each one waits for a click."); } else { say("Nothing on this slide has an animation yet."); } }); }
      }
      ribbon = bar1;
      app.addEventListener("pointerdown", stopPeek, true);
      app.addEventListener("keydown", stopPeek, true);
      slideEl.addEventListener("pointerdown", function (e) { if (animOn && !e.target.closest(".ppt-box, .ppt-pic, .ppt-frame")) { cur = null; draw2(); } });
      app.addEventListener("focusin", function () { if (animOn) { draw2(); } });

      function showDur() { if (late) { late(); } if (dur) { dur.value = here().mov.tr ? String(here().mov.du) : ""; dur.disabled = !here().mov.tr; } }
      function keepBoth(list, words) {   // a change to the movement: one step for Undo. The selection and the typing box stay
        if (sameDeck(list, st.slides)) { say("Nothing changed. It is like that already."); return false; }
        keepOld();
        last = null;
        st.slides = list;
        changed();
        say(words);
        return true;
      }
      function slideAs(s) { return st.slides.map(function (x, i) { return i === st.at ? s : x; }); }
      function transWords(s) { return "Slide " + (st.at + 1) + " comes in with " + transName(s.mov) + (s.mov.to ? ", " + sideName(s.mov.to) : "") + "."; }
      function slideTo(m, words) { settle(); if (keepBoth(slideAs(withTrans(here(), m)), words) && m.tr) { peekSlide(words); } }
      function toAll() {
        settle();
        var m = here().mov;
        keepBoth(st.slides.map(function (s) { return MORE && hasEnd("ttime") ? withMov(s, { tr: m.tr, du: m.du, to: m.to, af: m.af, nc: m.nc }) : withTrans(s, m); }), MORE && hasEnd("ttime") ? "Every slide has the transition and the timing of this slide now. " + MORE.timingWords(m) : m.tr ? "Every slide has the transition " + transName(m) + " now, with the same Duration." : "No slide has a transition now.");
      }

      function menu(k, title, groups) {   // the choices open under the buttons. groups: [[name, [{label, on, go}]]]
        var was = B[k].getAttribute("aria-expanded") === "true", box1;
        if (was) { closeText(); return; }
        openBox(title);
        B[k].setAttribute("aria-expanded", "true");
        groups.forEach(function (g) {
          if (g[0]) { textBox.appendChild(elx("p", "ppt-choices-name", g[0])); }
          box1 = elx("div", "wd-menu ppt-choices");
          g[1].forEach(function (x) {
            var b = button("wd-opt", null, function () { closeText(); B[k].focus({ preventScroll: true }); x.go(); });
            b.appendChild(elx("span", null, x.label));
            b.setAttribute("aria-pressed", String(!!x.on));
            box1.appendChild(b);
          });
          textBox.appendChild(box1);
        });
        (textBox.querySelector('[aria-pressed="true"]') || textBox.querySelector("button")).focus({ preventScroll: true });
      }
      function transBox() {
        var m = here().mov;
        menu("trans", "Transition for slide " + (st.at + 1), [["", [{ label: "None", on: !m.tr, go: function () { slideTo({}, "Slide " + (st.at + 1) + " has no transition now."); } }].concat(Object.keys(TRANS).map(function (k) {
          return { label: TRANS[k][0], on: m.tr === k, go: function () { var s = withTrans(here(), { tr: k }); slideTo(s.mov, transWords(s)); } };
        }))]]);
      }
      function sidesOfSlide() {
        var m = here().mov, sides = m.tr ? TRANS[m.tr][2] : [];
        if (!sides.length) { closeText(); say(m.tr ? transName(m) + " has no options here." : "Choose a transition for this slide first.", !m.tr); return; }
        menu("topt", "Effect Options: " + transName(m), [["", sides.map(function (k) { return { label: sideName(k), on: m.to === k, go: function () { slideTo({ tr: m.tr, du: m.du, to: k }, "Slide " + (st.at + 1) + " comes in " + sideName(k).toLowerCase() + "."); } }; })]]);
      }

      function target() {   // what an animation button works on: {box, at}, or null
        var s = here(), c = P.chosen(), b = small ? open : cur && cur.id === s.id ? cur.box : "";
        if (sorting) { return null; }
        if (c.length) { return P.isUnit() ? { box: "", at: withMates(s.pics, c) } : null; }
        return b && b in s.text ? { box: b, at: [] } : null;
      }
      function first1() {
        settle();
        var w = target();
        if (!w) { closeText(); say(P.chosen().length > 1 ? "Select one object at a time, or put them in a group first." : (small ? "Tap" : "Click") + " a box, a picture or a shape on the slide first.", true); return null; }
        if (MORE && !w.box && MORE.isClip(here().pics[w.at[0]])) { closeText(); say("A video or a sound has its own Start setting. Choose a box, a picture or a shape for an animation.", true); return null; }
        if (w.box && !here().text[w.box].trim()) { closeText(); say("This box is empty. Type some words in it first.", true); return null; }
        return w;
      }
      function animWords(s, w) { var a = anOf(s, w), n = pointsOf1(s, w); return whoName(s, w) + ": " + ANIMS[a.k][0] + (a.to ? ", " + sideName(a.to) : "") + (n > 1 ? ", one point for each click." : ". It comes on a click."); }
      function pointsOf1(s, w) { var a = anOf(s, w); return w.box && a.by ? pointsOf(s, w.box).length : 1; }
      function thingTo(w, set) {
        var s = withAn(here(), w, set);
        if (keepBoth(slideAs(s), set ? animWords(s, w) : whoName(s, w) + " has no animation now. It is there from the start.") && set) { peekThings(w, animWords(s, w)); }
      }
      function animBox() {
        var w = first1(), a = w && anOf(here(), w);
        if (!w) { return; }
        menu("anim", "Animation for " + whoName(here(), w), [["", [{ label: "None", on: !a, go: function () { thingTo(w, null); } }].concat(Object.keys(ANIMS).filter(function (k) { return k !== "play"; }).map(function (k) { return { label: ANIMS[k][0], on: !!a && a.k === k, go: function () { thingTo(w, { k: k }); } }; }))]]);
      }
      function optionsBox() {
        var w = first1(), a = w && anOf(here(), w), g = [];
        if (!w) { return; }
        if (!a) { closeText(); say("Choose an animation for it first.", true); return; }
        if (ANIMS[a.k][2].length) { g.push(["Direction", ANIMS[a.k][2].map(function (k) { return { label: sideName(k), on: a.to === k, go: function () { thingTo(w, { to: k }); } }; })]); }
        if (w.box && pointsOf(here(), w.box).length > 1) { g.push(["Sequence", [["All at Once", false], ["By Paragraph", true]].map(function (x) { return { label: x[0], on: !!a.by === x[1], go: function () { thingTo(w, { by: x[1] }); } }; })]); }
        if (!g.length) { closeText(); say(ANIMS[a.k][0] + " has no options for this."); return; }
        menu("aopt", "Effect Options: " + whoName(here(), w), g);
      }
      function turn(d, who) {
        var w = who || first1(), s;
        if (!w) { return; }
        settle();
        if (!anOf(here(), w)) { say("Choose an animation for it first.", true); return; }
        s = turned(here(), w, d);
        if (!s) { say(whoName(here(), w) + " is " + (d < 0 ? "first" : "last") + " already."); return; }
        keepBoth(slideAs(s), whoName(s, w) + " appears " + (d < 0 ? "earlier" : "later") + " now. Its number is " + firstOf(s, w) + ".");
      }
      function firstOf(s, w) { return clicksOf(s).map(function (c) { return sameWho(c.m, w); }).indexOf(true) + 1; }

      // Playing it once over the slide
      function stopPeek() { clearTimeout(timer); if (film) { film.parentNode.removeChild(film); film = null; } }
      function lay(el) { el.style.left = slideEl.offsetLeft + "px"; el.style.top = slideEl.offsetTop + "px"; el.style.width = slideEl.offsetWidth + "px"; el.style.height = slideEl.offsetHeight + "px"; }
      function startFilm(words) {
        stopPeek();
        if (sorting || calm()) { say(words + (calm() ? " Your device asks for less movement, so you do not see it move." : "")); return null; }
        say(words);
        var s = here(), node = elx("div", "ppt-slide" + skinClass(s.skin));
        film = elx("div", "ppt-scene ppt-peek");
        film.setAttribute("aria-hidden", "true");
        node.innerHTML = slideHtml(s, false, st.at + 1);
        film.appendChild(node);
        lay(film);
        desk.appendChild(film);
        return node;
      }
      function peekSlide(words) {
        var node = startFilm(words), b = st.slides[st.at - 1], m = here().mov;
        if (!node) { return; }
        comeIn(film, node, b ? ["ppt-slide" + skinClass(b.skin), slideHtml(b, false, st.at)] : ["ppt-slide ppt-black", ""], m);
        timer = setTimeout(stopPeek, m.du * 1000 + 250);
      }
      function peekThings(w, words) {   // w: only this one, or null for all
        var node = startFilm(words), s = here(), l = clicksOf(s).filter(function (c) { return !w || sameWho(c.m, w); }), k = 0;
        if (!node) { return; }
        waitFrom(node, s, l, 0);
        timer = setTimeout(function next() {
          if (k === l.length) { stopPeek(); return; }
          var c = l[k++];
          bring(node, s, c);
          timer = setTimeout(next, ANIMS[c.m.an.k][1] * 1000 + 450);
        }, 350);
      }

      // The numbers, the mark around the box that the buttons work on, and the Animation Pane
      function draw2(keep) {   // keep: the size of the window changed, so a number that is being typed in the Duration box stays
        if (!keep) { showDur(); }
        if (!animOn) { return; }
        var s = here(), w = target(), r = slideEl.getBoundingClientRect(), taken = {};
        nums.textContent = "";
        boxesOf(s).forEach(function (b, i) { if (slideEl.children[i]) { slideEl.children[i].classList.toggle("is-target", !!w && w.box === b); } });
        if (!sorting && r.width) {
          lay(nums);
          clicksOf(s).forEach(function (c, i) {
            var box = c.m.box ? slideEl.children[boxesOf(s).indexOf(c.m.box)] : slideEl.querySelectorAll(".ppt-pic")[c.m.at[0]], el = c.lines ? box.querySelectorAll(".ppt-line, .wd-page > *")[c.lines[0]] || box : box, q = el.getBoundingClientRect(), n = elx("span", "ppt-num" + (w && sameWho(c.m, w) ? " is-on" : ""), String(i + 1));
            var left = Math.max(0, (c.lines ? box.getBoundingClientRect().left : q.left) - r.left - (small ? 17 : 24)), top = Math.max(0, q.top - r.top);
            while (taken[Math.round(left / 12) + " " + Math.round(top / 12)]) { left += 24; }
            taken[Math.round(left / 12) + " " + Math.round(top / 12)] = true;
            n.style.left = left / r.width * 100 + "%";
            n.style.top = top / r.height * 100 + "%";
            nums.appendChild(n);
          });
        }
        if (B.anpaint) { B.anpaint.setAttribute("aria-pressed", String(!!brush)); }
        if (brush && w && !(brush.id === s.id && sameWho(brush.w, w))) {
          var b1 = brush;
          brush = null;
          setTimeout(function () { var q = first1(); if (q) { thingTo(q, q.box ? b1.set : { k: b1.set.k, to: b1.set.to }); } else { draw2(); } }, 0);
        }
        if (B.apane) { B.apane.setAttribute("aria-pressed", String(!apane.hidden)); }
        if (!apane.hidden) { drawList(s, w); }
      }
      function drawList(s, w) {
        var l = movesOf(s), html = JSON.stringify([s.id, l, w, s.text]), focus = apane.contains(DOC.activeElement) && DOC.activeElement.getAttribute("data-row");
        if (apane._html === html) { return; }
        apane._html = html;
        apane.textContent = "";
        apane.setAttribute("role", "group");
        apane.setAttribute("aria-label", "Animation Pane");
        apane.appendChild(elx("p", "ppt-pane-title", "Animation Pane"));
        if (!l.length) { apane.appendChild(elx("p", "ppt-pane-note", "Nothing on this slide has an animation yet.")); return; }
        l.forEach(function (m, i) {
          var line1 = elx("div", "ppt-pane-row"), k = firstOf(s, m), n = pointsOf1(s, m), name = whoName(s, m), key = m.box || "o" + m.at[0], a = button("ppt-pane-name", null, function () { if (m.box) { enter(m.box); } else { P.select(m.at[0]); } draw2(); });
          a.appendChild(elx("strong", null, (k ? n > 1 ? k + " to " + (k + n - 1) : k : "-") + "  " + name));
          a.appendChild(DOC.createTextNode(" \u201c" + clickWords(s, { m: m, lines: null }) + "\u201d, " + ANIMS[m.an.k][0]));
          a.setAttribute("aria-pressed", String(!!w && sameWho(m, w)));
          a.setAttribute("data-row", "a" + key);
          line1.appendChild(a);
          [[-1, "\u25b2", "Move Earlier: ", !i], [1, "\u25bc", "Move Later: ", i === l.length - 1]].forEach(function (x) {
            var b = button("ppt-pane-add", x[1], function () { turn(x[0], { box: m.box, at: m.at }); });
            b.setAttribute("aria-label", x[2] + name);
            b.title = x[2].slice(0, -2);
            b.disabled = x[3];
            b.setAttribute("data-row", (x[0] < 0 ? "e" : "l") + key);
            line1.appendChild(b);
          });
          apane.appendChild(line1);
        });
        apane.appendChild(elx("p", "ppt-pane-note", "Number 1 appears first."));
        if (focus) { var f1 = apane.querySelector('[data-row="' + focus + '"]'); if (f1 && f1.disabled) { f1 = apane.querySelector('[data-row="a' + focus.slice(1) + '"]'); } if (f1) { f1.focus({ preventScroll: true }); } }
      }
      return { draw: function () { stopPeek(); draw2(); }, place: function () { if (film) { lay(film); } draw2(true); } };
    }

    // --- Notes, slide numbers, reading order and the checker (Section 9). The Notes pane is under the slide, and the Notes button in the bar at the bottom hides it. The two lists stay open and change with the slide
    function endTools() {
      var notes = null, head = null, notesBtn = null;
      if (hasEnd("notes")) {
        var l = elx("label");
        head = elx("span", "ppt-notes-head");
        notes = elx("textarea", "ppt-notes-in");
        notes.rows = 3; notes.maxLength = NOTES_MAX; notes.placeholder = "Click to add notes";
        l.appendChild(head);
        l.appendChild(notes);
        notesBox.appendChild(l);
        notesBtn = button("ppt-notesbtn", "Notes", function () { notesBox.hidden = !notesBox.hidden; drawEnd(); if (!notesBox.hidden) { notes.focus({ preventScroll: true }); } say(notesBox.hidden ? "The Notes pane is hidden. Your notes are still there." : "The Notes pane is open under the slide."); });
        notesBtn.title = "Show or hide the Notes pane";
        bar.appendChild(notesBtn);
        notes.addEventListener("focus", function () { cur = null; if (small && open) { settle(); open = ""; onShow = ""; draw(); } P.leave(); });
        notes.addEventListener("input", function () {   // Undo takes back one word at a time, as in the boxes
          var was = here().ex.no || "", now = clean(notes.value), key = here().id + " notes", i = st.at;
          if (now === was || !now.trim() && !was) { return; }
          var d = diff(was, now), bit = now.slice(d.a, d.y), kind = d.x === d.a ? "type" : bit ? "fix" : "cut";
          if (!(last && last.key === key && !redo.length && undo.length && (kind === "type" ? last.kind === "type" && !(/\S/.test(bit) && /\s$/.test(was.slice(0, d.a))) : kind === "fix" ? last.kind === "type" : last.kind === "cut"))) { keepOld(); }
          last = { key: key, kind: kind === "fix" ? "type" : kind };
          st.slides = st.slides.map(function (s, k) { return k === i ? withExtra(s, { no: now }) : s; });
          changed();
        });
      }
      function swap(list, words) {   // one step for Undo
        if (sameDeck(list, st.slides)) { say("Nothing changed. It is like that already."); return; }
        settle();
        keepOld();
        last = null;
        st.slides = list;
        changed();
        say(words);
      }
      function tick(label, on) {
        var d = elx("label", "wd-tick"), c = elx("input");
        c.type = "checkbox"; c.checked = !!on;
        d.appendChild(c);
        d.appendChild(elx("span", null, label));
        d.box = c;
        return d;
      }
      function footBox(cls) {   // Insert > Slide Number and Insert > Header & Footer open the same box
        var b = app.querySelector("." + cls), was = b.getAttribute("aria-expanded") === "true";
        settle();
        closeText();
        if (was) { return; }
        openBox("Header & Footer");
        b.setAttribute("aria-expanded", "true");
        var now = here(), like = hasFoot(now) ? now : st.slides.filter(hasFoot)[0] || now, titles = st.slides.filter(function (s) { return s.lay === "title"; });
        var n = tick("Slide number", like.ex.nu), f = tick("Footer", like.ex.ft), t = tick("Don\u2019t show on title slide", titles.length && titles.length < st.slides.length && st.slides.every(function (s) { return hasFoot(s) !== (s.lay === "title"); })), l = elx("label", "wd-field ppt-footwords"), words = elx("input"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons");
        words.type = "text"; words.maxLength = 60; words.autocomplete = "off"; words.value = like.ex.ft || ""; words.disabled = !f.box.checked;
        l.appendChild(elx("span", null, "Words for the footer"));
        l.appendChild(words);
        msg.setAttribute("role", "alert");
        f.box.addEventListener("change", function () { words.disabled = !f.box.checked; if (f.box.checked) { words.focus(); } });
        function apply(all) {
          var w = words.value.replace(/\s+/g, " ").trim(), set = { nu: n.box.checked, ft: f.box.checked ? w : "" }, i = st.at, on = [n.box.checked ? "a slide number" : "", set.ft ? "the footer" : ""].filter(Boolean).join(" and ");
          if (f.box.checked && !w) { msg.textContent = "Type the words for the footer, or take the tick away."; words.focus(); return; }
          var list = footAll(st.slides, set, t.box.checked, all ? undefined : i);
          closeText();
          b.focus({ preventScroll: true });
          swap(list, !on ? (all ? "No slide has" : "This slide does not have") + " a slide number or a footer now." : all ? "Every slide" + (t.box.checked && titles.length ? ", apart from the title slide," : "") + " has " + on + " now." : t.box.checked && here().lay === "title" ? "The title slide does not show " + on + "." : "Slide " + (i + 1) + " has " + on + " now. The other slides did not change.");
        }
        row.appendChild(button("quiz-button ppt-foot-one", "Apply", function () { apply(false); }));
        row.appendChild(button("quiz-button ppt-foot-all", "Apply to All", function () { apply(true); }));
        row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { closeText(); b.focus({ preventScroll: true }); }));
        [n, f, l, t, msg, row].forEach(function (x) { textBox.appendChild(x); });
        (cls === "ppt-rb-foot" ? f : n).box.focus({ preventScroll: true });
      }
      function hasFoot(s) { return !!(s.ex.nu || s.ex.ft); }

      function toggle(which) {
        var p = which === "access" ? cpane : which === "print" ? ppane : rpane;
        p.hidden = !p.hidden;
        p._html = "";
        drawEnd();
        if (which === "print") { if (!p.hidden) { ppane.querySelector(".wd-opt, select").focus(); } say(p.hidden ? "The print preview is closed." : "The print preview is open under the slide."); return; }
        say(p.hidden ? "The list is closed." : which === "access" ? (issuesOf(st.slides).length ? "The checker found something. Look at the list under the slide." : "The checker found no problems.") : "The Reading Order pane is open under the slide.");
      }
      function redrawn(p, html, name) {   // a list is only made again when something in it changed. -> true: fill it
        if (p._html === html) { return false; }
        p._html = html;
        p.textContent = "";
        p.setAttribute("role", "group");
        p.setAttribute("aria-label", name);
        p.appendChild(elx("p", "ppt-pane-title", name));
        return true;
      }
      function drawEnd() {
        var s = here();
        if (notes) {
          head.textContent = "Notes for slide " + (st.at + 1);
          if (clean(notes.value) !== (s.ex.no || "") && !(notes.value.trim() === "" && !s.ex.no && DOC.activeElement === notes)) { notes.value = s.ex.no || ""; }
          notesBtn.setAttribute("aria-pressed", String(!notesBox.hidden));
          if (sorting) { notesBox.classList.add("is-off"); } else { notesBox.classList.remove("is-off"); }
        }
        Array.prototype.forEach.call(slideEl.querySelectorAll(".ppt-foot"), function (x) { slideEl.removeChild(x); });
        slideEl.insertAdjacentHTML("beforeend", footHtml(s, st.at + 1));
        [["access", cpane], ["reading", rpane], ["print", ppane]].forEach(function (x) { if (hasEnd(x[0])) { app.querySelector(".ppt-rb-" + x[0]).setAttribute("aria-pressed", String(!x[1].hidden)); } });
        if (!cpane.hidden) { drawIssues(); }
        if (!rpane.hidden) { drawReading(s); }
        if (!ppane.hidden) { drawPages(); }
      }
      // The print preview: File > Print in PowerPoint. The pages are drawn, and nothing goes to a printer
      var paper = null, layNow = "full", pageNow = 0;
      function drawPages() {
        var all = st.slides, per = PRINTS[layNow][1], many = Math.ceil(all.length / per);
        if (MORE) {
          if (!paper) { paper = MORE.printPane({ pane: ppane, elx: elx, button: button, esc: escHtml, start: cfg.paper, slides: function () { return st.slides; }, at: function () { return st.at; }, jobs: function () { return st.did.pj || []; }, one: function (s, i) { return '<div class="ppt-slide' + skinClass(s.skin) + '">' + slideHtml(s, false, i + 1) + "</div>"; },
            print: function (job, words) { did({ pj: (st.did.pj || []).concat([job]) }); say(words); }, close: function () { toggle("print"); app.querySelector(".ppt-rb-print").focus({ preventScroll: true }); } }); }
          paper();
          return;
        }
        if (!paper) { makePages(); }
        pageNow = Math.min(pageNow, many - 1);
        var one = function (s, i) { return '<div class="ppt-slide' + skinClass(s.skin) + '">' + slideHtml(s, false, i + 1) + "</div>"; }, from = pageNow * per;
        paper.sheet.className = "ppt-paper is-" + layNow;
        paper.sheet.innerHTML = all.slice(from, from + per).map(function (s, k) {
          return layNow === "full" ? one(s, from) : layNow === "notes" ? one(s, from) + '<div class="ppt-paper-notes">' + escHtml(s.ex.no || "").replace(/\n/g, "<br>") + '</div><div class="ppt-paper-n">' + (from + 1) + "</div>" :
            '<div class="ppt-paper-row"><div>' + one(s, from + k) + '<div class="ppt-paper-n">' + (from + k + 1) + '</div></div><div class="ppt-paper-lines"></div></div>';
        }).join("");
        var words = "Page " + (pageNow + 1) + " of " + many + ": " + (layNow === "three" ? "slide" + (from + 1 < Math.min(from + 3, all.length) ? "s " + (from + 1) + " to " + Math.min(from + 3, all.length) + ", with lines" : " " + (from + 1) + ", with lines") : "slide " + (from + 1) + (layNow === "notes" ? all[from].ex.no ? " and its notes" : ". It has no notes" : ""));
        paper.sheet.setAttribute("aria-label", words);
        paper.count.textContent = words;
        paper.back.disabled = !pageNow;
        paper.next.disabled = pageNow === many - 1;
        paper.opts.forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-print") === layNow)); });
      }
      function makePages() {
        var opts = elx("div", "wd-menu"), sheet1 = elx("div"), move = elx("p", "ppt-paper-move"), row = elx("p", "wd-savebox-buttons"), count = elx("span"), turn = function (d) { return function () { pageNow += d; drawPages(); var b = d < 0 ? paper.back : paper.next; if (b.disabled) { (d < 0 ? paper.next : paper.back).focus({ preventScroll: true }); } }; };
        ppane.setAttribute("role", "group");
        ppane.setAttribute("aria-label", "Print");
        ppane.appendChild(elx("p", "ppt-pane-title", "Print"));
        paper = { sheet: sheet1, count: count, opts: Object.keys(PRINTS).map(function (k) {
          var b = button("wd-opt", (k === "three" ? "Handouts: " : "") + PRINTS[k][0], function () { layNow = k; pageNow = 0; drawPages(); });
          b.setAttribute("data-print", k);
          opts.appendChild(b);
          return b;
        }), back: button("ppt-pane-add", "\u25c0", turn(-1)), next: button("ppt-pane-add", "\u25b6", turn(1)) };
        paper.back.setAttribute("aria-label", "Page before");
        paper.next.setAttribute("aria-label", "Next page");
        count.setAttribute("role", "status");
        sheet1.setAttribute("role", "img");
        [paper.back, count, paper.next].forEach(function (x) { move.appendChild(x); });
        row.appendChild(button("quiz-button ppt-print-ok", "Print", function () {
          var many = Math.ceil(st.slides.length / PRINTS[layNow][1]);
          did({ pr: (st.did.pr || []).filter(function (k) { return k !== layNow; }).concat([layNow]) });
          say("You printed " + PRINTS[layNow][0] + ": " + many + (many === 1 ? " page." : " pages.") + " This is practice, so nothing goes to a real printer.");
        }));
        row.appendChild(button("quiz-button pdf-secondary", "Close", function () { toggle("print"); app.querySelector(".ppt-rb-print").focus({ preventScroll: true }); }));
        [opts, move, sheet1, row].forEach(function (x) { ppane.appendChild(x); });
      }
      function rehearsed(times) {   // the question at the end of Rehearse Timings
        var sum = times.reduce(function (a, b) { return a + b; }, 0), l = elx("p", "ppt-times"), row = elx("p", "wd-savebox-buttons");
        openBox("Rehearse Timings");
        textBox.appendChild(elx("p", "ppt-times-sum", "Your talk took " + clock(sum) + ". Keep the timings?"));
        times.forEach(function (t, i) { l.appendChild(elx("span", null, "Slide " + (i + 1) + ": " + clock(t))); });
        textBox.appendChild(l);
        row.appendChild(button("quiz-button ppt-times-no", "No", function () { closeText(); toSlide(); say("No timings are kept. You still change the slides yourself."); }));
        row.appendChild(button("quiz-button pdf-secondary ppt-times-yes", "Yes", function () { closeText(); toSlide(); say("In PowerPoint, the slides would now move on by themselves after these times. In this practice they still wait for you."); }));
        textBox.appendChild(row);
        row.firstChild.focus();
      }
      function drawIssues() {
        var l = issuesOf(st.slides), had = cpane.contains(DOC.activeElement), kind = "";
        if (!redrawn(cpane, JSON.stringify(l), "Accessibility Checker")) { return; }
        l.map(function (x, i) { return [x, i]; }).sort(function (a, b) { return ISSUES.indexOf(a[0].kind) - ISSUES.indexOf(b[0].kind) || a[1] - b[1]; }).forEach(function (y) {
          var x = y[0], line1 = elx("div", "ppt-pane-row"), a;
          if (x.kind !== kind) { kind = x.kind; cpane.appendChild(elx("p", "ppt-choices-name", kind)); }
          a = button("ppt-pane-name", x.what, function () {
            goTo(x.slide);
            if (x.pic >= 0) { P.select(x.pic); } else if (x.kind === "Check reading order") { if (hasEnd("reading") && rpane.hidden) { toggle("reading"); } toSlide(); } else { enter("title"); }
          });
          line1.appendChild(a);
          cpane.appendChild(line1);
        });
        cpane.appendChild(elx("p", "ppt-pane-note", l.length ? "Click a line to go to that place." : "No problems found. The checker cannot see everything, so read your slides too."));
        if (had) { (cpane.querySelector("button") || slideEl).focus({ preventScroll: true }); }
      }
      function drawReading(s) {
        var focus = rpane.contains(DOC.activeElement) && DOC.activeElement.getAttribute("data-row"), us = unitsOf(s.pics, s.pics.map(function (o, k) { return k; })), n = 0;
        if (!redrawn(rpane, JSON.stringify([s.id, s.text, s.pics]), "Reading Order")) { return; }
        function row(name, words, go) {
          var line1 = elx("div", "ppt-pane-row"), a = button("ppt-pane-name", null, go);
          a.appendChild(elx("strong", null, ++n + "  " + name));
          a.appendChild(DOC.createTextNode(" " + words));
          line1.appendChild(a);
          rpane.appendChild(line1);
          return line1;
        }
        boxesOf(s).forEach(function (b) { row(boxName(s, b) + " box", s.text[b].trim() ? shown(s.text[b]) : "(empty)", function () { enter(b); }); });
        us.forEach(function (u, k) {
          var m = { box: "", at: u }, o = s.pics[u[0]], name = whoName(s, m), words = u.length > 1 || o.table || o.chart ? "" : o.shape ? o.text.trim() ? shown(o.text) : "(no words)" : o.deco ? "(decorative: not read)" : o.alt.trim() ? shown(o.alt) : "(no alt text)";
          var line1 = row(name, words, function () { P.select(u[0]); });
          line1.firstChild.setAttribute("data-row", "a" + k);
          [[-1, "\u25b2", "Move Up: ", !k], [1, "\u25bc", "Move Down: ", k === us.length - 1]].forEach(function (x) {
            var b = button("ppt-pane-add", x[1], function () { rpane._next = (x[0] < 0 ? "u" : "d") + (k + x[0]); P.leave(); swap(st.slides.map(function (y, i) { return i === st.at ? readLater(y, u[0], x[0]) : y; }), name + " is read " + (x[0] < 0 ? "earlier" : "later") + " now."); });
            b.setAttribute("aria-label", x[2] + name);
            b.title = x[2].slice(0, -2);
            b.disabled = x[3];
            b.setAttribute("data-row", (x[0] < 0 ? "u" : "d") + k);
            line1.appendChild(b);
          });
        });
        rpane.appendChild(elx("p", "ppt-pane-note", "Number 1 is read first." + (us.length > 1 ? " Use the arrows to move an object up or down." : "")));
        focus = rpane._next || focus;
        rpane._next = "";
        if (focus) { var f1 = rpane.querySelector('[data-row="' + focus + '"]'); if (f1 && f1.disabled) { f1 = rpane.querySelector('[data-row="a' + focus.slice(1) + '"]'); } if (f1) { f1.focus({ preventScroll: true }); } }
      }
      return { draw: drawEnd, foot: footBox, toggle: toggle, rehearsed: rehearsed };
    }
    var ISSUES = ["Missing slide title", "Same title on two slides", "Missing alt text", "Check reading order"];

    // --- Dragging a thumbnail with the mouse. On touch screens a drag scrolls the thumbnails, so there the buttons move a slide
    function dropPlace(x, y) {   // how many thumbnails come before the mouse
      var list = Array.prototype.map.call(thumbs.children, function (b) { return b.getBoundingClientRect(); }), end = list[list.length - 1], column = !sorting && app.classList.contains("is-wide");
      if (column) { return list.filter(function (r) { return y > r.top + r.height / 2; }).length; }
      y = Math.max(list[0].top + 1, Math.min(y, end.bottom - 1));
      return list.filter(function (r) { return y > r.bottom || y >= r.top && x > r.left + r.width / 2; }).length;
    }
    function mark(at) { Array.prototype.forEach.call(thumbs.children, function (b, i) { b.classList.toggle("is-before", at === i); b.classList.toggle("is-after", at === i + 1 && i === thumbs.children.length - 1); }); }
    function endDrag(drop) {
      var d = drag;
      drag = null;
      mark(-1);
      app.classList.remove("is-dragging");
      if (!d) { return; }
      d.b.classList.remove("is-moving");
      if (!d.on) { return; }
      thumbs._noClick = true;   // letting go also makes a click
      setTimeout(function () { thumbs._noClick = false; }, 0);
      if (drop && d.to !== d.i && d.to !== d.i + 1) { moveTo(d.i, d.to > d.i ? d.to - 1 : d.to); }
      else { goTo(d.i); }
      thumbs.children[st.at].focus({ preventScroll: true });
    }
    if (has("move")) {
      thumbs.addEventListener("pointerdown", function (e) {
        var b = e.target.closest(".ppt-thumb");
        if (b && e.button === 0 && e.pointerType !== "touch") { settle(); drag = { b: b, i: Array.prototype.indexOf.call(thumbs.children, b), x: e.clientX, y: e.clientY, on: false }; }
      });
      thumbs.addEventListener("pointermove", function (e) {
        if (!drag) { return; }
        if (!drag.on) {
          if (Math.abs(e.clientX - drag.x) + Math.abs(e.clientY - drag.y) < 7) { return; }
          drag.on = true;
          thumbs.setPointerCapture(e.pointerId);
          app.classList.add("is-dragging");
          drag.b.classList.add("is-moving");
        }
        var r = thumbs.getBoundingClientRect();   // near an edge, the thumbnails scroll
        thumbs.scrollTop += e.clientY > r.bottom - 24 ? 12 : e.clientY < r.top + 24 ? -12 : 0;
        thumbs.scrollLeft += e.clientX > r.right - 24 ? 12 : e.clientX < r.left + 24 ? -12 : 0;
        drag.to = dropPlace(e.clientX, e.clientY);
        mark(drag.to);
      });
      thumbs.addEventListener("pointerup", function () { endDrag(true); });
      thumbs.addEventListener("pointercancel", function () { endDrag(false); });
    }
    if (has("sorter")) { thumbs.addEventListener("dblclick", function (e) { if (sorting && e.target.closest(".ppt-thumb")) { setView(false); } }); }

    function step(from, to, word) {   // Undo and Redo
      settle();
      if (!from.length) { say("There is nothing to " + word + "."); return; }
      var now = st.slides, had = app.contains(DOC.activeElement);
      to.push(now);
      st.slides = from.pop();
      last = null;
      var w = whereChanged(now, st.slides), a = now[st.at], b = st.slides[st.at];
      var extras = function (s) { return JSON.stringify([s.mov, s.ex]); };
      if (a && b && a.id === b.id && (a.skin !== b.skin || extras(a) !== extras(b) || now.length === st.slides.length && now.filter(function (s, i) { return extras(s) !== extras(st.slides[i]); }).length > 1)) { w = { i: st.at }; }   // a theme or Apply To All changes every slide: stay on this one
      st.at = w.i;
      if (small && !w.box) { open = ""; }
      changed();
      closeGallery();
      if (had && w.box && (!small || open)) { enter(w.box, w.pos); }
      else if (had && !app.contains(DOC.activeElement)) { toSlide(); }   // its box has gone, and the next key must still come here
      say(word === "undo" ? "Undone. Redo brings it back." : "Redone.");
    }
    function settle() { Object.keys(editors).forEach(function (k) { editors[k].pg.finish(); }); }   // a word that a phone keyboard is still writing is finished first
    function goTo(i, focus) {
      settle();
      if (i < 0 || i >= st.slides.length || i === st.at) { return; }
      st.at = i;
      last = null;
      open = "";
      closeGallery();
      closeText();
      draw();
      tell();
      if (focus) { toSlide(); }
    }

    // --- Drawing
    function draw() {
      var s = here(), live = {};
      st.slides.forEach(function (x) { boxesOf(x).forEach(function (b) { live[keyOf(x, b)] = x; }); });
      Object.keys(editors).forEach(function (k) { var e = editors[k]; if (live[k]) { fill(e, live[k]); } else if (e.holder.parentNode) { e.holder.parentNode.removeChild(e.holder); } });
      drawSlide(s);
      drawThumbs();
      undoBtn.disabled = !undo.length;
      redoBtn.disabled = !redo.length;
      app.classList.toggle("is-sorter", sorting);
      if (upBtn) { upBtn.disabled = !st.at; downBtn.disabled = st.at === st.slides.length - 1; }
      if (hideBtn) { hideBtn.querySelector("span").textContent = s.ex.hd ? "Unhide Slide" : "Hide Slide"; hideBtn.setAttribute("aria-label", s.ex.hd ? "Unhide Slide: show this slide again in the slide show" : "Hide Slide: the slide show skips this slide"); hideBtn.title = hideBtn.getAttribute("aria-label"); }
      if (delBtn) { delBtn.disabled = st.slides.length === 1; }
      if (sorterBtn) { normalBtn.setAttribute("aria-pressed", String(!sorting)); sorterBtn.setAttribute("aria-pressed", String(sorting)); }
      where.textContent = MV && MV.isOn() ? "Slide Master" : "Slide " + (st.at + 1) + " of " + st.slides.length;
      var v = st.saved, was = v && v.text === deckText(st.slides);
      fileName.textContent = (v ? v.name + ".pptx" : (cfg.save && cfg.save.name) || "Presentation1") + " - PowerPoint";
      saveState.textContent = !cfg.save ? "" : !v ? "Not saved yet" : isCloud(v.folder) ? "AutoSave: On. Saved to " + v.folder : was ? "Saved to " + v.folder : "Changes not saved";
      saveState.classList.toggle("is-off", !!cfg.save && !was);
      measure();
      showText();
      M.draw();
      E.draw();
      if (MV) { MV.draw(); }
    }
    var onShow = "";   // which slide and which kind of boxes are drawn now
    function drawSlide(s) {
      slideEl.className = "ppt-slide is-live" + skinClass(s.skin);
      panel.className = "ppt-panel" + skinClass(s.skin);
      var want = s.id + s.lay + boxesOf(s).join() + (small ? " small" : " big");
      slideEl.setAttribute("aria-label", slideName(s, st.at));
      if (small) {
        if (onShow !== want || slideEl.getAttribute("data-text") !== deckText([s]) + open) {
          slideEl.innerHTML = slideHtml(s, true);
          slideEl.setAttribute("data-text", deckText([s]) + open);
          boxesOf(s).forEach(function (b, i) {
            var el = slideEl.children[i];
            if (isLocked(s, b)) { el.classList.add("is-locked"); return; }
            el.setAttribute("role", "button");
            el.setAttribute("data-box", b);
            el.tabIndex = 0;
            el.setAttribute("aria-label", boxName(s, b) + ": " + (s.text[b].trim() || "empty") + ". Tap to type.");
            el.classList.toggle("is-on", b === open);
          });
        }
        drawPanel();
      } else if (onShow !== want) {
        slideEl.textContent = "";
        slideEl.removeAttribute("data-text");
        panel.textContent = "";
        boxesOf(s).forEach(function (b) {
          var el = elx("div", "ppt-box ppt-box-" + b + " ppt-in-" + placeOf(s, b));
          if (isLocked(s, b)) { el.className += " is-locked"; el.innerHTML = '<span class="ppt-text">' + linesHtml(s, b) + "</span>"; }
          else { el.setAttribute("data-prompt", PROMPTS[b]); el.setAttribute("data-box", b); el.appendChild(named(s, b).holder); }
          slideEl.appendChild(el);
        });
      }
      if (!small) { boxesOf(s).forEach(function (b, i) { slideEl.children[i].classList.toggle("is-empty", s.text[b] === "" && !isLocked(s, b)); }); }
      onShow = want;
      P.draw();
    }
    function drawPanel() {
      var s = here(), key = open ? keyOf(s, open) + s.lay : P.one() ? "shape " + s.id + " " + P.one().id : P.tbl() ? "table " + s.id + " " + P.tbl().id + " " + P.tbl().table.length + "x" + P.tbl().table[0].length + P.tbl().hr : P.at() ? P.at().chart ? "chart" : "picture" : "";
      if (panel.getAttribute("data-key") === key && panel.firstChild) { return; }
      panel.textContent = "";
      panel.setAttribute("data-key", key);
      if (!open && P.tbl()) { P.tablePanel(); return; }
      if (!open && P.one()) {   // the words of a shape
        var top = elx("p", "ppt-panel-head");
        top.appendChild(elx("span", null, "Words in " + objName(P.one())));
        top.appendChild(button("ppt-panel-done", "Done", function () { P.type.blur(); P.leave(); drawPanel(); }));
        panel.appendChild(top);
        P.type.style.cssText = "";
        panel.appendChild(P.type);
        return;
      }
      if (!open) { panel.appendChild(elx("p", "ppt-panel-hint", key ? P.at().many ? "Drag the objects, or use the buttons above the slide." : P.at().chart ? "Drag the chart, or use the buttons above the slide." : isLine(P.at()) ? "Drag the line or one of its ends, or use the buttons above the slide." : "Drag the picture, or use the buttons above the slide." : boxesOf(s).every(function (b) { return isLocked(s, b); }) ? "This slide is locked." : "Tap a box on the slide to type in it.")); return; }
      var head = elx("p", "ppt-panel-head");
      head.appendChild(elx("span", null, boxName(s, open) + " box, slide " + (st.at + 1)));
      head.appendChild(button("ppt-panel-done", "Done", function () { settle(); open = ""; if (DOC.activeElement) { DOC.activeElement.blur(); } onShow = ""; draw(); }));
      panel.appendChild(head);
      panel.appendChild(named(s, open).holder);
    }
    function openPanel(box) {
      if (open !== box) { settle(); open = box; last = null; onShow = ""; draw(); }
    }
    function drawThumbs() {
      if (MORE && MORE.deckLook) { MORE.deckLook(root, Object.assign({ adv: cfg.ad }, st), slideEl, here()); }   // js/powerpoint-advanced.js: the looks of the presentation and of this slide
      st.slides.forEach(function (s, i) {
        var b = thumbs.children[i], html = '<span class="ppt-thumb-n" aria-hidden="true">' + (i + 1) + '</span><span class="ppt-slide' + skinClass(s.skin) + '" aria-hidden="true">' + slideHtml(s, false, i + 1) + "</span>", moves = !!s.mov.tr || !!s.mov.box || s.pics.some(function (p) { return p.an; });
        if (moves) { html = html.replace((i + 1) + "</span>", (i + 1) + '<span class="ppt-star">\u2605</span></span>'); }   // as in PowerPoint: something on this slide moves
        if (MORE && s.mov.af !== undefined) { html += '<span class="ppt-thumb-time" title="After">' + MORE.stamp(s.mov.af) + "</span>"; }   // Slide Sorter shows the time too
        if (s.ex.hd) { html = html.replace('class="ppt-thumb-n"', 'class="ppt-thumb-n is-cut"'); }   // a line through the number of a hidden slide
        if (!b) {
          b = button("ppt-thumb", null, function () { if (thumbs._noClick) { return; } this.focus({ preventScroll: true }); goTo(Array.prototype.indexOf.call(thumbs.children, this), false); });
          thumbs.appendChild(b);
        }
        if (b._html !== html) { b.innerHTML = b._html = html; }
        b.classList.toggle("is-hiddenslide", !!s.ex.hd);
        if (MORE && MORE.secOf) { b.setAttribute("data-sec", MORE.secOf(s, i, st.slides)); }   // js/powerpoint-advanced.js: the name of the section that starts here
        b.setAttribute("aria-label", slideName(s, i) + (s.ex.hd ? ". Hidden slide" : "") + (moves ? ". It has a transition or an animation." : ""));
        if (i === st.at) { b.setAttribute("aria-current", "true"); } else { b.removeAttribute("aria-current"); }
      });
      while (thumbs.children.length > st.slides.length) { thumbs.removeChild(thumbs.lastChild); }
      var now = thumbs.children[st.at], tr = thumbs.getBoundingClientRect(), r = now.getBoundingClientRect();   // the open slide's thumbnail stays in view, without moving the web page
      if (r.left < tr.left || r.right > tr.right) { thumbs.scrollLeft += r.left - tr.left - 12; }
      if (r.top < tr.top || r.bottom > tr.bottom) { thumbs.scrollTop += r.top - tr.top - 12; }
    }
    function measure() {   // PowerPoint makes the text smaller when a box is too full. Here the box says so
      var too = Array.prototype.filter.call(slideEl.children, function (el) {
        var t = el.querySelector(small ? ".ppt-text" : ".wd-page, .ppt-text"), over = !!t && el.clientHeight > 0 && t.scrollHeight > el.clientHeight + 3;
        el.classList.toggle("is-full", over);
        return over;
      }).length;
      var tight = here().pics.filter(function (o) { return o.shape && !wordsFit(o); })[0];
      var tall = here().pics.filter(function (o) { return o.table && (o.y + o.h > SH + 0.05 || tightCell(o)); })[0];
      full.textContent = tall ? objName(tall) + (tightCell(tall) ? " has a word that is wider than its column." : " is too long for the slide.") : too ? "Too much text for the box. PowerPoint would make it smaller." : tight ? "The words do not fit in " + objName(tight) + "." : "";
    }
    function resize() {
      var w = app.clientWidth;
      if (!w) { return; }   // this step of the lesson is not on show
      var next = w < SMALL, note = root.querySelector(".wd-keynote");
      app.classList.toggle("is-wide", w >= WIDE);
      if (next !== small) {
        small = next;
        app.classList.toggle("is-small", small);
        onShow = "";
        panel.removeAttribute("data-key");
        open = "";
        if (note) { note.textContent = (animOn ? (small ? "Tap" : "Click") + " a box, a picture or a shape on the slide. Then choose an animation for it." : transOn ? (small ? "Tap" : "Click") + " a small slide to open it. Then choose a transition for it." : small ? "Tap a box on the slide, then type in the box under it." : "Click a box on the slide, then type.") + (picRow.parentNode && !animOn ? (small ? " Tap" : " Click") + (P.type.hasAttribute("data-tables") && !P.type.hasAttribute("data-draws") ? " a cell of a table to type in it." : P.type.hasAttribute("data-charts") && !P.type.hasAttribute("data-draws") ? " a chart to select it." : P.type.hasAttribute("data-draws") ? " an object to select it." : " a picture to select it.") : "") + (start.some(function (s) { return s.locks.length; }) ? " Boxes with a grey background are locked." : ""); }
        draw();
      } else { measure(); }
      M.place();
    }

    // --- Mouse, touch and keys
    slideEl.addEventListener("pointerdown", function (e) { P.down(e); });
    slideEl.addEventListener("contextmenu", function (e) {
      if (P.menu(e)) { e.preventDefault(); return; }
      if (MORE && hasPic("link") && e.target.closest(".wd-page") && (e.target.closest(".wd-ln") || String(window.getSelection()).trim())) {   // words with a link, or selected words
        var g = window.getSelection(), on = e.target.closest(".wd-ln");
        if (on && !String(g).trim()) { g.setBaseAndExtent(on.firstChild || on, 0, on.firstChild || on, 0); }
        e.preventDefault();
        openMenu(e.clientX, e.clientY, on ? [["Edit Link", "", function () { openLink(); }], ["Remove Link", "", unlink]] : [["Link", "", function () { openLink(); }]]);
        menu._words = g.rangeCount ? g.getRangeAt(0).cloneRange() : null;
      }
    });
    slideEl.addEventListener("click", function (e) {
      var el = e.target.closest("[data-box]");
      if (P.click(e)) { return; }
      if (small && el) { enter(el.getAttribute("data-box")); return; }
      if (e.target.closest(".is-locked")) { say("That box is part of the question, so it is locked.", true); }
    });
    slideEl.addEventListener("mousedown", function (e) {   // a click in the empty part of a box puts the cursor at the end of its text
      var el = e.target.closest("[data-box]");
      if (small || !el || e.target.closest(".wd-page")) { return; }
      e.preventDefault();
      enter(el.getAttribute("data-box"));
    });
    app.addEventListener("beforeinput", function (e) {   // Enter on an empty bullet makes one more, as in PowerPoint. Word would end the list
      var ed = rich && e.inputType === "insertParagraph" && e.target.closest(".wd-page") && boxNow();
      if (!ed || ed.page !== e.target.closest(".wd-page") || !isPressed(ed, "wd-rb-bullet") && !isList(here(), ed.box)) { return; }
      var i = lineOf(ed), s = here(), l = s.text[ed.box].split("\n"), f = s.fmt[ed.box] ? s.fmt[ed.box].slice() : null;
      if (l[i] !== "" || !window.getSelection().isCollapsed) { return; }
      e.preventDefault();
      e.stopPropagation();
      l.splice(i, 0, "");
      if (f) { f.splice(i, 0, f[i]); }
      keepOld();
      last = null;
      st.slides = st.slides.map(function (x, k) { return k === st.at ? withText(s, ed.box, l.join("\n"), f) : x; });
      changed();
      enter(ed.box, l.slice(0, i + 1).join("\n").length + 1);
    }, true);
    app.addEventListener("beforeinput", function (e) {   // Undo from a phone's keyboard, a shake or the browser's menu
      if (/^history/.test(e.inputType || "") && e.target.closest && e.target.closest(".wd-page, .ppt-type, .ppt-tcell, .ppt-dcell, .ppt-notes-in")) { e.preventDefault(); e.stopPropagation(); step(e.inputType === "historyUndo" ? undo : redo, e.inputType === "historyUndo" ? redo : undo, e.inputType === "historyUndo" ? "undo" : "redo"); }
    }, true);
    app.addEventListener("keydown", function (e) {   // before the text box sees the key
      if (e.isComposing || e.keyCode === 229) { return; }
      var k = (e.key || "").toLowerCase(), cmd = (MAC ? e.metaKey : e.ctrlKey) && !e.altKey, inSave = saveBox.contains(e.target), onThumb = e.target.closest(".ppt-thumb"), hit = true;
      if (menu && menu.contains(e.target)) { return; }
      if (P.key(e, k)) { hit = true; }
      else if (k === "escape" && drag && drag.on) { endDrag(false); }
      else if (k === "f5" && e.altKey && hasEnd("presenter")) { runShow(0, "presenter"); }
      else if (cmd && k === "p" && hasEnd("print")) { if (ppane.hidden) { E.toggle("print"); } else { ppane.querySelector(".wd-opt, select").focus(); } }
      else if (k === "escape" && ppane.contains(e.target)) { E.toggle("print"); toSlide(); }
      else if (k === "f5" || MAC && e.metaKey && k === "enter") {
        var fromHere = k === "f5" ? e.shiftKey : !e.shiftKey;
        if (has("show")) { runShow(fromHere ? st.at : 0); } else { say("There is no slide show in this step."); }
      } else if (k === "k" && (e.ctrlKey || e.metaKey) && !e.altKey && MORE && hasPic("link")) { openLink();
      } else if (k === "m" && e.ctrlKey && !e.altKey && !e.shiftKey) { if (has("new")) { addSlide(); } else { say("You do not need a new slide here."); } }
      else if (cmd && k === "s" && !e.shiftKey) { doSave(); }
      else if (inSave) { hit = false; }
      else if (cmd && k === "z") { if (e.shiftKey) { step(redo, undo, "redo"); } else { step(undo, redo, "undo"); } }
      else if (cmd && k === "y") { step(redo, undo, "redo"); }
      else if (cmd && k === "d") { if (has("duplicate")) { duplicate(); } else { say("There is no Duplicate in this step."); } }   // Ctrl + D and Ctrl + Shift + D: Microsoft's pages name both
      else if (cfg.spell && k === "f7") { nextSlip(null); }
      else if (e.target.classList.contains("ppt-notes-in")) { if (k === "escape") { toSlide(); } else { hit = false; } }   // the other keys belong to the notes
      else if (k === "escape" && !textBox.hidden) { closeText(); var back = boxNow(); if (back) { back.page.focus({ preventScroll: true }); } else { toSlide(); } }
      else if (textBox.contains(e.target)) { hit = false; }
      else if (hasText("font") && cmd && e.shiftKey && /^[<>,.]$/.test(k)) { stepSize(/[>.]/.test(k) ? 1 : -1); }
      else if (hasText("align") && cmd && !e.shiftKey && /^[lerj]$/.test(k) && e.target.closest(".wd-page")) { alignTo({ l: "left", e: "center", r: "right", j: "justify" }[k]); }
      else if (k === "tab" && rich && e.target.closest(".wd-page")) {   // a level in or out. In a title, or with no bullets, Tab goes to the next box
        var ed = boxNow();
        if (!ed || !isPressed(ed, "wd-rb-bullet")) { e.stopPropagation(); return; }
        var was = st.slides, back1 = e.shiftKey;
        pressing = true;
        soon(function () { pressing = false; echo(ed, was === st.slides || deckText(was) !== deckText(st.slides) && sameWords(was, st.slides) ? levelSaid(ed, was, back1 ? -1 : 1) : "That put a gap in the text. For a sub-bullet, put the cursor at the start of the point first."); });
        hit = false;
      }
      else if (k === "escape" && !gallery.hidden) { closeGallery(); toSlide(); }
      else if (gallery.contains(e.target)) { hit = false; }
      else if (cmd && /^arrow(up|down)$/.test(k) && has("move") && !e.target.closest(".wd-page")) {
        if (e.shiftKey) { moveTo(st.at, k === "arrowup" ? 0 : st.slides.length - 1); } else { moveBy(k === "arrowup" ? -1 : 1); }
        toMoved(onThumb);
      }
      else if (onThumb && (k === "delete" || k === "backspace") && has("delete")) { remove(); }
      else if (onThumb && sorting && k === "enter") { setView(false); }
      else if (onThumb && sorting && /^arrow(up|down)$/.test(k)) {   // up or down one row
        var top = thumbs.children[0].offsetTop, wide = Array.prototype.filter.call(thumbs.children, function (b) { return b.offsetTop === top; }).length, to = st.at + (k === "arrowdown" ? wide : -wide);
        if (to >= 0 && to < st.slides.length) { goTo(to); toMoved(true); }
      }
      else if ((k === "pagedown" || k === "pageup") && !e.ctrlKey) { goTo(st.at + (k === "pagedown" ? 1 : -1), true); }
      else if (onThumb && /^arrow(up|down|left|right)$/.test(k)) { goTo(st.at + (/down|right/.test(k) ? 1 : -1)); thumbs.children[st.at].focus({ preventScroll: true }); }
      else if ((k === "enter" || k === " ") && e.target.getAttribute("role") === "button") { enter(e.target.getAttribute("data-box")); }
      else if (k === "escape" && e.target.closest(".wd-page")) { slideEl.focus({ preventScroll: true }); }
      else { hit = false; }
      if (hit) { e.preventDefault(); e.stopPropagation(); }
    }, true);

    function sameWords(a, b) { return a.length === b.length && a.every(function (s, i) { return JSON.stringify(s.text) === JSON.stringify(b[i].text); }); }
    function toMoved(onThumb) { if (onThumb) { thumbs.children[st.at].focus({ preventScroll: true }); } }   // the keys follow the slide

    // --- Saving: a practice Save As box, as in Word Basic. Nothing is written to the learner's computer
    function doSave() {
      settle();
      if (!cfg.save) { say("Your work here is kept for you, so there is nothing to save. In PowerPoint, Ctrl + S saves your presentation."); return; }
      if (!st.saved) { openSave(); return; }
      st.saved = { name: st.saved.name, folder: st.saved.folder, text: deckText(st.slides) };
      changed();
      say("Saved again as " + st.saved.name + ".pptx in " + st.saved.folder + ".");
    }
    function openSave(kind) {   // kind: true for Create PDF. The Save As button gives its click, and that is not true
      var pdf = kind === true, had = pdf ? st.did.pdf || st.saved : st.saved;
      settle();
      closeText();
      saveBox.textContent = "";
      saveBox.hidden = false;
      saveBox.setAttribute("role", "group");
      saveBox.setAttribute("aria-label", pdf ? "Create PDF" : "Save As");
      saveBox.appendChild(elx("p", "wd-savebox-title", pdf ? "Create PDF" : "Save As"));
      var l1 = elx("label", "wd-field"), l2 = elx("label", "wd-field"), name = elx("input"), wrap = elx("span", "wd-namewrap"), folder = elx("select"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons");
      name.type = "text";
      name.maxLength = 80;
      name.autocomplete = "off";
      name.spellcheck = false;
      name.value = had ? had.name : cfg.save.name || "Presentation1";
      wrap.appendChild(name);
      wrap.appendChild(elx("span", "wd-ext", pdf ? ".pdf" : ".pptx"));
      l1.appendChild(elx("span", null, "File name"));
      l1.appendChild(wrap);
      (cfg.save.folders || ["Documents"]).forEach(function (f) { var op = elx("option", null, f); op.value = f; folder.appendChild(op); });
      if (had) { folder.value = had.folder; }
      l2.appendChild(elx("span", null, "Folder"));
      l2.appendChild(folder);
      msg.setAttribute("role", "alert");
      function close() { saveBox.hidden = true; toSlide(); }
      function go() {
        var n = bareName(pdf ? name.value.trim().replace(/\.pdf$/i, "") : name.value), bad = W.badName(n);
        if (bad) { msg.textContent = bad; name.focus(); return; }
        if (pdf) {
          close();
          did({ pdf: { name: n, folder: folder.value, text: deckText(st.slides) } });
          say("The PDF " + n + ".pdf is in " + folder.value + ". " + (st.saved ? "Your presentation is still open here, so you can go on changing it." : "Your presentation itself is not saved yet."));
          return;
        }
        st.saved = { name: n, folder: folder.value, text: deckText(st.slides) };
        close();
        changed();
        say("Saved as " + n + ".pptx in " + st.saved.folder + "." + (isCloud(st.saved.folder) ? " AutoSave is on, so new changes are saved for you." : ""));
      }
      row.appendChild(button("quiz-button wd-save-ok", pdf ? "Create PDF" : "Save", go));
      row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { close(); say("Not saved."); }));
      [l1, l2, msg, row].forEach(function (x) { saveBox.appendChild(x); });
      saveBox.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); close(); } else if (e.key === "Enter" && e.target === name) { e.preventDefault(); go(); } };
      name.focus();
      name.select();
    }

    function runShow(from, view) {   // view: "presenter", "rehearse" or nothing
      settle();
      closeText();
      if (DOC.activeElement && DOC.activeElement !== DOC.body) { DOC.activeElement.blur(); }   // a phone's keyboard closes
      openShow(st.slides, from, function (at, far, more) {
        var run = [from + 1, far + 1, st.slides.length], set = { bl: st.did.bl || more.bl, ju: (st.did.ju || []).concat(more.ju), lk: (st.did.lk || []).concat(more.lk) };
        if (more.lo) { set.lo = true; }
        st.shows = addRun(st.shows, run);
        if (view) { set[view === "rehearse" ? "re" : "pv"] = addRun(st.did[view === "rehearse" ? "re" : "pv"], run); }
        st.did = readDid(Object.assign({}, st.did, set));
        open = "";
        st.at = at;   // PowerPoint goes back to the last slide that was on the screen
        last = null;
        draw();
        tell();
        toSlide();
        say("The slide show has ended.");
        if (view === "rehearse") { E.rehearsed(more.times); }
      }, view, MORE ? Object.assign({}, cfg, { setup: st.did.su || cfg.setup }) : cfg);
    }
    function openSetup() {   // Slide Show > Set Up Slide Show
      var b = app.querySelector(".ppt-rb-setup"), close = function () { closeText(); b.focus({ preventScroll: true }); };
      if (b.getAttribute("aria-expanded") === "true") { close(); return; }
      settle();
      MORE.setupBox({ elx: elx, button: button, box: textBox, close: close, now: st.did.su || cfg.setup, open: function (t) { openBox(t); b.setAttribute("aria-expanded", "true"); }, put: function (u, words) { did({ su: u }); say(words); } });
    }

    function setAll(code) {   // code: saved work, or "" for the starting presentation
      var e = readEdits(code, start);
      st = e ? { slides: e.slides, at: e.at, saved: e.saved, shows: e.shows, ignored: e.ignored, did: e.did } : { slides: start, at: at0, saved: first, shows: [], ignored: [], did: {} };
      listWords();
      if (cfg.spell) { Object.keys(editors).forEach(function (k) { var x = st.slides.filter(function (y) { return keyOf(y, editors[k].box) === k; })[0]; if (x && editors[k].box in x.text) { fill(editors[k], x, true); } }); }
      cur = null;
      P.leave();
      closeText();
      undo = e ? [] : (cfg.history || []).map(function (h) { return h.map(function (x, i) { var s = readSlide(x, i); return start[i] ? makeSlide(s.lay, s.text, start[i].locks, i, start[i].id, s.fmt, s.skin, s.pics, s.mov, s.ex) : s; }); });
      redo = [];
      last = null;
      open = "";
      onShow = "";
      panel.removeAttribute("data-key");
      saveBox.hidden = true;
      sorting = false;
      closeGallery();
      closeMenu(false);
      draw();
      return !!e;
    }
    setAll(o.edits || "");
    resize();
    if (window.ResizeObserver) { new ResizeObserver(resize).observe(app); } else { window.addEventListener("resize", resize); }

    return {
      root: root, tools: tools, say: say, finish: settle, state: function () { return MORE ? Object.assign({ setup: cfg.setup, adv: cfg.ad }, st) : st; },
      edits: function () { return writeEdits(st, start, first, at0); }, setEdits: setAll,
      apply: function (solution) {   // the help ladder's "Copy it into my editor"
        var s = parseSolution(solution, start);
        keepOld();
        last = null;
        st = { slides: s.slides, at: s.at, shows: s.shows, ignored: st.ignored.concat(s.ignored), did: readDid(Object.assign({}, st.did, s.did)), saved: s.save ? { name: s.save.name, folder: s.save.folder, text: deckText(s.slides) } : st.saved ? { name: st.saved.name, folder: st.saved.folder, text: deckText(s.slides) } : null };
        open = "";
        onShow = "";
        P.leave();
        closeGallery();
        listWords();
        closeText();
        draw();
      },
      focus: toSlide
    };
  }

  /* Movement on a drawn slide (Section 8). node is a .ppt-slide with the HTML of slideHtml(s): its children are the boxes, then the objects. The rules for .ppt-tr-, .ppt-an- and .ppt-old are in css/styles.css.
     People who asked their device for less movement (calm) see the end result at once, and the words say what would move. */
  function calm() { return !!window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches; }
  function partsIn(node, s, c) {   // the elements that click c brings
    var n = boxesOf(s), el;
    if (!c.m.box) { return c.m.at.map(function (i) { return node.children[n.length + i]; }); }
    el = node.children[n.indexOf(c.m.box)];
    return c.lines ? c.lines.map(function (i) { return el.querySelectorAll(".ppt-line")[i]; }) : [el];
  }
  function waitFrom(node, s, clicks, k) {   // the clicks from number k on have not come yet
    clicks.forEach(function (c, i) { if (c.m.an.k === "play") { return; } partsIn(node, s, c).forEach(function (el) { el.classList.toggle("is-waiting", i >= k); el.classList.remove("ppt-an-fade", "ppt-an-fly", "ppt-an-bounce"); }); });
  }
  function bring(node, s, c, mp) {   // one click: its things appear, with their movement. mp: what plays the clips in a slide show
    if (c.m.an.k === "play") { if (mp) { mp.play(c.m.at[0]); } return; }
    partsIn(node, s, c).forEach(function (el) {
      el.classList.remove("is-waiting");
      if (c.lines) { el.closest(".ppt-box").classList.add("is-open"); }   // a line that flies in may start outside its box
      if (!calm() && c.m.an.k !== "appear") { el.classList.add("ppt-an-" + c.m.an.k); if (c.m.an.to) { el.setAttribute("data-from", c.m.an.to); } }
    });
  }
  function comeIn(scene, node, was, m) {   // the transition m of the slide in node. was: [class, HTML] of the slide before it
    leaveScene(scene, node);
    if (!m.tr || calm()) { return; }
    (m.tr === "checker" ? ["-a", "-b"] : [""]).forEach(function (k) {
      var o = elx("div", was[0] + " ppt-old ppt-old-" + m.tr + k);
      o.innerHTML = was[1];
      o.setAttribute("aria-hidden", "true");
      if (m.to) { o.setAttribute("data-from", m.to); }
      o.style.animationDuration = m.du + "s";
      scene.appendChild(o);
    });
    node.classList.add("ppt-tr-" + m.tr);
    if (m.to) { node.setAttribute("data-from", m.to); }
    node.style.animationDuration = m.du + "s";
    scene._timer = setTimeout(function () { leaveScene(scene, node); }, m.du * 1000 + 60);
  }
  function leaveScene(scene, node) {   // the transition is over, or a click cut it short
    clearTimeout(scene._timer);
    Array.prototype.forEach.call(scene.querySelectorAll(".ppt-old"), function (o) { scene.removeChild(o); });
    node.classList.remove("ppt-tr-fade", "ppt-tr-push", "ppt-tr-wipe", "ppt-tr-checker");
    node.removeAttribute("data-from");
    node.style.animationDuration = "";
  }

  /* ---------- 6. The slide show ---------- */

  function clock(ms) { var t = Math.round(ms / 1000); return Math.floor(t / 60) + ":" + ("0" + t % 60).slice(-2); }
  /* Shows the slides one at a time over the whole window, and on the full screen where the browser allows it (iPhones do not).
     view: "presenter" also shows the next slide, the notes and a timer, and "rehearse" two timers. Without it, only the slide.
     done(at, far, more): the last slide on the screen, and the furthest one. more: {bl: the black screen was used, ju: the slides that they jumped to, times: the time on each slide}. */
  function openShow(slides, from, done, view, cfg) {
    var at = from, far = from, over = false, ended = false, wasFull = false, clicks = [], done1 = 0;   // clicks: what the clicks on this slide bring (Section 8). done1: how many have come
    var MP = MORE ? MORE.player({ elx: elx, button: button, images: IMAGES, calm: calm, note: function (t) { note.classList.add("is-shown"); note.textContent = t; } }, slides) : null;   // plays video, sound and animated images
    function near(i, d) { var r = MORE && MORE.route ? MORE.route(i, d) : null; if (r !== null) { return r; } do { i += d; } while (slides[i] && slides[i].ex.hd); return slides[i] ? i : -1; }   // the next slide, or the one before, that is not hidden. -1: there is none
    var LK = MORE ? MORE.linkShow({ at: function () { return at; }, near: near, count: slides.length, docs: cfg.docs || [], end: function () { finish(); }, note: function (t) { note.classList.add("is-shown"); note.textContent = t; }, go: function (i) { over = false; at = i; draw("slide"); stage.focus({ preventScroll: true }); } }) : null;   // links and action buttons
    var AT = MORE ? MORE.autoShow({ setup: cfg.setup, view: view, slides: slides, button: button, note: function (t) { note.classList.add("is-shown"); note.textContent = t; }, next: function () { done1 = clicks.length; go(1); } }) : null;   // slides that change by themselves
    if (!from && slides[0].ex.hd) { at = far = Math.max(0, near(0, 1)); }
    var scene = elx("div", "ppt-scene"), note = elx("p", "ppt-show-note" + (calm() ? " is-shown" : ""));
    note.setAttribute("role", "status");
    var box = elx("div", "ppt-show"), stage = elx("div", "ppt-stage"), slide = elx("div", "ppt-slide"), end = elx("p", "ppt-show-end", "End of slide show, click to exit."), bar = elx("div", "ppt-show-bar"), count = elx("span", "ppt-show-n");
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.setAttribute("aria-label", "Slide show");
    if (MORE && MORE.showLook) { box.className += MORE.showLook(cfg); }   // js/powerpoint-advanced.js
    stage.tabIndex = -1;
    stage.setAttribute("aria-live", "polite");
    scene.appendChild(slide);
    stage.appendChild(scene);
    stage.appendChild(end);
    var back = button("ppt-show-btn", "\u25c0 Back", function () { go(-1); }), next = button("ppt-show-btn", "Next \u25b6", function () { go(1); }), stop = button("ppt-show-btn ppt-show-stop", "End show", finish);
    var blank = "", digits = "", used = { bl: false, ju: [], lk: [], times: slides.map(function () { return 0; }) }, began = Date.now(), lapAt = from, lapFrom = began;   // blank: "black" or "white" while the slide is hidden. digits: the slide number that is being typed
    if (LK) { used.lk = LK.log; }
    var pv = view === "presenter" ? presenter() : null, pair = view === "rehearse" ? elx("p", "ppt-show-times") : null, ticking = view ? setInterval(tick, 500) : 0;
    [back, count, next].concat(MP && MP.button ? [MP.button] : [], AT && AT.button ? [AT.button] : [], pv ? [pv.black, pv.every] : [], [stop]).forEach(function (x) { bar.appendChild(x); });
    box.appendChild(pv ? pv.main : stage);
    if (pv) { box.classList.add("is-presenter"); note.classList.add("is-shown"); box.appendChild(pv.all); }
    if (pair) { box.classList.add("is-rehearse"); box.appendChild(pair); }
    box.appendChild(note);
    box.appendChild(bar);
    (DOC.fullscreenElement || DOC.body).appendChild(box);
    DOC.documentElement.classList.add("ppt-showing");

    function draw(was, all) {   // was: the slide before, when the show goes forward. all: everything on the slide is there already
      var s = slides[at], old = [slide.className, slide.innerHTML];
      lap();
      setBlank("");
      slide.hidden = scene.hidden = over;
      end.hidden = !over;
      note.textContent = "";
      leaveScene(scene, slide);
      if (!over) {
        slide.className = "ppt-slide" + skinClass(s.skin);
        slide.innerHTML = slideHtml(s, false, at + 1);
        far = Math.max(far, near(at, 1) < 0 ? slides.length - 1 : at);   // hidden slides at the end do not count
        clicks = MORE && MORE.timeline && MORE.timeline(s) || clicksOf(s);   // the Animation Pane of js/powerpoint-advanced.js
        done1 = all ? clicks.length : 0;
        (clicks.tl ? MORE.tlWait : waitFrom)(slide, s, clicks, done1);
        if (was) {
          comeIn(scene, slide, was === "black" ? ["ppt-slide ppt-black", ""] : old, s.mov);
          if (s.mov.tr && calm()) { note.textContent = "Slide " + (at + 1) + " comes in with " + transName(s.mov) + ". Your device asks for less movement, so it is here at once."; }
        }
        if (LK) { LK.draw(slide); }
        if (MP) { MP.draw(slide, s, done1, all); }
      } else if (MP) { MP.stop(); }
      if (MORE && MORE.showDrawn) { MORE.showDrawn(slide, s, was, over, calm(), note); }
      if (AT) { AT.draw(over ? null : s); back.hidden = next.hidden = AT.kiosk; }
      buttons();
    }
    function buttons() {
      back.disabled = near(at, -1) < 0 && !over && !done1;
      count.textContent = over ? "End" : (at + 1) + " / " + slides.length;
      count.setAttribute("aria-label", over ? "End of the slide show" : "Slide " + (at + 1) + " of " + slides.length);
      if (back.disabled && DOC.activeElement === back) { stage.focus({ preventScroll: true }); }
      if (pv) { pv.draw(); }
    }
    function lap() {   // the time on the slide that was there until now
      var now = Date.now();
      if (lapAt >= 0) { used.times[lapAt] += now - lapFrom; }
      lapFrom = now;
      lapAt = over ? -1 : at;
    }
    function tick() {
      var now = Date.now();
      if (pv) { pv.time.textContent = clock(now - began); }
      if (pair && lapAt >= 0) { pair.textContent = "This slide " + clock(used.times[lapAt] + now - lapFrom) + "   Whole talk " + clock(now - began); }
    }
    function setBlank(k) {   // B or a full stop: a black screen. W or a comma: a white one. "" brings the slide back
      if (blank === k) { return; }
      if (blank === "black" && !k) { used.bl = true; }
      blank = over ? "" : k;
      scene.hidden = over || !!blank;
      stage.classList.toggle("is-black", blank === "black");
      stage.classList.toggle("is-white", blank === "white");
      note.textContent = blank ? "The screen is " + blank + ". Press " + (blank === "black" ? "B" : "W") + " again to bring the slide back." : "";
      if (pv) { pv.black.setAttribute("aria-pressed", String(blank === "black")); }
    }
    function jump(i) {   // straight to a slide
      if (!slides[i]) { note.textContent = "There is no slide " + (i + 1) + ". The last one is slide " + slides.length + "."; return; }
      used.ju.push(i + 1);
      over = false;
      at = i;
      draw("slide");
    }
    function presenter() {   // the parts of Presenter view: this slide (the stage), the next slide, the notes, the timer and all the slides
      var o = { main: elx("div", "ppt-pv"), all: elx("div", "ppt-pv-all"), time: elx("strong", null, "0:00") }, side = elx("div", "ppt-pv-side"), head = elx("p", "ppt-pv-head"), nextHead = elx("p", "ppt-pv-head"), nextSlide = elx("div", "ppt-slide"), nextEnd = elx("p", "ppt-pv-end", "End of the slide show"), row = elx("div", "ppt-pv-noterow"), words = elx("div", "ppt-pv-notes"), sizes = [1, 1.25, 1.6, 2], z = 1;
      head.appendChild(DOC.createTextNode("Only you see this screen. Time: "));
      head.appendChild(o.time);
      function size(d) { return function () { z = Math.max(0, Math.min(sizes.length - 1, z + d)); words.style.fontSize = sizes[z] + "rem"; }; }
      size(0)();
      var less = button("ppt-show-btn", "A\u2212", size(-1)), more = button("ppt-show-btn", "A+", size(1));
      less.setAttribute("aria-label", "Make the notes smaller");
      more.setAttribute("aria-label", "Make the notes bigger");
      row.appendChild(elx("p", "ppt-pv-head", "Your notes"));
      row.appendChild(less);
      row.appendChild(more);
      words.tabIndex = 0;
      words.setAttribute("role", "region");
      words.setAttribute("aria-label", "Your notes");
      nextSlide.setAttribute("aria-hidden", "true");
      [nextHead, nextSlide, nextEnd, row, words].forEach(function (x) { side.appendChild(x); });
      [head, stage, side].forEach(function (x) { o.main.appendChild(x); });
      o.black = button("ppt-show-btn ppt-show-black", "Black screen", function () { if (!o.all.hidden) { o.see(false); } setBlank(blank ? "" : "black"); stage.focus({ preventScroll: true }); });
      o.black.setAttribute("aria-pressed", "false");
      o.every = button("ppt-show-btn ppt-show-all", "See all slides", function () { o.see(o.all.hidden); });
      o.every.setAttribute("aria-expanded", "false");
      o.all.hidden = true;
      o.all.setAttribute("role", "group");
      o.all.setAttribute("aria-label", "All slides");
      slides.forEach(function (s, i) {
        var b = button("ppt-pv-pick", null, function () { o.see(false); jump(i); });
        b.innerHTML = '<span class="ppt-slide' + skinClass(s.skin) + '" aria-hidden="true">' + slideHtml(s, false, i + 1) + "</span><span>" + (i + 1) + "</span>";
        b.setAttribute("aria-label", slideName(s, i));
        o.all.appendChild(b);
      });
      o.see = function (on) {
        o.all.hidden = !on;
        o.main.hidden = on;
        o.every.setAttribute("aria-expanded", String(on));
        if (on) { o.all.children[at].focus(); } else { stage.focus({ preventScroll: true }); }
      };
      o.draw = function () {
        var to = near(at, 1), n = slides[to], s = slides[at], step1 = !over && clicks[done1];
        nextHead.textContent = step1 ? "Next click: " + (step1.words || clickWords(s, step1)) : "Next slide";
        nextSlide.hidden = over || !n;
        nextEnd.hidden = !nextSlide.hidden;
        if (n) { nextSlide.className = "ppt-slide" + skinClass(n.skin); nextSlide.innerHTML = slideHtml(n, false, to + 1); }
        words.textContent = over ? "" : s.ex.no || "This slide has no notes.";
        words.scrollTop = 0;
        o.black.disabled = over;
      };
      return o;
    }
    function go(d) {
      if (pv && !pv.all.hidden) { pv.see(false); }
      if (blank) { setBlank(""); return; }
      if (over) { if (d > 0) { finish(); return; } over = false; draw(null, true); return; }
      if (d > 0 && done1 < clicks.length) {   // the next thing on this slide
        leaveScene(scene, slide);
        if (clicks.tl) { note.textContent = "Now: " + MORE.tlBring(slide, slides[at], clicks, done1, calm()); done1++; buttons(); return; }
        if (clicks[done1].m.an.k === "play") { note.textContent = "Now playing: " + clickWords(slides[at], clicks[done1]); }
        bring(slide, slides[at], clicks[done1], MP);
        if (clicks[done1].m.an.k !== "play") { note.textContent = "Now on the slide: " + clickWords(slides[at], clicks[done1]) + (calm() && clicks[done1].m.an.k !== "appear" ? " (" + ANIMS[clicks[done1].m.an.k][0] + ")" : ""); }
        done1++;
        if (MP) { MP.due(done1); }
        buttons();
        return;
      }
      if (d < 0 && done1) { leaveScene(scene, slide); done1--; if (MP) { MP.stop(); } (clicks.tl ? MORE.tlWait : waitFrom)(slide, slides[at], clicks, done1); note.textContent = ""; buttons(); return; }
      if (near(at, d) < 0 && d > 0 && AT && AT.loops) { AT.round(); at = near(-1, 1); draw("slide"); return; }   // the loop starts again
      if (near(at, d) < 0) { if (d > 0) { over = true; draw(); } return; }
      at = near(at, d);
      draw(d > 0 ? "slide" : null, d < 0);
    }
    function finish() {
      if (ended) { return; }
      ended = true;
      if (MORE && MORE.showDone) { MORE.showDone(); }
      clearInterval(ticking);
      if (AT) { AT.stop(); used.lo = AT.lo(); }
      if (MP) { MP.stop(); }
      lap();
      DOC.removeEventListener("fullscreenchange", onFull);
      DOC.documentElement.classList.remove("ppt-showing");
      var gone = false, clear = function () { if (!gone) { gone = true; box.parentNode.removeChild(box); done(at, far, used); } };   // the cursor can only go back to the slide when the show has gone
      if (wasFull && DOC.fullscreenElement === box) { box.classList.add("is-over"); DOC.exitFullscreen().then(clear, clear); setTimeout(clear, 600); }   // taken away too early, it would close the lesson's own full screen too
      else { clear(); }
    }
    function onFull() { if (DOC.fullscreenElement === box) { wasFull = true; } else if (wasFull) { finish(); } }   // Esc leaves the full screen before the page sees the key
    stage.addEventListener("click", function (e) { if (LK && LK.follow(e.target) || MP && MP.click(e)) { return; } if (AT && !over && AT.holds(slides[at]) && (AT.kiosk || done1 >= clicks.length)) { note.textContent = AT.kiosk ? "A kiosk show does not listen to clicks. Press Esc to end it." : "On Mouse Click is off for this slide."; note.classList.add("is-shown"); return; } go(1); });
    box.addEventListener("keydown", function (e) {
      var k = e.key, onButton = e.target.closest("button");
      if (k === "Tab") {   // Tab stays in the show
        var list = Array.prototype.filter.call(box.querySelectorAll('button, [tabindex="0"]'), function (b) { return !b.disabled && b.offsetWidth > 0; }), i = list.indexOf(DOC.activeElement);
        e.preventDefault();
        list[(i + (e.shiftKey ? (i < 0 ? list.length : list.length - 1) : 1)) % list.length].focus();
        return;
      }
      if (e.ctrlKey || e.metaKey || e.altKey) { return; }
      if (pv && !pv.all.hidden) { if (k === "Escape") { pv.see(false); e.preventDefault(); e.stopPropagation(); } return; }   // the other keys belong to the list of slides
      if (LK && k === "Enter" && !digits && e.target.closest("[data-ln]")) { e.preventDefault(); e.stopPropagation(); LK.follow(e.target); return; }
      if (AT && AT.kiosk && k !== "Escape") { return; }
      var number = digits;
      digits = /^\d$/.test(k) ? (digits + k).slice(-3) : "";
      if (digits) { note.textContent = "Go to slide " + digits + ": press Enter."; }
      else if (k === "Enter" && number) { jump(Number(number) - 1); }
      else if ((k === "Enter" || k === " ") && onButton || k.indexOf("Arrow") === 0 && e.target.classList.contains("ppt-pv-notes")) { return; }
      else if (/^[bB.]$/.test(k)) { setBlank(blank === "black" ? "" : "black"); }
      else if (/^[wW,]$/.test(k)) { setBlank(blank === "white" ? "" : "white"); }
      else if (k === "Escape") { finish(); }
      else if (/^(ArrowRight|ArrowDown|PageDown|Enter| |n|N)$/.test(k)) { go(1); }
      else if (/^(ArrowLeft|ArrowUp|PageUp|Backspace|p|P)$/.test(k)) { go(-1); }
      else if (k === "Home" || k === "End") { over = false; at = k === "Home" ? 0 : slides.length - 1; if (slides[at].ex.hd) { at = Math.max(0, near(at, k === "Home" ? 1 : -1)); } draw(); }
      else if (k !== "F5") { return; }
      e.preventDefault();
      e.stopPropagation();
    });
    DOC.addEventListener("fullscreenchange", onFull);
    draw("black");
    stage.focus({ preventScroll: true });
    if (box.requestFullscreen) { box.requestFullscreen().catch(function () { /* the show already covers the window */ }); }
  }

  /* ---------- 7. Task editor and examples ---------- */

  /* The task editor used by js/py-course.js, with the same buttons as makeEditor in js/word-course.js. kit: the lesson player's helpers.
     opts: { code (the learner's work), task, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task || {}, isTask = !!opts.task, box = mount.closest("[data-pc-task]"), beforeReset = null, undoBtn = null;
    function keep(code, now) { kit.progress.code[opts.taskId] = code; kit.saveProgress(!now); }
    var pg = buildDeck(mount, {
      deck: task.deck, edits: opts.code, task: isTask,
      onChange: function (code) {
        if (!isTask) { return; }
        keep(code);
        if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      }
    });
    if (!isTask) { return { focus: pg.focus }; }
    var submit = button("quiz-button pc-submit", "\u2713 Submit", mark), fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen", toggleFull);
    submit.setAttribute("data-pc-action", "");
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the slides bigger";
    pg.tools.appendChild(submit);
    pg.tools.appendChild(fullBtn);
    var result = elx("div", "pc-result"), resetRow = elx("p", "pc-reset-row");
    result.hidden = true;
    result.tabIndex = -1;
    pg.root.appendChild(result);
    undoBtn = button("py-linkbtn", "Undo reset", function () {
      if (beforeReset === null) { return; }
      pg.setEdits(beforeReset);
      keep(beforeReset, true);
      beforeReset = null;
      undoBtn.hidden = true;
      pg.say("Your work is back.");
    });
    undoBtn.hidden = true;
    resetRow.appendChild(undoBtn);
    resetRow.appendChild(button("py-linkbtn", "Reset slides", function () {
      beforeReset = pg.edits();
      pg.setEdits("");
      keep("", true);
      undoBtn.hidden = false;
      pg.say("The slides are back to how they started. Click Undo reset to get your own work back.");
    }));
    pg.root.appendChild(resetRow);
    var items = box ? box.querySelectorAll("[data-pc-check]") : [];

    function mark() {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      pg.finish();
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      var results = runChecks(task.checks || [], pg.state()), passed = results.every(function (m) { return m.ok; });
      items.forEach(function (li, k) {
        var old = li.querySelector(".pc-check-msg"), m = results[k];
        li.classList.remove("is-pass", "is-fail");
        if (old) { old.remove(); }
        if (!m) { return; }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(elx("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed
        ? "<p><strong>Great work!</strong> Your slides passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your slides, then click Submit again.</p>";
      pg.say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.resultThenContinue) { kit.resultThenContinue(result); } else if (kit.reveal) { kit.reveal(result, false); } };   // a pass shows the result, then glides to Continue (the page is too tall to show both)
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    }
    if (box) {   // the help ladder in js/py-course.js uses the same three functions as for a Word Basic page
      box.wdPage = {
        get: pg.edits,
        set: function (v) { pg.setEdits(v); keep(pg.edits(), true); },
        solve: function (solution) { pg.apply(solution); keep(pg.edits(), true); }
      };
    }

    // Full screen (tablets and larger), as in the other course editors
    var fullBox = box || pg.root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      fullBox.classList.toggle("ppt-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    function toggleFull() {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && DOC.fullscreenElement && DOC.exitFullscreen) { DOC.exitFullscreen().catch(function () {}); }
    }
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    if (opts.code) { pg.say("Your saved work is back from last time."); }
    return { focus: pg.focus };
  }

  function initExamples() {
    DOC.querySelectorAll("[data-ppt-deck]").forEach(function (holder, k) {
      var deck;
      try { deck = JSON.parse(holder.getAttribute("data-ppt-deck")); } catch (e) { return; }
      holder.textContent = "";
      var pg = buildDeck(holder, { deck: deck, noHelp: k > 0 });
      var rb = button("quiz-button pdf-secondary", Array.isArray(deck.tools) && deck.tools.indexOf("reset") >= 0 ? "Start again" : "Reset", function () { pg.setEdits(""); pg.say("The slides are back as they were."); });
      rb.title = "Put the slides back as they were";
      pg.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  var api = { pointsOf: pointsOf, colour: escHtml, editor: makeEditor, buildDeck: buildDeck, runChecks: runChecks, parseSolution: parseSolution, startSlides: startSlides, startSaved: startSaved, startAt: startAt,
    withMov: withMov, readEdits: readEdits, writeEdits: writeEdits, deckText: deckText, issuesOf: issuesOf, withLayout: withLayout, sameDeck: sameDeck, whereChanged: whereChanged, slideHtml: slideHtml, LAYOUTS: LAYOUTS, SIZES: SIZES, formatsOf: formatsOf, toPage: toPage, fromPage: fromPage, THEMES: THEMES, BACKS: BACKS, PAIRS: PAIRS, skinClass: skinClass, picSrc: picSrc, readSkin: readSkin, changeSkin: changeSkin, PICS: PICS, AREAS: AREAS, isStretched: isStretched, insertPic: insertPic, SHAPES: SHAPES, outline: outlineOf, numOf: numOf, chartTitle: chartTitle, chartInside: chartInside, PAINTS: PAINTS, WEIGHTS: WEIGHTS, insertShape: insertShape, objName: objName, wordsFit: wordsFit, alignObjs: alignObjs, spaceObjs: spaceObjs, groupObjs: groupObjs, TSTYLES: TSTYLES, insertTable: insertTable, editTable: editTable, rowHeights: rowHeights, CHARTS: CHARTS, SAMPLES: SAMPLES, insertChart: insertChart, chartTitle: chartTitle, TRANS: TRANS, ANIMS: ANIMS, PRINTS: PRINTS, movesOf: movesOf, clicksOf: clicksOf, withAn: withAn, turned: turned, issuesOf: issuesOf, readLater: readLater, footForNew: footForNew, withExtra: withExtra, copyObjs: copyObjs, withPics: withPics, picWith: picWith, withSkin: withSkin, withText: withText, startSlide: readSlide, withLook: withLook, withFmt: function (s, fmt, pics) { return makeSlide(s.lay, s.text, s.locks, s.from, s.id, fmt, s.skin, pics, s.mov, s.ex); } };
  if (typeof window !== "undefined") { window.PowerPointCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
  if (DOC) {   // last: js/powerpoint-igcse.js needs window.PowerPointCourse to draw the examples
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }
}());
