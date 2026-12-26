/* PowerPoint for IGCSE ICT (powerpoint-igcse/ pages): the parts of the slide editor that only this course needs.
   Load order: js/word-course.js, this file, js/powerpoint-course.js, js/py-course.js. js/powerpoint-course.js looks for window.PowerPointMore and works without it,
   so the PowerPoint Basic pages do not load this file.

   1. Import: Home > New Slide > Slides from Outline (Section 1)
   In a lesson, "deck" can have "files", the files that the learner can choose from. The deck needs the tools "new" and "layout", because the command is at the
   end of the New Slide list. generate.py checks the files (PPT_FILES).
     "files": [{"name": "volcano.txt", "text": "Volcanoes\n\tA volcano is an opening\n\t\tHot rock comes out"},
               {"name": "volcano.rtf", "look": "c:blue", "paras": [["Heading 1", "Volcanoes"], ["Heading 2", "A volcano is an opening"], ["Normal", "This line stays out"]]}]
   .txt: a line with no tab is the title of a new slide; one tab is a bullet, two tabs a sub-bullet.
   .rtf: Heading 1 is a title, Heading 2 a bullet, Heading 3 a sub-bullet. Other text stays out. With no Heading 1 or Heading 2 at all, every line is a slide. "look": the look that the headings
   bring with them (Home > Reset takes it away).
   The new slides come after the slide that is open, all with the layout Title and Content. What was there stays, so a new presentation keeps its empty first slide.
   Check "source": every slide of the file is there and no word has changed. "want": [["Volcanoes", ["A volcano is an opening", ...]], ...] (scripts/make_powerpoint_igcse_section1.py makes it from the file).
   Solution line: "[Slides from Outline: volcano.txt, after slide 1]". The slides themselves are in the solution too, so this line only tells the learner how they came there.

   2. The master slide (Section 2)
   A master is one short text, kept in the skin of every slide ("ma:..."), so saving, Undo, new slides and Reset treat it like a theme. It says only what is different from the theme:
     "t=f.times,s.40,b.1,c.darkblue,al.center;1=k.square;2=i.1,k.dash;bg=paleyellow;title.t=c.red"
   t: the title, 1 to 3: the levels of text, bg: the background (a key of BACKS). title.t: the title of one layout only (a layout master).
   f: font, s: size, c: colour, al: left, center or right, b, i, u: 1, k: bullet, a key of BULLETS.
   Objects of the slide master come after that. Places and sizes are in hundredths of a cm (1690 is 16.9 cm), from the top left corner of the slide:
     "line=x.233,y.1740,w.2921,wt.300,c.darkblue;pic=n.lighthouse,x.50,y.1690,h.200;num=x.2392,y.0"
   line: a straight line (wt: hundredths of a point), pic: a logo (n: a key of PICS; its width follows its height), num: the place of the slide number box. They are behind the words, on every layout.
   In a lesson: "deck": {"master": "t=c.red", ...} and "tools": ["master"]. More tools: "mobjects" a line and a logo ("logo": "kite" in the deck, or a lighthouse), "mnumber" moving the slide number box.
   With "mnumber" or "footer" the view shows the three footer boxes. The words of the footer and the number of a slide are not in the master: they are s.ex in js/powerpoint-course.js, as in PowerPoint.
   Check "master": "want" is a master as text. The slide master must have all that it says, and no layout that is used can say something else. Check "follows": no slide has direct
   formatting ("slides": [2, 3], or all). Check "room": the line, the logo, the footer and the number are inside the slide and cover no words and not each other, on every slide.
   Solution lines: "[Master, Title: Times New Roman, 40 pt, Bold, Dark Blue, Center]", "[Master, Second level: Italic, Dash bullet]", "[Master, Two Content layout, Title: Red]" (words as in
     lookWords(); "Not bold" takes bold away, "Theme look" takes all of it away), "[Master, background: Pale Yellow]",
   "[Master, Line: Dark Blue, 3 pt, 29.21 cm wide, 2.33 cm from the left, 17.4 cm from the top]", "[Master, Logo: Lighthouse, 2 cm high, 0.5 cm from the left, 16.9 cm from the top]" (it comes on the master if it is not there)
   and "[Master, Slide number box: 0 cm from the top]".
   Slides that are only shown (questions, notes): generate.py writes the master as data-ppt-ma on the slide, and showMasters() draws it.

   3. Objects on a slide (Section 3)
   New kinds of shape in "pics": line, arrow, crect, cround and coval (callouts). They work like the shapes of PowerPoint Basic. A line can be 0 cm high or wide. Its own keys: fx and fy: it starts at the right or at the
   bottom, hd: "start", "end" or "" (the arrowhead; an arrow has "end"). A callout has its tip at tx and ty, as part of its width and height (1.125 is just under it), so the tip moves when the callout moves, as in PowerPoint.
   More keys: lk: Lock aspect ratio (on for pictures, off for the rest), alt and deco for shapes and tables, and for tables sh (shading: a key of PAINTS for each cell) and va ("m" or "b" for each cell).
   Tools: "exact" the Format pane, "arrows" arrowheads and flip, "symbol" the Symbol box, "tshade" cell shading and "tvalign" vertical alignment, both with a Select menu. "alt" works for shapes and tables too.
   Solution lines: "[Insert Rectangular Callout on slide 1: Hello]", "[Insert Arrow on slide 1]", "[Shape Arrow 2, slide 1: Outline Dark Red, Weight 3 pt, 6 cm wide, Arrowhead at the start, Flip Horizontal]",
     "[Shape Rectangular Callout 1, slide 1: Tip 9 cm from the left and 7 cm from the top]" (after its size and place), "[Change Table 1, slide 1: Shading row 1 Pale Yellow, Align Middle table]", "[Alt text Arrow 2, slide 1: ...]"
     and "[Symbol \u00b0 (00B0), slide 2]", which only tells the learner what to do. The symbol itself is in the words.
   Checks: exact, points, tidy, alttext and cells, see CHECKS.

   4. Charts (Section 4)
   More kinds of chart in "pics": column (its name here is Clustered Column), stack, bar, sbar and pie. More keys of a chart: ct and vt, the titles of the category axis and the value axis, and mn, mx and mu, the Minimum,
   Maximum and Major unit that the learner typed. A plain column chart is still drawn by js/powerpoint-course.js, so the charts of PowerPoint Basic do not change.
   Tools, beside "chart", "cdata", "ctype" and "celems" ("charts" is all four): "ctitles" Axis Titles and "cscale" Format Axis. "sheets" in the deck are data files that open under the grid of the chart:
     "sheets": [{"name": "ferry.csv", "rows": [["Day", "Cars"], ["Monday", "120"]]}]   up to 8 columns and 10 rows, all text
   Solution lines: "[Insert Clustered Column Chart on slide 1]", "[Change Chart 1, slide 1: Type Stacked Bar, Category axis title Day, Value axis title Number of Cars, Scale 0 to 48 in steps of 8]" ("title off" takes it away)
     and "[Data file ferry.csv: copy columns A and C]", which only tells the learner what to do.
   Labels, legend and sectors: lc: what the labels of a pie say, when "lab" is not enough: n (category name), v (value), p (percentage), as "np". lp: the place of the labels, "in" (Inside End), "ctr" (Center) or "fit" (Best Fit, a pie
   only); without it, they are outside, and in the middle of a stacked part. lg: the legend is on the right ("r") or at the top ("t"). ex: how far each sector is pulled out, in percent: [15, 0, 0].
   Such a pie is drawn here (pie()), any other pie is still drawn by js/powerpoint-course.js. Name and percentage are on two lines, as in PowerPoint.
   Tools: "clabels" Data Labels, "clegend" Legend and "cpull" Point Explosion (also: click the pie, click a sector, drag it).
   Solution lines: "[Change Chart 1, slide 1: Data Labels Category Name + Percentage, Labels Outside End, Legend Right, Pull out Car by 15%]" ("Pull out all sectors by 0%" puts them back)
   Check: plot, see CHECKS.

   5. Sound, video and movement (Section 5)
   A clip is a picture in "pics": {"pic": "marblerun", "x", "y", "w", "h", "st": "auto"}. pic: a key of MEDIA. st: how a video or a sound starts: "auto" (Automatically), "click" (When Clicked On), or left out: In Click
   Sequence. hs: Hide During Show, for a sound. A clip in the click sequence, or one that starts automatically, has the animation "play" in "an", as in PowerPoint, so it has its turn between the other animations.
   Tools: "video" and "audio" (Insert Video and Insert Audio), "playback" (Start, Hide During Show), "anpaint" (Animation Painter) and "hide" (Hide Slide). "media" in the deck: the clips to choose from. An animated image
     is in the list of "pic", when "pics" in the deck names it. A hidden slide has "hidden": true.
   Solution lines: "[Insert marble-run.mp4 on slide 2]", "[Clip marble-run.mp4, slide 2: Start Automatically]" (also "Hide During Show" and "Show the icon"), "[Hide slide 5]", "[Unhide slide 5]" and "[Animation Painter: from slide 2 to slide 4]",
     which only tells the learner what to do.
   Checks: media, hidden and moving, see CHECKS.

   6. Links and action buttons (Section 6)
   A link is one short text. On words it is a part of their look, "ln:s3", and on an object it is the key "ln": "s3". What it says: s3 (slide 3), next, prev, first, last or end (End Show), f.price-list.pdf (a file), w.address (a website),
   m.address!subject (an email), and after a ~ the ScreenTip. Words in it are encoded, see enc(). s0 is a slide that was deleted. When slides move, relink() changes the numbers. "lt": true: only the words in the shape are linked.
   Shapes: sunny (its name is Sun) and the action buttons. Any shape or picture can be a button. "docs" in the deck: the files in the folder of the presentation. A link to another file is a broken link.
   Tools: "link" (Link and Remove Link) and "action" (Action, and the action buttons in the list of shapes).
   Solution lines: '[Link "bread course", slide 2: slide 3, ScreenTip See more]' (also "Next Slide", "First Slide" ..., "file price-list.pdf" and "email hello@school.example, subject My question"; an object has its name in place of the words:
     "[Link Apple, slide 1: slide 2]"), "[Action Sun 3, slide 6: First Slide]", '[Remove Link "bread course", slide 2]' and "[Test all the links]": every link was clicked in the slide show.
   Checks: link and tested, see CHECKS.

   7. Showing and printing (Section 7)
   Two more keys of "mov" in a slide: af: After, the seconds until the slide changes by itself, and nc: true, On Mouse Click is off. Apply To All copies both. In the show, a slide with a time moves on by itself (autoShow).
   "setup" in the deck is what the Set Up Slide Show box says at the start, "paper" what the Print pane says: {"t": "speaker", "window" or "kiosk", "lp": loop, "man": Advance slides Manually} and {"l": a key of PAPERS, "o": "p" or "l",
     "r": "4" (Custom Range), "hd": false (Print Hidden Slides is off)}. What the learner did is in st.did: su (as "setup"), lo (the show started again by itself), pj: what was printed, [{l, o, s: the slides on the paper, n: their notes}].
   Tools: "ttime" On Mouse Click and After, "setup" Set Up Slide Show, and "print", which has more choices here than in PowerPoint Basic.
   Solution lines: "[Timing of all slides: After 8 seconds, not On Mouse Click]" (or "Timing of slide 3", "On Mouse Click", "no After"), "[Set Up Slide Show: Browsed at a kiosk]" (also "Presented by a speaker, Loop, Manually"),
     "[Watch the loop]", and "[Print Notes Pages: slide 4, Portrait]" or "[Print 2 Slides: all slides, Portrait, no hidden slides]".
   Checks: timing, setup, printout, saynotes and readable, see CHECKS. */
