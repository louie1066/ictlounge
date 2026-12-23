/* CV Maker, part 3: the page (tools/cv-maker.html). Five steps: design, about you, experience, skills, preview and download.
   The boxes on the page hold the details; read() collects them, js/cv-draw.js draws them and js/cv-files.js makes the files.
   Nothing is uploaded or remembered. "Save my details" downloads a small file that "Open saved details" can read again.
   Registers the "cv" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.cv = start;
  var D = window.CvDraw, F = window.CvFiles, APP = "computelounge-cv";
  var TYPES = {
    pdf: ["PDF", "application/pdf", "PDF looks the same on every device. This is the safest choice for most jobs."],
    docx: ["Word file", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "You can edit this file in Word, Google Docs or LibreOffice. Lines may move a little, so check the pages before you send it."],
    txt: ["text file", "text/plain", "Words only, with no design or photo. Good for pasting into online forms."],
    png: ["picture", "image/png", "Very sharp. More than one page comes as a ZIP file with one picture for each page. Do not use a picture for job websites."],
    jpg: ["picture", "image/jpeg", "A smaller file than PNG. More than one page comes as a ZIP file with one picture for each page. Do not use a picture for job websites."]
  };
  // The repeating boxes in step 3: heading, button text, what each box is called, and the hint for the points.
  var LISTS = {
    jobs: { head: "Work experience", one: "Job", add: "Add a job", title: "Job title", org: "Employer", now: "I still work here", points: "What you did and achieved", hint: "One point per line. Start with a strong verb, and use numbers when you can.", eg: "Trained 12 new staff to use the till\nCut waiting times by 20%" },
    schools: { head: "Education", one: "Course", add: "Add a course", title: "Qualification or course", org: "School, college or university", now: "I am still studying this", points: "Grades or details", hint: "One point per line.", eg: "Maths (A), English (B), Computer Science (A)" },
    projects: { head: "Projects (optional)", one: "Project", add: "Add a project", title: "Project name", org: "Web address, class or team", now: "I am still working on this", points: "What you made and how", hint: "One point per line. Useful if you have not had many jobs.", eg: "" },
    volunteer: { head: "Volunteering (optional)", one: "Role", add: "Add a volunteer role", title: "Role", org: "Organisation", now: "I still do this", points: "What you did", hint: "One point per line.", eg: "" }
  };
  var TEXTS = ["name", "role", "email", "phone", "place", "profile", "skills", "languages", "certificates", "awards", "interests", "references"].concat(D.PERSONAL.map(function (p) { return p[0]; }));

  function make(tag, props, kids) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) { if (k in el && k !== "for") { el[k] = props[k]; } else { el.setAttribute(k, props[k]); } });
    (kids || []).forEach(function (c) { el.append(c); });
    return el;
  }

  function start(box, h) {
    var $ = function (s) { return box.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(box.querySelectorAll(s)); };
    var steps = $$("[data-step]"), tabs = $$("[data-go]"), now = 0, uid = 0, dirty = false, busy = false, result = null, photo = null, shots = null, latest = null, turn = 0;
    var note = $("[data-note]"), status = $("[data-status]"), done = $("[data-done]"), link = $("[data-download]"), progress = h.makeProgress(box);
    var calm = function () { return matchMedia("(prefers-reduced-motion: reduce)").matches; };

    // ---------- step 1: design ----------
    D.TEMPLATES.forEach(function (t, i) {
      $("[data-layouts]").append(make("label", { className: "cv-layout" }, [make("input", { type: "radio", name: "cv-layout", value: t.id, defaultChecked: !i }), make("div", { className: "cv-thumb" }),
        make("b", { textContent: t.name }), make("small", { textContent: t.text })].concat(t.simple ? [make("em", { textContent: "Easy to scan" })] : [])));
      $("[data-q-layout]").append(make("option", { value: t.id, textContent: t.name }));
    });
    D.COLOURS.forEach(function (c, i) {
      var dot = make("span", { title: c[0] });
      $("[data-colours]").append(make("label", {}, [make("input", { type: "radio", name: "cv-colour", value: i, defaultChecked: !i, "aria-label": c[0] }), dot]));
    });
    function picked(name) { return $('input[name="' + name + '"]:checked').value; }
    function pickIt(name, value) { var el = $$('input[name="' + name + '"]').filter(function (e) { return e.value === String(value); })[0]; if (el) { el.checked = true; } }
    function hex() { return D.COLOURS[picked("cv-colour")][picked("cv-shade")]; }   // the chosen colour in the chosen shade
    function paintDots() { $$("[data-colours] span").forEach(function (dot, i) { dot.style.background = D.COLOURS[i][picked("cv-shade")]; }); }
    function pickHex(value) {   // from a saved file: find which colour and shade it is
      D.COLOURS.forEach(function (c, i) { var k = c.indexOf(value, 1); if (k > 0) { pickIt("cv-colour", i); pickIt("cv-shade", k); } });
    }
    function design() {
      return { template: picked("cv-layout"), pages: Number(picked("cv-pages")), icons: picked("cv-icons") === "yes", colour: hex(), first: picked("cv-first"), font: $("[data-font]").value };
    }
    function drawLayouts() {   // the small pictures are real pages, drawn as SVG with the chosen colour, font and icons
      var o = design(), my = ++turn; paintDots();
      D.loadFont(o.font).then(function () {
        if (my !== turn) { return; }
        $$(".cv-thumb").forEach(function (el, i) {
          el.innerHTML = D.toSvg(D.fit(D.SAMPLE, Object.assign({}, o, { template: D.TEMPLATES[i].id, pages: 1, photo: D.FACES })).pages[0], o.font);
        });
      }).catch(function () { note.textContent = "The fonts could not be loaded. Check your internet connection and reload the page."; });
    }

    // ---------- step 1: magnifying glass (desktop, with a mouse) ----------
    // Moving the mouse over a layout shows a round lens with the page about four times bigger. The pictures are SVG, so they stay sharp.
    // The button on each card opens the whole page large: "Full screen" on phones and tablets, a small magnifier on desktop.
    var desk = window.matchMedia("(min-width: 1024px) and (hover: hover) and (pointer: fine)"), ZOOM = 800, holder = $("[data-layouts]");   // ZOOM: page width inside the lens
    var lens = make("div", { className: "cv-lens", hidden: true, "aria-hidden": "true" }), big = null; holder.append(lens);
    $$(".cv-layout").forEach(function (card, i) {
      var t = D.TEMPLATES[i], thumb = card.querySelector(".cv-thumb"), look = make("button", { type: "button", className: "cv-look", "aria-label": "Full screen view of the " + t.name + " layout", title: "See it larger" });
      look.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M10.5 7.8v5.4M7.8 10.5h5.4"/></svg><span>Full screen</span>';
      card.append(look);
      look.addEventListener("click", function (e) { e.preventDefault(); lens.hidden = true; showBig(i); });
      thumb.addEventListener("pointerenter", function (e) {
        var pic = thumb.querySelector("svg"); if (!desk.matches || e.pointerType !== "mouse" || !pic) { return; }
        lens.textContent = ""; lens.append(pic.cloneNode(true)); lens.hidden = false; moveLens(e);
      });
      thumb.addEventListener("pointermove", moveLens);
      thumb.addEventListener("pointerleave", function () { lens.hidden = true; });
      function moveLens(e) {
        if (lens.hidden) { return; }
        var pic = thumb.querySelector("svg").getBoundingClientRect(), box2 = holder.getBoundingClientRect(), r = lens.offsetWidth / 2, k = ZOOM / pic.width;
        lens.style.transform = "translate(" + (e.clientX - box2.left - r) + "px," + (e.clientY - box2.top - r) + "px)";
        lens.firstChild.style.transform = "translate(" + (r - 3 - (e.clientX - pic.left) * k) + "px," + (r - 3 - (e.clientY - pic.top) * k) + "px)";   // 3: the lens border
      }
    });
    function showBig(i) {
      var t = D.TEMPLATES[i];
      if (!big) {
        big = make("dialog", { className: "cv-big", "aria-labelledby": "cv-big-name" });
        big.append(make("div", { className: "cv-big-bar" }, [make("h2", { id: "cv-big-name" }), make("button", { type: "button", className: "quiz-button", textContent: "Use this layout" }), make("button", { type: "button", className: "quiz-button pdf-secondary", textContent: "Close" })]), make("div", { className: "cv-big-page", tabIndex: 0 }));
        document.body.append(big);
        big.addEventListener("click", function (e) { if (e.target === big) { big.close(); } });
        big.querySelectorAll("button")[1].addEventListener("click", function () { big.close(); });
      }
      big.querySelector("h2").textContent = t.name;
      big.querySelector("button").onclick = function () { pickIt("cv-layout", t.id); forget(); big.close(); };
      var page = big.querySelector(".cv-big-page"), pic = $$(".cv-thumb")[i].querySelector("svg").cloneNode(true);
      pic.removeAttribute("aria-hidden"); pic.setAttribute("role", "img"); pic.setAttribute("aria-label", "Example CV in the " + t.name + " layout: " + t.text);
      page.textContent = ""; page.append(pic); big.showModal(); page.scrollTop = 0;
    }

    // ---------- step 2: links and photo ----------
    function addLink(kind, url) {
      var n = ++uid, list = $("[data-links]");
      var sel = make("select", { className: "pdf-text", "aria-label": "Type of link" }, Object.keys(D.LINKS).map(function (k) { return make("option", { value: k, textContent: k }); }));
      sel.value = D.LINKS[kind] ? kind : "Other";
      var text = make("input", { type: "text", id: "cv-link-" + n, className: "pdf-text", maxLength: 200, value: url || "", placeholder: "Web address", "aria-label": "Web address", inputMode: "url", autocapitalize: "off", spellcheck: false });
      var off = make("button", { type: "button", className: "pdf-small", textContent: "Remove", "aria-label": "Remove this link" });
      var row = make("div", { className: "cv-link" }, [sel, text, off]);
      off.addEventListener("click", function () { row.remove(); changed(); linkButton(); $("[data-add-link]").focus(); });
      list.append(row); linkButton(); return text;
    }
    function linkButton() { $("[data-add-link]").disabled = $("[data-links]").children.length >= 6; }
    $("[data-add-link]").addEventListener("click", function () { addLink("Website", "").focus(); });

    var crop = $("[data-crop]"), zoom = $("[data-zoom]"), px = $("[data-px]"), py = $("[data-py]"), photoSay = $("[data-photo-status]");
    function showPhoto() {
      $("[data-photo]").hidden = !photo; $("[data-drop]").hidden = !!photo; shots = null;
      if (photo) { drawCrop(crop); }
    }
    function drawCrop(cv) {
      var im = photo.img, side = Math.min(im.naturalWidth, im.naturalHeight) / photo.zoom, g = cv.getContext("2d");
      g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height);
      g.drawImage(im, (im.naturalWidth - side) * photo.x, (im.naturalHeight - side) * photo.y, side, side, 0, 0, cv.width, cv.height);
    }
    function photoShapes() {   // the cropped photo, square and round, for the layouts
      if (!photo) { return null; }
      if (!shots) {
        var sq = make("canvas", { width: 480, height: 480 }), ro = make("canvas", { width: 480, height: 480 }), g = ro.getContext("2d");
        drawCrop(sq); g.beginPath(); g.arc(240, 240, 239, 0, 7); g.clip(); g.drawImage(sq, 0, 0);
        shots = { square: sq.toDataURL("image/jpeg", 0.92), circle: ro.toDataURL("image/png") };
      }
      return shots;
    }
    async function setPhoto(src, z, x, y) {
      var img = await D.loadImage(src), most = Math.max(img.naturalWidth, img.naturalHeight), k = Math.min(1, 1200 / most);
      if (!most) { throw new Error("empty"); }
      var cv = make("canvas", { width: Math.max(1, Math.round(img.naturalWidth * k)), height: Math.max(1, Math.round(img.naturalHeight * k)) }), g = cv.getContext("2d");
      g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(img, 0, 0, cv.width, cv.height);
      var small = cv.toDataURL("image/jpeg", 0.92);
      photo = { img: await D.loadImage(small), src: small, zoom: z, x: x, y: y }; zoom.value = z; px.value = x; py.value = y; showPhoto();
    }
    async function openPhoto(file) {
      if (!file) { return; }
      var url = URL.createObjectURL(file); photoSay.textContent = "";
      try { await setPhoto(url, 1, 0.5, 0.3); changed(); zoom.focus({ preventScroll: true }); }
      catch (e) { photoSay.textContent = "This photo could not be opened. Try a JPG or PNG picture."; }
      URL.revokeObjectURL(url); $("[data-input]").value = "";
    }
    [zoom, px, py].forEach(function (el) { el.addEventListener("input", function () { photo.zoom = Number(zoom.value); photo.x = Number(px.value); photo.y = Number(py.value); showPhoto(); }); });
    var drag = null;
    crop.addEventListener("pointerdown", function (e) { drag = [e.clientX, e.clientY, photo.x, photo.y]; crop.setPointerCapture(e.pointerId); });
    crop.addEventListener("pointermove", function (e) {
      if (!drag) { return; }
      var im = photo.img, side = Math.min(im.naturalWidth, im.naturalHeight) / photo.zoom, k = side / crop.clientWidth, keep = function (v) { return Math.max(0, Math.min(1, v)); };
      if (im.naturalWidth > side) { photo.x = keep(drag[2] - (e.clientX - drag[0]) * k / (im.naturalWidth - side)); }
      if (im.naturalHeight > side) { photo.y = keep(drag[3] - (e.clientY - drag[1]) * k / (im.naturalHeight - side)); }
      px.value = photo.x; py.value = photo.y; showPhoto(); changed();
    });
    ["pointerup", "pointercancel"].forEach(function (t) { crop.addEventListener(t, function () { drag = null; }); });
    var drop = $("[data-drop]");
    $("[data-pick]").addEventListener("click", function () { $("[data-input]").click(); });
    $("[data-input]").addEventListener("change", function () { openPhoto(this.files[0]); });
    ["dragenter", "dragover"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.add("is-over"); }); });
    ["dragleave", "drop"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.remove("is-over"); }); });
    drop.addEventListener("drop", function (e) { openPhoto(e.dataTransfer.files[0]); });
    $("[data-photo-off]").addEventListener("click", function () { photo = null; showPhoto(); changed(); $("[data-pick]").focus(); });

    function countWords() {
      var n = (($("#cv-profile").value.match(/\S+/g)) || []).length;
      $("[data-words]").textContent = h.plural(n, "word") + (n > 100 ? ". Try to keep it under 100." : ". About 40 to 80 words works well.");
    }

    // ---------- step 3: jobs, courses, projects, volunteering ----------
    Object.keys(LISTS).forEach(function (key) {
      var L = LISTS[key], wrap = $('[data-list="' + key + '"]'), add = make("button", { type: "button", className: "pdf-small", textContent: L.add });
      wrap.append(make("h3", { textContent: L.head }), make("div", { className: "cv-entries" }), add);
      add.addEventListener("click", function () { addEntry(key, {}).querySelector("input").focus(); });
    });
    function addEntry(key, e) {
      var L = LISTS[key], n = ++uid, holder = $('[data-list="' + key + '"] .cv-entries');
      function field(name, label, more) {
        var id = "cv-e" + n + "-" + name;
        return make("div", {}, [make("label", { for: id, textContent: label }), make("input", Object.assign({ type: "text", id: id, className: "pdf-text", maxLength: 120, value: e[name] || "", "data-e": name }, more))]);
      }
      var nowBox = make("input", { type: "checkbox", checked: !!e.now, "data-e": "now" }), to = field("to", "To", { maxLength: 30, placeholder: "Aug 2026" });
      var pid = "cv-e" + n + "-points", points = make("textarea", { id: pid, className: "pdf-text cv-area", rows: 4, maxLength: 2500, value: e.points || "", placeholder: L.eg, "data-e": "points", "aria-describedby": pid + "-help" });
      var up = make("button", { type: "button", className: "pdf-small", textContent: "Move up" }), down = make("button", { type: "button", className: "pdf-small", textContent: "Move down" }), off = make("button", { type: "button", className: "pdf-small", textContent: "Remove" });
      var set = make("fieldset", { className: "cv-entry" }, [make("legend", {}), make("div", { className: "cv-fields" }, [
        field("title", L.title), field("org", L.org), field("place", "Town or city"), make("div", {}, [make("label", { className: "cv-now" }, [nowBox, L.now])]),
        field("from", "From", { maxLength: 30, placeholder: "Sep 2024" }), to,
        make("div", { className: "cv-wide" }, [make("label", { for: pid, textContent: L.points }), points, make("p", { className: "cv-help", id: pid + "-help", textContent: L.hint })])
      ]), make("div", { className: "cv-entry-buttons" }, [up, down, off])]);
      function toNow() { to.querySelector("input").disabled = nowBox.checked; }
      nowBox.addEventListener("change", toNow); toNow();
      up.addEventListener("click", function () { if (set.previousElementSibling) { set.previousElementSibling.before(set); number(key); changed(); (up.disabled ? down : up).focus(); } });
      down.addEventListener("click", function () { if (set.nextElementSibling) { set.nextElementSibling.after(set); number(key); changed(); (down.disabled ? up : down).focus(); } });
      off.addEventListener("click", async function () {
        var full = Array.prototype.some.call(set.querySelectorAll("input[type=text], textarea"), function (i) { return i.value.trim(); });
        if (full && !(await window.siteConfirm({ title: "Remove this " + L.one.toLowerCase() + "?", message: "What you typed in these boxes will be lost.", confirmText: "Yes, remove it" }))) { return; }
        set.remove(); number(key); changed(); $('[data-list="' + key + '"] > button').focus();
      });
      holder.append(set); number(key); return set;
    }
    function number(key) {
      var all = $$('[data-list="' + key + '"] .cv-entry');
      all.forEach(function (s, i) {
        s.querySelector("legend").textContent = LISTS[key].one + " " + (i + 1); var b = s.querySelectorAll(".cv-entry-buttons button");
        b[0].disabled = !i; b[1].disabled = i === all.length - 1; b[0].hidden = b[1].hidden = all.length < 2;
      });
      $('[data-list="' + key + '"] > button').disabled = all.length >= 15;
    }

    // ---------- reading and filling the boxes ----------
    function read() {
      var d = {};
      TEXTS.forEach(function (k) { d[k] = $('[data-f="' + k + '"]').value; });
      d.links = $$(".cv-link").map(function (r) { return { kind: r.querySelector("select").value, url: r.querySelector("input").value }; });
      Object.keys(LISTS).forEach(function (key) {
        d[key] = $$('[data-list="' + key + '"] .cv-entry').map(function (s) {
          var e = {}; s.querySelectorAll("[data-e]").forEach(function (i) { e[i.getAttribute("data-e")] = i.type === "checkbox" ? i.checked : i.value; }); return e;
        });
      });
      return d;
    }
    function text(v) { return typeof v === "string" ? v.slice(0, 5000) : ""; }
    function fill(d) {   // d can come from a file, so only plain text is taken from it
      TEXTS.forEach(function (k) { $('[data-f="' + k + '"]').value = text(d[k]); });
      $("[data-links]").textContent = "";
      (Array.isArray(d.links) ? d.links : []).slice(0, 6).forEach(function (l) { if (l) { addLink(text(l.kind), text(l.url)); } });
      linkButton();
      Object.keys(LISTS).forEach(function (key) {
        $('[data-list="' + key + '"] .cv-entries').textContent = "";
        (Array.isArray(d[key]) ? d[key] : []).slice(0, 15).forEach(function (e) { if (e) { addEntry(key, { title: text(e.title), org: text(e.org), place: text(e.place), from: text(e.from), to: text(e.to), now: e.now === true, points: text(e.points) }); } });
        number(key);
      });
      $("[data-personal]").open = D.PERSONAL.some(function (p) { return text(d[p[0]]); });   // open the optional boxes if any are filled in
      countWords();
    }
    var EMPTY = { links: [{ kind: "LinkedIn", url: "" }], jobs: [{}], schools: [{}] };
    function hasWork() {
      var d = read();
      return !!photo || TEXTS.some(function (k) { return d[k].trim(); }) || d.links.some(function (l) { return l.url.trim(); }) || Object.keys(LISTS).some(function (k) { return d[k].some(function (e) { return (e.title + e.org + e.place + e.from + e.to + e.points).trim(); }); });
    }
    function forget() { if (result) { URL.revokeObjectURL(result.url); result = null; } done.hidden = true; status.textContent = ""; }
    function changed() { dirty = true; forget(); note.textContent = ""; }
    function sure(title) { return hasWork() ? window.siteConfirm({ title: title, message: "The details you have typed will be replaced. Press Save my details first if you want to keep them.", confirmText: "Yes, continue" }) : Promise.resolve(true); }
    function refresh() { drawLayouts(); if (now === 4) { preview(); } }

    $("[data-example]").addEventListener("click", async function () {
      if (!(await sure("Fill in an example?"))) { return; }
      photo = null; showPhoto(); fill(D.SAMPLE); forget(); dirty = false; note.textContent = "The example is filled in. Maya is not a real person. Change the words to your own."; if (now === 4) { preview(); }
    });
    $("[data-clear]").addEventListener("click", async function () {
      if (hasWork() && !(await window.siteConfirm({ title: "Clear everything?", message: "All your details and your photo will be removed from this page.", confirmText: "Yes, clear everything" }))) { return; }
      photo = null; showPhoto(); fill(EMPTY); forget(); dirty = false; note.textContent = "Everything is cleared."; if (now === 4) { preview(); }
    });
    function fileName() { return D.clean(read().name).replace(/[\\\/:*?"<>|]+/g, " ").replace(/\s+/g, " ").trim().slice(0, 60).replace(/[. ]+$/, ""); }
    $("[data-save]").addEventListener("click", function () {
      var data = { app: APP, version: 1, details: read(), design: design(), photo: photo ? { src: photo.src, zoom: photo.zoom, x: photo.x, y: photo.y } : null };
      var url = URL.createObjectURL(new Blob([JSON.stringify(data)], { type: "application/json" })), a = make("a", { href: url, download: (fileName() || "My") + " CV details.json" });
      document.body.append(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(url); }, 10000);
      dirty = false; note.textContent = "Saved to your Downloads folder. Use Open saved details to carry on later.";
    });
    $("[data-open]").addEventListener("click", function () { $("[data-open-input]").click(); });
    $("[data-open-input]").addEventListener("change", async function () {
      var file = this.files[0], data; if (!file) { return; }
      try { data = JSON.parse(await file.text()); } catch (e) { data = null; }
      this.value = "";
      if (!data || data.app !== APP || !data.details) { note.textContent = "This is not a CV Maker file. Choose the file that Save my details made. Its name ends in CV details.json."; return; }
      if (!(await sure("Open these details?"))) { return; }
      var o = data.design || {}, p = data.photo; photo = null; showPhoto(); fill(data.details);
      pickIt("cv-layout", o.template); pickIt("cv-pages", o.pages); pickIt("cv-icons", o.icons === false ? "no" : "yes"); pickHex(o.colour); pickIt("cv-first", o.first);
      if (D.FONTS[o.font]) { $("[data-font]").value = o.font; }
      var num = function (v, lo, hi, std) { return typeof v === "number" && v >= lo && v <= hi ? v : std; };
      if (p && /^data:image\/(jpeg|png);base64,/.test(p.src)) { try { await setPhoto(p.src, num(p.zoom, 1, 4, 1), num(p.x, 0, 1, 0.5), num(p.y, 0, 1, 0.3)); } catch (e) { /* the rest is still useful */ } }
      forget(); dirty = false; note.textContent = "Your details are open."; refresh();
    });

    // ---------- step 5: preview and download ----------
    async function preview() {
      var o = design(), d = read(), my = ++turn, say = $("[data-fit]");
      $("[data-q-layout]").value = o.template; $("[data-q-pages]").value = o.pages; o.photo = photoShapes();
      try { await D.loadFont(o.font); } catch (e) { say.textContent = "The fonts could not be loaded. Check your internet connection and reload the page."; return; }
      if (my !== turn) { return; }
      var r = D.fit(d, o), n = r.pages.length; latest = { res: r, d: d, o: o };
      $("[data-preview]").innerHTML = r.pages.map(function (p, i) { return D.toSvg(p, o.font, "CV preview, page " + (i + 1) + " of " + n); }).join("");
      say.textContent = !r.fits ? "Your CV needs " + h.plural(n, "page") + ", but you chose " + o.pages + ". Shorten your points" + (o.pages < 3 ? ", or choose more pages." : ".")
        : n < o.pages ? "Your CV fits on " + h.plural(n, "page") + ", so you do not need " + (o.pages - n > 1 ? "the other pages." : "page " + o.pages + ".")
          : r.info.scale < 1 ? "Your CV fits on " + h.plural(n, "page") + ". The text is a little smaller to make it fit."
            : n > 1 && r.full < 0.3 ? "Page " + n + " is nearly empty. Add more details" + (D.fit(d, Object.assign({}, o, { pages: n - 1 })).fits ? ", or choose " + h.plural(n - 1, "page") + "." : ", or shorten your points to fit " + h.plural(n - 1, "page") + ".") : "Your CV fits on " + h.plural(n, "page") + ".";
      var tips = [];
      if (!D.clean(d.name)) { tips.push("Add your name (step 2)."); }
      if (!D.clean(d.email) && !D.clean(d.phone)) { tips.push("Add an email address or phone number, so employers can contact you (step 2)."); }
      else if (D.clean(d.email) && !/^\S+@\S+\.\S+$/.test(D.clean(d.email))) { tips.push("Check your email address. It does not look complete (step 2)."); }
      if (!D.clean(d.profile)) { tips.push("Add a short profile (step 2)."); }
      if (!D.clean(d.skills)) { tips.push("Add some skills (step 4)."); }
      $("[data-checks]").textContent = ""; tips.forEach(function (t) { $("[data-checks]").append(make("li", { textContent: t })); });
    }

    async function build() {
      if (busy) { return; }
      forget(); await preview(); if (!latest) { return; }
      busy = true; $("[data-make-row]").hidden = true; box.classList.add("is-busy");
      var kind = $("[data-format]").value, r = latest.res, d = latest.d, o = latest.o, began = Date.now(), bytes, ext = kind, mime = TYPES[kind][1];
      var tick = function (f, words) { progress.set(f * 0.95, words); };
      progress.show("cv", "Starting");
      try {
        if (kind === "pdf") { tick(0.1, "Getting the fonts ready"); bytes = await F.pdf(r, d, o, tick); }
        else if (kind === "docx") { tick(0.3, "Writing the Word file"); await h.wait(30); bytes = F.docx(r, d, o, h); }
        else if (kind === "txt") { tick(0.5, "Writing the text"); bytes = F.txt(d, o); }
        else {
          var files = [], base = fileName() || "My";
          for (var i = 0; i < r.pages.length; i++) {
            tick(0.1 + 0.8 * i / r.pages.length, "Drawing page " + (i + 1));
            var cv = await D.toCanvas(r.pages[i], o.font, 2480 / D.W), blob = await new Promise(function (ok) { cv.toBlob(ok, mime, 0.93); });
            if (!blob) { throw new Error("canvas"); }
            files.push({ name: base + " CV page " + (i + 1) + "." + kind, bytes: new Uint8Array(await blob.arrayBuffer()) }); cv.width = cv.height = 0;
          }
          if (files.length > 1) { bytes = h.makeZip(files); ext = "zip"; mime = "application/zip"; } else { bytes = files[0].bytes; }
        }
        await progress.finish(began + 1700);   // let the picture play one full turn (about 3.4 s), as the E-book Converter does
        var name = (fileName() ? fileName() + " " : "My ") + "CV." + ext, file = new Blob([bytes], { type: mime });
        result = { url: URL.createObjectURL(file) };
        link.href = result.url; link.download = name; link.textContent = "Download " + (ext === "zip" ? "pictures (ZIP)" : TYPES[kind][0]);
        $("[data-made]").textContent = name + " (" + h.formatSize(file.size) + ")" + (kind === "pdf" && await F.hasPictures(r, o.font) ? ". Some words use an alphabet that is saved as pictures in a PDF. Choose Word to keep them as text." : "");
        done.hidden = false; status.textContent = "Finished.";
      } catch (err) {
        if (window.console) { console.error(err); }
        status.textContent = "This file could not be made. Try again, or choose a different file type.";
      }
      progress.hide(); $("[data-make-row]").hidden = false; busy = false;
      if (!done.hidden) { done.scrollIntoView({ block: "nearest", behavior: calm() ? "auto" : "smooth" }); }
    }

    function go(n, quiet) {
      if (busy) { return; }
      now = n;
      steps.forEach(function (s, i) { s.hidden = i !== n; });
      tabs.forEach(function (t, i) { if (i === n) { t.setAttribute("aria-current", "step"); } else { t.removeAttribute("aria-current"); } });
      $("[data-back]").hidden = !n; $("[data-next]").hidden = n === 4; $("[data-next]").textContent = n === 3 ? "Preview my CV" : "Next";
      if (n === 4) { preview(); } else if (!n) { drawLayouts(); }
      if (!quiet) { steps[n].querySelector("h2").focus({ preventScroll: true }); box.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); }
    }
    tabs.forEach(function (t, i) { t.addEventListener("click", function () { go(i); }); });
    $("[data-back]").addEventListener("click", function () { go(now - 1); });
    $("[data-next]").addEventListener("click", function () { go(now + 1); });

    steps[0].addEventListener("change", function () { forget(); drawLayouts(); });
    [1, 2, 3].forEach(function (i) { steps[i].addEventListener("input", changed); });
    $("#cv-profile").addEventListener("input", countWords);
    $("[data-q-layout]").addEventListener("change", function () { pickIt("cv-layout", this.value); forget(); preview(); });
    $("[data-q-pages]").addEventListener("change", function () { pickIt("cv-pages", this.value); forget(); preview(); });
    function formatHelp() { $("[data-format-help]").textContent = TYPES[$("[data-format]").value][2]; }
    $("[data-format]").addEventListener("change", function () { forget(); formatHelp(); });
    $("[data-make]").addEventListener("click", build);
    link.addEventListener("click", function () { dirty = false; });
    window.addEventListener("beforeunload", function (e) { if (dirty && hasWork()) { e.preventDefault(); e.returnValue = ""; } });

    fill(EMPTY); formatHelp(); go(0, true);
  }
})();
