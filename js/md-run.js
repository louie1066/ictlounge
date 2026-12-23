/* Markdown Basic course (markdown-course/ pages): reading Markdown. Used by js/html-course.js (the editor, data-course="markdown-course")
   and js/py-course.js (colours). Needs js/vendor/markdown-it first. Exported as window.MdRun.

   Parts of this file:
   1. Converter: Markdown to HTML with markdown-it, plus GitHub's extras (tables, crossed-out text, task lists, footnotes, alert boxes,
      jump links to headings). HTML typed in the Markdown is kept; the preview's sandbox is what stops scripts (js/html-course.js).
   2. "Check your Markdown": Markdown never shows an error, so this finds marks that did not work and explains each one with its line.
      It reads markdown-it's own result: a mark is only reported when it is still there as plain text.
   3. Colours for the code box and examples, with an option to show every space as a dot
   4. Marking for Submit: code_has / code_lacks read the text as typed; has, count and attr read the finished page; valid = no mistakes */
(function (G) {
  "use strict";
  if (!G.markdownit) { return; }

  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function code(text) { return "<code>" + esc(text) + "</code>"; }
  function short(text, n) { text = String(text).trim(); return text.length > (n || 28) ? text.slice(0, n || 28).trim() + "…" : text; }

  /* ---------- 1. Converter ---------- */

  var ALERTS = { note: "Note", tip: "Tip", important: "Important", warning: "Warning", caution: "Caution" };

  // > [!NOTE] on its own line starts an alert box, as on GitHub
  function alertBoxes(state) {
    var t = state.tokens;
    for (var i = 0; i + 2 < t.length; i++) {
      if (t[i].type !== "blockquote_open" || t[i + 1].type !== "paragraph_open" || t[i + 2].type !== "inline") { continue; }
      var m = /^\[!(note|tip|important|warning|caution)\][ \t]*(\n|$)/i.exec(t[i + 2].content);
      if (!m) { continue; }
      var kind = m[1].toLowerCase(), depth = 0, j = i;
      for (; j < t.length; j++) {
        if (t[j].type === "blockquote_open") { depth++; }
        if (t[j].type === "blockquote_close" && --depth === 0) { break; }
      }
      t[i].tag = "div";
      t[i].attrSet("class", "md-alert md-alert-" + kind);
      if (t[j]) { t[j].tag = "div"; }
      t[i + 2].content = t[i + 2].content.slice(m[0].length);
      if (t[i + 2].map) { t[i + 2].map = [t[i + 2].map[0] + 1, t[i + 2].map[1]]; }
      var title = new state.Token("html_block", "", 0);
      title.content = "<p class=\"md-alert-title\">" + ALERTS[kind] + "</p>\n";
      if (t[i + 2].content) { t.splice(i + 1, 0, title); } else { t.splice(i + 1, 3, title); }   // the marker's own paragraph is dropped when it holds nothing else
    }
  }

  // GitHub's ids for headings: "My hobbies" is #my-hobbies. Only added when the text has a jump link, so "See the HTML" stays simple.
  function headingIds(state) {
    if (!/\]\(#|^\s*\[[^\]]+\]:\s*#/m.test(state.src)) { return; }
    var used = {};
    state.tokens.forEach(function (tok, i) {
      if (tok.type !== "heading_open") { return; }
      var words = (state.tokens[i + 1].children || []).map(function (c) { return /^(text|text_special|code_inline)$/.test(c.type) ? c.content : ""; }).join("");
      var id = slug(words), n = used[id];
      used[id] = (n || 0) + 1;
      tok.attrSet("id", n ? id + "-" + n : id);
    });
  }

  function make() {
    var md = G.markdownit({ html: true, linkify: true });
    // Web addresses become links by themselves when they start with http, https or www. A name such as notes.md does not.
    md.linkify.set({ fuzzyLink: false });
    md.linkify.add("www.", {
      validate: function (text, pos) {
        var m = /^[a-z0-9-]+(\.[a-z0-9-]+)+(\/[^\s<]*[^\s<.,:;!?)"'])?/i.exec(text.slice(pos));
        return m ? m[0].length : 0;
      },
      normalize: function (match) { match.url = "http://" + match.url; }
    });
    if (G.markdownitFootnote) { md.use(G.markdownitFootnote); }
    if (G.markdownitTaskLists) { md.use(G.markdownitTaskLists); }
    md.core.ruler.after("block", "alert_boxes", alertBoxes);
    md.core.ruler.push("heading_ids", headingIds);
    return md;
  }
  var writer = make(), reader = make();
  reader.core.ruler.disable("text_join");   // keeps \* apart from a * that did not work

  function toHtml(src) { return writer.render(String(src)); }

  // The finished page for the preview: the HTML with a plain, readable style (close to how GitHub shows Markdown)
  var STYLE = "body{margin:14px;font:16px/1.5 Arial,Helvetica,sans-serif;color:#1e293b;background:#fff;overflow-wrap:break-word}" +
    "body>:first-child{margin-top:0}h1,h2,h3,h4,h5,h6{line-height:1.25;margin:1.1em 0 .5em}h1{font-size:2em}h2{font-size:1.5em}h3{font-size:1.25em}" +
    "h4{font-size:1em}h5{font-size:.875em}h6{font-size:.85em;color:#475569}p,ul,ol,table,pre,blockquote{margin:0 0 1em}" +
    "li>p{margin:.5em 0}ul ul,ul ol,ol ul,ol ol{margin:0}img{max-width:100%;height:auto}a{color:#1d4ed8}hr{border:0;border-top:3px solid #cbd5e1;margin:1.4em 0}" +
    "blockquote{padding:0 1em;color:#475569;border-left:4px solid #94a3b8}code{font:.9em ui-monospace,Menlo,Consolas,monospace;background:#e8edf3;padding:.15em .35em;border-radius:4px}" +
    "pre{background:#eef2f6;padding:12px;border-radius:6px;overflow:auto}pre code{background:none;padding:0}" +
    "table{border-collapse:collapse}th,td{border:1px solid #94a3b8;padding:6px 12px}th{background:#eef2f6}" +
    ".contains-task-list{list-style:none;padding-left:.4em}.task-list-item-checkbox{margin-right:.5em}" +
    ".md-alert{margin:0 0 1em;padding:8px 14px;border-left:5px solid #1d4ed8;background:#eff6ff}.md-alert>:last-child{margin-bottom:0}.md-alert-title{font-weight:700;margin:0 0 4px;color:#1d4ed8}" +
    ".md-alert-tip{border-color:#15803d;background:#f0fdf4}.md-alert-tip .md-alert-title{color:#15803d}" +
    ".md-alert-important{border-color:#6d28d9;background:#f5f3ff}.md-alert-important .md-alert-title{color:#6d28d9}" +
    ".md-alert-warning{border-color:#b45309;background:#fffbeb}.md-alert-warning .md-alert-title{color:#92400e}" +
    ".md-alert-caution{border-color:#b91c1c;background:#fef2f2}.md-alert-caution .md-alert-title{color:#b91c1c}" +
    ".footnotes{font-size:.9em}.footnotes-sep{margin-top:2em}";
  function page(src) {
    return "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><style>" + STYLE + "</style></head><body>\n" + toHtml(src) + "</body></html>";
  }

  /* ---------- 2. Check your Markdown ---------- */

  // The text of an inline token that is still plain, line by line. \u0001 stands for code, \u0002 for a mark typed with \ before it.
  function plainLines(tok) {
    var out = [""];
    (tok.children || []).forEach(function (c) {
      if (c.type === "softbreak" || c.type === "hardbreak") { out.push(""); }
      else if (c.type === "text") { out[out.length - 1] += c.content; }
      else if (c.type === "code_inline") { out[out.length - 1] += "\u0001"; }
      else if (c.type === "text_special") { out[out.length - 1] += c.content === c.markup ? c.content : "\u0002"; }   // \\ before a letter or a space is not a mark, so it stays as typed
    });
    return out;
  }
  var ADDRESS = /[.\/#:@]/;
  var PICTURE = /\.(png|jpe?g|gif|svg|webp)$/i;
  function slug(words) { return words.toLowerCase().trim().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s/g, "-"); }   // a heading's address, without the #
  function label(words) { return words.trim().replace(/\s+/g, " ").toLowerCase(); }   // Markdown reads [Map] and [map] as the same label

  // Tables (Section 4), read from the line as typed. cells: the parts between the | marks (\\| is not a mark). isDash: a row of dashes.
  // dashLike: a row that was meant to be one, such as |___|___| or |---;|
  function bare(l) { return String(l || "").replace(/^[\s>]+/, "").replace(/\s+$/, ""); }
  function cells(l) {
    var c = bare(l).replace(/\\\|/g, "\u0002").split("|");
    if (c.length > 1 && !c[0].trim()) { c.shift(); }
    if (c.length > 1 && !c[c.length - 1].trim()) { c.pop(); }
    return c;
  }
  function isDash(l) { return bare(l).indexOf("|") !== -1 && cells(l).every(function (c) { return /^\s*:?-+:?\s*$/.test(c); }); }
  function dashLike(l) { l = bare(l); return l.indexOf("|") !== -1 && /[-\u2013\u2014_=]/.test(l) && /^[\s:;.|\u2013\u2014_=-]+$/.test(l); }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }

  /* Returns [{ line, html, tip }] in line order. A tip is good advice, not a mistake: it does not stop a task from passing. */
  function problems(src) {
    src = String(src).replace(/\r\n?/g, "\n");
    var out = [], raw = src.split("\n"), env = {}, tokens = reader.parse(src, env), rowLine = 1;
    function add(line, html, tip) {
      if (!out.some(function (p) { return p.line === line && p.html === html; })) { out.push({ line: line, html: html, tip: !!tip }); }
    }
    // Section 3: every place a jump link can go (headings, and any id or name typed as HTML), and every label with an address line
    var places = {}, labels = {}, headings = {};
    tokens.forEach(function (tok, i) {
      if (tok.type !== "heading_open") { return; }
      headings[slug(tokens[i + 1].content)] = true;
      if (tok.attrGet("id")) { places[tok.attrGet("id")] = true; }
    });
    src.replace(/\s(?:id|name)\s*=\s*["']?([^\s"'>]+)/gi, function (all, id) { places[id] = true; return all; });
    Object.keys(env.references || {}).forEach(function (k) { labels[label(k)] = true; });
    // [words][label] that did not work: finds out why. The message goes on the address line when that is where the mistake is.
    function noLabel(line, name) {
      var want = label(name), found = false;
      raw.forEach(function (l, k) {
        var a = /^\s*\[([^\[\]]+)\](:?)\s*(\S*)/.exec(l);
        if (found || !a || label(a[1]) !== want) { return; }
        if (a[2] && a[3]) { found = true; }   // it has an address, so it is in a paragraph: the "blank line above" message below covers it
        else if (a[2]) { found = true; add(k + 1, "This address line has no address. Write it after the colon, like " + code("[" + a[1] + "]: https://example.com") + "."); }
        else if (/^(https?:|www\.)/i.test(a[3])) { found = true; add(k + 1, "An address line needs a colon after the label. Write " + code("[" + a[1] + "]: " + short(a[3], 40)) + "."); }
      });
      if (!found) { add(line, "No address line has the label " + code("[" + name + "]") + ". At the bottom of the page, add " + code("[" + name + "]: https://example.com") + ", with your own address."); }
    }
    function checkLink(line, c, next) {
      var to = c.attrGet("href") || "", plain = to;
      try { plain = decodeURIComponent(to); } catch (e) { /* a stray % in the address: use it as typed */ }
      if (next && next.type === "link_close") { add(line, "This link has no words, so nobody can click it. Write them between the square brackets, like " + code("[Bus times](https://example.com)") + "."); }
      if (/^(www\.[a-z0-9-]|[a-z0-9-]+\.(com|org|net|edu|gov|uk|io|info)(\/|$))/i.test(to)) {
        add(line, "This address needs " + code("https://") + " at the start. Write " + code("https://" + short(to, 40)) + ".");
      } else if (plain.length > 1 && plain.charAt(0) === "#" && plain !== "#top" && !places[plain.slice(1)]) {
        var near = slug(plain.slice(1));
        add(line, "No heading on this page has the address " + code(plain) + ". " + (places[near] ? "Write " + code("#" + near) + ", in small letters."
          : "Use the words of the heading in small letters, with " + code("-") + " for each space."));
      } else if (/^[^#.\/:]+$/.test(plain) && headings[slug(plain)]) {
        add(line, "A jump link needs a " + code("#") + " at the start of its address. Write " + code("#" + slug(plain)) + ".");
      } else if (PICTURE.test(to) && !/^[a-z]+:/i.test(to) && !/!\s+\[/.test(raw[line - 1] || "") && next && next.type !== "image") {
        add(line, "This is a link to a picture file. To show the picture on the page, put " + code("!") + " before the " + code("[") + ".", true);
      }
    }

    // Section 4: code blocks. A closing line that did not work, a block that swallowed the next one, and code typed beside the opening marks
    function checkFence(tok) {
      var mk = tok.markup, ch = mk.charAt(0), first = tok.map[0] + 1, last = bare(raw[tok.map[1] - 1]), info = tok.info.trim(), k, m;
      var closed = tok.map[1] - tok.map[0] > 1 && last.length >= mk.length && last.split("").every(function (c) { return c === ch; });
      if (/\s|[()=;"'<>{}\[\]]/.test(info) || (info && closed && !tok.content.trim())) {
        add(first, "Text on the same line as the opening " + code(mk) + " does not show on the page. Only a language name goes there. Move " + code(short(info)) + " to the next line.");
      }
      for (k = first; k < tok.map[1] - (closed ? 1 : 0); k++) {
        m = new RegExp("^ {0,3}(" + ch + "+)(.*)$").exec(String(raw[k]).replace(/^(\s*>)+ ?/, ""));
        if (!m) { continue; }
        if (m[1].length >= mk.length && m[2].trim()) {
          return add(k + 1, closed ? "A new code block starts here, but the one on line " + first + " is still open. Put " + code(mk) + " on a line of its own where the first one ends."
            : "This line does not close the code block, because there is text after the " + code(mk) + ". Delete " + code(short(m[2])) + ", or move it to the next line.");
        }
        if (!closed && m[1].length < mk.length && !m[2].trim()) {
          return add(k + 1, "This line does not close the code block. It has " + m[1].length + " of the " + mk.length + " marks it needs. Write " + code(mk) + ".");
        }
      }
      if (!closed) { add(first, "The code block that starts on this line is never closed, so everything after it shows as code. Put " + code(mk) + " on a line of its own where the code ends."); }
    }
    // Section 4: a table that works, but has a row above it, a row with too many or too few cells, or normal text straight under it
    function checkTable(i) {
      var at = tokens[i].map[0], cols = cells(raw[at]).length, before = tokens[i - 1];
      if (before && before.type === "paragraph_close" && at && /^\|.*\|/.test(bare(raw[at - 1]))) {
        add(at + 2, "The row of dashes is in the wrong place. Move it up, so that it is straight under the headings.");
      }
      for (var k = at + 2; k < tokens[i].map[1]; k++) {
        var n = cells(raw[k]).length;
        if (!bare(raw[k])) { continue; }
        if (n > cols) { add(k + 1, "This row has " + plural(n, "cell") + ", but the table has " + plural(cols, "column") + ", so the end of the row does not show. Take out the extra " + code("|") + ". To show a " + code("|") + " in a cell, write " + code("\\|") + "."); }
        else if (cols > 1 && bare(raw[k]).indexOf("|") === -1) { add(k + 1, "This line is straight under the table, so it became a row. Leave a blank line above it."); }
        else if (n < cols) { add(k + 1, "This row has " + plural(n, "cell") + ", but the table has " + plural(cols, "column") + ". The last box is empty.", true); }
      }
    }
    // Section 4: rows of | that stayed as text. at: the paragraph's first line; i: its token. Returns nothing.
    function checkRows(at, count, i) {
      var rows = raw.slice(at - 1, at - 1 + count), run = [], k = 0, dash = -1;
      function piped(l, loose) { l = bare(l); return /^\|.*\|/.test(l) || (loose && /\S\s*\|\s*\S/.test(l)); }
      var all = rows.every(function (l) { return piped(l, count > 1); });
      while (k < count && !piped(rows[k], all)) { k++; }
      for (; k < count && piped(rows[k], all); k++) { run.push(k); if (dash < 0 && dashLike(rows[k])) { dash = run.length - 1; } }
      if (!run.length || (run.length === 1 && count > 1)) { return; }
      var line = at + run[0], cols = cells(rows[run[0]]).length, prev = tokens[i - 2], next = tokens[i + 2], up = at - 2, d, bad;
      while (up >= 0 && !bare(raw[up])) { up--; }   // the last line with text above this paragraph
      if (dash < 0 && run[0] === 0 && prev && prev.type === "table_close" && cells(raw[up]).length === cols) {
        return add(line, "This row is not in the table, because there is a blank line above it. Delete the blank line.");
      }
      if (dash === 0 && prev && prev.type === "paragraph_close" && piped(raw[up], true) && isDash(rows[run[0]])) {
        return add(line, "There is a blank line between the headings and the row of dashes. Delete it.");
      }
      if (next && next.type === "paragraph_open" && dashLike(raw[next.map[0]])) { return; }   // the message goes on the row of dashes
      if (next && next.type === "table_open" && next.map[0] === at - 1 + count) { return; }   // checkTable has this one
      if (dash < 0) {
        return add(line, count === 1 ? "This row is not in a table. A table needs headings, then a row of dashes such as " + code("|---|---|") + " straight under them."
          : "This table has no row of dashes, so it stays as plain text. Under the headings, add a row such as " + code("|" + new Array(cols + 1).join("---|")) + ".");
      }
      d = rows[run[dash]];
      bad = cells(d).filter(function (c) { return !/^\s*:?-+:?\s*$/.test(c); }).join("|");
      line = at + run[dash];
      if (dash !== 1) { add(line, "The row of dashes is in the wrong place. It goes straight under the headings."); }
      else if (/[_=]/.test(bad)) { add(line, "Use dashes in this row, not " + code(/_/.test(bad) ? "_" : "=") + ". Write " + code("---") + "."); }
      else if (/[\u2013\u2014]/.test(bad)) { add(line, "This row has a long dash. Use the short dash on your keyboard, three times: " + code("---") + "."); }
      else if (/[;.]/.test(bad)) { add(line, "To line up a column, use a colon " + code(":") + ", not " + code(/;/.test(bad) ? ";" : ".") + "."); }
      else if (/:/.test(bad)) { add(line, "A colon goes at the end of the dashes, with no space. Write " + code(":---") + ", " + code(":---:") + " or " + code("---:") + "."); }
      else if (cells(d).length !== cols) { add(line, "The headings have " + plural(cols, "column") + ", but this row has " + cells(d).length + ". Write " + code("---") + " once for each heading."); }
      else { add(at + run[0], "This table needs a blank line above it."); }
    }

    // Section 5: footnotes, fold-out boxes and comments, read from the whole text with all code taken out
    function checkExtras() {
      var hidden = {}, k;
      tokens.forEach(function (tok) { if (tok.map && (tok.type === "fence" || tok.type === "code_block")) { for (k = tok.map[0]; k < tok.map[1]; k++) { hidden[k] = true; } } });
      var text = raw.map(function (l, n) { return hidden[n] ? "" : l.replace(/`+[^`]*`+/g, ""); });
      function lineOf(re) { for (var n = 0; n < text.length; n++) { if (re.test(text[n])) { return n + 1; } } return 0; }
      // a note line that no [^label] in the text uses does not show
      var refs = (env.footnotes && env.footnotes.refs) || {};
      Object.keys(refs).forEach(function (key) {
        if (refs[key] >= 0) { return; }
        var name = key.slice(1), line = lineOf({ test: function (l) { return l.replace(/^[\s>]+/, "").indexOf("[^" + name + "]:") === 0; } });
        if (line) { add(line, "This note does not show, because no " + code("[^" + name + "]") + " in the text points to it. Put " + code("[^" + name + "]") + " after the words it is about."); }
      });
      text.forEach(function (l, n) {
        var m = /\[\^([^\]\n]*\s[^\]\n]*)\]/.exec(l);
        if (m) { add(n + 1, "A footnote label cannot have a space in it. Write " + code("[^" + m[1].trim().replace(/\s+/g, "-") + "]") + "."); }
      });
      // <details>, <summary> and <!-- need their endings
      var all = text.join("\n").replace(/<!--[\s\S]*?-->/g, function (c) { return c.replace(/[^\n]/g, " "); }), open = all.indexOf("<!--");
      if (open !== -1) { add(all.slice(0, open).split("\n").length, "This comment is never closed, so the text after it is hidden. Put " + code("-->") + " where the comment ends."); all = all.slice(0, open); }
      ["details", "summary"].forEach(function (tag) {
        var re = new RegExp("<(/?)" + tag + "(?=[\\s>])[^>]*>", "gi"), stack = [], m;
        while ((m = re.exec(all)) !== null) { if (m[1]) { stack.pop(); } else { stack.push(all.slice(0, m.index).split("\n").length); } }
        if (stack.length) { add(stack[0], "This " + code("<" + tag + ">") + " is never closed. Put " + code("</" + tag + ">") + " where it ends."); }
      });
      // Markdown straight under <summary> (no blank line) is not read
      tokens.forEach(function (tok) {
        if (tok.type !== "html_block" || !tok.map || !/<(details|summary)[\s>]/i.test(tok.content)) { return; }
        for (k = tok.map[0]; k < tok.map[1]; k++) {
          if (/\*\*|__|~~|`|^\s*([-+*]|\d+\.|#{1,6})\s|\*\S[^*]*\*|\]\(/.test(raw[k])) {
            add(k + 1, "Markdown here is not read, so the marks show on the page. Leave a blank line under " + code("</summary>") + ".");
            return;
          }
        }
      });
    }
    checkExtras();

    var lastLevel = 0, titleLine = 0, listLine = 1, quoteOpen = false;
    tokens.forEach(function (tok, i) {
      if (tok.map) { rowLine = tok.map[0] + 1; }
      if (tok.type === "fence") {
        checkFence(tok);
        return;
      }
      if (tok.type === "table_open") { checkTable(i); }
      // A list indented too little is not inside the item above it (Section 2): a tip with the number of spaces it needs
      if (tok.type === "bullet_list_open" || tok.type === "ordered_list_open") {
        if (tok.level === 0) { listLine = rowLine; }
        var before = tokens[i - 1], indent = /^ */.exec(raw[rowLine - 1])[0].length, up = rowLine - 2, item;
        if (before && /_list_close$/.test(before.type) && before.level === tok.level && indent) {
          while (up >= 0 && !(item = /^( *(?:\d{1,9}[.)]|[-+*]) +)\S/.exec(raw[up]))) { up--; }
          if (item && indent < item[1].length) {
            add(rowLine, "This list is not inside the item above it. To put it inside, start the line with " + item[1].length + " spaces.", true);
          }
        }
      }
      if (tok.type === "list_item_open" && /^ \S/.test(raw[rowLine - 1]) && tokens[i - 1].type === "list_item_close" && tok.level === 1 && !/^ /.test(raw[listLine - 1])) {
        add(rowLine, "One space does not put this item inside the one above it. Line up its mark with the first letter of the item above.", true);
      }
      if (tok.type === "code_block") {
        add(rowLine, "This line starts with four or more spaces, so Markdown shows it as code. Delete the spaces at the start.");
        return;
      }
      if (tok.type === "heading_open") {
        var level = Number(tok.tag.slice(1));
        if (tok.markup === "-" || tok.markup === "=") {
          add(rowLine, "The " + code(tok.markup + tok.markup + tok.markup) + " straight under this text turns it into a heading. For a dividing line, leave a blank line above it.", true);
        }
        if (level === 1 && titleLine) { add(rowLine, "This page already has a title on line " + titleLine + ". Use " + code("##") + " for a section.", true); }
        else if (lastLevel && level > lastLevel + 1) {
          add(rowLine, "This heading jumps from " + code("######".slice(0, lastLevel)) + " to " + code("######".slice(0, level)) + ". Go down one level at a time: use " + code("######".slice(0, lastLevel + 1)) + ".", true);
        }
        if (level === 1 && !titleLine) { titleLine = rowLine; }
        lastLevel = level;
        return;
      }
      if (tok.type !== "inline") { return; }

      var start = tok.map ? tok.map[0] + 1 : rowLine, lines = plainLines(tok), inText = i > 0 && tokens[i - 1].type === "paragraph_open", m;
      // Pictures with no words between the square brackets, and links with no address
      var at = start;
      (tok.children || []).forEach(function (c, n) {
        if (c.type === "softbreak" || c.type === "hardbreak") { at++; }
        if (c.type === "link_open" && c.attrGet("href")) { checkLink(at, c, tok.children[n + 1]); }
        if (c.type === "image" && !c.content.trim()) { add(at, "This picture has no description. Write a few words between the square brackets, like " + code("![A red bus](bus.png)") + "."); }
        if (c.type === "link_open" && !c.attrGet("href")) { add(at, "This link has no address. Put it between the round brackets, like " + code("[BBC](https://www.bbc.co.uk)") + "."); }
      });

      // A table with no row of dashes stays as text with | in it
      if (inText) {
        checkRows(start, lines.length, i);
      }

      // Code marks (Section 4): ''' or two backticks used as a fence, and a backtick with no partner
      var fenceTold = false, cell = i > 0 && /^t[hd]_open$/.test(tokens[i - 1].type);
      if (inText) {
        (tok.children || []).forEach(function (c) {
          if (c.type === "code_inline" && c.markup.length > 2) { add(start, "This shows as code in a sentence. For a code block, put each " + code("```") + " on a line of its own.", true); }
        });
      }

      var inItem = inText && tokens[i - 2] && tokens[i - 2].type === "list_item_open", inQuote = inText && tokens[i - 2] && tokens[i - 2].type === "blockquote_open";
      lines.forEach(function (t, k) {
        var line = start + k, src1 = raw[line - 1] || "";
        // Task lists (Section 5): the box is [ ] or [x], after a list mark, with a space after it
        if (inItem && k === 0 && /^\s*(>\s*)*([-+*]|\d{1,9}[.)])\s+\[/.test(src1)) {
          if (/^(\[\]|\[\s+[xX]\s*\]|\[[xX]\s+\]|\[\s{2,}\])(?![(\[:])/.test(t)) {
            add(line, "No tick box shows. Write " + code("[ ]") + " with one space inside, or " + code("[x]") + " with no spaces.");
          } else if (/^\[[ xX]\][^\s(\[:]/.test(t)) {
            add(line, "No tick box shows. Put a space after the " + code("]") + ".");
          }
        } else if (inText && !inItem && /^\s*\[[ xX]?\]\s+\S/.test(t)) {
          add(line, "A task starts with a list mark. Write " + code("- [ ]") + " and then the job.");
        }
        // Footnotes (Section 5): a [^label] still on the page has no working note line
        var note = /\[\^([^\]\s]+)\](:?)/g, fm;
        while ((fm = note.exec(t)) !== null) {
          var want = code("[^" + fm[1] + "]: Your note.");
          if (!fm[2] && fm.index === 0 && /^\s*\[\^[^\]]+\]\s+\S/.test(t)) { add(line, "A note line needs a colon after the label. Write " + want); }
          else if (!env.footnotes || !env.footnotes.refs || env.footnotes.refs[":" + fm[1]] === undefined) {
            add(line, "No note line has the label " + code("[^" + fm[1] + "]") + ". At the bottom of the page, add " + want);
          }
        }
        // Alert boxes (Section 5): [!TIP] still on the page
        var al = /^\s*\[\s*!\s*([A-Za-z]+)\s*\](.*)$/.exec(t);
        if (al) {
          var kind = al[1].toUpperCase(), mark = code("> [!" + kind + "]");
          if (!ALERTS[al[1].toLowerCase()]) { add(line, "There is no alert box called " + code(kind) + ". Use " + code("NOTE") + ", " + code("TIP") + " or " + code("WARNING") + "."); }
          else if (!inQuote) { add(line, (/^\s*>/.test(src1) ? "The alert line must be the first line of its quote. Leave a blank line above " : "An alert box starts with " + code(">") + ". Write ") + mark + "."); }
          else if (k === 0 && al[2].trim()) { add(line, "Nothing can follow the " + code("]") + " on this line. Move the words to the next line, and start it with " + code(">") + "."); }
          else if (k === 0) { add(line, "No spaces go inside the brackets. Write " + mark + "."); }
          else { add(line, "The alert line must be the first line of its quote. Leave a blank line above " + mark + "."); }
        }
        if (inText && /^\s*('{3}|"{3}|[\u2018\u2019]{3})\s*[\w+#-]*\s*$/.test(src1)) {
          if (!quoteOpen) { add(line, "A code block starts and ends with three backticks, " + code("```") + ". These are quote marks."); }
          quoteOpen = !quoteOpen;
        }
        if (inText && !fenceTold && /^\s*(`{1,2}|``[a-z]+)\s*$/i.test(src1)) {
          fenceTold = true;
          add(line, "A code block needs three backticks, " + code("```") + ", on the line above the code and on the line below it.");
        }
        if (!fenceTold && t.indexOf("`") !== -1) {
          if (!cell || !/`[^`]*\|[^`]*`/.test(src1)) { add(line, "Code in a sentence needs a backtick " + code("`") + " at both ends. One is missing on this line."); }
          else if (!out.some(function (p) { return p.line === line; })) { add(line, "A " + code("|") + " starts a new cell, even in code. To show it, write " + code("\\|") + "."); }
        }
        if (inText) {
          if ((m = /^\s*(#{1,6})\u00a0/.exec(t))) { add(line, "There is a special space after " + code(m[1]) + ". Delete it, then press the space bar."); }
          else if (/^\s*#{7,}/.test(t)) { add(line, "There are only six heading levels. Use one to six " + code("#") + " signs."); }
          else if ((m = /^\s*(#{1,6})([^#\s].*)$/.exec(t))) { add(line, "A heading needs a space after the " + code("#") + ". Write " + code(m[1] + " " + short(m[2])) + "."); }
          if ((m = /^\s*\*([A-Za-z].*)$/.exec(t)) && !/^\s*\*[A-Za-z]/.test(lines[k - 1] || "") && !/^\s*\*[A-Za-z]/.test(lines[k + 1] || "")) {
            add(line, "Italic text starts here with " + code("*") + " but does not end. Put " + code("*") + " after the last italic word. For a bullet, put a space after the " + code("*") + ".");
          } else if ((m = /^\s*([-+*])([A-Za-z\[].*)$/.exec(t))) {
            add(line, "A bullet needs a space after the " + code(m[1]) + ". Write " + code(m[1] + " " + short(m[2])) + "." + (m[1] === "*" ? " For italic text, put a " + code("*") + " at both ends." : ""));
          }
          if ((m = /^\s*(\d{1,9}[.)])([A-Za-z\u0001*_].*)$/.exec(t))) { add(line, "A numbered item needs a space after the " + code(m[1].slice(-1)) + ". Write " + code(m[1] + " " + short(m[2].replace(/\u0001/g, "…"))) + "."); }
        }
        // ** or __ still on the page: a space just inside the marks, or only one end
        ["**", "__"].forEach(function (mk) {
          var q = mk === "**" ? "\\*\\*" : "__", bad = t.indexOf(mk) !== -1 && !/^[\s*_]+$/.test(t);
          if (!bad) { return; }
          if (new RegExp(q + "\\s+[^*_]*" + q).test(t) || new RegExp(q + "[^*_\\s][^*_]*\\s+" + q).test(t)) {
            add(line, "Bold text has no space just inside the marks. Write " + code(mk + "bold" + mk) + ", not " + code(mk + " bold " + mk) + ".");
          } else if (new RegExp("(^|[\\s(])" + q + "\\S").test(t)) {
            add(line, "Bold text starts here with " + code(mk) + " but does not end. Put " + code(mk) + " after the last bold word.");
          } else if (new RegExp("\\S" + q + "($|[\\s.,!?)])").test(t)) {
            add(line, "There is a " + code(mk) + " here with no " + code(mk) + " before it. Bold text needs the marks at both ends.");
          }
        });
        // ~~ still on the page (a space just inside, or only one end), or one ~ at each end
        if (t.indexOf("~~") !== -1 && !/^[\s~]+$/.test(t)) {
          if (/~~\s+[^~]*~~/.test(t) || /~~[^~\s][^~]*\s+~~/.test(t)) { add(line, "Crossed-out text has no space just inside the marks. Write " + code("~~old~~") + ", not " + code("~~ old ~~") + "."); }
          else { add(line, "Crossed-out text needs " + code("~~") + " at both ends. One end is missing on this line."); }
        } else if (/(^|[\s(])~[^~\s]([^~]*[^~\s])?~($|[\s.,!?)])/.test(t)) {
          add(line, "Crossed-out text needs two " + code("~") + " signs at each end. Write " + code("~~old~~") + ".");
        }
        if ((m = /\(([^()\n]+)\)\[([^\]\n]{2,})\]/.exec(t)) && ADDRESS.test(m[2])) {
          add(line, "The brackets are the wrong way round. A link is " + code("[words](address)") + ": square brackets first, then round.");
        }
        if ((m = /\[([^\[\]]{2,})\]\s+\(([^()\s]+)\)/.exec(t)) && ADDRESS.test(m[2])) {
          add(line, "There is a space between " + code("]") + " and " + code("(") + ". Delete it, so the two brackets touch.");
        }
        if ((m = /\[[^\[\]]*\]\(([^()]*\S\s+\S[^()]*)\)/.exec(t))) {
          add(line, m[1].trim().charAt(0) === "#"
            ? "A jump link cannot have a space in it. Write " + code("#" + slug(m[1].trim().slice(1))) + ", with " + code("-") + " for each space."
            : "An address cannot have a space in it. Take the space out, or rename the file, like " + code(short(m[1].trim().replace(/\s+/g, "-"))) + ".");
        }
        // Links and pictures (Section 3): a bracket is missing, a space after !, or a label with no address line
        if ((m = /\[[^\[\]]+\]\(([^()\s]+)(?:\s[^()]*)?$/.exec(t)) && (ADDRESS.test(m[1]))) {
          add(line, "This round bracket is never closed. Put " + code(")") + " straight after the address.");
        } else if ((m = /\[([^\[\]()]+)\((?:https?:\/\/|www\.|#)[^()\s]+\)(?![^\[]*\])/i.exec(t))) {
          add(line, "The " + code("]") + " is missing. Put it straight after the link words, before the " + code("(") + ".");
        }
        if (/(^|\s)!\s+\[[^\[\]]*\]\([^()\s]+\)/.test(src1) && /(^|\s)!\s/.test(t) && PICTURE.test(/!\s+\[[^\[\]]*\]\(([^()\s]+)\)/.exec(src1)[1])) {
          add(line, "There is a space between " + code("!") + " and " + code("[") + ". Delete it to show the picture.");
        }
        if ((m = /^\s*\[([^\[\]^][^\[\]]*)\]:\s*\S/.exec(t)) && k > 0) {
          add(line, "An address line needs a blank line above it. Without one, it is part of the text and shows on the page.");
        }
        var pairs = /(^|[^\w\]])\[([^\[\]]+)\]( *)\[([^\[\]^][^\[\]]*)\]/g;
        while ((m = pairs.exec(t)) !== null) { if (!m[3]) { noLabel(line, m[4]); } }
        if ((m = /\[([^\[\]]{2,})\] +\[([^\[\]]+)\](?![(\[:])/.exec(src1)) && labels[label(m[2])] && t.indexOf("[" + m[1] + "] ") !== -1) {
          add(line, "There is a space between the two pairs of square brackets. Delete it, so that they touch.");
        }
        // Line breaks (Section 1): \ must be the very last thing on the line, with another line after it
        if (/\\[ \t]+$/.test(src1) && /\\\s*$/.test(t)) { add(line, "Nothing can come after the " + code("\\") + ", not even a space. Delete the space at the end of this line."); }
        else if (/\\$/.test(t)) { add(line, "The " + code("\\") + " shows on the page, because no line comes after it in this paragraph. Delete it."); }
        else if (k < lines.length - 1 && /[^\s] $/.test(src1)) { add(line, "This line ends with one space. A line break needs two spaces, or a " + code("\\") + ".", true); }
        else if (k < lines.length - 1 && /[^\/:]\/$/.test(t)) { add(line, "For a line break, use a backslash " + code("\\") + ", not " + code("/") + ".", true); }
      });
    });
    out.sort(function (a, b) { return a.line - b.line; });
    return out;
  }

  /* ---------- 3. Colours ---------- */

  // spaces: true shows every space as a dot (drawn by CSS on .md-sp, so the text keeps its width and wraps at the same places)
  function colour(src, spaces) {
    function txt(s) { return spaces ? esc(s).replace(/ /g, "<span class=\"md-sp\"> </span>") : esc(s); }
    function span(cls, s) { return s ? "<span class=\"ce-" + cls + "\">" + txt(s) + "</span>" : ""; }
    var INLINE = /(\\[!-\/:-@\[-`{-~])|(`+)([^`]|[^`][\s\S]*?[^`])\2(?!`)|(!?\[)([^\[\]]*)(\]\()([^()\s]*)([^()]*)(\))|(<\/?[A-Za-z!][^>]*>)|(\*{1,3}|_{1,3}|~~)|(\\$)|(\|)|(!?\[)([^\[\]]+)(\]\[)([^\[\]]+)(\])/g;
    function inline(s, base) {
      function plain(x) { return base ? span(base, x) : txt(x); }
      var out = "", last = 0, m;
      INLINE.lastIndex = 0;
      while ((m = INLINE.exec(s)) !== null) {
        out += plain(s.slice(last, m.index));
        if (m[1]) { out += span("com", m[1]); }
        else if (m[2]) { out += span("str", m[0]); }
        else if (m[4]) { out += span("kw", m[4]) + inline2(m[5]) + span("kw", m[6]) + span("str", m[7]) + plain(m[8]) + span("kw", m[9]); }
        else if (m[10]) { out += span("tag", m[10]); }
        else if (m[14]) { out += span("kw", m[14]) + inline2(m[15]) + span("kw", m[16]) + span("str", m[17]) + span("kw", m[18]); }   // [words][label]
        else { out += span("kw", m[0]); }
        last = m.index + m[0].length;
      }
      return out + plain(s.slice(last));
    }
    function inline2(s) { return span("fn", s); }
    var fence = "";
    return String(src).split("\n").map(function (line) {
      var m = /^(\s*(?:>\s?)*)(`{3,}|~{3,})(.*)$/.exec(line);
      if (fence) {
        if (m && m[2].charAt(0) === fence.charAt(0) && m[2].length >= fence.length && !m[3].trim()) { fence = ""; return txt(m[1]) + span("kw", m[2]) + txt(m[3]); }
        return span("str", line);
      }
      if (m && m[3].indexOf("`") === -1) { fence = m[2]; return txt(m[1]) + span("kw", m[2]) + span("fn", m[3]); }
      if ((m = /^( {0,3})(#{1,6})(?=[ \t]|$)(.*)$/.exec(line))) { return txt(m[1]) + span("kw", m[2]) + inline(m[3], "tag"); }
      if (/^ {0,3}([-*_])([ \t]*\1){2,}[ \t]*$/.test(line)) { return span("kw", line); }
      if ((m = /^(\s*)((?:[-*+]|\d{1,9}[.)]) (?:\[[ xX]\] )?|>+ ?)(.*)$/.exec(line))) { return txt(m[1]) + span("num", m[2]) + inline(m[3]); }
      if ((m = /^( {0,3})(\[)([^\[\]^][^\[\]]*)(\]:)(\s*)(\S*)(.*)$/.exec(line))) { return txt(m[1]) + span("kw", m[2]) + span("str", m[3]) + span("kw", m[4]) + txt(m[5]) + span("str", m[6]) + txt(m[7]); }   // [label]: address
      return inline(line);
    }).join("\n");
  }

  /* ---------- 4. Marking ---------- */

  // checks as in js/html-course.js. runChecks is HtmlCourse.runChecks, which reads the finished page. Calls back with [{ ok, message }].
  function mark(checks, src, runChecks, callback) {
    src = String(src).replace(/\r\n?/g, "\n");
    var onPage = checks.filter(function (c) { return !/^(code_has|code_lacks|valid)$/.test(c.type); });
    runChecks(onPage, toHtml(src), function (marks) {
      var next = 0;
      callback(checks.map(function (c) {
        if (onPage.indexOf(c) !== -1) { return marks[next++]; }
        var ok;
        if (c.type === "valid") { ok = !problems(src).some(function (p) { return !p.tip; }); }
        else {
          var found = (String(src).match(new RegExp(c.pattern, (c.flags || "i").replace("g", "") + "g")) || []).length;
          ok = c.type === "code_has" ? found >= (c.min || 1) : found === 0;
        }
        return { ok: ok, message: ok ? "" : c.fail };
      }));
    });
  }

  G.MdRun = { toHtml: toHtml, page: page, problems: problems, colour: colour, mark: mark };
}(typeof window !== "undefined" ? window : globalThis));