(function () {
  "use strict";

  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}, NODE = typeof module !== "undefined" && typeof require === "function";
  function word() { return ROOT.WordCourse || (NODE ? require("./word-course.js") : null); }   // the other two files. Asked for when needed: js/powerpoint-course.js loads after this one
  function ppt() { return ROOT.PowerPointCourse || (NODE ? require("./powerpoint-course.js") : null); }
  var STYLE_LEVEL = { "Heading 1": 0, "Heading 2": 1, "Heading 3": 2 };

  function linesOf(file) {   // every line of a file: [{level (-1: it stays out), text, mark: the style name, or the number of tabs}]
    if (file.paras) {
      var styled = file.paras.some(function (p) { return p[0] === "Heading 1" || p[0] === "Heading 2"; });
      return file.paras.map(function (p) { return { level: !styled ? 0 : p[0] in STYLE_LEVEL ? STYLE_LEVEL[p[0]] : -1, text: p[1], mark: p[0] }; });
    }
    return String(file.text).split("\n").map(function (l) { var tabs = /^\t*/.exec(l)[0].length; return { level: Math.min(tabs, 3), text: l.slice(tabs), mark: tabs }; });
  }
  function slidesOf(file) {   // -> slides as in a lesson
    var out = [];
    linesOf(file).forEach(function (l) {
      if (l.level < 0) { return; }
      if (!l.level || !out.length) { out.push({ layout: "content", title: "", body: [] }); }
      var s = out[out.length - 1], line = { t: l.text };
      if (file.look && l.text) { line.look = file.look; }
      if (!l.level) { s.title = [line]; return; }
      if (l.level > 1) { line.f = "lv:" + Math.min(l.level - 1, 2); }
      s.body.push(line);
    });
    return out;
  }

  /* The Insert Outline box. kit: what js/powerpoint-course.js gives: files, box, button, elx, add(slides, words), close(), folder */
  function openOutline(kit) {
    var box = kit.box, elx = kit.elx, list = elx("div", "ppt-files"), look = elx("div", "ppt-file"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons"), chosen = null;
    box.textContent = "";
    box.hidden = false;
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Insert Outline");
    box.appendChild(elx("p", "wd-savebox-title", "Insert Outline"));
    box.appendChild(elx("p", "ppt-files-where", "Documents: choose a file to look at it, then click Insert."));
    list.setAttribute("role", "group");
    list.setAttribute("aria-label", "Files");
    look.hidden = true;
    look.setAttribute("aria-live", "polite");
    msg.setAttribute("role", "alert");
    kit.files.forEach(function (f) {
      var b = kit.button("wd-opt ppt-file-pick", f.name, function () { pick(f); });
      b.setAttribute("aria-pressed", "false");
      b.setAttribute("data-file", f.name);
      list.appendChild(b);
    });
    function pick(f) {
      chosen = f;
      msg.textContent = "";
      Array.prototype.forEach.call(list.children, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-file") === f.name)); });
      look.innerHTML = fileHtml(f);
      look.hidden = false;
    }
    function go() {
      if (!chosen) { msg.textContent = "Choose a file first."; list.children[0].focus(); return; }
      var slides = slidesOf(chosen), n = slides.length;
      kit.close();
      kit.add(slides, n + (n === 1 ? " slide" : " slides") + " came in from " + chosen.name + ".");
    }
    row.appendChild(kit.button("quiz-button ppt-file-ok", "Insert", go));
    row.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", kit.close));
    [list, look, msg, row].forEach(function (x) { box.appendChild(x); });
    box.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); kit.close(); } };
    list.children[0].focus({ preventScroll: true });
  }

  // The words of a file, with its tabs or its style names. ppt_file_html() in generate.py is the same
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function fileHtml(f) {
    return '<p class="ppt-file-name">' + esc(f.name) + "</p><ul>" + linesOf(f).map(function (l) {
      var mark = f.paras ? '<span class="ppt-file-style">' + esc(l.mark) + "</span>" : new Array(l.mark + 1).join('<span class="ppt-file-tab"><span class="visually-hidden">Tab </span><span aria-hidden="true">\u2192</span></span>');
      return "<li>" + mark + "<span>" + (l.text ? esc(l.text) : '<em class="ppt-file-empty">(empty line)</em>') + "</span></li>";
    }).join("") + "</ul>";
  }

  /* ---------- 2. The master slide ---------- */
  var BULLETS = { dot: ["Dot", "\\2022"], square: ["Square", "\\25AA"], dash: ["Dash", "\\2013"], arrow: ["Arrow", "\\27A2"], tick: ["Tick", "\\2713"], none: ["None", ""] };
  var FONTS = { aptos: ["Aptos", 'Aptos, Calibri, Carlito, "Segoe UI", Arial, sans-serif'], arial: ["Arial", "Arial, Helvetica, sans-serif"], calibri: ["Calibri", "Calibri, Carlito, sans-serif"],
    comic: ["Comic Sans MS", '"Comic Sans MS", "Comic Neue", "Chalkboard SE", cursive'], georgia: ["Georgia", 'Georgia, "Noto Serif", serif'], impact: ["Impact", 'Impact, "Arial Narrow", "Roboto Condensed", sans-serif'],
    times: ["Times New Roman", '"Times New Roman", Times, serif'], verdana: ["Verdana", 'Verdana, "DejaVu Sans", sans-serif'] };   // as .wd-f-... in css/styles.css
  var LAYS = ["title", "content", "section", "two", "only"], KEYS = ["t", "1", "2", "3"], PROPS = ["f", "s", "b", "i", "u", "c", "al", "k"];
  var KEY_NAMES = { t: "Title", 1: "First level", 2: "Second level", 3: "Third level" }, COLOURS = ["auto", "white", "darkred", "red", "orange", "yellow", "lightgreen", "green", "lightblue", "blue", "darkblue", "purple", "lightgrey"], LAY_NAMES = { title: "Title Slide", content: "Title and Content", section: "Section Header", two: "Two Content", only: "Title Only" };

  var OBJS = { line: ["Line", ["x", "y", "w", "wt", "c"]], pic: ["Logo", ["n", "x", "y", "h"]], num: ["Slide number box", ["x", "y"]] }, NUM_BOX = { x: 2392, y: 1766, w: 762, h: 101 }, LINE_MAX = 3387, PT = 0.0353;   // NUM_BOX: its usual place, and its size
  var MEASURES = { w: " cm wide", h: " cm high", x: " cm from the left", y: " cm from the top" };

  function keyName(lay, k) { return OBJS[k] ? OBJS[k][0] : k === "1" && lay === "title" ? "Subtitle" : k === "1" && lay === "section" ? "Text" : KEY_NAMES[k]; }

  function readMaster(ma) {   // -> {"t": {f, s, ...}, "1": {...}, "title.t": {...}, bg: ""}
    var o = { bg: "" };
    String(ma || "").split(";").forEach(function (x) {
      var i = x.indexOf("="), k = x.slice(0, i), v = x.slice(i + 1), key = k.split(".");
      if (k === "bg") { o.bg = v; return; }
      if (OBJS[k]) { o[k] = {}; v.split(",").forEach(function (y) { var j = y.indexOf("."), p = y.slice(0, j), w = y.slice(j + 1); if (OBJS[k][1].indexOf(p) >= 0 && (p === "c" || p === "n" ? /^[a-z]+$/ : /^\d{1,4}$/).test(w)) { o[k][p] = w; } }); return; }
      if (i < 0 || KEYS.indexOf(key[key.length - 1]) < 0 || key.length > 2 || key.length === 2 && LAYS.indexOf(key[0]) < 0) { return; }
      v.split(",").forEach(function (y) { var j = y.indexOf("."), p = y.slice(0, j), w = y.slice(j + 1); if (PROPS.indexOf(p) >= 0 && /^[a-z0-9]+$/.test(w)) { (o[k] = o[k] || {})[p] = w; } });
    });
    return o;
  }
  function writeMaster(o) {   // always in the same order, so two masters can be compared as text
    var out = [];
    [""].concat(LAYS).forEach(function (l) { KEYS.forEach(function (k) { var x = o[(l ? l + "." : "") + k], v = x ? PROPS.filter(function (p) { return x[p]; }).map(function (p) { return p + "." + x[p]; }).join(",") : ""; if (v) { out.push((l ? l + "." : "") + k + "=" + v); } }); });
    return out.concat(o.bg ? ["bg=" + o.bg] : [], Object.keys(OBJS).filter(function (k) { return o[k]; }).map(function (k) { return k + "=" + OBJS[k][1].filter(function (p) { return o[k][p]; }).map(function (p) { return p + "." + o[k][p]; }).join(","); })).join(";");
  }
  function tidyMaster(ma) { return writeMaster(readMaster(ma)); }
  function changeMaster(ma, key, set) { var o = readMaster(ma); if (key === "bg") { o.bg = set; } else if (set === null) { delete o[key]; } else { o[key] = Object.assign({}, o[key], set); } return writeMaster(o); }
  /* What a line gets. The master says it for every layout, and a layout master can say something else. As in PowerPoint, some layouts have a look of their own that the slide master does not change:
     the big headings of Title Slide and Section Header, the size of the words under them, the centred Title Slide, and the grey words of Section Header */
  function masterLook(ma, lay, b, lv) {
    var o = readMaster(ma), under = b === "subtitle" || lay === "section" && b !== "title", k = b === "title" ? "t" : under ? "1" : String(lv + 1), base = Object.assign({}, o[k]);
    if (lay === "title" || lay === "section") { delete base.s; delete base.al; }
    if (under || b === "title") { delete base.k; }
    if (lay === "section" && under) { delete base.c; }
    return Object.assign(base, o[lay + "." + k]);
  }

  function logoRatio(n) { var p = ppt().PICS[n] || [0, 1, 1]; return p[1] / p[2]; }
  function artOf(ma) {   // the objects as {key, name, x, y, w, h} in cm
    var o = readMaster(ma), out = [];
    if (o.line) { out.push({ key: "line", name: "line", x: o.line.x / 100, y: o.line.y / 100, w: o.line.w / 100, h: o.line.wt / 100 * PT }); }
    if (o.pic) { out.push({ key: "pic", name: "logo", x: o.pic.x / 100, y: o.pic.y / 100, w: o.pic.h / 100 * logoRatio(o.pic.n), h: o.pic.h / 100 }); }
    return out;
  }
  function numberBox(ma) { var n = Object.assign({}, NUM_BOX, readMaster(ma).num); return { key: "num", name: "slide number", x: n.x / 100, y: n.y / 100, w: n.w / 100, h: n.h / 100 }; }
  function firstObj(key, logo) { return key === "line" ? { x: "1194", y: "952", w: "1000", wt: "100" } : key === "pic" ? { n: logo, x: String(Math.round(1693.5 - 400 * logoRatio(logo))), y: "553", h: "800" } : {}; }   // a new object is in the middle of the slide, as in PowerPoint
  function cut(n) { return Math.round(n * 1000) / 1000; }
  function artCss(ma, C) {   // the line and the logo are backgrounds of the slide, so they are behind the words in every view, and generate.py needs no copy of them
    var o = readMaster(ma), art = artOf(ma), imgs = [], sizes = [], places = [], W = 33.87, H = 19.05, css = "";
    art.forEach(function (a) {
      var col = o.line && o.line.c ? HEX(o.line.c) : "#156082";
      imgs.unshift(a.key === "line" ? "linear-gradient(" + col + "," + col + ")" : 'url("' + ppt().picSrc(o.pic.n) + '")');
      sizes.unshift(cut(a.w / W * 100) + "% " + (a.key === "line" ? "max(1px," + cut(a.h / H * 100) + "%)" : cut(a.h / H * 100) + "%"));
      places.unshift(cut(Math.abs(W - a.w) < 0.01 ? 0 : a.x / (W - a.w) * 100) + "% " + cut(a.y / (H - a.h) * 100) + "%");   // a percentage of a background place is of the space that is left
    });
    if (art.length) { css = ".ppt-slide" + C + "{background-image:" + imgs.join(",") + ";background-size:" + sizes.join(",") + ";background-position:" + places.join(",") + ";background-repeat:no-repeat;-webkit-print-color-adjust:exact;print-color-adjust:exact}\n"; }
    if (o.num) { var n = numberBox(ma); css += C + " .ppt-foot.is-number{left:" + cut(n.x / W * 100) + "%;top:" + cut(n.y / H * 100) + "%}\n"; }
    return css;
  }

  var made = {};   // the style rules of each master, made once
  function masterClass(ma) {
    if (!made[ma]) {
      made[ma] = "ppt-ma-" + (Object.keys(made).length + 1);
      if (typeof document !== "undefined") { var st = document.createElement("style"); st.textContent = masterCss(ma, "." + made[ma]); document.head.appendChild(st); }
    }
    return " " + made[ma];
  }
  function lookCss(l, sizes) {
    return (l.f && FONTS[l.f] ? "font-family:" + FONTS[l.f][1] + ";" : "") + (l.s && sizes ? "font-size:" + Math.round(l.s / 9.6 * 1000) / 1000 + "cqw;" : "") + (l.b ? "font-weight:700;" : "") + (l.i ? "font-style:italic;" : "") +
      (l.u ? "text-decoration:underline;" : "") + (l.c ? "color:" + HEX(l.c) + ";" : "") + (l.al ? "text-align:" + l.al + ";" : "");
  }
  function HEX(c) { return word().formatOf("c:" + c).hex; }
  function masterCss(ma, C) {
    var css = "", bg = readMaster(ma).bg;
    function rule(sel, body) { if (body) { css += sel + "{" + body + "}\n"; } }
    if (bg) { rule(C + ':not([class*="ppt-bg-"])', "--ppt-back:" + BACK_HEX(bg)); }
    LAYS.forEach(function (lay) {
      ["title", "subtitle", "body", "body2"].forEach(function (b) {
        if ((b === "subtitle") !== (lay === "title") && b !== "title" || lay === "only" && b !== "title" || b === "body2" && lay !== "two") { return; }
        var box = " .ppt-box-" + b + ".ppt-in-" + lay, one = b === "title" || b === "subtitle" || lay === "section";
        (one ? [0] : [0, 1, 2]).forEach(function (lv) {
          var l = masterLook(ma, lay, b, lv), not = lv ? "" : ":not(.ppt-lv-1,.ppt-lv-2)", notW = lv ? "" : ":not(.wd-lv-1,.wd-lv-2)", mark = l.k && BULLETS[l.k];
          var a = ".ppt-slide" + C + box + " .ppt-line" + (lv ? ".ppt-lv-" + lv : not), w = " .ppt-ed.is-rich .wd-page .wd-p" + (lv ? ".wd-lv-" + lv : notW), e = ".ppt-slide" + C + box + w;
          rule(a + "," + e, lookCss(l, true));
          if (mark) { rule(a + ":not(.is-empty,.ppt-plain)::before," + e + ":not(.is-empty)::before", l.k === "none" ? "content:none" : 'content:"' + mark[1] + '"'); if (l.k === "none") { rule(a + "," + e, "padding-left:0"); } }
          if (lay === "content" || lay === "title" && b === "subtitle") { rule(".ppt-panel" + C + " .ppt-ed-" + b + ".is-rich .wd-page .wd-p" + (lv ? ".wd-lv-" + lv : notW), lookCss(l, false)); }   // the typing box on phones
        });
      });
    });
    return css + artCss(ma, C);
  }
  function BACK_HEX(k) { var P = ppt(); return P && P.BACKS[k] ? P.BACKS[k][1] : "#ffffff"; }

  function wordFor(p, v) {   // "Times New Roman", "40 pt", "Bold", "Dark Blue", "Center", "Dash bullet"
    return p === "f" ? FONTS[v][0] : p === "s" ? v + " pt" : p === "c" ? word().formatOf("c:" + v).colour : p === "al" ? { left: "Align Left", center: "Center", right: "Align Right" }[v] : p === "k" ? (v === "none" ? "No" : BULLETS[v][0]) + " bullet" : { b: "Bold", i: "Italic", u: "Underline" }[p];
  }
  function lookWords(x) { return PROPS.filter(function (p) { return x[p]; }).map(function (p) { return wordFor(p, x[p]); }).join(", "); }
  function readWord(w) {   // the other way round -> {f: "times"}, or null
    var m = /^(\d+) pt$/.exec(w), out = null;
    if (m) { return { s: m[1] }; }
    if ((m = /^Not (bold|italic|underline)$/.exec(w))) { out = {}; out[m[1].charAt(0)] = ""; return out; }
    [["f", Object.keys(FONTS)], ["c", COLOURS], ["al", ["left", "center", "right"]], ["k", Object.keys(BULLETS)], ["b", ["1"]], ["i", ["1"]], ["u", ["1"]]].forEach(function (x) {
      x[1].forEach(function (v) { if (!out && wordFor(x[0], v) === w) { out = {}; out[x[0]] = v === "auto" ? "" : v; } });
    });
    return out;
  }
  function masterStep(l) {   // a solution line about the master -> what it does to a master, or null
    var m = /^\[Master, (?:(.+) layout, )?(.+?): (.+)\]$/.exec(l);
    if (!m) { return null; }
    var lay = m[1] ? LAYS.filter(function (x) { return LAY_NAMES[x] === m[1]; })[0] : "", key = KEYS.filter(function (k) { return keyName(lay, k) === m[2]; })[0], B = ppt().BACKS, back = Object.keys(B).filter(function (k) { return B[k][0] === m[3]; })[0], sets;
    var obj = Object.keys(OBJS).filter(function (k) { return OBJS[k][0] === m[2]; })[0];
    if (obj) {
      var put = {};
      m[3].split(", ").forEach(function (w) {
        var n = /^([\d.]+)( pt| cm .+)$/.exec(w), p = n && (n[2] === " pt" ? "wt" : Object.keys(MEASURES).filter(function (q) { return MEASURES[q] === n[2]; })[0]), c = COLOURS.filter(function (x) { return wordFor("c", x) === w; })[0], pic = Object.keys(ppt().PICS).filter(function (x) { return ppt().PICS[x][0] === w; })[0];
        if (p && OBJS[obj][1].indexOf(p) >= 0) { put[p] = String(Math.round(n[1] * 100)); } else if (c && obj === "line") { put.c = c; } else if (pic && obj === "pic") { put.n = pic; } else { throw new Error("A solution line that is not understood: " + l); }
      });
      return function (ma) { return changeMaster(readMaster(ma)[obj] ? ma : changeMaster(ma, obj, firstObj(obj, put.n || "lighthouse")), obj, put); };
    }
    if (m[2] === "background" && back) { return function (ma) { return changeMaster(ma, "bg", back); }; }
    sets = m[3] === "Theme look" ? [{ f: "", s: "", b: "", i: "", u: "", c: "", al: "", k: "" }] : m[3].split(", ").map(readWord);
    if (lay === undefined || !key || sets.indexOf(null) >= 0) { throw new Error("A solution line that is not understood: " + l); }
    return function (ma) { return sets.reduce(function (x, set) { return changeMaster(x, (lay ? lay + "." : "") + key, set); }, ma); };
  }

  /* Slide Master view. kit: what js/powerpoint-course.js gives. The masters are on the left (or above, on a phone) and the open one is beside them. A line is chosen on the slide or with the
     buttons above it, because a line on a phone is only a few pixels high. Every change goes to all the slides at once and is one step for Undo */
  function masterView(kit) {
    var elx = kit.elx, el = elx("div", "ppt-master"), list = elx("div", "ppt-master-list"), side = elx("div", "ppt-master-side"), slide = elx("div"), bar = elx("div", "ppt-master-bar"), pick = elx("div", "ppt-master-pick"), panel = elx("div", "ppt-master-colours"), msg = elx("p", "ppt-master-note"), lay = "", key = "t", on = false, open = "", C = {}, F = {}, keys = KEYS.concat(kit.has("mobjects") ? ["line", "pic"] : [], kit.has("mnumber") ? ["num"] : []), feet = kit.has("mnumber") || kit.has("footer");
    el.hidden = true;
    pick.setAttribute("role", "group");
    pick.setAttribute("aria-label", "Line to change");
    [""].concat(LAYS).forEach(function (l) { var b = kit.button("ppt-master-thumb" + (l ? "" : " is-top"), null, function () { lay = l; open = ""; if (!keys.some(function (k) { return k === key && hasKey(k); })) { key = "t"; } draw(); }); b.setAttribute("data-master", l || "top"); list.appendChild(b); });
    keys.forEach(function (k) { var b = kit.button("wd-opt", keyName("", k), function () { key = k; open = ""; if (OBJS[k] && k !== "num" && !readMaster(kit.now())[k]) { kit.set(changeMaster(kit.now(), k, firstObj(k, kit.logo)), "The " + OBJS[k][0].toLowerCase() + " is on the slide master now, in the middle. Type its size and its position."); } draw(); }); b.setAttribute("data-key", k); pick.appendChild(b); });
    function hasKey(k) { return !lay || !OBJS[k] && (k === "t" || (lay === "title" || lay === "section" ? k === "1" : lay !== "only")); }
    function sel(name, label, options, fn) {
      var w = elx("label", "ppt-master-field", label), s = elx("select");
      s.setAttribute("data-set", name);
      options.forEach(function (o) { var x = elx("option", null, o[1]); x.value = o[0]; s.appendChild(x); });
      s.addEventListener("change", function () { fn(s.value); });
      w.appendChild(s); bar.appendChild(w); C[name] = s;
    }
    function shades(name, label, options, fn) {   // a list with colour squares. options: [value, name, colour]
      var w = elx("div", "ppt-master-field"), b = kit.button("wd-opt", null, function () { open = open === name ? "" : name; draw(); if (open) { (panel.querySelector("[aria-pressed=true]") || panel.firstChild).focus({ preventScroll: true }); } });
      b.setAttribute("data-set", name);
      w.appendChild(elx("span", "", label)); w.appendChild(b); bar.appendChild(w);
      C[name] = b;
      b._draw = function (now) {
        var at = options.filter(function (o) { return o[0] === now; })[0] || options[0];
        shade(b, at[2], at[1]);
        b.appendChild(elx("span", "ppt-master-down"));
        b.setAttribute("aria-label", label + ": " + at[1]);
        b.setAttribute("aria-expanded", String(open === name));
        if (open !== name) { return; }
        panel.setAttribute("aria-label", label);
        options.forEach(function (o) {
          var x = kit.button("wd-opt", null, function () { open = ""; fn(o[0]); draw(); b.focus({ preventScroll: true }); });
          shade(x, o[2], o[1]);
          x.setAttribute("data-value", o[0]);
          x.setAttribute("aria-pressed", String(o === at));
          panel.appendChild(x);
        });
      };
    }
    function shade(b, hex, name) { var d = elx("span", "wd-dot"); b.textContent = ""; d.style.background = hex || "none"; b.appendChild(d); b.appendChild(elx("span", "", name)); }
    function put(p, v) { var set = {}; set[p] = v; kit.set(changeMaster(kit.now(), (lay ? lay + "." : "") + key, set), (lay ? LAY_NAMES[lay] + " layout" : "Slide master") + ", " + keyName(lay, key).toLowerCase() + ": " + (v ? lookWords(set) : "back to the theme") + "."); }
    sel("f", "Font", [["", "Theme font"]].concat(Object.keys(FONTS).map(function (f) { return [f, FONTS[f][0]]; })), function (v) { put("f", v); });
    sel("s", "Size", [["", "Usual"]].concat(kit.sizes.map(function (n) { return [String(n), n + " pt"]; })), function (v) { put("s", v); });
    shades("c", "Color", COLOURS.map(function (c) { return [c === "auto" ? "" : c, kit.hex(c).colour, c === "auto" ? "" : kit.hex(c).hex]; }), function (v) { put("c", v); });
    [["b", "Bold"], ["i", "Italic"], ["u", "Underline"]].forEach(function (x) { var b = kit.button("wd-rb wd-rb-" + x[1].toLowerCase(), null, function () { put(x[0], b.getAttribute("aria-pressed") === "true" ? "" : "1"); }); b.innerHTML = "<span>" + x[1].charAt(0) + "</span>"; b.title = x[1]; b.setAttribute("aria-label", x[1]); b.setAttribute("data-set", x[0]); bar.appendChild(b); C[x[0]] = b; });
    sel("al", "Align", [["", "Usual"], ["left", "Left"], ["center", "Center"], ["right", "Right"]], function (v) { put("al", v); });
    function cmBox(p, label) {   // Width, Height and the two positions of an object
      var w = elx("label", "ppt-master-field ppt-master-cm", label + " (cm)"), i = elx("input"), was = "";
      i.type = "text"; i.inputMode = "decimal"; i.autocomplete = "off"; i.maxLength = 6;
      i.setAttribute("data-set", p);
      i.addEventListener("focus", function () { was = i.value; i.select(); });
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); i.blur(); } if (!e.ctrlKey && !e.metaKey) { e.stopPropagation(); } });
      i.addEventListener("change", function () {
        var t = i.value.trim().replace(",", ".").replace(/ *cm$/i, ""), n = Math.round(t * 100), low = p === "x" || p === "y" ? 0 : 20, high = p === "y" || p === "h" ? 1900 : LINE_MAX, set = {};
        if (!/^\d*\.?\d+$|^\d+\.$/.test(t) || n < low || n > high) { i.value = was; kit.say("Type a number from " + low / 100 + " to " + high / 100 + " in the box " + label + "."); return; }
        set[p] = String(n);
        kit.set(changeMaster(kit.now(), key, set), "Slide master, " + OBJS[key][0].toLowerCase() + ": " + n / 100 + MEASURES[p] + ".");
      });
      w.appendChild(i); bar.appendChild(w); F[p] = i;
    }
    if (keys.length > KEYS.length) {
      sel("wt", "Weight", [50, 100, 150, 225, 300, 450, 600].map(function (n) { return [String(n), n / 100 + " pt"]; }), function (v) { kit.set(changeMaster(kit.now(), "line", { wt: v }), "Slide master, line: " + v / 100 + " pt."); });
      cmBox("w", "Width"); cmBox("h", "Height"); cmBox("x", "Horizontal position"); cmBox("y", "Vertical position");
      F.gone = kit.button("wd-opt ppt-master-gone", "Delete", function () { var k = key; key = "t"; kit.set(changeMaster(kit.now(), k, null), "The " + OBJS[k][0].toLowerCase() + " is not on the master any more."); });
      bar.appendChild(F.gone);
    }
    sel("k", "Bullets", [["", "Usual"]].concat(Object.keys(BULLETS).map(function (k) { return [k, BULLETS[k][0]]; })), function (v) { put("k", v); });
    shades("bg", "Background Styles", [["", "Theme", "#ffffff"]].concat(Object.keys(kit.backs).map(function (k) { return [k, kit.backs[k][0], kit.backs[k][1]]; })), function (v) { kit.set(changeMaster(kit.now(), "bg", v), "Background of every slide: " + (v ? kit.backs[v][0] : "the theme") + "."); });
    slide.addEventListener("click", function (e) { var l = e.target.closest("[data-key]"); if (l) { key = l.getAttribute("data-key"); open = ""; draw(); } });
    var shut = kit.button("quiz-button ppt-master-close", "Close Master View", function () { toggle(); });
    panel.setAttribute("role", "group");
    [pick, bar, panel, slide, msg, shut].forEach(function (x) { side.appendChild(x); });
    el.appendChild(list); el.appendChild(side);

    function sample(l) {   // the slide that a master shows
      var t = { title: "Click to edit Master title style" }, levels = "Edit Master text styles\nSecond level\nThird level", f = [[0, ""], [0, "lv:1"], [0, "lv:2"]], a = l || "content";
      if (a === "title") { t.subtitle = "Click to edit Master subtitle style"; } else if (a === "section") { t.body = "Edit Master text styles"; } else if (a !== "only") { t.body = levels; if (a === "two") { t.body2 = levels; } }
      return kit.slide(a, t, a === "content" || a === "two" ? { body: f, body2: f } : {}, kit.now());
    }
    function spot(a, words, k) {   // a frame around an object, or one of the three footer boxes
      var e = elx("span", "ppt-master-spot" + (k && k === key ? " is-picked" : "") + (words === undefined ? "" : " is-foot"), words);
      e.style.cssText = "left:" + cut(a.x / 33.87 * 100) + "%;top:" + cut(a.y / 19.05 * 100) + "%;width:" + cut(a.w / 33.87 * 100) + "%;height:" + cut(a.h / 19.05 * 100) + "%";
      if (k) { e.setAttribute("data-key", k); }
      slide.appendChild(e);
    }
    function draw() {
      if (!on) { return; }
      [""].concat(LAYS).forEach(function (l, i) {
        var s = sample(l), b = list.children[i];
        b.innerHTML = '<span class="ppt-slide' + kit.cls(s.skin) + '" aria-hidden="true">' + kit.html(s, false) + "</span><span>" + (l ? LAY_NAMES[l] + " layout" : "Slide master") + "</span>";
        b.setAttribute("aria-pressed", String(l === lay));
      });
      var s = sample(lay), at = readMaster(kit.now())[(lay ? lay + "." : "") + key] || {};
      slide.className = "ppt-slide ppt-master-slide" + kit.cls(s.skin);
      slide.innerHTML = kit.html(s, false);
      Array.prototype.forEach.call(slide.querySelectorAll(".ppt-line"), function (l) { var k = l.closest(".ppt-box-title") ? "t" : l.classList.contains("ppt-lv-1") ? "2" : l.classList.contains("ppt-lv-2") ? "3" : "1"; l.setAttribute("data-key", k); l.classList.toggle("is-picked", k === key); });
      if (!lay && keys.length > KEYS.length) { artOf(kit.now()).forEach(function (a) { spot(a, undefined, a.key); }); }
      if (feet) { spot({ x: 2.33, y: 17.66, w: 7.62, h: 1.01 }, "Date"); spot({ x: 11.22, y: 17.66, w: 11.43, h: 1.01 }, kit.foot() || "Footer"); spot(numberBox(kit.now()), "\u2039#\u203a", !lay && kit.has("mnumber") ? "num" : ""); slide.lastChild.classList.add("is-number"); }
      Array.prototype.forEach.call(pick.children, function (b) { var k = b.getAttribute("data-key"); b.hidden = !hasKey(k); b.textContent = (k === "line" || k === "pic") && !readMaster(kit.now())[k] ? "Insert " + keyName("", k) : keyName(lay, k); b.setAttribute("aria-pressed", String(k === key)); });
      ["f", "s", "al", "k"].forEach(function (p) { C[p].value = at[p] || ""; });
      panel.textContent = "";
      panel.hidden = !open;
      C.c._draw(at.c || "");
      C.bg._draw(readMaster(kit.now()).bg);
      ["b", "i", "u"].forEach(function (p) { C[p].setAttribute("aria-pressed", String(!!at[p])); C[p].hidden = !!lay; });
      ["s", "al", "bg"].forEach(function (p) { C[p].parentNode.hidden = !!lay; });
      C.k.parentNode.hidden = !!lay || key === "t";
      var obj = OBJS[key];
      if (obj) { ["f", "s", "al", "k", "bg"].concat(key === "line" ? [] : ["c"]).forEach(function (p) { C[p].parentNode.hidden = true; }); ["b", "i", "u"].forEach(function (p) { C[p].hidden = true; }); } else { C.f.parentNode.hidden = C.c.parentNode.hidden = false; }
      if (F.x) {
        var box = key === "num" ? Object.assign({}, NUM_BOX, at) : at;
        C.wt.parentNode.hidden = key !== "line"; C.wt.value = at.wt || "";
        ["w", "h", "x", "y"].forEach(function (p) { F[p].parentNode.hidden = !obj || obj[1].indexOf(p) < 0; F[p].value = box[p] ? String(box[p] / 100) : ""; });
        F.gone.hidden = !obj || key === "num";
      }
      msg.textContent = obj ? "The positions are from the left side and from the top of the slide. The slide is 33.87 cm wide and 19.05 cm high." : lay ? "This is a layout master. A change here reaches only slides with the layout " + LAY_NAMES[lay] + "." : "This is the slide master. Click a line on the slide, then choose its look. A change here reaches every slide.";
    }
    function toggle() {
      on = !on;
      if (on) { kit.open(); lay = ""; key = "t"; open = ""; }
      el.hidden = !on;
      kit.app.classList.toggle("is-master", on);
      kit.app.querySelector(".ppt-rb-master").setAttribute("aria-pressed", String(on));
      if (on) { draw(); list.children[0].focus({ preventScroll: true }); } else { kit.close(); }
    }
    return { el: el, toggle: toggle, draw: draw, isOn: function () { return on; } };
  }

  /* ---------- 3. Objects on a slide ---------- */
  var SW = 33.87, SH = 19.05;
  // The new kinds of shape, as in SHAPES of js/powerpoint-course.js: the name, the size it starts with (cm) and the part that holds the words. generate.py has the same list (PPT_MORE_SHAPES)
  var SHAPES = { line: ["Line", 8, 0, [0, 0, 1, 1]], arrow: ["Arrow", 8, 0, [0, 0, 1, 1]], crect: ["Rectangular Callout", 8, 4, [0, 0, 1, 1]], cround: ["Rounded Callout", 8, 4, [0.03, 0.03, 0.97, 0.97]], coval: ["Oval Callout", 8, 5, [0.146, 0.146, 0.854, 0.854]],
    sunny: ["Sun", 6, 6, [0.3, 0.3, 0.7, 0.7]], abprev: ["Action Button Back", 3, 3, [0, 0, 1, 1]], abnext: ["Action Button Next", 3, 3, [0, 0, 1, 1]], abfirst: ["Action Button Beginning", 3, 3, [0, 0, 1, 1]], ablast: ["Action Button End", 3, 3, [0, 0, 1, 1]], abhome: ["Action Button Home", 3, 3, [0, 0, 1, 1]], abblank: ["Action Button Blank", 5, 2, [0, 0, 1, 1]] };
  var TIP = [0.292, 1.125], HEADS = { "": "No arrowhead", start: "Arrowhead at the start", end: "Arrowhead at the end" };   // TIP: where the tip of a new callout is, as part of its width and height
  var TOOLS = ["exact", "arrows", "tshade", "tvalign", "ctitles", "cscale", "clabels", "clegend", "cpull", "video", "audio", "playback", "link", "action"];
  function cm2(n) { return Math.round(n * 100) / 100; }
  function isLine(o) { return !!o && (o.shape === "line" || o.shape === "arrow"); }
  function isCall(o) { return !!o && /^c(rect|round|oval)$/.test(o.shape || ""); }
  function headOf(o) { return o.hd === undefined ? o.shape === "arrow" ? "end" : "" : o.hd; }
  function tipOf(o) { return { x: o.x + (o.tx === undefined ? TIP[0] : o.tx) * o.w, y: o.y + (o.ty === undefined ? TIP[1] : o.ty) * o.h }; }   // in cm on the slide
  function endsOf(o) { return [{ x: o.fx ? o.x + o.w : o.x, y: o.fy ? o.y + o.h : o.y }, { x: o.fx ? o.x : o.x + o.w, y: o.fy ? o.y : o.y + o.h }]; }   // where a line starts and where it ends
  function lockOf(o) { return o.lk === undefined ? !!o.pic : o.lk; }

  function grid(v, t, good) {   // shading or vertical alignment of every cell, or undefined when it is all the usual one
    if (!Array.isArray(v) || v.length !== t.length || !v.every(function (r) { return Array.isArray(r) && r.length === t[0].length && r.every(function (x) { return !x || good(x); }); })) { return undefined; }
    return v.some(function (r) { return r.some(Boolean); }) ? v.map(function (r) { return r.map(function (x) { return x || ""; }); }) : undefined;
  }
  /* What only this course knows about an object. It is kept only when it is not the usual thing, so old saved work and PowerPoint Basic stay as they were. o: the new object, q: what it is made of */
  function keep(o, q) {
    var n3 = function (v) { return Math.round(v * 1000) / 1000; };
    if (typeof q.lk === "boolean" && q.lk !== !!o.pic) { o.lk = q.lk; }
    if (!o.pic && !o.chart) { if (q.deco === true) { o.deco = true; } else if (q.alt) { o.alt = String(q.alt).slice(0, 250); } }
    if (isLine(o)) {
      o.fill = o.text = "";
      if (q.fx) { o.fx = true; }
      if (q.fy) { o.fy = true; }
      if (q.hd in HEADS && q.hd !== (o.shape === "arrow" ? "end" : "")) { o.hd = q.hd; }
    }
    if (isCall(o) && isFinite(q.tx) && isFinite(q.ty) && (n3(q.tx) !== TIP[0] || n3(q.ty) !== TIP[1])) { o.tx = n3(q.tx); o.ty = n3(q.ty); }
    if (o.table) {
      var sh = grid(q.sh, o.table, function (x) { return !!ppt().PAINTS[x]; }), va = grid(q.va, o.table, function (x) { return x === "m" || x === "b"; });
      if (sh) { o.sh = sh; }
      if (va) { o.va = va; }
    }
    if (goodLink(q.ln)) { o.ln = q.ln; if (q.lt === true && o.text) { o.lt = true; } }
    return o.pic ? keepClip(o, q) : o;
  }
  function extra(p) {   // the same things from a lesson or from saved work, or null
    var out = {}, any = false;
    if (p.chart) { keepChart(out, p); return Object.keys(out).length ? out : null; }
    ["lk", "alt", "deco", "fx", "fy", "hd", "tx", "ty", "sh", "va", "st", "hs", "ln", "lt"].forEach(function (k) { if (p[k] !== undefined && !(p.pic && (k === "alt" || k === "deco"))) { out[k] = p[k]; any = true; } });
    if (p.table && out.sh === undefined && out.va === undefined && !out.alt && out.lk === undefined && !out.deco) { any = false; }
    return any ? out : null;
  }
  function fresh(o) { return isLine(o) ? { line: "teal", wt: 1 } : {}; }   // a new line is thin, as in PowerPoint

  function span(o) {   // a line can be as thin as 0 cm. -> the smallest and the biggest places it can have
    o.w = Math.max(0, Math.min(60, o.w));
    o.h = Math.max(0, Math.min(60, o.h));
    if (o.w + o.h < 0.2) { o.w = 0.2; }
    o.x = Math.max(Math.min(0, 1 - o.w), Math.min(Math.max(SW - 1, SW - o.w), o.x));
    o.y = Math.max(Math.min(0, 1 - o.h), Math.min(Math.max(SH - 1, SH - o.h), o.y));
  }

  /* The drawings, in cm. ppt_more_outline() in generate.py is the same */
  function N(v) { return String(Math.round(v * 100) / 100); }
  function outline(k, w, h, o) {
    if (k === "sunny" || /^ab/.test(k)) { return buttonPath(k, w, h); }
    if (k === "line" || k === "arrow") { return linePath(o || { shape: k, x: 0, y: 0, w: w, h: h, wt: 2.25 }); }
    var tx = o && o.tx !== undefined ? o.tx : TIP[0], ty = o && o.ty !== undefined ? o.ty : TIP[1], dx = (tx - 0.5) * w, dy = (ty - 0.5) * h, tip = N(tx * w) + " " + N(ty * h);
    if (k === "coval") {   // the tip comes out of the oval, 11 degrees to each side
      var a = Math.atan2(dy * w, dx * h), at = function (t) { return N(w / 2 + w / 2 * Math.cos(t)) + " " + N(h / 2 + h / 2 * Math.sin(t)); };
      return "M" + at(a + 0.192) + "A" + N(w / 2) + " " + N(h / 2) + " 0 1 1 " + at(a - 0.192) + "L" + tip + "Z";
    }
    var r = k === "cround" ? Math.min(w, h) / 6 : 0, flat = Math.abs(dy) >= Math.abs(dx * h / w), side = flat ? dy < 0 ? 0 : 2 : dx > 0 ? 1 : 3;   // the side that the tip comes out of: 0 top, 1 right, 2 bottom, 3 left
    var p1 = (flat ? dx : dy) > 0 ? 7 / 12 : 2 / 12, p2 = (flat ? dx : dy) > 0 ? 10 / 12 : 5 / 12;
    var bend = function (x, y) { return r ? "A" + N(r) + " " + N(r) + " 0 0 1 " + N(x) + " " + N(y) : ""; };
    return "M" + N(r) + " 0" + (side === 0 ? "L" + N(w * p1) + " 0L" + tip + "L" + N(w * p2) + " 0" : "") + "L" + N(w - r) + " 0" + bend(w, r) + (side === 1 ? "L" + N(w) + " " + N(h * p1) + "L" + tip + "L" + N(w) + " " + N(h * p2) : "") + "L" + N(w) + " " + N(h - r) + bend(w - r, h) +
      (side === 2 ? "L" + N(w * p2) + " " + N(h) + "L" + tip + "L" + N(w * p1) + " " + N(h) : "") + "L" + N(r) + " " + N(h) + bend(0, h - r) + (side === 3 ? "L0 " + N(h * p2) + "L" + tip + "L0 " + N(h * p1) : "") + "L0 " + N(r) + bend(r, 0) + "Z";
  }
  function linePath(o) {   // a line and its arrowhead, from the top left corner of the object. The head is a triangle of 4.5 times the weight, and its point ends exactly at the end of the line
    var e = endsOf(o), a = { x: e[0].x - o.x, y: e[0].y - o.y }, b = { x: e[1].x - o.x, y: e[1].y - o.y }, hd = headOf(o), at = hd === "start" ? a : b, from = hd === "start" ? b : a;
    var long = Math.sqrt((b.x - a.x) * (b.x - a.x) + (b.y - a.y) * (b.y - a.y)) || 1, ux = (at.x - from.x) / long, uy = (at.y - from.y) / long, pen = o.wt * PT, s = Math.min(long, Math.max(o.wt, 2.25) * 4.5 * PT), tip = pen / 2;
    var P = function (back, out) { return N(at.x - ux * back - uy * out) + " " + N(at.y - uy * back + ux * out); };
    if (!hd) { return "M" + N(a.x) + " " + N(a.y) + "L" + N(b.x) + " " + N(b.y); }
    return "M" + N(from.x) + " " + N(from.y) + "L" + P(s, 0) + "M" + P(tip, 0) + "L" + P(s, s / 2 - pen / 2) + "L" + P(s, pen / 2 - s / 2) + "Z";
  }
  function said(o, words, name) { return o.deco ? ' aria-hidden="true"' : o.alt ? ' role="img" aria-label="' + esc(o.alt) + '"' : words ? ' aria-hidden="true"' : ' role="img" aria-label="' + name + '"'; }
  function inside(o) {   // the drawing of a line. The clear line under it is wider, so that a finger can hit it. A line of 0 cm high has no box to draw in, so the drawing is 1 cm bigger at every side
    var P = ppt().PAINTS, c = o.line ? P[o.line][1] : "none", d = linePath(o), q = function (v) { return Math.round(v / SW * 10000) / 100; };
    return '<svg class="ppt-lineart" viewBox="-1 -1 ' + N(o.w + 2) + " " + N(o.h + 2) + '"' + said(o, false, SHAPES[o.shape][0]) + ' style="left:' + q(-1) + "cqw;top:" + q(-1) + "cqw;width:" + q(o.w + 2) + "cqw;height:" + q(o.h + 2) + 'cqw"><path class="ppt-hit" d="' + d + '"/><path d="' + d + '" fill="' + c + '" stroke="' + c + '" stroke-width="' + cm2(o.wt * PT) + '" stroke-linejoin="round"/></svg>';
  }
  function dark(hex) { var c = [1, 3, 5].map(function (i) { return parseInt(hex.slice(i, i + 2), 16); }); return c[0] * 0.299 + c[1] * 0.587 + c[2] * 0.114 < 140; }
  function cellStyle(o, r, c) {   // ppt_cell_style() in generate.py is the same. The words turn white or dark, so that they are easy to read: simpler than PowerPoint
    var s = o.sh && o.sh[r][c] ? ppt().PAINTS[o.sh[r][c]][1] : "", v = o.va ? o.va[r][c] : "";
    s = (s ? "background:" + s + ";color:" + (dark(s) ? "#ffffff" : "#1f1f1f") + ";" : "") + (v ? "align-content:" + (v === "m" ? "center" : "end") : "");
    return s ? ' style="' + s + '"' : "";
  }
  function movedCells(t, n, what, r, c) {   // after a row or a column came or went: the shading and the vertical alignment go with their cells
    var out = {};
    ["sh", "va"].forEach(function (k) {
      if (!t[k]) { return; }
      var l = t[k].map(function (x) { return x.slice(); });
      if (what === "above" || what === "below") { l.splice(what === "below" ? r + 1 : r, 0, l[r].slice()); }
      else if (what === "delrow") { l.splice(r, 1); }
      else { l.forEach(function (x) { if (what === "delcol") { x.splice(c, 1); } else { x.splice(what === "right" ? c + 1 : c, 0, x[c]); } }); }
      out[k] = l;
    });
    return Object.assign({}, n, out);
  }
  function inScope(scope, cell, r, c) { return scope === "all" || (scope === "row" ? r === cell[0] : scope === "col" ? c === cell[1] : r === cell[0] && c === cell[1]); }
  function setCells(t, key, v, scope, cell) {   // -> what changes in the table
    var out = {};
    out[key] = t.table.map(function (row, r) { return row.map(function (x, c) { return inScope(scope, cell, r, c) ? v : t[key] ? t[key][r][c] : ""; }); });
    return out;
  }

  /* Dragging: the ends of a line, and the tip of a callout. -> what changes in the object */
  function pulled(o, d, dx, dy, straight) {
    if (d === "sector") { return draggedSector(o, dx, dy); }
    if (d === "tip") { var t = tipOf(o); return { tx: (t.x + dx - o.x) / o.w, ty: (t.y + dy - o.y) / o.h }; }
    var e = endsOf(o), west = /w/.test(d), north = /n/.test(d), i = (e[0].x < e[1].x || e[0].x === e[1].x && !o.fx) === west && (e[0].y < e[1].y || e[0].y === e[1].y && !o.fy) === north ? 0 : 1, a = e[1 - i], b = { x: e[i].x + dx, y: e[i].y + dy }, w = Math.abs(b.x - a.x), h = Math.abs(b.y - a.y);
    if (straight || h < 0.3 || w < 0.3) { if (w >= h) { b.y = a.y; } else { b.x = a.x; } }   // Shift keeps it straight. Without Shift, a line that is almost straight becomes straight
    e[i] = b;
    return fromEnds(e);
  }
  function fromEnds(e) { return { x: Math.min(e[0].x, e[1].x), y: Math.min(e[0].y, e[1].y), w: Math.abs(e[0].x - e[1].x), h: Math.abs(e[0].y - e[1].y), fx: e[0].x > e[1].x, fy: e[0].y > e[1].y }; }
  function flipped(o, down) {   // Flip Horizontal or Flip Vertical. A line that goes straight down has no left and right, so nothing changes there
    if (isLine(o)) { return down ? { fy: !o.fy } : { fx: !o.fx }; }
    return down ? { tx: o.tx === undefined ? TIP[0] : o.tx, ty: 1 - (o.ty === undefined ? TIP[1] : o.ty) } : { tx: 1 - (o.tx === undefined ? TIP[0] : o.tx), ty: o.ty === undefined ? TIP[1] : o.ty };
  }
  function dress(frame, p) {   // the frame around a line has a handle at each end, and the frame around a callout has the yellow handle
    var e = isLine(p) && endsOf(p), h = frame.querySelector(".ppt-h-tip"), t = isCall(p) && tipOf(p);
    frame.classList.toggle("is-line", !!e);
    frame.classList.toggle("is-rising", !!e && (e[0].x < e[1].x) !== (e[0].y < e[1].y) && p.w > 0 && p.h > 0);
    frame.classList.toggle("is-callout", !!t);
    if (t) { h.style.left = cut((t.x - p.x) / p.w * 100) + "%"; h.style.top = cut((t.y - p.y) / p.h * 100) + "%"; h.setAttribute("aria-label", "Yellow handle: the tip of the callout. The arrow keys move it."); }
    if (h) { h.hidden = !t; }
  }

  // Solution lines: words that js/powerpoint-course.js does not know. -> what changes in the object, or null
  function shapeWord(o, w) {
    var m = /^Tip ([\d.]+) cm from the left and ([\d.]+) cm from the top$/.exec(w), h = Object.keys(HEADS).filter(function (k) { return HEADS[k] === w; })[0];
    return m && isCall(o) ? { tx: (m[1] - o.x) / o.w, ty: (m[2] - o.y) / o.h } : h !== undefined && isLine(o) ? { hd: h } : /^Flip (Horizontal|Vertical)$/.test(w) ? flipped(o, /V/.test(w)) : null;
  }
  function tableWord(t, w) {   // "Shading row 1 Pale Yellow", "Align Middle table"
    var m = /^(?:Shading (?:(row|column) (\d)|(table)) (.+)|Align (Top|Middle|Bottom) (?:(row|column) (\d)|(table)))$/.exec(w), P = ppt().PAINTS, k, one, n;
    if (!m) { return null; }
    one = m[1] || m[6]; n = Number(m[2] || m[7] || 1) - 1;
    k = m[4] && Object.keys(P).filter(function (x) { return P[x][0] === m[4]; })[0];
    if (m[4] && !k) { return null; }
    return setCells(t, k ? "sh" : "va", k || { Top: "", Middle: "m", Bottom: "b" }[m[5]], one === "row" ? "row" : one ? "col" : "all", [n, n]);
  }

  /* The Symbol box. About 30 symbols in 4 subsets, with their names and codes. Any other code works too */
  var SYMBOLS = {
    "Latin-1 Supplement": ["\u00a9 Copyright sign", "\u00ae Registered sign", "\u00b0 Degree sign", "\u00b1 Plus-minus sign", "\u00d7 Multiplication sign", "\u00f7 Division sign", "\u00bd One half", "\u00bc One quarter", "\u00be Three quarters", "\u00b2 Squared", "\u00b3 Cubed", "\u00a3 Pound sign", "\u00a5 Yen sign", "\u00a2 Cent sign", "\u00a7 Section sign"],
    "Currency Symbols": ["\u20ac Euro sign", "\u20b9 Indian rupee sign", "\u20a9 Won sign", "\u20ba Turkish lira sign", "\u20bd Rouble sign"],
    Arrows: ["\u2190 Leftwards arrow", "\u2191 Upwards arrow", "\u2192 Rightwards arrow", "\u2193 Downwards arrow"],
    "Mathematical Operators": ["\u221a Square root", "\u221e Infinity", "\u2248 Almost equal to", "\u2260 Not equal to", "\u2264 Less than or equal to", "\u2265 Greater than or equal to"]
  };
  function codeOf(ch) { return ("000" + ch.charCodeAt(0).toString(16).toUpperCase()).slice(-4); }
  function charOf(code) {   // "00B0" -> the degree sign. "": not a code of something you can see
    var t = String(code).trim().replace(/^U\+/i, ""), n = /^[0-9a-f]{2,4}$/i.test(t) ? parseInt(t, 16) : 0, c = n ? String.fromCharCode(n) : "";
    return n > 32 && !/[\u007f-\u00a0\u00ad\u0300-\u036f\u200b-\u200f\u2028-\u202f\u2060-\u206f\ud800-\uf8ff\ufeff]/.test(c) ? c : "";
  }
  /* kit: elx, button, say, open(title), close(), where(): the place of the cursor as {el, put(ch)}, or null */
  function symbolBox(kit) {
    var spot = kit.where(), elx = kit.elx, row = elx("div", "ppt-symbar"), grid1 = elx("div", "ppt-symbols"), name = elx("p", "ppt-symname"), keys = elx("p", "wd-savebox-buttons"), pick = "", sub, code;
    if (!spot) { kit.say("Click in the words first, at the place where the symbol goes. Then choose Symbol.", true); return; }
    kit.open("Symbol");
    function field(label, el) { var l = elx("label", "wd-cmbox"); l.appendChild(elx("span", null, label)); l.appendChild(el); row.appendChild(l); return el; }
    sub = field("Subset", elx("select", "ppt-symsub"));
    Object.keys(SYMBOLS).forEach(function (k) { var o = elx("option", null, k); o.value = k; sub.appendChild(o); });
    code = field("Character code", elx("input", "ppt-symcode"));
    code.type = "text"; code.maxLength = 6; code.autocomplete = "off"; code.spellcheck = false;
    grid1.setAttribute("role", "group");
    name.setAttribute("role", "status");
    function list() {
      grid1.textContent = "";
      grid1.setAttribute("aria-label", "Symbols: " + sub.value);
      SYMBOLS[sub.value].forEach(function (x) { var b = kit.button("ppt-symbol", x.charAt(0), function () { choose(x.charAt(0)); }); b.title = x.slice(2); b.setAttribute("aria-label", x.slice(2)); b.setAttribute("data-symbol", x.charAt(0)); b.addEventListener("dblclick", go); grid1.appendChild(b); });
    }
    function mark() { Array.prototype.forEach.call(grid1.children, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-symbol") === pick)); }); }
    function choose(ch, typed) {
      var its = "";
      Object.keys(SYMBOLS).forEach(function (k) { SYMBOLS[k].forEach(function (x) { if (x.charAt(0) === ch) { its = x.slice(2); if (sub.value !== k) { sub.value = k; list(); } } }); });
      pick = ch;
      mark();
      if (!typed) { code.value = ch && codeOf(ch); }
      name.textContent = ch ? ch + "  " + (its || "Character") + ", code " + codeOf(ch) : typed ? "Type a code of 4 letters and numbers, such as 00B0." : "";
    }
    function go() {
      if (!pick) { name.textContent = "Choose a symbol first."; return; }
      if (spot.put(pick)) { kit.say("The symbol " + pick + " is in your words."); name.textContent = pick + " is in. Click Close when you are ready."; } else { kit.close(); kit.say("Click in the words first, at the place where the symbol goes.", true); }
    }
    sub.addEventListener("change", function () { list(); mark(); });
    code.addEventListener("input", function () { choose(charOf(code.value), true); });
    code.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
    list();
    keys.appendChild(kit.button("quiz-button ppt-symbol-ok", "Insert", go));
    keys.appendChild(kit.button("quiz-button pdf-secondary ppt-symbol-close", "Close", function () { kit.close(); spot.back(); }));
    [row, grid1, name, keys].forEach(function (x) { kit.box.appendChild(x); });
    choose("");
  }

  /* The Format pane: exact size and position, and Lock aspect ratio. It stays open while the learner clicks other objects. kit: elx, button, say, at(): the object, put(object, words), with(object, changes), name(object), desk, app */
  function formatPane(kit) {
    var elx = kit.elx, el = elx("div", "ppt-pane ppt-fpane"), F = {}, note = elx("p", "ppt-pane-note"), box = elx("div", "ppt-ffields"), tick = elx("label", "wd-tick"), lock = elx("input"), head = elx("p", "ppt-panel-head"), title = elx("span");
    var LABEL = { h: "Height", w: "Width", x: "Horizontal position", y: "Vertical position" };
    el.hidden = true;
    el.setAttribute("role", "group");
    el.setAttribute("aria-label", "Format pane: size and position");
    head.appendChild(title);
    head.appendChild(kit.button("ppt-panel-done ppt-fpane-close", "Close", function () { toggle(); }));
    ["h", "w", "lock", "x", "y"].forEach(function (k) {
      if (k === "lock") { lock.type = "checkbox"; lock.className = "ppt-lock"; tick.appendChild(lock); tick.appendChild(elx("span", null, "Lock aspect ratio")); box.appendChild(tick); return; }
      var l = elx("label", "wd-cmbox"), i = elx("input");
      i.type = "text"; i.inputMode = "decimal"; i.autocomplete = "off"; i.maxLength = 6;
      i.setAttribute("data-cm", k);
      [elx("span", null, LABEL[k]), i, elx("span", null, "cm")].forEach(function (x) { l.appendChild(x); });
      i.addEventListener("focus", function () { i.select(); });
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); set(k, i); i.select(); } });
      i.addEventListener("change", function () { set(k, i); });
      box.appendChild(l);
      F[k] = i;
    });
    lock.addEventListener("change", function () { var p = kit.at(); if (p) { kit.put(kit["with"](p, { lk: lock.checked }), "Lock aspect ratio is " + (lock.checked ? "on: height and width change together." : "off: height and width change one at a time.")); } });
    [head, box, note].forEach(function (x) { el.appendChild(x); });
    function set(k, i) {
      var p = kit.at(), t = i.value.trim().replace(",", ".").replace(/ *cm$/i, ""), v = Math.round(Number(t) * 100) / 100, size = k === "w" || k === "h", low = size ? isLine(p) ? 0 : 1 : -30, c = {}, n;
      if (!p || t === String(p[k])) { sync(); return; }
      if (!/^-?(\d+\.?\d*|\.\d+)$/.test(t) || v < low || v > (size ? 60 : 40)) { sync(); kit.say(size ? "Type a size from " + low + " to 60 cm." : "Type a position in cm, such as 3 or 6.5.", true); return; }
      c[k] = v;
      if (size && lockOf(p) && p.w && p.h) { c[k === "w" ? "h" : "w"] = k === "w" ? v * p.h / p.w : v * p.w / p.h; }
      n = kit["with"](p, c);
      kit.put(n, Math.abs(n[k] - v) > 0.005 ? (p.table && k === "w" ? "The table cannot be so narrow. " : "That is too far: the object would leave the slide. ") + LABEL[k] + ": " + n[k] + " cm." : kit.name(n) + ": " + (size ? cm2(n.h) + " cm high and " + cm2(n.w) + " cm wide." : n[k] + MEASURES[k] + "."));
      sync();
    }
    function sync() {   // called after every change
      if (el.hidden) { return; }
      var p = kit.at(), one = !!p && !p.many;
      kit.desk.classList.toggle("is-side", kit.desk.clientWidth >= 760);
      title.textContent = "Format " + (!one ? "" : p.pic ? "Picture: " : p.table ? "Table: " : p.chart ? "Chart: " : "Shape: ") + (one ? kit.name(p) : "pane");
      Object.keys(F).forEach(function (k) { F[k].disabled = !one || k === "h" && (!!p.table || p.shape === "text"); F[k].value = one ? String(cm2(p[k])) : ""; });
      lock.disabled = !one || !!p.table || p.shape === "text";
      lock.checked = one && lockOf(p);
      note.textContent = !p ? "Click an object on the slide to see its size and its position." : !one ? "Select only one object to type its size and its position." : p.table ? "The height of a table follows its words. Positions are from the top left corner of the slide." : "Positions are from the top left corner of the slide. The slide is 33.87 cm wide and 19.05 cm high.";
    }
    function toggle() { el.hidden = !el.hidden; kit.app.querySelectorAll(".ppt-pb-exact").forEach(function (b) { b.setAttribute("aria-pressed", String(!el.hidden)); }); if (el.hidden) { kit.desk.classList.remove("is-side"); kit.back(); } else { sync(); el.scrollIntoView({ block: "nearest" }); } }
    if (typeof ResizeObserver !== "undefined") { new ResizeObserver(function () { if (!el.hidden) { kit.desk.classList.toggle("is-side", kit.desk.clientWidth >= 760); } }).observe(kit.desk); }
    return { el: el, toggle: toggle, sync: sync };
  }

  /* ---------- 4. Charts ---------- */
  // The kinds of chart, as CHARTS in js/powerpoint-course.js. PowerPoint Basic has only column and pie, and calls the first one Column. generate.py has the same list (PPT_MORE_CHARTS)
  var CHARTS = { column: "Clustered Column", stack: "Stacked Column", bar: "Clustered Bar", sbar: "Stacked Bar", pie: "Pie" };
  var CHART_PICS = {   // the small pictures of the new kinds in the Insert Chart list
    stack: '<path class="ppt-c1" d="M7 24V13h6v11zM18 24V9h6v15zM29 24V15h6v9z"/><path class="ppt-c2" d="M7 13V7h6v6zM18 9V2h6v7zM29 15V9h6v6z"/><path class="ppt-gridline is-axis" d="M3 23.5H39"/>',
    bar: '<path class="ppt-c1" d="M4 2h22v5H4zM4 14h15v5H4z"/><path class="ppt-c2" d="M4 7h14v4H4zM4 19h28v4H4z"/><path class="ppt-gridline is-axis" d="M3.5 0V24"/>',
    sbar: '<path class="ppt-c1" d="M4 3h14v7H4zM4 14h19v7H4z"/><path class="ppt-c2" d="M18 3h9v7h-9zM23 14h13v7H23z"/><path class="ppt-gridline is-axis" d="M3.5 0V24"/>' };
  var MAX_MARKS = 50, ROOM = [6, 3];   // ROOM: the most categories and series of a chart, as MAX_CATS and MAX_SERIES in js/powerpoint-course.js
  function sideways(o) { return o.chart === "bar" || o.chart === "sbar"; }
  function piled(o) { return o.chart === "stack" || o.chart === "sbar"; }
  function isNum(v) { return typeof v === "number" && isFinite(v); }
  function isPlot(o) { return o.chart !== "pie" && (o.chart !== "column" || !!o.ct || !!o.vt || isNum(o.mn) || isNum(o.mx) || isNum(o.mu) || !!o.lp || !!o.lg); }   // a chart that js/powerpoint-course.js cannot draw by itself
  function keepChart(o, q) {   // as keep(), for a chart. ct and vt: the titles of the category axis and the value axis. mn, mx and mu: Minimum, Maximum and Major unit, when the learner typed them
    if (q.lk === true) { o.lk = true; }
    if (goodLink(q.ln)) { o.ln = q.ln; }
    ["ct", "vt"].forEach(function (k) { var t = typeof q[k] === "string" ? q[k].replace(/\s+/g, " ").trim().slice(0, 60) : ""; if (t) { o[k] = t; } });
    ["mn", "mx", "mu"].forEach(function (k) { if (isNum(q[k]) && q[k] >= 0 && (k !== "mu" || q[k] > 0)) { o[k] = q[k]; } });
    if (q.chart === "pie" && /^(n|np|nv|vp|nvp)$/.test(q.lc || "")) { o.lc = q.lc; }
    if (placesFor(q.chart).slice(1).indexOf(q.lp) >= 0) { o.lp = q.lp; }
    if (q.lg === "r" || q.lg === "t") { o.lg = q.lg; }
    if (q.chart === "pie" && Array.isArray(q.ex) && q.data) {
      var ex = q.data.slice(1).map(function (r, i) { return Math.max(0, Math.min(100, Math.round(Number(q.ex[i]) || 0))); });
      if (ex.some(Boolean)) { o.ex = ex; }
    }
    return o;
  }
  // Labels, legend and sectors
  var PLACES = { out: "Outside End", "in": "Inside End", ctr: "Center", fit: "Best Fit" }, LEGENDS = { b: "Bottom", r: "Right", t: "Top" }, SAYS = { n: "Category Name", v: "Value", p: "Percentage" };
  function placesFor(k) { return k === "pie" ? ["out", "in", "ctr", "fit"] : k === "stack" || k === "sbar" ? ["ctr", "in"] : ["out", "in", "ctr"]; }   // the first one is the usual place. A stacked chart has no Outside End
  function placeOf(o) { return o.lp || placesFor(o.chart)[0]; }
  function saysOf(o) { return o.chart === "pie" && o.lc || { value: "v", percent: "p" }[o.lab] || ""; }   // what the labels say: some of the letters n, v and p, in this order
  function saying(t) { return { lab: /p/.test(t) ? "percent" : /v/.test(t) ? "value" : "", lc: t.length > 1 || t === "n" ? t : "" }; }
  function isPie(o) { return o.chart === "pie" && (!!o.lc || !!o.lp || !!o.lg || !!o.ex); }   // a pie that js/powerpoint-course.js cannot draw by itself
  function legend(k) {   // on the right or at the top. k: {o, out, txt, names, w, top, end, cut, wide, em}. -> what is left for the chart: {w, top, end}. ppt_legend() in generate.py is the same
    var one = function (i, x, y, t) { k.out.push('<rect class="ppt-c' + (i + 1) + '" x="' + N(x) + '" y="' + N(y - 0.42) + '" width="0.42" height="0.42"/>'); k.txt(x + 0.58, y, t, "start"); }, words, long, x, y, lines = [[]], sizes = [0];
    if (k.o.lg === "r") {
      words = k.names.map(function (t) { return k.cut(t, k.w * 0.4, k.em); });
      long = 0.58 + Math.max.apply(null, words.map(function (t) { return k.wide(t, k.em); }));
      y = (k.top + k.end - words.length * 0.85) / 2 + 0.6;
      words.forEach(function (t, i) { one(i, k.w - 0.2 - long, y + i * 0.85, t); });
      return { w: k.w - long - 0.5, top: k.top, end: k.end };
    }
    k.names.forEach(function (t, i) { t = k.cut(t, k.w - 1.6, k.em); var n = lines.length - 1, a = 1.1 + k.wide(t, k.em); if (lines[n].length && sizes[n] + a > k.w - 0.2) { lines.push([]); sizes.push(0); n++; } lines[n].push([t, i, a]); sizes[n] += a; });
    lines.forEach(function (l, n) { x = (k.w - sizes[n]) / 2; l.forEach(function (e) { one(e[1], x, k.top + 0.6 + n * 0.85, e[0]); x += e[2]; }); });
    return { w: k.w, top: k.top + lines.length * 0.85 + 0.1, end: k.end };
  }
  function pie(k) {   // k: the same, with nums. ppt_pie() in generate.py is the same
    var o = k.o, em = k.em, has = saysOf(o), at = placeOf(o), ex = k.nums.map(function (r, i) { return (o.ex || [])[i] / 100 || 0; }), most = Math.max.apply(null, ex), vals = k.nums.map(function (r) { return r[0] || 0; }), sum = vals.reduce(function (a, b) { return a + b; }, 0), from = 0, LH = em * 1.2;
    var said = vals.map(function (v, i) { return !v || !has ? [] : [/n/.test(has) ? k.cut(k.names[i].trim(), k.w * 0.3, em) : "", [/v/.test(has) ? N(v) : "", /p/.test(has) ? Math.round(v / sum * 100) + "%" : ""].filter(Boolean).join(", ")].filter(Boolean); });
    var wides = said.map(function (l) { return Math.max.apply(null, [0].concat(l.map(function (t) { return k.wide(t, em); }))); }), rows = Math.max.apply(null, said.map(function (l) { return l.length; })), out = !!has && (at === "out" || at === "fit");
    var R = Math.max(0.5, Math.min(k.w / 2 - (out ? Math.max.apply(null, wides) + 0.4 : 0.2), (k.end - k.top) / 2 - (out ? rows * LH + 0.25 : 0.1)) / (1 + most)), cx = k.w / 2, cy = (k.top + k.end) / 2;
    vals.forEach(function (v, i) {
      if (!v) { return; }
      var to = from + v / sum * 2 * Math.PI, mid = (from + to) / 2, sx = Math.sin(mid), sy = -Math.cos(mid), x = cx + ex[i] * R * sx, y = cy + ex[i] * R * sy, p = function (a) { return N(x + R * Math.sin(a)) + " " + N(y - R * Math.cos(a)); }, l = said[i], high = l.length * LH;
      k.out.push(v === sum ? '<circle class="ppt-c' + (i + 1) + '" cx="' + N(cx) + '" cy="' + N(cy) + '" r="' + N(R) + '"/>' :
        '<path class="ppt-slice ppt-c' + (i + 1) + '" d="M' + N(x) + " " + N(y) + "L" + p(from) + "A" + N(R) + " " + N(R) + " 0 " + (to - from > Math.PI ? 1 : 0) + " 1 " + p(to) + 'Z"/>');
      var deep = R - Math.abs(sx) * wides[i] / 2 - Math.abs(sy) * high / 2 - 0.2, room = deep > 0 && (to - from) * deep > Math.max(high, Math.abs(sy) * wides[i]) + 0.2;   // room: the label fits inside, for Best Fit
      l.forEach(function (t, j) {
        if (at === "out" || at === "fit" && !room) { k.txt(x + (R + 0.25) * sx, y + (R + 0.25) * sy - high * (1 - sy) / 2 + (j + 0.75) * LH, t, sx > 0.2 ? "start" : sx < -0.2 ? "end" : "middle"); return; }
        var q = at === "ctr" ? R * 0.55 : Math.max(deep, R * 0.4);
        k.out.push('<text class="ppt-inlab" x="' + N(x + q * sx) + '" y="' + N(y + q * sy - high / 2 + (j + 0.75) * LH) + '" font-size="' + N(em) + '" text-anchor="middle">' + esc(t) + "</text>");
      });
      from = to;
    });
  }
  function pullWords(o) { return o.data.slice(1).map(function (r, i) { return (o.ex || [])[i] ? r[0].trim() + " " + o.ex[i] + "%" : ""; }).filter(Boolean).join(", "); }
  function numsOf(o) { return o.data.slice(1).map(function (r) { return r.slice(1).map(ppt().numOf); }); }
  function nice(n) { var p = Math.pow(10, Math.floor(Math.log10(n) + 1e-9)), f = n / p; return (f <= 1.0001 ? 1 : f <= 2.0001 ? 2 : f <= 5.0001 ? 5 : 10) * p; }   // 1, 2, 5 or 10 times a power of ten
  function axisOf(o, nums) {   // the scale: {lo, hi, step, marks}. What the learner did not type is chosen here, as js/powerpoint-course.js does it. ppt_axis() in generate.py is the same
    var most = 0, lo = isNum(o.mn) ? o.mn : 0, hi, step, marks = [], k;
    (nums || numsOf(o)).forEach(function (r) { var l = r.filter(function (n) { return n !== null; }); most = Math.max(most, piled(o) ? l.reduce(function (a, b) { return a + b; }, 0) : Math.max.apply(null, [0].concat(l))); });
    hi = isNum(o.mx) && o.mx > lo ? o.mx : 0;
    step = o.mu || nice(Math.max((hi || Math.max(most, lo)) - lo, 1e-6) / 5 || 1);
    if (!hi) { hi = lo + Math.max(1, Math.ceil((most - lo) / step - 1e-9)) * step; }
    for (k = 0; lo + k * step <= hi + 1e-9 && k <= MAX_MARKS; k++) { marks.push(Math.round((lo + k * step) * 100) / 100); }
    return { lo: lo, hi: hi, step: step, marks: marks };
  }
  /* The axes, the bars and the axis titles of a chart, in cm. The chart title and the legend are drawn already. k: {o, out, txt, nums, rows, names, top, end, cut, wide, em}: what chartInside() in
     js/powerpoint-course.js has at that moment. ppt_plot() in generate.py is the same */
  function plot(k) {
    var o = k.o, w = k.w, out = placeOf(o) === "out", side = sideways(o), pile = piled(o), A = axisOf(o, k.nums), marks = A.marks.map(String), n = k.names.length, top = k.top, end = k.end, em = k.em, low = side ? o.vt : o.ct, tall = side ? o.ct : o.vt, x0 = tall ? 0.95 : 0.25, x1 = w - 0.2, lowY = end - 0.12, x, y;
    var wide = function (l) { return Math.max.apply(null, l.map(function (t) { return k.wide(t, em); })); }, cut1 = function (v) { return Math.max(A.lo, Math.min(A.hi, v)); };
    var put = function (cls, d) { k.out.push('<path class="' + cls + '" d="' + d + '"/>'); };
    var rect = function (j, a, b, c, d) { if (c > 0.004 && d > 0.004) { k.out.push('<rect class="ppt-c' + (j + 1) + '" x="' + N(a) + '" y="' + N(b) + '" width="' + N(c) + '" height="' + N(d) + '"/>'); } };
    var inLab = function (a, b, v) { k.out.push('<text class="ppt-inlab" x="' + N(a) + '" y="' + N(b) + '" font-size="' + N(em) + '" text-anchor="middle">' + N(v) + "</text>"); };
    if (low) { end -= 0.85; }
    if (side) {
      var room = Math.min(w * 0.38, wide(k.rows.map(function (r) { return r[0].trim(); }))), cats = k.rows.map(function (r) { return k.cut(r[0].trim(), room + 0.01, em); });
      x0 += room + 0.15;
      x1 -= o.lab && out ? wide(k.nums.reduce(function (l, r) { return l.concat(r.map(function (v) { return v === null ? "" : N(v); })); }, [])) + 0.2 : k.wide(marks[marks.length - 1], em) / 2;
      end -= 0.86;
      top += 0.2;
      var along = function (v) { return x0 + (cut1(v) - A.lo) / (A.hi - A.lo) * (x1 - x0); }, band = (end - top) / k.rows.length, thick = band * 0.66 / (pile ? 1 : n);
      A.marks.forEach(function (v, i) { put("ppt-gridline" + (i ? "" : " is-axis"), "M" + N(along(v)) + " " + N(top) + "V" + N(end)); k.txt(along(v), end + 0.72, marks[i], "middle"); });
      k.nums.forEach(function (r, i) {   // the first category is at the bottom, as in PowerPoint
        var foot = end - band * (i + 0.17), sum = 0;
        r.forEach(function (v, j) {
          if (v === null) { return; }
          var a = along(pile ? sum : A.lo), b = along(pile ? sum + v : v), y1 = foot - thick * (pile ? 1 : j + 1);
          sum += v;
          rect(j, a, y1, b - a, thick * (pile || n === 1 ? 1 : 0.92));
          if (o.lab && out) { k.txt(b + 0.15, y1 + thick / 2 + em * 0.36, N(v), "start"); } else if (o.lab && b - a > k.wide(N(v), em)) { inLab(o.lp === "in" ? b - k.wide(N(v), em) / 2 - 0.12 : (a + b) / 2, y1 + thick / 2 + em * 0.36, v); }
        });
        k.txt(x0 - 0.15, end - band * (i + 0.5) + em * 0.36, cats[i], "end");
      });
    } else {
      x0 += wide(marks) + 0.15;
      var band2 = (x1 - x0) / k.rows.length, bar = band2 * 0.66 / (pile ? 1 : n), under = k.under(band2);
      end -= Math.max.apply(null, under.map(function (l) { return l.length; })) * 0.76 + 0.1;
      top += o.lab && out ? 0.85 : 0.35;
      var up = function (v) { return end - (cut1(v) - A.lo) / (A.hi - A.lo) * (end - top); };
      A.marks.forEach(function (v, i) { put("ppt-gridline" + (i ? "" : " is-axis"), "M" + N(x0) + " " + N(up(v)) + "H" + N(x1)); k.txt(x0 - 0.15, up(v) + em * 0.36, marks[i], "end"); });
      k.nums.forEach(function (r, i) {
        var sum = 0;
        r.forEach(function (v, j) {
          if (v === null) { return; }
          var a = up(pile ? sum : A.lo), b = up(pile ? sum + v : v), left = x0 + band2 * (i + 0.17) + (pile ? 0 : bar * j);
          sum += v;
          rect(j, left, b, bar * (pile || n === 1 ? 1 : 0.92), a - b);
          if (o.lab && out) { k.txt(left + bar / 2, b - 0.2, N(v), "middle"); } else if (o.lab && a - b > em) { inLab(left + bar / 2, o.lp === "in" ? b + em * 0.95 : (a + b) / 2 + em * 0.36, v); }
        });
        under[i].forEach(function (t, j) { k.txt(x0 + band2 * (i + 0.5), end + 0.72 + j * 0.76, t, "middle"); });
      });
    }
    if (low) { k.txt((x0 + x1) / 2, lowY, k.cut(low, x1 - x0, em), "middle"); }
    if (tall) { x = 0.75; y = (top + end) / 2; k.out.push('<text x="' + N(x) + '" y="' + N(y) + '" font-size="' + N(em) + '" text-anchor="middle" transform="rotate(-90 ' + N(x) + " " + N(y) + ')">' + esc(k.cut(tall, end - top + 1.2, em)) + "</text>"); }
  }
  function axisWords(o) {   // for people who cannot see the chart
    var more = (o.lp && saysOf(o) ? "; data labels: " + PLACES[o.lp] : "") + (o.leg && o.lg ? "; legend: " + LEGENDS[o.lg] : "") + (o.ex ? "; pulled out: " + pullWords(o) : "");
    if (!isPlot(o)) { return more; }
    var A = axisOf(o);
    return more + (o.ct ? "; title of the category axis: " + o.ct : "") + (o.vt ? "; title of the value axis: " + o.vt : "") + (isNum(o.mn) || isNum(o.mx) || isNum(o.mu) ? "; value axis from " + N(A.lo) + " to " + N(A.hi) + " in steps of " + N(A.step) : "");
  }
  function chartWord(o, w) {   // a word of a solution line -> what changes in the chart, or null
    var t = /^Type (.+)$/.exec(w), k = t && Object.keys(CHARTS).filter(function (x) { return CHARTS[x] === t[1]; })[0], a = /^(Category|Value) axis title (.+)$/.exec(w), s = /^Scale ([\d.]+) to ([\d.]+) in steps of ([\d.]+)$/.exec(w), out = {};
    if (k) { return { chart: k }; }
    if (a) { out[a[1] === "Value" ? "vt" : "ct"] = a[2] === "off" ? "" : a[2]; return out; }
    var d = /^Data Labels (.+)$/.exec(w), g = /^Legend (Bottom|Right|Top)$/.exec(w), u = /^Pull out (.+) by (\d+)%$/.exec(w), key = function (l, v) { return Object.keys(l).filter(function (x) { return l[x] === v; })[0]; };
    if (d) { return saying(d[1] === "off" ? "" : d[1].split(" + ").map(function (x) { return key(SAYS, x); }).join("")); }
    if (/^Labels /.test(w)) { a = key(PLACES, w.slice(7)); return placesFor(o.chart).indexOf(a) >= 0 ? { lp: a } : null; }
    if (g) { return { leg: true, lg: key(LEGENDS, g[1]) }; }
    if (u) { a = o.data.slice(1).map(function (r) { return r[0].trim(); }); return u[1] === "all sectors" || a.indexOf(u[1]) >= 0 ? { ex: a.map(function (t, i) { return u[1] === "all sectors" || t === u[1] ? Number(u[2]) : (o.ex || [])[i] || 0; }) } : null; }
    return s ? { mn: Number(s[1]), mx: Number(s[2]), mu: Number(s[3]) } : null;
  }

  /* Pulling out a sector with the mouse. SECTOR: the sector that is selected: {key: which chart, k: its number, full: the radius of the whole drawing, off: how far it is out, in cm} */
  var SECTOR = null;
  function sectorOf(o, k) { var v = o.data.slice(1).map(function (r) { return ppt().numOf(r[1]) || 0; }), sum = v.reduce(function (a, b) { return a + b; }, 0), to = v.slice(0, k + 1).reduce(function (a, b) { return a + b; }, 0); return (to - v[k] / 2) / sum * 2 * Math.PI; }   // its middle, as an angle from the top
  function withSector(o, k, by) { return { ex: o.data.slice(1).map(function (r, i) { return k < 0 || i === k ? by : (o.ex || [])[i] || 0; }) }; }   // k: -1 for all the sectors
  function draggedSector(o, dx, dy) {   // the pie gets smaller when a sector goes out, as in PowerPoint
    if (!SECTOR) { return {}; }
    var mid = sectorOf(o, SECTOR.k), q = Math.max(0, Math.min(SECTOR.full / 2, SECTOR.off + dx * Math.sin(mid) - dy * Math.cos(mid)));
    return withSector(o, SECTOR.k, Math.min(100, Math.round(q / Math.max(0.1, SECTOR.full - q) * 100)));
  }

  /* The buttons Axis Titles and Format Axis, and Data Labels, Legend and Point Explosion. kit: has(tool), add(key, class, label, title, fn), chart(): the selected chart, put(chart, words), with(chart, changes), elx, button, open(title), close(), box, back(), say, small(), where(): the id of the slide, el(): the chart on the slide.
     -> what the mouse can do with a pie: tap(event): a click on a sector selects it, grab(event): "sector" when the selected sector is under the mouse, mark(): shows which one is selected, words(chart): what to say after a drag */
  function chartTools(kit) {
    var elx = kit.elx;
    function openIt(key, title, fields, note, ok, more) {   // a box with fields: [[key, label, value, is a number]]
      var c = kit.chart(), F = {}, row = elx("p", "wd-savebox-buttons"), go, was = !kit.box.hidden && kit.box.getAttribute("aria-label") === title;
      kit.close();
      if (was) { kit.back(); return; }
      if (!c) { kit.say("Click the chart first.", true); return; }
      if (c.chart === "pie") { kit.say("A pie chart has no axes, so it has no " + (key === "ctitles" ? "axis titles." : "scale."), true); return; }
      kit.open(title);
      kit.button4[key].setAttribute("aria-expanded", "true");
      fields(c).forEach(function (f) {
        var l = elx("label", "wd-field ppt-axisfield" + (f[3] ? " is-num" : "")), i = elx("input");
        l.appendChild(elx("span", null, f[1]));
        i.type = "text"; i.autocomplete = "off"; i.maxLength = f[3] ? 8 : 60; i.value = f[2];
        if (f[3]) { i.inputMode = "decimal"; }
        i.setAttribute("data-ax", f[0]);
        i.addEventListener("focus", function () { i.select(); });
        i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go.click(); } });
        l.appendChild(i);
        kit.box.appendChild(l);
        F[f[0]] = i;
      });
      kit.box.appendChild(elx("p", "ppt-pane-note", note));
      go = kit.button("quiz-button ppt-axis-ok", "OK", function () { var r = ok(kit.chart() || c, F); if (typeof r === "string") { kit.say(r, true); return; } kit.close(); kit.put(kit["with"](kit.chart() || c, r.set), r.words); kit.back(); });
      row.appendChild(go);
      if (more) { row.appendChild(kit.button("quiz-button pdf-secondary ppt-axis-auto", more[0], function () { kit.close(); kit.put(kit["with"](kit.chart() || c, more[1]), more[2]); kit.back(); })); }
      row.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", function () { kit.close(); kit.back(); }));
      kit.box.appendChild(row);
      kit.box.querySelector("input").focus({ preventScroll: !kit.small() });
    }
    kit.button4 = {};
    function tool(key, label, title, fn) { if (kit.has(key)) { kit.button4[key] = kit.add(key, "wd-rb-menu ppt-pb-" + key, label, title, fn); kit.button4[key].setAttribute("aria-expanded", "false"); } }
    tool("ctitles", "Axis Titles", "Axis Titles: type the title of each axis", function () {
      openIt("ctitles", "Axis Titles", function (c) { return [[sideways(c) ? "vt" : "ct", "Primary Horizontal (under the chart)", (sideways(c) ? c.vt : c.ct) || ""], [sideways(c) ? "ct" : "vt", "Primary Vertical (beside the chart)", (sideways(c) ? c.ct : c.vt) || ""]]; },
        "An empty box means no title.", function (c, F) { return { set: { ct: F.ct.value, vt: F.vt.value }, words: "The axis titles are ready." }; });
    });
    tool("cscale", "Format Axis", "Format Axis: the minimum, the maximum and the major unit of the value axis", function () {
      openIt("cscale", "Format Axis: the value axis", function (c) { var A = axisOf(c); return [["mn", "Minimum", N(A.lo), true], ["mx", "Maximum", N(A.hi), true], ["mu", "Major unit", N(A.step), true]]; },
        "Major unit: the gap between two numbers on the axis.", function (c, F) {
          var A = axisOf(c), now = { mn: N(A.lo), mx: N(A.hi), mu: N(A.step) }, v = {}, set = {};
          if (Object.keys(F).some(function (k) { var t = F[k].value.trim().replace(/,(?=\d{3}(\D|$))/g, "").replace(",", "."); v[k] = Number(t); return !/^\d+(\.\d+)?$/.test(t); })) { return "Type a number in each box, such as 0 or 25."; }
          if (v.mx <= v.mn) { return "The maximum must be higher than the minimum."; }
          if (!v.mu) { return "The major unit must be more than 0."; }
          if ((v.mx - v.mn) / v.mu > MAX_MARKS) { return "That major unit is too small. The axis would have more than " + MAX_MARKS + " numbers."; }
          Object.keys(v).forEach(function (k) { set[k] = isNum(c[k]) || N(v[k]) !== now[k] ? v[k] : undefined; });
          return { set: set, words: "The value axis goes from " + N(v.mn) + " to " + N(v.mx) + " in steps of " + N(v.mu) + "." };
        }, ["Reset", { mn: undefined, mx: undefined, mu: undefined }, "The scale is automatic again."]);
    });
    function opened(key, title) {   // an empty box for one of the three buttons below. -> the chart, or null
      var was = !kit.box.hidden && kit.box.getAttribute("aria-label") === title, c = kit.chart();
      kit.close();
      if (was) { kit.back(); return null; }
      if (!c) { kit.say("Click the chart first.", true); return null; }
      if (key === "cpull" && c.chart !== "pie") { kit.say("Only a pie chart has sectors.", true); return null; }
      kit.open(title);
      kit.button4[key].setAttribute("aria-expanded", "true");
      return c;
    }
    function picker(label, options, now) {   // a list. options: [[value, words]]
      var l = elx("label", "wd-field ppt-axisfield"), s = elx("select");
      l.appendChild(elx("span", null, label));
      options.forEach(function (o) { var x = elx("option", null, o[1]); x.value = o[0]; s.appendChild(x); });
      s.value = now;
      l.appendChild(s);
      kit.box.appendChild(l);
      return s;
    }
    function endRow(go, more) {   // OK, more buttons, Cancel
      var row = elx("p", "wd-savebox-buttons");
      row.appendChild(kit.button("quiz-button ppt-axis-ok", "OK", go));
      if (more) { row.appendChild(more); }
      row.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", function () { kit.close(); kit.back(); }));
      kit.box.appendChild(row);
      kit.box.onkeydown = null;
      kit.box.querySelector("input, select").focus({ preventScroll: !kit.small() });
    }
    function change(set, words) { var c = kit.chart(); kit.close(); if (c) { kit.put(kit["with"](c, set), words); } kit.back(); }
    tool("clabels", "Data Labels", "Data Labels: what the labels say, and where they are", function () {
      var c = opened("clabels", "Format Data Labels"), T = {}, has, row, place;
      if (!c) { return; }
      has = saysOf(c);
      kit.box.appendChild(elx("p", "ppt-choices-name", "Label Contains"));
      row = elx("p", "ppt-labelticks");
      (c.chart === "pie" ? ["n", "v", "p"] : ["v"]).forEach(function (k) {
        var l = elx("label", "wd-tick"), i = elx("input");
        i.type = "checkbox"; i.checked = has.indexOf(k) >= 0;
        i.setAttribute("data-says", k);
        l.appendChild(i);
        l.appendChild(elx("span", null, SAYS[k]));
        row.appendChild(l);
        T[k] = i;
      });
      kit.box.appendChild(row);
      place = picker("Label Position", (c.chart === "pie" ? ["ctr", "in", "out", "fit"] : c.chart === "stack" || c.chart === "sbar" ? ["ctr", "in"] : ["ctr", "in", "out"]).map(function (k) { return [k, PLACES[k]]; }), !has && c.chart === "pie" ? "fit" : placeOf(c));   // new labels of a pie start with Best Fit, as in PowerPoint
      place.setAttribute("data-place", "");
      kit.box.appendChild(elx("p", "ppt-pane-note", c.chart === "stack" || c.chart === "sbar" ? "A stacked chart has no Outside End, because the next series is on top." : "No tick means no labels."));
      endRow(function () {
        var t = Object.keys(T).filter(function (k) { return T[k].checked; }).join("");
        change(Object.assign(saying(t), { lp: t ? place.value : undefined }), t ? "Data labels: " + t.split("").map(function (k) { return SAYS[k]; }).join(" and ") + ", " + PLACES[place.value] + "." : "The chart has no data labels now.");
      });
    });
    tool("clegend", "Legend", "Legend: none, or its place", function () {
      var c = opened("clegend", "Legend"), row = elx("div", "wd-menu ppt-choices"), first;
      if (!c) { return; }
      ["", "r", "t", "b"].forEach(function (k) {
        var b = kit.button("wd-opt", k ? LEGENDS[k] : "None", function () { change({ leg: !!k, lg: k }, k ? "Legend: " + LEGENDS[k] + "." : "The legend is off."); }), on = c.leg ? k === (c.lg || "b") : !k;
        b.setAttribute("aria-pressed", String(on));
        b.setAttribute("data-legend", k || "none");
        if (on) { first = b; }
        row.appendChild(b);
      });
      kit.box.appendChild(row);
      first.focus({ preventScroll: !kit.small() });
    });
    tool("cpull", "Point Explosion", "Point Explosion: pull out one sector of a pie", function () {
      var c = opened("cpull", "Format Data Point"), who, l, by, names, sync;
      if (!c) { return; }
      names = c.data.slice(1).map(function (r, i) { return [String(i), r[0].trim() || "Sector " + (i + 1)]; });
      who = picker("Sector", names.concat([["-1", "All sectors (Pie Explosion)"]]), picked() ? String(SECTOR.k) : "0");
      who.setAttribute("data-sector", "");
      l = elx("label", "wd-field ppt-axisfield is-num");
      by = elx("input");
      by.type = "text"; by.inputMode = "numeric"; by.maxLength = 4; by.autocomplete = "off";
      by.setAttribute("data-by", "");
      l.appendChild(elx("span", null, "Point Explosion (%)"));
      l.appendChild(by);
      kit.box.appendChild(l);
      sync = function () { var ex = c.ex || []; by.value = String(who.value === "-1" ? Math.max.apply(null, [0].concat(ex)) : ex[who.value] || 0); };
      who.addEventListener("change", sync);
      sync();
      by.addEventListener("focus", function () { by.select(); });
      function go() {
        var t = by.value.trim().replace(/ *%$/, ""), k = Number(who.value);
        if (!/^\d{1,3}$/.test(t) || Number(t) > 100) { kit.say("Type a percentage from 0 to 100.", true); return; }
        change(withSector(c, k, Number(t)), (k < 0 ? "All sectors" : names[k][1]) + ": " + (Number(t) ? "pulled out by " + Number(t) + "%." : "back in the pie."));
      }
      by.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      kit.box.appendChild(elx("p", "ppt-pane-note", "0% is not pulled out. You can also click the pie, click one sector, and drag it."));
      endRow(go, kit.button("quiz-button pdf-secondary ppt-axis-auto", "All to 0%", function () { change({ ex: undefined }, "No sector is pulled out now."); }));
    });
    function keyOf() { var c = kit.chart(); return c && c.chart === "pie" && kit.has("cpull") ? kit.where() + " " + c.id : ""; }
    function picked() { return SECTOR && SECTOR.key === keyOf() && SECTOR.k < kit.chart().data.length - 1; }
    function slices() { var e = kit.el(); return e ? Array.prototype.slice.call(e.querySelectorAll(".ppt-slice")) : []; }
    function numberOf(s) { return Number(/ppt-c(\d)/.exec(s.getAttribute("class"))[1]) - 1; }
    function sliceAt(e) {   // the number of the sector under the mouse, or -1
      var hit = -1;
      slices().some(function (s) { var p = s.ownerSVGElement.createSVGPoint(); p.x = e.x; p.y = e.y; if (s.isPointInFill(p.matrixTransform(s.getScreenCTM().inverse()))) { hit = numberOf(s); } return hit >= 0; });
      return hit;
    }
    function mark() { slices().forEach(function (s) { s.classList.toggle("is-picked", !!picked() && numberOf(s) === SECTOR.k); }); }
    return {
      mark: mark,
      tap: function (e) {
        if (!keyOf()) { return false; }
        var k = sliceAt(e), was = picked();
        SECTOR = k < 0 ? null : { key: keyOf(), k: k };
        mark();
        if (k >= 0) { kit.say(kit.chart().data[k + 1][0].trim() + ": this sector is selected. Drag it out, or click Point Explosion."); } else if (was) { kit.say("The whole chart is selected."); }
        return k >= 0;
      },
      grab: function (e) {
        if (!picked() || sliceAt({ x: e.clientX, y: e.clientY }) !== SECTOR.k) { return ""; }
        var s = slices().filter(function (x) { return numberOf(x) === SECTOR.k; })[0], R = Number(/A([\d.]+)/.exec(s.getAttribute("d"))[1]), ex = kit.chart().ex || [];
        SECTOR.full = R * (1 + Math.max.apply(null, [0].concat(ex)) / 100);
        SECTOR.off = R * (ex[SECTOR.k] || 0) / 100;
        return "sector";
      },
      words: function (o) { var v = (o.ex || [])[SECTOR.k] || 0; return o.data[SECTOR.k + 1][0].trim() + ": " + (v ? "pulled out by " + v + "%." : "back in the pie."); }
    };
  }

  /* A data file under the grid of a chart, like a small Excel window. The learner clicks column letters and row numbers, then Copy, then Paste. files: "sheets" of the deck: [{name, rows: [[text]]}].
     kit: elx, button, say, files, chart(), put(chart, words), with(chart, changes) */
  function pasted(o, rows) {   // the copied cells go into the grid from cell A1, over what is there. -> the data, or a sentence that says why not
    var high = Math.max(o.data.length, rows.length), across = Math.max(o.data[0].length, rows[0].length);
    if (rows.length > ROOM[0] + 1 || rows[0].length > ROOM[1] + 1) { return "Those are too many cells for this chart. Choose only the rows and columns that you need."; }
    return Array.apply(null, Array(high)).map(function (x, r) { return Array.apply(null, Array(across)).map(function (y, c) { return rows[r] && rows[r][c] !== undefined ? rows[r][c] : (o.data[r] || [])[c] || ""; }); });
  }
  function dataFile(kit) {
    var elx = kit.elx, el = elx("div", "ppt-datafile"), head = elx("p", "ppt-panel-head"), names = elx("div", "wd-menu ppt-choices"), box = elx("div", "ppt-dfbox"), row = elx("p", "wd-savebox-buttons"), at = 0, cols = [], rows = [], clip = null, open, paste;
    var AZ = "ABCDEFGH";
    open = kit.button("quiz-button pdf-secondary ppt-df-open", "Open data file", function () { el.hidden = !el.hidden; open.setAttribute("aria-expanded", String(!el.hidden)); if (!el.hidden) { el.scrollIntoView({ block: "nearest" }); } });
    open.setAttribute("aria-expanded", "false");
    paste = kit.button("quiz-button ppt-df-paste", "Paste in A1", function () {
      var c = kit.chart(), d = c && pasted(c, clip), left;
      if (!c) { kit.say("Click the chart first.", true); return; }
      if (typeof d === "string") { kit.say(d, true); return; }
      left = d.length > clip.length || d[0].length > clip[0].length;
      kit.put(kit["with"](c, { data: d }), left ? "Pasted. The grid still has old rows or columns beside your data. Delete the ones that you do not need." : "Pasted. The chart shows your data now.");
    });
    paste.disabled = true;
    el.hidden = true;
    el.setAttribute("role", "group");
    el.setAttribute("aria-label", "Data file");
    function choose(k) { at = k; cols = []; rows = kit.files[k].rows.map(function (x, i) { return i; }); draw(); }
    function flip(l, k) { var i = l.indexOf(k); if (i < 0) { l.push(k); l.sort(function (a, b) { return a - b; }); } else { l.splice(i, 1); } mark(); }
    function draw() {
      var f = kit.files[at], t = elx("table", "ppt-dftable"), tr = elx("tr");
      head.textContent = "";
      head.appendChild(elx("span", null, f.name));
      Array.prototype.forEach.call(names.children, function (b, i) { b.setAttribute("aria-pressed", String(i === at)); });
      tr.appendChild(elx("td"));
      f.rows[0].forEach(function (x, c) { var h = elx("th"); h.appendChild(pick("col", c, AZ.charAt(c), "Column " + AZ.charAt(c) + ", " + x)); tr.appendChild(h); });
      t.appendChild(tr);
      f.rows.forEach(function (r, i) {
        var q = elx("tr"), h = elx("th");
        h.appendChild(pick("row", i, String(i + 1), "Row " + (i + 1) + ", " + r[0]));
        q.appendChild(h);
        r.forEach(function (x, c) { var d = elx("td", c && i ? "is-num" : "", x); d.setAttribute("data-cell", i + "," + c); q.appendChild(d); });
        t.appendChild(q);
      });
      box.textContent = "";
      box.appendChild(t);
      mark();
    }
    function pick(what, k, label, said) { var b = kit.button("ppt-dfpick", label, function () { flip(what === "col" ? cols : rows, k); }); b.setAttribute("aria-label", said); b.setAttribute("data-" + what, k); return b; }
    function mark() {
      Array.prototype.forEach.call(box.querySelectorAll("[data-col], [data-row]"), function (b) { b.setAttribute("aria-pressed", String(b.hasAttribute("data-col") ? cols.indexOf(Number(b.getAttribute("data-col"))) >= 0 : rows.indexOf(Number(b.getAttribute("data-row"))) >= 0)); });
      Array.prototype.forEach.call(box.querySelectorAll("[data-cell]"), function (d) { var p = d.getAttribute("data-cell").split(","); d.classList.toggle("is-in", rows.indexOf(Number(p[0])) >= 0 && cols.indexOf(Number(p[1])) >= 0); });
    }
    kit.files.forEach(function (f, k) { names.appendChild(kit.button("wd-opt ppt-df-name", f.name, function () { choose(k); })); names.lastChild.setAttribute("data-file", f.name); });
    names.hidden = kit.files.length < 2;
    row.appendChild(kit.button("quiz-button ppt-df-copy", "Copy", function () {
      if (!cols.length || !rows.length) { kit.say("Click the letters of the columns that you need first.", true); return; }
      clip = rows.map(function (r) { return cols.map(function (c) { return kit.files[at].rows[r][c]; }); });
      paste.disabled = false;
      kit.say("Copied: " + cols.length + (cols.length === 1 ? " column" : " columns") + " and " + rows.length + (rows.length === 1 ? " row" : " rows") + ". Now click Paste in A1.");
    }));
    [head, names, elx("p", "ppt-pane-note", "Click a letter to select its column. All rows are selected: click a number to leave out that row."), box, row].forEach(function (x) { el.appendChild(x); });
    choose(0);
    return { el: el, open: open, paste: paste };
  }

  /* Checks. t: helpers of js/powerpoint-course.js. -> "" when all is well, or what is wrong */

  /* ---------- 5. Sound, video and movement ---------- */
  // The clips: file name, size on the slide (cm) and kind. scripts/make_powerpoint_igcse_media.py makes them. The first picture of a clip is the .svg file with the same name. generate.py has the same list (PPT_MEDIA)
  var MEDIA = { marblerun: ["marble-run.mp4", 12.8, 7.2, "video"], windturbine: ["wind-turbine.mp4", 12.8, 7.2, "video"], puppetshow: ["puppet-show.mp4", 12.8, 7.2, "video"],
    finishbell: ["finish-bell.mp3", 2.2, 2.2, "audio"], trainwhistle: ["train-whistle.mp3", 2.2, 2.2, "audio"], drumbeat: ["drum-beat.mp3", 2.2, 2.2, "audio"],
    spinningwheel: ["spinning-wheel.gif", 6, 7.2, "gif"], hotchocolate: ["hot-chocolate.gif", 6, 7.2, "gif"], wheelstill: ["spinning-wheel.png", 6, 7.2, "still"], chocolatestill: ["hot-chocolate.png", 6, 7.2, "still"],
    shotprint: ["print-settings.png", 14.4, 9, "still"], shotsetup: ["set-up-show.png", 14.4, 9, "still"], shotslide: ["only-the-slide.png", 14.4, 9, "still"] };   // the last three are screenshots (Section 7)
  var STARTS = { "": "In Click Sequence", auto: "Automatically", click: "When Clicked On" }, GIF_TIME = 5000;   // an animated image stops after 5 seconds, so that nobody has to look at something that never stops
  var CLIP_PICS = {};   // for the list of pictures in js/powerpoint-course.js
  Object.keys(MEDIA).forEach(function (k) { CLIP_PICS[k] = MEDIA[k].slice(0, 3); });
  function kindOf(o) { return o.pic && MEDIA[o.pic] ? MEDIA[o.pic][3] : ""; }
  function isClip(o) { return /^(video|audio)$/.test(kindOf(o)); }   // it has a Start setting
  function keepClip(o, q) {   // as keep(), for a picture. The animation comes last, so two clips can be compared as text
    if (!isClip(o)) { return o; }
    delete o.an;
    if (q.st === "auto" || q.st === "click") { o.st = q.st; }
    if (q.hs === true && kindOf(o) === "audio") { o.hs = true; }
    if (o.st !== "click") { o.an = { k: "play", n: q.an && q.an.k === "play" ? q.an.n : 9999 }; }
    return o;
  }
  function waits(s, m) { return !(m.at.length && s.pics[m.at[0]].st === "auto"); }   // false: this turn on the slide needs no click
  function clipFile(name) { return MEDIA[name] ? "powerpoint-media/" + (MEDIA[name][3] === "audio" ? "speaker" : MEDIA[name][0].replace(/\.[a-z0-9]+$/, "")) + ".svg" : ""; }   // its first picture, in images/
  function clipClass(p) { var k = kindOf(p); return k ? " ppt-clip is-" + k + (p.hs ? " is-iconoff" : "") : ""; }

  /* The clips in the slide show. kit: elx, button, images: the folder, note(words), calm(). A video has no sound. A sound waits until the learner has clicked Sound on.
     People who asked their device for less movement get a Play button in place of a clip that starts by itself. Some phones do not let a video start by itself; then the Play button comes too */
  function player(kit, slides) {
    var P = ppt(), slide = null, node = null, now = {}, loud = false, api = {}, any = slides.some(function (s) { return s.pics.some(function (p) { return kindOf(p) === "audio"; }); });   // now: what is playing on this slide: {place in s.pics: {el, end()}}
    api.button = any ? kit.button("ppt-show-btn ppt-show-sound", "\ud83d\udd0a Sound on", function () {
      loud = !loud;
      api.button.textContent = loud ? "\ud83d\udd07 Sound off" : "\ud83d\udd0a Sound on";
      api.button.setAttribute("aria-pressed", String(loud));
      Object.keys(now).forEach(function (i) { if (now[i].wants) { if (loud) { api.play(i); } else { now[i].el.pause(); } } });
    }) : null;
    if (api.button) { api.button.setAttribute("aria-pressed", "false"); }
    function name(i) { return MEDIA[slide.pics[i].pic][0]; }
    function spot(i) { return node.querySelectorAll(".ppt-pic")[i]; }
    function playButton(i, words) {
      var el = spot(i), b = el.querySelector(".ppt-clipbtn");
      if (b) { return; }
      b = kit.elx("button", "ppt-clipbtn");
      b.type = "button";
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>';
      b.setAttribute("aria-label", (words || "Play") + " " + name(i));
      b.setAttribute("data-clip", i);
      el.appendChild(b);
    }
    function noButton(i) { var b = spot(i).querySelector(".ppt-clipbtn"); if (b) { b.parentNode.removeChild(b); } }
    function end(i) { if (now[i]) { now[i].end(); delete now[i]; } }
    api.stop = function () { Object.keys(now).forEach(end); };
    api.draw = function (el, s, done, back) {   // a slide has come. done: how many clicks are over. back: the show went back, and nothing starts
      api.stop();
      slide = s;
      node = el;
      s.pics.forEach(function (p, i) {
        if (kindOf(p) === "gif") { if (kit.calm() || back) { playButton(i); } else { api.play(i); } }
        else if (isClip(p) && p.st === "click" && !p.hs) { playButton(i); }
      });
      if (!back) { api.due(done); } else { s.pics.forEach(function (p, i) { if (isClip(p) && p.st === "auto" && !p.hs) { playButton(i); } }); }
    };
    api.due = function (done) {   // the clips that start automatically wait for the clicks before their turn
      slide.pics.forEach(function (p, i) {
        if (!isClip(p) || p.st !== "auto") { return; }
        var before = P.clicksOf(slide).filter(function (c) { return c.m.an.n < p.an.n; }).length;
        if (before === done) { if (kit.calm() && kindOf(p) === "video") { playButton(i); } else { api.play(i); } }
      });
    };
    api.play = function (i) {
      var p = slide.pics[i], kind = kindOf(p), el = spot(i), v, img, t;
      end(i);
      noButton(i);
      if (kind === "gif") {
        img = el.querySelector("img");
        var still = img.getAttribute("src");
        img.src = kit.images + "powerpoint-media/" + MEDIA[p.pic][0];
        t = setTimeout(function () { end(i); playButton(i, "Play again:"); }, GIF_TIME);
        now[i] = { end: function () { clearTimeout(t); img.src = still; } };
        return;
      }
      if (kind === "audio") {
        kit.note(MEDIA[p.pic][0] + (loud ? " plays now." : " plays now, but the sound is off. Click Sound on to hear it."));
        v = new Audio();
        now[i] = { el: v, wants: true, end: function () { v.pause(); el.classList.remove("is-playing"); } };
        el.classList.add("is-playing");
        if (!loud) { return; }
      } else {
        v = kit.elx("video", "ppt-clipfilm");
        v.muted = true;
        v.playsInline = true;
        v.setAttribute("aria-label", p.alt || MEDIA[p.pic][0]);
        el.appendChild(v);
        now[i] = { el: v, end: function () { v.pause(); if (v.parentNode) { v.parentNode.removeChild(v); } } };
      }
      v.src = kit.images + "powerpoint-media/" + MEDIA[p.pic][0];
      v.addEventListener("ended", function () { el.classList.remove("is-playing"); if (now[i]) { now[i].wants = false; now[i].over = true; } if (p.st === "click") { playButton(i, "Play again:"); } });
      if (ROOT.PowerPointMore.clipPlays) { ROOT.PowerPointMore.clipPlays(v, p); }   // js/powerpoint-advanced.js: Trim, Fade and Play Across Slides
      var go = v.play();
      if (go && go.catch) { go.catch(function () { if (now[i] && now[i].el === v && !now[i].over) { end(i); playButton(i); } }); }
    };
    api.click = function (e) {   // a click in the show. true: it was for a clip, so the show does not go on
      var b = e.target.closest(".ppt-clipbtn"), el = e.target.closest(".ppt-pic"), i = b ? Number(b.getAttribute("data-clip")) : el && node ? Array.prototype.indexOf.call(node.querySelectorAll(".ppt-pic"), el) : -1, p = slide && slide.pics[i], n = now[i];
      if (!p || !b && !(isClip(p) && (p.st === "click" || n && n.el))) { return false; }
      if (b || !n || n.over) { api.play(i); } else if (n.el && n.el.src) { if (n.el.paused) { n.el.play(); } else { n.el.pause(); } }
      return true;
    };
    return api;
  }

  /* The buttons for clips. kit: add, menuButton, at, put, "with", has. sync(p) is called when another object is selected */
  function clipTools(kit) {
    var B = {};
    kit.menuButton("start", "Start", function () { return [["", Object.keys(STARTS).map(function (k) { return { label: STARTS[k], on: function (o) { return (o.st || "") === k; }, go: function () { var p = kit.at(); kit.put(kit["with"](p, { st: k }), MEDIA[p.pic][0] + " starts: " + STARTS[k] + "."); } }; })]]; });
    B.hide = kit.add("clipicon", "ppt-pb-clipicon", "Hide During Show", "Hide During Show: the audio icon does not show in the slide show", function () { var p = kit.at(); kit.put(kit["with"](p, { hs: !p.hs }), p.hs ? "The audio icon shows in the slide show." : "The audio icon is hidden in the slide show now."); });
    return { sync: function (p) {
      var clip = !!p && isClip(p), st = kit.bar.querySelector(".ppt-pb-start");
      st.hidden = !clip;
      B.hide.hidden = !clip || kindOf(p) !== "audio";
      B.hide.setAttribute("aria-pressed", String(!!p && !!p.hs));
    } };
  }
  function clipStep(l) {   // a solution line about a clip or a hidden slide -> what it does to the slides, or null
    var m = /^\[(Hide|Unhide) slide (\d+)\]$/.exec(l), P = ppt(), i, k, set = {};
    if (m) { i = m[2] - 1; return function (slides) { return slides.map(function (s, n) { return n === i ? P.withExtra(s, { hd: m[1] === "Hide" }) : s; }); }; }
    m = /^\[Clip (.+?), slide (\d+): (.+)\]$/.exec(l);
    if (!m) { return null; }
    i = m[2] - 1;
    m[3].split(", ").forEach(function (w) {
      k = Object.keys(STARTS).filter(function (x) { return "Start " + STARTS[x] === w; })[0];
      if (k !== undefined) { set.st = k; } else if (w === "Hide During Show" || w === "Show the icon") { set.hs = w.charAt(0) === "H"; } else { throw new Error("A solution line that is not understood: " + l); }
    });
    return function (slides) {
      if (!slides[i] || !slides[i].pics.some(function (p) { return isClip(p) && MEDIA[p.pic][0] === m[1]; })) { throw new Error("A clip that is not there: " + l); }
      return slides.map(function (s, n) { return n !== i ? s : P.withPics(s, s.pics.map(function (p) { return isClip(p) && MEDIA[p.pic][0] === m[1] ? P.picWith(p, set) : p; })); });
    };
  }

  /* ---------- 6. Links and action buttons ---------- */
  var JUMPS = { next: "Next Slide", prev: "Previous Slide", first: "First Slide", last: "Last Slide", end: "End Show" }, AB_START = { abprev: "prev", abnext: "next", abfirst: "first", ablast: "last", abhome: "first" };   // AB_START: what Action Settings suggests for a new action button
  function buttonPath(k, w, h) {   // the sun, and the action buttons: a rectangle with a sign that is cut out of it. ppt_button_path() in generate.py is the same
    var x = w / 2, y = h / 2, g = Math.min(w, h) * 0.28, P = function (l) { return "M" + l.map(function (p) { return N(p[0]) + " " + N(p[1]); }).join("L") + "Z"; }, i, a, out;
    if (k === "sunny") {
      out = "M" + N(w * 0.25) + " " + N(y) + "A" + N(w / 4) + " " + N(h / 4) + " 0 1 1 " + N(w * 0.75) + " " + N(y) + "A" + N(w / 4) + " " + N(h / 4) + " 0 1 1 " + N(w * 0.25) + " " + N(y) + "Z";
      for (i = 0; i < 8; i++) { a = i * Math.PI / 4; out += P([[a, 0.5], [a + 0.24, 0.31], [a - 0.24, 0.31]].map(function (q) { return [x + w * q[1] * Math.sin(q[0]), y - h * q[1] * Math.cos(q[0])]; })); }
      return out;
    }
    out = P([[0, 0], [w, 0], [w, h], [0, h]]);
    if (k === "abnext") { return out + P([[x - g, y - g], [x - g, y + g], [x + g, y]]); }
    if (k === "abprev") { return out + P([[x + g, y - g], [x - g, y], [x + g, y + g]]); }
    if (k === "abfirst") { return out + P([[x + g, y - g], [x - g * 0.6, y], [x + g, y + g]]) + P([[x - g, y - g], [x - g, y + g], [x - g * 0.7, y + g], [x - g * 0.7, y - g]]); }
    if (k === "ablast") { return out + P([[x - g, y - g], [x - g, y + g], [x + g * 0.6, y]]) + P([[x + g * 0.7, y - g], [x + g * 0.7, y + g], [x + g, y + g], [x + g, y - g]]); }
    if (k === "abhome") { return out + P([[x, y - g], [x - g, y], [x - g * 0.7, y], [x - g * 0.7, y + g], [x + g * 0.7, y + g], [x + g * 0.7, y], [x + g, y]]); }
    return out;
  }
  function enc(t) { return encodeURIComponent(t).replace(/[!'()*~]/g, function (c) { return "%" + c.charCodeAt(0).toString(16).toUpperCase(); }); }
  function dec(t) { try { return decodeURIComponent(t); } catch (e) { return ""; } }
  function goodLink(l) { return typeof l === "string" && /^(s\d{1,3}|next|prev|first|last|end|[fw]\.[\w.%-]+|m\.[\w.%-]+(![\w.%-]*)?)(~[\w.%-]+)?$/.test(l) && l.length < 700; }
  function readLink(l) {   // -> {k: the kind, to, n: the number of the slide, file, web, mail, subject, tip}
    var a = String(l || "").split("~"), t = a[0], o = { k: "", to: t, tip: dec(a[1] || ""), subject: "" }, m;
    if ((m = /^s(\d+)$/.exec(t))) { o.k = "slide"; o.n = Number(m[1]); }
    else if (JUMPS[t]) { o.k = "jump"; }
    else if (/^[fwm]\./.test(t)) { m = t.slice(2).split("!"); o.k = { f: "file", w: "web", m: "mail" }[t.charAt(0)]; o[o.k] = dec(m[0]); o.subject = dec(m[1] || ""); }
    return o;
  }
  function writeLink(o) { return (o.k === "slide" ? "s" + o.n : o.k === "jump" ? o.to : o.k === "file" ? "f." + enc(o.file) : o.k === "web" ? "w." + enc(o.web) : "m." + enc(o.mail) + (o.subject ? "!" + enc(o.subject) : "")) + (o.tip ? "~" + enc(o.tip) : ""); }
  function goal(l) { var o = readLink(l); return o.k === "slide" ? o.n ? "slide " + o.n : "a slide that is not there any more" : o.k === "jump" ? JUMPS[o.to] : o.k === "mail" ? "an email to " + o.mail : "the " + (o.k === "file" ? "file " + o.file : "website " + o.web); }
  function linkAttr(l) { var o = readLink(l); return ' data-ln="' + esc(l) + '" title="' + esc(o.tip || goal(l)) + '"'; }
  function linkedPic(h, p) {   // the HTML of an object, with its link
    if (!p.ln) { return h; }
    return p.lt ? h.replace('<span class="ppt-otext"', '<span class="ppt-otext is-linked"' + linkAttr(p.ln)) : h.replace('<span class="ppt-pic', "<span" + linkAttr(p.ln) + ' class="ppt-pic is-linked');
  }
  function lookLink(look) { var m = /(?:^| )ln:(\S+)/.exec(look || ""); return m ? m[1] : ""; }
  function onlyLinks(m) { var l = Array.isArray(m) ? m.map(function (x) { var k = lookLink(x[1]); return [x[0], k ? "ln:" + k : ""]; }) : 0; return l && l.some(function (x) { return x[1]; }) ? l : 0; }   // for the Reset button: the looks go away, the links stay
  function otherLook(m) { return Array.isArray(m) && m.some(function (x) { return String(x[1]).replace(/(^| )ln:\S+/, "").trim(); }); }   // a look that is not only a link
  function relink(was, now) {   // slides came, went or moved: the links go on to the same slides. A link to a slide that is gone becomes s0
    var P = ppt(), map = {}, any = false;
    if (was.length === now.length && was.every(function (s, i) { return s.id === now[i].id; })) { return now; }
    was.forEach(function (s, i) { var k = now.map(function (x) { return x.id; }).indexOf(s.id) + 1; map[i + 1] = k; if (k !== i + 1) { any = true; } });
    if (!any) { return now; }
    var one = function (l) { return l.replace(/^s(\d+)/, function (a, n) { return "s" + (n in map ? map[n] : n); }); };
    return now.map(function (s) {
      var fmt = JSON.stringify(s.fmt), f2 = fmt.replace(/((?:"| )ln:)(s\d+)/g, function (a, b, l) { return b + one(l); }), linked = s.pics.some(function (p) { return /^s\d/.test(p.ln || ""); });
      return fmt === f2 && !linked ? s : P.withFmt(s, JSON.parse(f2), linked ? s.pics.map(function (p) { return p.ln ? P.picWith(p, { ln: one(p.ln) }) : p; }) : s.pics);
    });
  }
  function linksOf(slides) {   // every link: {i: slide, ln, t: the linked words, box, or o: the object}
    var out = [];
    slides.forEach(function (s, i) {
      Object.keys(s.text).forEach(function (b) {
        s.text[b].split("\n").forEach(function (t, k) {
          var m = ((s.fmt[b] || [])[k] || [])[0], at = 0, last = null;
          (Array.isArray(m) ? m : []).forEach(function (x) { var l = lookLink(x[1]), w = t.slice(at, at + x[0]); at += x[0]; if (l && last && last.ln === l) { last.t += w; } else { last = l ? { i: i, ln: l, t: w, box: b, line: k } : null; if (last) { out.push(last); } } });
        });
      });
      s.pics.forEach(function (o) { if (o.ln) { out.push({ i: i, ln: o.ln, o: o, t: "" }); } });
    });
    return out;
  }

  /* The Insert Hyperlink box, and Action Settings ("action"). kit: elx, button, open, close, box, say, small, slides: their names, docs: the files, spot: {name, ln, words: true for words on a slide, put(ln, message), back()} */
  function linkBox(kit, action) {
    var elx = kit.elx, spot = kit.spot, now = readLink(spot.ln), kind = action ? "action" : { slide: "place", jump: "place", mail: "mail" }[now.k] || (now.k ? "file" : "place"), F = {}, tabs = elx("div", "wd-menu ppt-linktabs"), form = elx("div", "wd-form"), keys = elx("p", "wd-savebox-buttons"), note = elx("p", "wd-savebox-msg");
    kit.open(action ? "Action Settings" : spot.ln ? "Edit Hyperlink" : "Insert Hyperlink");
    kit.box.appendChild(elx("p", "ppt-linkwhat", (spot.words ? "Text to display: " : "Object: ") + spot.name));
    note.setAttribute("role", "alert");
    function field(k, label, el, v) { var l = elx("label", "wd-field"); l.appendChild(elx("span", null, label)); el.setAttribute("data-link", k); l.appendChild(el); form.appendChild(l); if (v) { el.value = v; } F[k] = el; return el; }
    function input(k, label, v, type) { var i = elx("input"); i.type = type || "text"; i.autocomplete = "off"; i.spellcheck = false; i.setAttribute("autocapitalize", "off"); i.maxLength = 120; return field(k, label, i, v); }
    function select(k, label, list, v) { var s1 = elx("select"); list.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; s1.appendChild(o); }); return field(k, label, s1, v); }
    var places = [["", "Choose a place"]].concat(["first", "last", "next", "prev"].map(function (k) { return [k, JUMPS[k]]; }), kit.slides.map(function (t, i) { return ["s" + (i + 1), t]; }));
    function fill() {
      form.textContent = "";
      F = {};
      note.textContent = "";
      Array.prototype.forEach.call(tabs.children, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-kind") === kind)); });
      if (kind === "action") {
        select("to", "Hyperlink to:", [["", "None"]].concat(["next", "prev", "first", "last", "end"].map(function (k) { return [k, JUMPS[k]]; }), [["slide", "Slide\u2026"]]), now.k === "slide" ? "slide" : now.k === "jump" ? now.to : kit.first || "");
        select("n", "Slide", kit.slides.map(function (t, i) { return [String(i + 1), t]; }), now.n ? String(now.n) : "1");
        var show = function () { F.n.parentNode.hidden = F.to.value !== "slide"; };
        F.to.addEventListener("change", show);
        show();
        return;
      }
      if (kind === "place") { select("to", "Select a place in this document", places, now.k === "slide" || now.k === "jump" ? now.to : ""); }
      if (kind === "file") {
        select("file", "Files in the folder", [["", "Choose a file"]].concat(kit.docs.map(function (t) { return [t, t]; })), now.k === "file" ? now.file : "");
        input("web", "or the address of a web page", now.k === "web" ? now.web : "");
      }
      if (kind === "mail") { input("mail", "E-mail address", now.mail, "email"); input("subject", "Subject", now.subject).setAttribute("autocapitalize", "sentences"); }
      input("tip", "ScreenTip", now.tip).setAttribute("autocapitalize", "sentences");
      F.tip.parentNode.classList.add("ppt-linktip");
    }
    if (!action) {
      tabs.setAttribute("role", "group");
      tabs.setAttribute("aria-label", "Link to");
      [["file", "Existing File or Web Page"], ["place", "Place in This Document"], ["mail", "E-mail Address"]].forEach(function (x) { var b = kit.button("wd-opt", x[1], function () { kind = x[0]; fill(); }); b.setAttribute("data-kind", x[0]); tabs.appendChild(b); });
      kit.box.appendChild(tabs);
    }
    function clean1(k) { return F[k] ? F[k].value.replace(/\s+/g, " ").trim() : ""; }
    function go() {
      var o = { tip: clean1("tip") }, bad = "";
      if (kind === "action") {
        if (!F.to.value) { kit.close(); if (spot.ln) { spot.put("", "The object has no action now."); } spot.back(); return; }
        o = F.to.value === "slide" ? { k: "slide", n: Number(F.n.value) } : { k: "jump", to: F.to.value };
        o.tip = now.tip;
      } else if (kind === "place") { bad = F.to.value ? "" : "Choose a slide first."; o = Object.assign(/^s\d/.test(F.to.value) ? { k: "slide", n: Number(F.to.value.slice(1)) } : { k: "jump", to: F.to.value }, { tip: o.tip }); }
      else if (kind === "file") { bad = clean1("web") || F.file.value ? "" : "Choose a file first."; o = Object.assign(clean1("web") ? { k: "web", web: clean1("web") } : { k: "file", file: F.file.value }, { tip: o.tip }); }
      else { o.k = "mail"; o.mail = clean1("mail").replace(/^mailto:/i, ""); o.subject = clean1("subject"); bad = /^[^\s@]+@[^\s@]+$/.test(o.mail) ? "" : "Type an email address with an @ in it."; }
      if (bad) { note.textContent = bad; return; }
      var l = writeLink(o);
      if (!goodLink(l)) { note.textContent = "That is too long for a link."; return; }
      kit.close();
      spot.put(l, (spot.words ? "\u201c" + spot.name + "\u201d" : spot.name) + " goes to " + goal(l) + ". Test it in the slide show.");
      spot.back();
    }
    fill();
    form.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); go(); } });
    keys.appendChild(kit.button("quiz-button ppt-link-ok", "OK", go));
    keys.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", function () { kit.close(); spot.back(); }));
    [form, note, keys].forEach(function (x) { kit.box.appendChild(x); });
    (tabs.querySelector('[aria-pressed="true"]') || F.to).focus({ preventScroll: true });
  }

  /* The links in the slide show. kit: at(): the number of the open slide, go(i): a slide, near(i, d), end(), note(words), docs, count. log: what was clicked, for the check "tested" */
  function linkShow(kit) {
    var log = [];
    return {
      log: log,
      draw: function (node) { node.querySelectorAll("[data-ln]").forEach(function (e) { e.tabIndex = 0; e.setAttribute("role", "link"); }); },
      follow: function (el) {   // true: el is in a link
        var e = el.closest("[data-ln]"), l = e && e.getAttribute("data-ln"), o = l && readLink(l), i = kit.at(), to;
        if (!o) { return false; }
        log.push(i + 1 + " " + l);
        if (o.k === "slide" || o.k === "jump") {
          if (o.to === "end") { kit.end(); return true; }
          to = o.k === "slide" ? o.n - 1 : o.to === "first" ? kit.near(-1, 1) : o.to === "last" ? kit.near(kit.count, -1) : kit.near(i, o.to === "next" ? 1 : -1);
          if (to < 0 || to >= kit.count) { kit.note(o.k === "slide" ? "This link is broken: the slide is not there any more." : "There is no slide in this direction."); } else { kit.go(to); }
          return true;
        }
        kit.note(o.k === "mail" ? "Here an email program opens. To: " + o.mail + (o.subject ? ". Subject: " + o.subject : "") + ". This is practice, so nothing is sent." : o.k === "web" ? "Here a browser opens " + o.web + ". This is practice, so nothing opens." :
          kit.docs.indexOf(o.file) < 0 ? "This link is broken: there is no file " + o.file + " in the folder." : "Here " + o.file + " opens. This is practice, so nothing opens.");
        return true;
      }
    };
  }

  /* ---------- Section 7: timings, Set Up Slide Show, a show that runs by itself, and printing ---------- */

  var SHOWS = { speaker: "Presented by a speaker (full screen)", window: "Browsed by an individual (window)", kiosk: "Browsed at a kiosk (full screen)" };
  var PAPERS = { full: ["Full Page Slides", 1], notes: ["Notes Pages", 1], h2: ["2 Slides", 2], h3: ["3 Slides", 3], h4: ["4 Slides Horizontal", 4], h6: ["6 Slides Horizontal", 6] };   // the name, and how many slides are on a page
  function secs(n) { return n + (n === 1 ? " second" : " seconds"); }
  function keepTiming(o, m) { if (m.af >= 0 && m.af <= 3600 && m.af !== null) { o.af = cm2(Number(m.af)); } if (m.nc === true) { o.nc = true; } return o; }
  function readSetup(u) { u = u && typeof u === "object" ? u : {}; var o = { t: SHOWS[u.t] ? u.t : "speaker" }; if (u.lp === true || o.t === "kiosk") { o.lp = true; } if (u.man === true) { o.man = true; } return o; }
  function readJob(j) { return j && PAPERS[j.l] && Array.isArray(j.s) ? { l: j.l, o: j.o === "l" ? "l" : "p", s: j.s.map(Number).filter(function (n) { return n > 0; }), n: String(j.n || "") } : null; }
  function stamp(n) { var m = Math.floor(n / 60), s = cm2(n - m * 60); return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s; }   // 8 -> 00:08, as in the After box
  function timingWords(m) { return (m.nc ? "On Mouse Click is off" : "On Mouse Click is on") + (m.af === undefined ? ", and there is no time." : ", and the slide changes after " + secs(m.af) + "."); }

  /* On Mouse Click and After, in the row Transitions. kit: elx, row, now(): the mov of the open slide, set(mov, words), say -> draw() */
  function timeTools(kit) {
    var elx = kit.elx, tick = function (cls, label) { var l = elx("label", "ppt-timetick"), i = elx("input", cls); i.type = "checkbox"; l.appendChild(i); l.appendChild(elx("span", null, label)); kit.row.appendChild(l); return i; };
    kit.row.appendChild(elx("span", "wd-picbar-name", "Advance Slide"));
    var click = tick("ppt-t-click", "On Mouse Click"), after = tick("ppt-t-after", "After"), box = elx("input", "ppt-t-secs");
    box.type = "text"; box.inputMode = "decimal"; box.maxLength = 8; box.autocomplete = "off";
    box.setAttribute("aria-label", "After: the time in seconds, or as minutes:seconds");
    kit.row.appendChild(box);
    function draw() { var m = kit.now(); click.checked = !m.nc; after.checked = m.af !== undefined; box.value = stamp(m.af || 0); }
    function set(x) { var m = Object.assign({}, kit.now(), x); if (x.af === null) { delete m.af; } kit.set(m, timingWords(m)); draw(); }
    click.addEventListener("change", function () { set({ nc: !click.checked }); });
    after.addEventListener("change", function () { set({ af: after.checked ? 0 : null }); if (after.checked) { box.focus({ preventScroll: true }); box.select(); } });
    box.addEventListener("change", function () {
      var p = /^\s*(?:(\d{1,2}):)?(\d{1,4}(?:[.,]\d{1,2})?)\s*s?\s*$/.exec(box.value), v = p ? Number(p[1] || 0) * 60 + Number(p[2].replace(",", ".")) : NaN;
      if (!(v >= 0 && v <= 3600)) { draw(); kit.say("Type the seconds, such as 8, or minutes and seconds, such as 00:08.", true); return; }
      set({ af: v });
    });
    box.addEventListener("focus", function () { box.select(); });
    box.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); box.blur(); } });
    return draw;
  }

  /* The Set Up Show box. kit: elx, button, box, open(title), close(), now, put(setup, words) */
  function setupBox(kit) {
    var elx = kit.elx, u = readSetup(kit.now), keys = elx("p", "wd-savebox-buttons"), pick = function (g, v) { return g.filter(function (x) { return x.i.checked; })[0].v === v; };
    kit.open("Set Up Show");
    function group(name, list, now) {
      var f = elx("fieldset", "ppt-setgroup"), out = [];
      f.appendChild(elx("legend", null, name));
      list.forEach(function (x) { var l = elx("label"), i = elx("input"); i.type = x[2] || "radio"; i.name = "ppt-" + name.replace(/ /g, "-"); i.setAttribute("data-set", x[0]); i.checked = now === x[0]; l.appendChild(i); l.appendChild(elx("span", null, x[1])); f.appendChild(l); out.push({ v: x[0], i: i }); });
      kit.box.appendChild(f);
      return out;
    }
    var types = group("Show type", Object.keys(SHOWS).map(function (k) { return [k, SHOWS[k]]; }), u.t), loop = group("Show options", [["loop", "Loop continuously until 'Esc'", "checkbox"]], u.lp ? "loop" : "")[0].i, adv = group("Advance slides", [["man", "Manually"], ["auto", "Using timings, if present"]], u.man ? "man" : "auto");
    function kiosk() { var k = pick(types, "kiosk"); if (k) { loop.checked = true; } loop.disabled = k; }   // as in PowerPoint: a kiosk always loops
    types.forEach(function (x) { x.i.addEventListener("change", kiosk); });
    kiosk();
    keys.appendChild(kit.button("quiz-button ppt-setup-ok", "OK", function () {
      var o = readSetup({ t: types.filter(function (x) { return x.i.checked; })[0].v, lp: loop.checked, man: pick(adv, "man") });
      kit.close();
      kit.put(o, SHOWS[o.t] + ". " + (o.lp ? "The show loops until Esc is pressed" : "The show ends after the last slide") + (o.man ? ", and you change the slides yourself." : ", and slides with a time change by themselves."));
    }));
    keys.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", kit.close));
    kit.box.appendChild(keys);
    types.filter(function (x) { return x.i.checked; })[0].i.focus({ preventScroll: true });
  }

  /* A show that runs by itself. kit: setup, view, slides, elx, button, next(): the next slide, note(words) -> {button (Pause) or null, draw(slide or null), holds(slide): a click does nothing, loops, kiosk, stop(), round(), lo()} */
  function autoShow(kit) {
    var u = readSetup(kit.setup), off = u.man || !!kit.view, timer = 0, halt = false, on = null, seen = false, any = !off && kit.slides.some(function (s) { return s.mov.af !== undefined && !s.ex.hd; });
    function go() {
      clearTimeout(timer);
      if (!on || off || halt) { return; }
      if (on.mov.af !== undefined) { timer = setTimeout(kit.next, Math.max(on.mov.af, 0.4) * 1000); }
      else if (u.lp && any) { kit.note("This slide has no time in After, so the show waits here."); }
    }
    var btn = any ? kit.button("ppt-show-btn ppt-show-pause", "Pause", function () { halt = !halt; btn.textContent = halt ? "Go on" : "Pause"; kit.note(halt ? "The show waits." : ""); go(); }) : null;
    return { button: btn, loops: !!u.lp && !kit.view, kiosk: u.t === "kiosk" && !kit.view, draw: function (s) { on = s; go(); }, stop: function () { on = null; clearTimeout(timer); }, round: function () { seen = true; }, lo: function () { return seen; },
      holds: function (s) { return !kit.view && (u.t === "kiosk" || !!s.mov.nc); } };
  }

  /* File > Print. kit: pane, elx, button, slides(), at(): the number of the open slide, one(s, i): the HTML of a slide, esc, start: "paper" of the deck, jobs(): what was printed, print(job, words), close() -> draw() */
  function printPane(kit) {
    var elx = kit.elx, F = {}, form = elx("div", "wd-form ppt-printform"), note = elx("p", "wd-savebox-msg"), sheet1 = elx("div"), move = elx("p", "ppt-paper-move"), count = elx("span"), keys = elx("p", "wd-savebox-buttons"), done = elx("p", "ppt-printed"), page = 0, old = kit.start || {}, hd = old.hd !== false;
    function field(k, label, el) { var l = elx("label", "wd-field"); l.appendChild(elx("span", null, label)); el.setAttribute("data-paper", k); l.appendChild(el); form.appendChild(l); F[k] = el; el.addEventListener("change", function () { page = 0; draw(); }); return el; }
    function select(k, label, list, v) { var s = elx("select"); list.forEach(function (g) { var into = s; if (g[2]) { into = elx("optgroup"); into.label = g[0]; s.appendChild(into); } (g[2] || [g]).forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; into.appendChild(o); }); }); field(k, label, s).value = v; }
    kit.pane.setAttribute("role", "group");
    kit.pane.setAttribute("aria-label", "Print");
    kit.pane.appendChild(elx("p", "ppt-pane-title", "Print"));
    select("w", "Which slides", [["all", "Print All Slides"], ["now", "Print Current Slide"], ["range", "Custom Range"]], old.r ? "range" : "all");
    var r = field("r", "Slides", elx("input")); r.type = "text"; r.autocomplete = "off"; r.maxLength = 40; r.placeholder = "1,3,5-7"; r.value = old.r || "";
    r.addEventListener("input", function () { F.w.value = r.value.trim() ? "range" : "all"; page = 0; draw(); });
    r.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); r.blur(); } });
    var hl = elx("label", "ppt-timetick ppt-printhidden"), hi = elx("input"); hi.type = "checkbox"; hi.checked = hd; hi.setAttribute("data-paper", "hd"); hl.appendChild(hi); hl.appendChild(elx("span", null, "Print Hidden Slides")); form.appendChild(hl);
    hi.addEventListener("change", function () { page = 0; draw(); });
    var opts = function (l) { return l.map(function (k) { return [k, PAPERS[k][0]]; }); };
    select("l", "Layout", [["Print Layout", "", opts(["full", "notes"])], ["Handouts", "", opts(["h2", "h3", "h4", "h6"])]], old.l || "full");
    select("o", "Orientation", [["p", "Portrait Orientation"], ["l", "Landscape Orientation"]], old.o || "p");
    function chosen() {   // -> {s: numbers of the slides, bad: words}
      var all = kit.slides(), l = [], bad = "", hides = all.some(function (s) { return s.ex.hd; });
      if (F.w.value === "now") { l = [kit.at() + 1]; }
      else if (F.w.value === "range") {
        if (!r.value.trim()) { bad = "Type the numbers of the slides, such as 4 or 1,3 or 2-5."; }
        r.value.split(/[,;]/).forEach(function (x) { var m = /^\s*(\d+)\s*(?:-\s*(\d+)\s*)?$/.exec(x), i; if (!m && x.trim()) { bad = "Type numbers such as 4 or 1,3 or 2-5."; } if (m) { for (i = Number(m[1]); i <= Math.min(Number(m[2] || m[1]), all.length); i++) { if (i && l.indexOf(i) < 0) { l.push(i); } } } });
      } else { l = all.map(function (s, i) { return i + 1; }); }
      hl.hidden = !hides;
      if (hides && !hi.checked) { l = l.filter(function (n) { return !all[n - 1].ex.hd; }); }
      return { s: l, bad: bad || (l.length ? "" : "There is no slide to print with these settings.") };
    }
    function told(l) { return (l.length > 1 ? "slides " : "slide ") + (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l[l.length - 1] : l[0]); }
    function draw() {
      var all = kit.slides(), c = chosen(), lay = F.l.value, per = PAPERS[lay][1], many = Math.ceil(c.s.length / per), o = F.o.value, on;
      note.textContent = c.bad;
      F.o.parentNode.hidden = lay === "full";
      okBtn.disabled = !!c.bad;
      move.hidden = sheet1.hidden = !!c.bad;
      done.textContent = kit.jobs().length ? "Printed: " + kit.jobs().map(function (j) { return PAPERS[j.l][0] + (j.l === "full" ? "" : ", " + (j.o === "p" ? "Portrait" : "Landscape")) + ", " + told(j.s); }).join(". ") + "." : "";
      if (c.bad) { return; }
      page = Math.min(page, many - 1);
      on = c.s.slice(page * per, page * per + per);
      sheet1.className = "ppt-paper is-" + (lay === "h3" ? "three" : lay) + (lay !== "full" && o === "l" ? " is-wide" : "");
      sheet1.innerHTML = on.map(function (n) {
        var h = kit.one(all[n - 1], n - 1), num = '<div class="ppt-paper-n">' + n + "</div>";
        return lay === "full" ? h : lay === "notes" ? h + '<div class="ppt-paper-notes">' + kit.esc(all[n - 1].ex.no || "").replace(/\n/g, "<br>") + "</div>" + num : lay === "h3" ? '<div class="ppt-paper-row"><div>' + h + num + '</div><div class="ppt-paper-lines"></div></div>' : "<div>" + h + num + "</div>";
      }).join("");
      count.textContent = "Page " + (page + 1) + " of " + many + ": " + told(on) + (lay === "notes" ? all[on[0] - 1].ex.no ? " and its notes" : ". It has no notes" : "");
      sheet1.setAttribute("aria-label", count.textContent);
      back.disabled = !page;
      next.disabled = page === many - 1;
    }
    function turn(d) { return function () { page += d; draw(); var b = d < 0 ? back : next; if (b.disabled) { (d < 0 ? next : back).focus({ preventScroll: true }); } }; }
    var back = kit.button("ppt-pane-add", "\u25c0", turn(-1)), next = kit.button("ppt-pane-add", "\u25b6", turn(1)), okBtn = kit.button("quiz-button ppt-print-ok", "Print", function () {
      var c = chosen(), lay = F.l.value, many = Math.ceil(c.s.length / PAPERS[lay][1]), all = kit.slides();
      if (c.bad) { return; }
      kit.print({ l: lay, o: lay === "full" ? "l" : F.o.value, s: c.s, n: lay === "notes" ? c.s.map(function (n) { return all[n - 1].ex.no || ""; }).join("|") : "" }, "You printed " + PAPERS[lay][0] + ": " + told(c.s) + ", on " + many + (many === 1 ? " page." : " pages.") + " This is practice, so nothing goes to a real printer.");
      draw();
    });
    back.setAttribute("aria-label", "Page before");
    next.setAttribute("aria-label", "Next page");
    count.setAttribute("role", "status");
    note.setAttribute("role", "alert");
    sheet1.setAttribute("role", "img");
    [back, count, next].forEach(function (x) { move.appendChild(x); });
    keys.appendChild(okBtn);
    keys.appendChild(kit.button("quiz-button pdf-secondary", "Close", kit.close));
    [form, note, move, sheet1, keys, done].forEach(function (x) { kit.pane.appendChild(x); });
    return draw;
  }

  function timeStep(l) {   // "[Timing of all slides: After 8 seconds, not On Mouse Click]" -> what it does to the slides, or null
    var m = /^\[Timing of (?:slide (\d+)|all slides): (.+)\]$/.exec(l), P = ppt(), x = {};
    if (!m) { return null; }
    m[2].split(", ").forEach(function (w) {
      var q = /^After ([\d.]+) seconds?$/.exec(w);
      if (q) { x.af = Number(q[1]); } else if (w === "no After") { x.af = undefined; } else if (/^(not )?On Mouse Click$/.test(w)) { x.nc = w.charAt(0) === "n"; } else { throw new Error("A solution line that is not understood: " + l); }
    });
    return function (slides) { if (m[1] > slides.length) { throw new Error("No such slide: " + l); } return slides.map(function (s, i) { return m[1] && Number(m[1]) !== i + 1 ? s : P.withMov(s, x); }); };
  }
  function showStep(l) {   // a solution line about Set Up Slide Show or Print -> what it puts in st.did, or null
    var m, w, u;
    if (l === "[Watch the loop]") { return function () { return { lo: true }; }; }
    if ((m = /^\[Set Up Slide Show: (.+)\]$/.exec(l))) {
      w = m[1].split(", ");
      u = { t: Object.keys(SHOWS).filter(function (k) { return SHOWS[k].replace(/ \(.+/, "") === w[0]; })[0], lp: w.indexOf("Loop") > 0, man: w.indexOf("Manually") > 0 };
      if (!u.t) { throw new Error("A solution line that is not understood: " + l); }
      return function () { return { su: readSetup(u) }; };
    }
    m = /^\[Print (.+?): (all slides|slides? [\d, ]+)(?:, (Portrait|Landscape))?(, no hidden slides)?\]$/.exec(l);
    w = m && Object.keys(PAPERS).filter(function (k) { return PAPERS[k][0] === m[1]; })[0];
    if (!w) { return null; }
    return function (slides, did) {
      var s = m[2] === "all slides" ? slides.map(function (x, i) { return i + 1; }) : m[2].match(/\d+/g).map(Number);
      if (m[4]) { s = s.filter(function (n) { return !slides[n - 1].ex.hd; }); }
      return { pj: (did.pj || []).concat([{ l: w, o: m[3] === "Landscape" || w === "full" ? "l" : "p", s: s, n: w === "notes" ? s.map(function (n) { return slides[n - 1].ex.no || ""; }).join("|") : "" }]) };
    };
  }

  function linkStep(l) {   // a solution line about a link -> what it does to the slides, or null
    var m = /^\[(Link|Remove Link|Action) (".+?"|.+?), slide (\d+)(?:: (.+))?\]$/.exec(l), P = ppt(), i, o = {}, name, ln;
    if (!m || (m[1] === "Remove Link") === !!m[4]) { return null; }
    i = m[3] - 1;
    name = m[2].replace(/^"|"$/g, "");
    if (m[4]) {
      m[4].split(/, (?=subject |ScreenTip )/).forEach(function (w) {
        var j = Object.keys(JUMPS).filter(function (k) { return JUMPS[k] === w; })[0], q = /^(slide|file|website|email|subject|ScreenTip) (.+)$/.exec(w);
        if (j) { o.k = "jump"; o.to = j; }
        else if (!q) { throw new Error("A solution line that is not understood: " + l); }
        else if (q[1] === "slide") { o.k = "slide"; o.n = Number(q[2]); }
        else if (q[1] === "subject") { o.subject = q[2]; } else if (q[1] === "ScreenTip") { o.tip = q[2]; }
        else { o.k = { file: "file", website: "web", email: "mail" }[q[1]]; o[o.k] = q[2]; }
      });
    }
    ln = m[4] ? writeLink(o) : "";
    return function (slides) {
      var done = false, out = slides.map(function (s, n) {
        if (n !== i) { return s; }
        if (m[2].charAt(0) !== '"') { return P.withPics(s, s.pics.map(function (p) { if (P.objName(p) !== name) { return p; } done = true; return P.picWith(p, { ln: ln, lt: false }); })); }
        Object.keys(s.text).some(function (b) {
          if (s.text[b].indexOf(name) < 0) { return false; }
          s = P.withLook(s, b, s.text[b].indexOf(name), s.text[b].indexOf(name) + name.length, { ln: ln });
          done = true;
          return true;
        });
        return s;
      });
      if (!done) { throw new Error("Something that is not on the slide: " + l); }
      return out;
    };
  }

  function objWord(p, v) { return p === "c" ? wordFor("c", v) : p === "n" ? "the picture " + ppt().PICS[v][0] : v / 100 + (p === "wt" ? " pt" : MEASURES[p]); }
  function onTop(p, q) { return p.x + 0.05 < q.x + q.w && q.x + 0.05 < p.x + p.w && p.y + 0.05 < q.y + q.h && q.y + 0.05 < p.y + p.h; }
  function along(o) { var e = endsOf(o), out = []; for (var i = 0; i <= 40; i++) { out.push({ x: e[0].x + (e[1].x - e[0].x) * i / 40, y: e[0].y + (e[1].y - e[0].y) * i / 40 }); } return out; }   // places on a line
  function inArea(p, a) { return p.x > a.x + 0.05 && p.x < a.x + a.w - 0.05 && p.y > a.y + 0.05 && p.y < a.y + a.h - 0.05; }
  function best(c, st, t, fn) {   // what is wrong with the best of the objects "of" on slide "slide", or ""
    var s = st.slides[c.slide - 1], l = t.find(s, c.of).map(function (i) { return fn(s.pics[i]); });
    return !l.length ? "is not on slide " + c.slide + " yet" : l.indexOf("") >= 0 ? "" : l[l.length - 1];
  }
  function exactly(have, want, what) {   // "" when the words are the same, with the same capital letters. Or: the first word that is not right
    have = String(have || "").replace(/\s+/g, " ").trim();
    if (have === want) { return ""; }
    if (!have) { return what + " is not there yet"; }
    var a = have.split(" "), b = want.split(" "), i = 0, q = function (x) { return "\u201c" + x + "\u201d"; };
    while (a[i] === b[i]) { i++; }
    return what + (a[i] && b[i] && a[i].toLowerCase() === b[i].toLowerCase() ? " has " + q(a[i]) + ". Look at the capital letters: it should be " + q(b[i]) : a.length === b.length ? " has " + q(a[i]) + ", and the task has " + q(b[i]) : " is " + q(have) + ", and the task has other words");
  }
  function told(t) { return t.split("").map(function (k) { return { n: "the category name", v: "the value", p: "the percentage" }[k]; }).join(" and "); }
  function badPull(o, name) {   // "" when only the sector "name" is pulled out, from 5% to 30%
    if (o.chart !== "pie") { return "The chart is not a pie"; }
    var names = o.data.slice(1).map(function (r) { return r[0].trim(); }), out = names.filter(function (t, i) { return (o.ex || [])[i] > 0; }), by = (o.ex || [])[names.indexOf(name)] || 0, rest = out.filter(function (t) { return t !== name; });
    if (!name) { return out.length ? "The sector " + out[0] + " is still pulled out" : ""; }
    return out.length > 1 && out.length === names.length ? "All the sectors are pulled out" : !out.length ? "No sector is pulled out yet" : rest.length ? "The sector " + rest[0] + " is pulled out" + (by ? " too" : "") : by < 5 ? name + " is out by only " + by + "%. Use 5% or more" : by > 30 ? name + " is out by " + by + "%. Use 30% or less" : "";
  }
  function numbers(l) { return l.length > 1 ? "Slides " + l.join(" and ") : "Slide " + l[0]; }
  var CHECKS = {
    /* Section 7. "timing": every slide (without the hidden ones), or the slides in "slides", changes by itself after "after" seconds ("min" and "max": any time between them; "none": true, no time), and "click" says if On Mouse Click is on */
    timing: function (c, st) {
      var got = "";
      st.slides.some(function (s, i) {
        var m = s.mov, n = "Slide " + (i + 1) + " ";
        if (c.slides ? c.slides.indexOf(i + 1) < 0 : s.ex.hd) { return false; }
        got = c.none ? m.af !== undefined ? n + "still changes by itself" : "" : m.af === undefined ? n + "has no time in After yet" : "after" in c && m.af !== c.after || m.af < c.min || m.af > c.max ? n + "changes after " + secs(m.af) : "";
        if (!got && "click" in c && !m.nc !== c.click) { got = n + (c.click ? "does not change on a click any more" : "still changes on a click"); }
        return !!got;
      });
      return got;
    },
    // "setup": the box Set Up Slide Show: "is" the type (a key of SHOWS, or a list), "loop": true or false, "auto": true when the slides use their timings. "seen": the show started again by itself
    setup: function (c, st) {
      var u = readSetup((st.did || {}).su || st.setup);
      if (c.is && [].concat(c.is).indexOf(u.t) < 0) { return "The show type is " + SHOWS[u.t]; }
      if ("loop" in c && !!u.lp !== c.loop) { return u.lp ? "The show still loops" : "The show does not loop yet"; }
      if ("auto" in c && !u.man !== c.auto) { return u.man ? "Advance slides is still Manually" : "The slides still use their timings"; }
      return c.seen && !(st.did || {}).lo ? "You have not seen the show start again yet" : "";
    },
    // "printout": something was printed with the layout "is" (a key of PAPERS), "portrait" (true or false) and just the slides in "slides"
    printout: function (c, st) {
      var l = (st.did || {}).pj || [], notes = function (j) { return j.s.map(function (n) { return (st.slides[n - 1] || { ex: {} }).ex.no || ""; }).join("|"); }, why = function (j) {
        var more = c.slides && j.s.filter(function (n) { return c.slides.indexOf(n) < 0; }), less = c.slides && c.slides.filter(function (n) { return j.s.indexOf(n) < 0; });
        return j.l !== c.is ? "You printed " + PAPERS[j.l][0] + ", and not " + PAPERS[c.is][0] : "portrait" in c && (j.o === "p") !== c.portrait ? "It is printed in " + (j.o === "p" ? "Portrait" : "Landscape") : more && more.length ? (more.length > 1 ? "Slides " : "Slide ") + more.join(", ") + (more.length > 1 ? " are" : " is") + " on the paper too" :
          less && less.length ? (less.length > 1 ? "Slides " : "Slide ") + less.join(", ") + (less.length > 1 ? " are" : " is") + " not on the paper" : j.l === "notes" && j.n !== notes(j) ? "You changed the notes after you printed them. Print them again" : "";
      };
      if (!l.length) { return "Nothing is printed yet"; }
      if (l.some(function (j) { return !why(j); })) { return ""; }
      return why(l.filter(function (j) { return j.l === c.is; }).slice(-1)[0] || l[l.length - 1]);
    },
    // "saynotes": the notes of slide "slide" are exactly "is"
    saynotes: function (c, st) { return exactly((st.slides[c.slide - 1].ex.no || "").replace(/\s+/g, " ").trim(), c.is, "The notes of slide " + c.slide); },
    // "readable": one of the screenshots "of" on slide "slide" is at least "min" cm wide, not distorted, and all of it is on the slide
    readable: function (c, st, t) {
      return best(c, st, t, function (o) { return ppt().isStretched(o) ? "is distorted" : o.w < c.min - 0.05 ? "is only " + cm2(o.w) + " cm wide. That is too small to read" : o.x < -0.05 || o.y < -0.05 || o.x + o.w > SW + 0.05 || o.y + o.h > SH + 0.05 ? "goes off the slide" : ""; });
    },
    /* Section 6. "link": the words "words" (only these words), or one of the objects "of", on slide "slide" have a link. "to": s3, first, next ... (a list is fine), "file", "mail" and "subject" with the same letters, "tip": the ScreenTip, "gone": true: no link */
    link: function (c, st, t) {
      var s = st.slides[c.slide - 1], all = linksOf(st.slides).filter(function (x) { return x.i === c.slide - 1; }), its, x, o, bad, q = function (w) { return "\u201c" + w + "\u201d"; }, name = c.words ? q(c.words) : "It";
      if (c.words) {
        its = all.filter(function (y) { return !y.o && (y.t.indexOf(c.words) >= 0 || c.words.indexOf(y.t.trim()) >= 0); });
        if (c.gone) { return its.length ? name + " still has a link" : ""; }
        if (!its.length) { return Object.keys(s.text).some(function (b) { return s.text[b].indexOf(c.words) >= 0; }) ? all.length && !all[0].o ? "The link is on " + q(all[0].t.trim()) + ", and not on " + name : name + " has no link yet" : "The words " + name + " are not on slide " + c.slide + " any more"; }
        x = its.filter(function (y) { return y.t.trim() === c.words; })[0] || its[0];
        if (x.t.trim() !== c.words || its.length > 1) { return "The link is on " + q(its.map(function (y) { return y.t.trim(); }).join(" ")) + ". It should be only on " + name; }
      } else {
        its = t.find(s, c.of).map(function (k) { return s.pics[k]; });
        if (!its.length) { return "The object is not on slide " + c.slide + " yet"; }
        x = its.filter(function (p) { return p.ln; }).sort(function (a, b) { return (a.lt ? 1 : 0) - (b.lt ? 1 : 0); })[0];
        name = ppt().objName(x || its[0]);
        if (c.gone) { return x ? name + " still has a link" : ""; }
        if (!x) { return name + " has no link yet"; }
        if (x.lt) { return "Only the words in " + name + " have the link, not the shape itself"; }
      }
      o = readLink(x.ln);
      if (c.to && [].concat(c.to).indexOf(o.to) < 0) { return name + " goes to " + goal(x.ln); }
      if (c.file && o.file !== c.file) { return name + " goes to " + goal(x.ln); }
      if (c.mail && (bad = o.k !== "mail" ? name + " goes to " + goal(x.ln) : exactly(o.mail, c.mail, "The address"))) { return bad; }
      if ("subject" in c && (bad = exactly(o.subject, c.subject, "The subject"))) { return bad; }
      return "tip" in c ? exactly(o.tip, c.tip, "The ScreenTip") : "";
    },
    // "tested": every link of the presentation was clicked in the slide show, as it is now
    tested: function (c, st) {
      var did = (st.did || {}).lk || [], all = linksOf(st.slides), left = all.filter(function (x) { return did.indexOf(x.i + 1 + " " + x.ln) < 0; });
      return !all.length ? "There are no links yet" : left.length ? "On slide " + (left[0].i + 1) + ", the link " + (left[0].o ? "on " + ppt().objName(left[0].o) : "\u201c" + left[0].t.trim() + "\u201d") + " was not clicked in the slide show yet" : "";
    },
    /* Section 5. "media": one of the clips "of" on slide "slide" has the Start setting "start" ("seq", "auto" or "click"), "hide": Hide During Show is on or off, "side": it is on the "left" or the "right" half, and "corner": it is in the bottom right corner ("br") */
    media: function (c, st, t) {
      return best(c, st, t, function (o) {
        var sq = STARTS[o.st || ""];
        if (c.side && (o.x + o.w / 2 < SW / 2 ? "left" : "right") !== c.side) { return "is not on the " + c.side + " side of the slide"; }
        if (c.corner && (o.x + o.w / 2 < SW * 0.78 || o.y + o.h / 2 < SH * 0.72)) { return "is not in the bottom right corner yet"; }
        if (o.x < -0.05 || o.y < -0.05 || o.x + o.w > SW + 0.05 || o.y + o.h > SH + 0.05) { return "goes off the slide"; }
        if (c.start && (o.st || "seq") !== c.start) { return "has the Start setting " + sq; }
        return "hide" in c && !!o.hs !== c.hide ? o.hs ? "is still hidden during the show" : "still shows its icon in the show" : "";
      });
    },
    // "hidden": the slides in "slides" are hidden, and no others
    hidden: function (c, st) {
      var is = st.slides.map(function (s, i) { return s.ex.hd ? i + 1 : 0; }).filter(Boolean), more = is.filter(function (n) { return c.slides.indexOf(n) < 0; }), less = c.slides.filter(function (n) { return is.indexOf(n) < 0; });
      return more.length ? numbers(more) + (more.length > 1 ? " are" : " is") + " hidden, and should not be" : less.length ? st.slides.length < less[less.length - 1] ? "There is no slide " + less[less.length - 1] + " any more. Undo brings it back" : numbers(less) + (less.length > 1 ? " are" : " is") + " not hidden yet" : "";
    },
    // "moving": the things in "of" ([slide number, box or object]) have the animation "is" ("by": true, one point for each click), and nothing else in the presentation is animated. A clip does not count
    moving: function (c, st, t) {
      var P = ppt(), want = c.of.map(function (w) { return w[0] + " " + (typeof w[1] === "string" ? w[1] : t.find(st.slides[w[0] - 1], w[1]).join()); }), have = {}, wrong = "";
      st.slides.forEach(function (s, i) { P.movesOf(s).forEach(function (m) { if (m.an.k !== "play") { have[i + 1 + " " + (m.box || m.at.join())] = m.an; } }); });
      want.some(function (k, i) {
        var a = have[k], where = "On slide " + c.of[i][0] + ", ";
        wrong = !a ? where + "something has no animation yet" : c.is && [].concat(c.is).indexOf(a.k) < 0 ? where + "the animation is " + P.ANIMS[a.k][0] : c.by && !a.by ? where + "the bullets come all at once" : "";
        return !!wrong;
      });
      Object.keys(have).some(function (k) { if (!wrong && want.indexOf(k) < 0) { wrong = "On slide " + k.split(" ")[0] + ", " + (/title/.test(k) ? "the title moves too" : "something else moves too"); } return !!wrong; });
      return wrong;
    },
    /* Section 4. "plot": one of the charts on slide "slide" is of the kind "kind", has the grid "cells", the title "title", the axis titles "cat" and "val" (all with the same capital letters; "" is none) and the scale "min", "max", "unit".
       "labels": what the labels say ("v", "np", or "" for none), "place": out, in, ctr or fit, "legend": false, true, or b, r or t for its place, "pull": the name of the only sector that is out, from 5% to 30% ("": none),
       "side": the chart is on the "left" or the "right" half of the slide, "full": no word in the chart is cut off */
    plot: function (c, st, t) {
      return best(Object.assign({ of: { kind: "chart" } }, c), st, t, function (o) {
        var bad, A;
        if (c.kind && o.chart !== c.kind) { return "The chart is a " + CHARTS[o.chart] + " chart"; }
        if (c.cells && (bad = t.chart(o, st.slides[c.slide - 1], { cells: c.cells }))) { return "The chart " + bad; }
        if ("title" in c && (bad = exactly(ppt().chartTitle(o), c.title, "The chart title"))) { return bad; }
        if ("cat" in c && (bad = o.ct && o.vt && c.val && c.cat !== c.val && o.ct.toLowerCase() === c.val.toLowerCase() && o.vt.toLowerCase() === (c.cat || "").toLowerCase() ? "The two axis titles are on the wrong axes" : c.cat === "" ? o.ct ? "The category axis still has a title" : "" : exactly(o.ct, c.cat, "The title of the category axis"))) { return bad; }
        if ("val" in c && (bad = c.val === "" ? o.vt ? "The value axis still has a title" : "" : exactly(o.vt, c.val, "The title of the value axis"))) { return bad; }
        if ("labels" in c && saysOf(o) !== c.labels) { return !saysOf(o) ? "The chart has no data labels yet" : !c.labels ? "The chart still has data labels" : "The labels show " + told(saysOf(o)) + ", and the task asks for " + told(c.labels); }
        if (c.place && !saysOf(o)) { return "The chart has no data labels yet"; }
        if (c.place && placeOf(o) !== c.place) { return "The place of the labels is " + PLACES[placeOf(o)] + ", and it should be " + PLACES[c.place]; }
        if ("legend" in c && o.leg !== !!c.legend) { return o.leg ? "The chart still has a legend" : "The chart has no legend yet"; }
        if (typeof c.legend === "string" && (o.lg || "b") !== c.legend) { return "The place of the legend is " + LEGENDS[o.lg || "b"] + ", and it should be " + LEGENDS[c.legend]; }
        if ("pull" in c && (bad = badPull(o, c.pull))) { return bad; }
        if (c.side && (o.x + o.w / 2 < SW / 2 ? "left" : "right") !== c.side) { return "The chart is not on the " + c.side + " side of the slide"; }
        if (c.full && (bad = />([^<>]*\u2026)</.exec(ppt().chartInside(o)))) { return "A label is cut off: " + bad[1] + " Make the chart wider"; }
        if (!("min" in c || "max" in c || "unit" in c)) { return ""; }
        if (o.chart === "pie") { return "A pie chart has no axes"; }
        A = axisOf(o);
        return "min" in c && Math.abs(A.lo - c.min) > 1e-6 ? "The value axis starts at " + N(A.lo) : "max" in c && Math.abs(A.hi - c.max) > 1e-6 ? "The value axis ends at " + N(A.hi) : "unit" in c && Math.abs(A.step - c.unit) > 1e-6 ? "The value axis goes up in steps of " + N(A.step) : "";
      }).replace(/^is not on slide/, "The chart is not on slide");
    },
    /* Section 3. "exact": one of the objects "of" (see findObjs) has the size and the position "w", "h", "x", "y" (in cm, right to 0.05), the words "says", the "fill", the "line" (a list is fine) and the weight "wt" */
    exact: function (c, st, t) {
      return best(c, st, t, function (o) {
        var bad = "", P = ppt().PAINTS;
        if (c.says && t.strict(o.text || "") !== t.strict(c.says)) { return o.text ? "says " + t.shown(o.text) : "has no words yet"; }
        ["h", "w", "x", "y"].forEach(function (k) { if (!bad && k in c && Math.abs(o[k] - c[k]) > 0.0501) { bad = "is " + cm2(o[k]) + MEASURES[k].replace("cm wide", o.h || !isLine(o) ? "cm wide" : "cm long") + ". It should be " + c[k] + " cm"; } });
        if (bad) { return bad; }
        if ("fill" in c && [].concat(c.fill).indexOf(o.fill) < 0) { return o.fill ? "has the fill " + P[o.fill][0] : "has no fill"; }
        if ("line" in c && [].concat(c.line).indexOf(o.line) < 0) { return o.line ? "has the colour " + P[o.line][0] : "has no colour"; }
        if ("wt" in c && [].concat(c.wt).indexOf(o.wt) < 0) { return "has the weight " + o.wt + " pt"; }
        return c.straight && o.w && o.h ? "is not straight yet" : c.whole && o.pic && ppt().isStretched(o) ? "is still distorted" : "";
      });
    },
    /* "points": the tip of a callout, or the end of an arrow that has the arrowhead, is inside the part "part" ([left, top, right, bottom], from 0 to 1) of the object "to", or of the area "at" [x, y, w, h] in cm.
       "from": the other end of an arrow is near this object */
    points: function (c, st, t) {
      var s = st.slides[c.slide - 1], goal = c.to ? t.find(s, c.to).map(function (i) { return s.pics[i]; })[0] : null, a = c.at || goal && [goal.x, goal.y, goal.w, goal.h], q = c.part || [0, 0, 1, 1];
      if (!a) { return "Something is not on slide " + c.slide + " any more"; }
      var x0 = a[0] + a[2] * q[0] - 0.25, x1 = a[0] + a[2] * q[2] + 0.25, y0 = a[1] + a[3] * q[1] - 0.25, y1 = a[1] + a[3] * q[3] + 0.25, hit = function (p) { return p.x >= x0 && p.x <= x1 && p.y >= y0 && p.y <= y1; };
      return best(c, st, t, function (o) {
        if (isCall(o)) { return hit(tipOf(o)) ? "" : "does not point at the right place yet"; }
        var hd = headOf(o), e = endsOf(o), head = e[hd === "start" ? 0 : 1], tail = e[hd === "start" ? 1 : 0], near = c.from && t.find(s, c.from).map(function (i) { return s.pics[i]; })[0];
        if (!hd) { return "has no arrowhead"; }
        if (!hit(head)) { return hit(tail) ? "points the wrong way" : "does not end at the right place yet"; }
        return near && Math.max(near.x - tail.x, tail.x - near.x - near.w, near.y - tail.y, tail.y - near.y - near.h) > 1.5 ? "does not start next to its words" : "";
      });
    },
    /* "tidy": on slide "slide", or on every slide, no object covers words or another object, and nothing is off the slide. A line, an arrow and the tip of a callout may touch a picture or a shape */
    tidy: function (c, st, t) {
      var wrong = "";
      st.slides.some(function (s, i) {
        if (c.slide && c.slide !== i + 1) { return false; }
        var words = t.boxes(s).filter(function (b) { return s.text[b].trim(); }).map(function (b) { return { a: t.area(s, b), name: b === "title" ? "the title" : b === "subtitle" ? "the subtitle" : "the bullets" }; });
        s.pics.some(function (o, k) {
          var name = "On slide " + (i + 1) + ", " + ppt().objName(o), pts = isLine(o) ? along(o) : isCall(o) ? [tipOf(o)] : [], off = o.x < -0.05 || o.y < -0.05 || o.x + o.w > SW + 0.05 || o.y + o.h > SH + 0.05 || pts.some(function (p) { return p.x < -0.05 || p.y < -0.05 || p.x > SW + 0.05 || p.y > SH + 0.05; });
          if (off) { wrong = name + " goes off the slide"; return true; }
          var over = function (a) { return isLine(o) ? pts.some(function (p) { return inArea(p, a); }) : onTop(o, a) || pts.some(function (p) { return inArea(p, a); }); };
          words.some(function (w) { if (over(w.a)) { wrong = name + " covers " + w.name; } return !!wrong; });
          if (wrong) { return true; }
          s.pics.some(function (q, n) {
            if (n === k || q.grp && q.grp === o.grp || isLine(q)) { return false; }
            var hasWords = !!q.table || !!q.chart || !!(q.text || "").trim();
            if (isLine(o) ? hasWords && pts.some(function (p) { return inArea(p, q); }) : onTop(o, q) || isCall(o) && hasWords && inArea(tipOf(o), q)) { wrong = name + " and " + ppt().objName(q) + " are on top of each other"; }
            return !!wrong;
          });
          return !!wrong;
        });
        return !!wrong;
      });
      return wrong;
    },
    // "alttext": the object "of" has the alt text "is" (word for word, but capital letters and a full stop do not matter), or at least "min" words, or it is marked as decorative ("deco": true)
    alttext: function (c, st, t) {
      return best(c, st, t, function (o) {
        var a = o.alt || "", n = a.split(/\s+/).filter(Boolean).length, flat = function (x) { return t.strict(x).toLowerCase().replace(/\s+/g, " ").replace(/[.!]+$/, ""); };
        if (c.deco) { return o.deco ? "" : "is not marked as decorative"; }
        if (o.deco) { return "is marked as decorative"; }
        if (!n) { return "has no alt text"; }
        return c.is && flat(a) !== flat(c.is) ? "has the alt text " + t.shown(a) : c.min && n < c.min ? "has very short alt text" : "";
      });
    },
    /* "cells": the table on slide "slide". "is": every word, exactly (capital letters too). "shade": {"row 1": "paleyellow"} (or "column 2", "table"). "valign": the same with "t", "m" or "b". "w", "x", "y" as in "exact" */
    cells: function (c, st, t) {
      return best(Object.assign({ of: { kind: "table" } }, c), st, t, function (o) {
        var bad = "", wide = o.table[0].length;
        if (c.is && (o.table.length !== c.is.length || wide !== c.is[0].length)) { return "has " + wide + (wide === 1 ? " column" : " columns") + " and " + o.table.length + (o.table.length === 1 ? " row" : " rows"); }
        if (c.is) { o.table.some(function (row, r) { return row.some(function (x, k) { if (t.strict(x) !== t.strict(c.is[r][k])) { bad = "has " + (x.trim() ? t.shown(x) : "nothing") + " in row " + (r + 1) + ", column " + (k + 1); } return !!bad; }); }); }
        ["shade", "valign"].forEach(function (key) {
          Object.keys(c[key] || {}).forEach(function (where) {
            var m = where.split(" "), list = [];
            o.table.forEach(function (row, r) { row.forEach(function (x, k) { if (where === "table" || (m[0] === "row" ? r : k) === m[1] - 1) { list.push(key === "shade" ? o.sh ? o.sh[r][k] : "" : o.va && o.va[r][k] || "t"); } }); });
            if (!bad && list.some(function (v) { return v !== c[key][where]; })) { bad = key === "shade" ? "does not have " + (c.shade[where] ? "the shading " + ppt().PAINTS[c.shade[where]][0] : "no shading") + " in " + (where === "table" ? "every cell" : where) : "does not have the words " + { t: "at the top", m: "in the middle", b: "at the bottom" }[c.valign[where]] + " of the cells in " + (where === "table" ? "the table" : where); }
          });
        });
        return bad;
      });
    },
    room: function (c, st, t) {
      var ma = (/(?:^| )ma:(\S+)/.exec(st.slides[0].skin) || ["", ""])[1], wrong = "";
      st.slides.some(function (s, i) {
        var n = numberBox(ma), l = artOf(ma), w = Math.min(11.43, (s.ex.ft || "").length * 0.24);
        if (s.ex.nu) { l.push(Object.assign(n, { x: n.x + n.w - 1.2, w: 1.2 })); }   // the number is on the right of its box
        if (s.ex.ft) { l.push({ name: "footer", x: 16.935 - w / 2, y: 17.66, w: w, h: 1.01 }); }
        return l.some(function (a, k) {
          var box = t.boxes(s).filter(function (b) { return s.text[b].trim() && onTop(a, t.area(s, b)); })[0], other = l.slice(k + 1).concat(s.pics.map(function (p) { return { name: "object on the slide", x: p.x, y: p.y, w: p.w, h: p.h }; })).filter(function (q) { return onTop(a, q); })[0];
          wrong = a.x < -0.05 || a.y < -0.05 || a.x + a.w > 33.92 || a.y + a.h > 19.1 ? "The " + a.name + " goes over the edge of the slide" : box ? "On slide " + (i + 1) + ", the " + a.name + " and the words in the " + (box === "title" ? "title" : box === "subtitle" ? "subtitle" : "text") + " are in the same place" : other ? "On slide " + (i + 1) + ", the " + a.name + " and the " + other.name + " are in the same place" : "";
          return !!wrong;
        });
      });
      return wrong;
    },
    source: function (c, st, t) {
      var used = [], wrong = "";
      c.want.some(function (w) {
        var at = -1;
        st.slides.some(function (s, i) { if (used.indexOf(i) < 0 && t.strict(s.text.title || "") === t.strict(w[0])) { at = i; } return at >= 0; });
        if (at < 0) { wrong = "The title " + t.shown(w[0]) + " is missing or has changed"; return true; }
        used.push(at);
        var have = [], s = st.slides[at];
        Object.keys(s.text).forEach(function (b) { if (b !== "title") { have = have.concat(s.text[b].split(/[\n\v]/).filter(function (x) { return x.trim(); }).map(t.strict)); } });
        w[1].some(function (l) { var k = have.indexOf(t.strict(l)); if (k < 0) { wrong = "On slide " + (at + 1) + ", the line " + t.shown(l) + " is missing or has changed"; } else { have.splice(k, 1); } return k < 0; });
        if (!wrong && have.length) { wrong = "Slide " + (at + 1) + " has a line that should not be there: " + t.shown(have[0]); }
        return !!wrong;
      });
      return wrong;
    },
    master: function (c, st) {
      var want = readMaster(c.want), have = readMaster((/(?:^| )ma:(\S+)/.exec(st.slides[0].skin) || ["", ""])[1]), wrong = "";   // every slide has the same master
      if (want.bg && have.bg !== want.bg) { return "On the slide master, the background should be " + ppt().BACKS[want.bg][0]; }
      Object.keys(want).some(function (k) {
        if (OBJS[k]) {
          var is = k === "num" ? Object.assign({}, NUM_BOX, have.num) : have[k];
          if (!is) { wrong = "There is no " + OBJS[k][0].toLowerCase() + " on the slide master yet"; return true; }
          return OBJS[k][1].some(function (p) {
            if (!(p in want[k]) || (p === "c" || p === "n" || p === "wt" ? is[p] === want[k][p] : Math.abs(is[p] - want[k][p]) <= 5)) { return false; }
            wrong = "On the slide master, the " + OBJS[k][0].toLowerCase() + " should be " + objWord(p, want[k][p]) + (p === "n" ? "" : ". It is " + (is[p] ? objWord(p, is[p]) : "another colour"));
            return true;
          });
        }
        return k !== "bg" && Object.keys(want[k]).some(function (p) {
          var key = k.split("."), lay = key.length > 1 ? key[0] : "", other;
          if ((have[k] || {})[p] !== want[k][p]) { wrong = (lay ? "The " + LAY_NAMES[lay] + " layout" : "The slide master") + " still needs this: " + keyName(lay, key[key.length - 1]).toLowerCase() + ", " + wordFor(p, want[k][p]); return true; }
          other = lay ? [] : st.slides.map(function (s) { return s.lay; }).filter(function (l) { var x = have[l + "." + k]; return x && x[p] && x[p] !== want[k][p]; });
          if (other.length) { wrong = "The " + LAY_NAMES[other[0]] + " layout still has its own look (" + keyName(other[0], k).toLowerCase() + ": " + wordFor(p, have[other[0] + "." + k][p]) + ")"; }
          return !!wrong;
        });
      });
      return wrong;
    },
    follows: function (c, st) {
      var bad = st.slides.map(function (s, i) { return i + 1; }).filter(function (n) {
        var s = st.slides[n - 1];
        return (!c.slides || c.slides.indexOf(n) >= 0) && (/(^| )bg:/.test(s.skin) || Object.keys(s.fmt).some(function (b) { return s.fmt[b].some(function (x) { return otherLook(x[0]) || /al:|ls:|li:/.test(x[1]); }); }));
      });
      return bad.length > 1 ? "Slides " + bad.join(", ") + " have direct formatting" : bad.length ? "Slide " + bad[0] + " has direct formatting" : "";
    }
  };

  function showMasters() { document.querySelectorAll("[data-ppt-ma]").forEach(function (e) { e.className += masterClass(tidyMaster(e.getAttribute("data-ppt-ma"))); }); }
  if (typeof document !== "undefined") { document.addEventListener("DOMContentLoaded", showMasters); }   // this file is a "defer" script, so it runs before that

  var api = { SHAPES: SHAPES, TOOLS: TOOLS, HEADS: HEADS, TIP: TIP, isLine: isLine, isCall: isCall, tipOf: tipOf, endsOf: endsOf, headOf: headOf, lockOf: lockOf, keep: keep, extra: extra, fresh: fresh, span: span, outline: outline, inside: inside, said: said, cellStyle: cellStyle, movedCells: movedCells, inScope: inScope, setCells: setCells, pulled: pulled, flipped: flipped, dress: dress,
    CHARTS: CHARTS, CHART_PICS: CHART_PICS, isPlot: isPlot, keepChart: keepChart, axisOf: axisOf, plot: plot, axisWords: axisWords, chartWord: chartWord, chartTools: chartTools, isPie: isPie, pie: pie, legend: legend, dataFile: dataFile,
    MEDIA: MEDIA, CLIP_PICS: CLIP_PICS, isClip: isClip, waits: waits, clipFile: clipFile, clipClass: clipClass, player: player, clipTools: clipTools, slideStep: function (l) { return clipStep(l) || linkStep(l) || timeStep(l); },
    didStep: function (l) {   // a solution line about what the learner does with the finished slides -> what is new in st.did, or null
      return l === "[Test all the links]" ? function (slides) { return { lk: linksOf(slides).map(function (x) { return x.i + 1 + " " + x.ln; }) }; } : showStep(l);
    },
    PAPERS: PAPERS, stamp: stamp, keepTiming: keepTiming, timingWords: timingWords, timeTools: timeTools, setupBox: setupBox, autoShow: autoShow, printPane: printPane,
    keepDid: function (o, x) { if (Array.isArray(x.lk) && x.lk.length) { o.lk = x.lk.map(String).filter(function (l, i, a) { return a.indexOf(l) === i && goodLink(l.replace(/^\d+ /, "")); }).slice(-40); }
      if (x.su) { o.su = readSetup(x.su); }
      if (x.lo === true) { o.lo = true; }
      if (Array.isArray(x.pj)) { var l = x.pj.map(readJob).filter(Boolean).slice(-12); if (l.length) { o.pj = l; } }
    },
    linkAttr: linkAttr, linkedPic: linkedPic, lookLink: lookLink, onlyLinks: onlyLinks, relink: relink, linksOf: linksOf, linkBox: linkBox, linkShow: linkShow, AB_START: AB_START,
    shapeWord: shapeWord, tableWord: tableWord, symbolBox: symbolBox, formatPane: formatPane, SYMBOLS: SYMBOLS, charOf: charOf, masterStep: masterStep, tidyMaster: tidyMaster, readMaster: readMaster, changeMaster: changeMaster, masterLook: masterLook, masterClass: masterClass, masterBack: function (ma) { return readMaster(ma).bg; }, masterView: masterView, lookWords: lookWords, openOutline: openOutline, slidesOf: slidesOf, linesOf: linesOf, fileHtml: fileHtml, checks: CHECKS, isStep: function (l) { return /^\[Slides from Outline: .+, after slide \d+\]$|^\[Symbol . \([0-9A-F]{4}\), slide \d+\]$|^\[Data file [a-z0-9-]+\.csv: .+\]$|^\[Animation Painter: from slide \d+ to slide \d+\]$/.test(l); } };
  ROOT.PowerPointMore = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
