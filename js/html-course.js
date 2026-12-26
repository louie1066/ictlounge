/* HTML Course (html-course/ pages, built by generate.py from content/html-course).
   The lesson player is js/py-course.js, the same as the Python courses. This file gives it what is different for HTML,
   as window.HtmlCourse. It must load before py-course.js.

   Parts of this file:
   1. Colours for HTML code (the same small colourers as the HTML, CSS and JavaScript Editor tool, js/code-editor.js)
   2. "Check your code": finds common beginner mistakes (a tag with no >, a missing quote mark, a misspelt tag,
      a tag that is never closed or closed in the wrong order, a mistake inside style="...") and explains each one with its line number
   3. Page checks for Submit: code_has / code_lacks (the code as typed), has (elements in the finished page), valid,
      style (the colour, size or font the browser really gives an element, read from a hidden copy of the page)
   4. The editor: code box with colours, line numbers and auto-indent, a live preview of the page, the help box;
      Try it editors have Run only, task editors have Run, Submit, Save and Upload */
(function () {
  "use strict";

  var madeOnce = {};   // SQL Intermediate: big tables the worker has already made on this page (js/sql-worker.js, shop-visits)
  /* ---------- 1. Colours ---------- */

  function escapeHtml(text) {
    return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

  /* ---------- 2. Syntax colouring ---------- */
  // Each colourer takes plain text and returns safe HTML (every piece of text is escaped).

  // Goes through text with a global regex; classify(match) returns a class name or "" for plain text.
  function colourWith(text, regex, classify) {
    var out = "", last = 0, m;
    regex.lastIndex = 0;
    while ((m = regex.exec(text)) !== null) {
      if (m[0] === "") { regex.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      var cls = classify(m);
      out += cls ? span(cls, m[0]) : escapeHtml(m[0]);
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }

  var JS_KEYWORDS = "var|let|const|function|return|if|else|for|while|do|break|continue|switch|case|default|new|this|class|extends|" +
    "typeof|instanceof|true|false|null|undefined|try|catch|finally|throw|in|of|async|await|import|export|delete|void";
  var JS_RE = new RegExp(
    "(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?(?:\\*\\/|$))" +                                  // 1 comment
    "|(\"(?:\\\\.|[^\"\\\\\\n])*\"?|'(?:\\\\.|[^'\\\\\\n])*'?|`(?:\\\\[\\s\\S]|[^`\\\\])*`?)" + // 2 string
    "|(\\b(?:" + JS_KEYWORDS + ")\\b)" +                                               // 3 keyword
    "|(\\b\\d+(?:\\.\\d+)?\\b)" +                                                       // 4 number
    "|(\\b[A-Za-z_$][\\w$]*(?=\\())", "g");                                             // 5 function call

  function colourJs(text) {
    return colourWith(text, JS_RE, function (m) {
      return m[1] ? "com" : m[2] ? "str" : m[3] ? "kw" : m[4] ? "num" : m[5] ? "fn" : "";
    });
  }

  // CSS: a small scanner that knows whether it is in a selector, a property name or a value.
  var CSS_GROUP_AT = /^\s*@(media|supports|keyframes|-webkit-keyframes|container|layer)\b/i;
  var CSS_VALUE_RE = /(#[0-9a-fA-F]{3,8}\b)|(-?\d*\.?\d+(?:px|em|rem|%|vh|vw|s|ms|deg|fr|ch|pt)?\b)|(!important)/g;

  function colourCssValue(text) {
    return colourWith(text, CSS_VALUE_RE, function (m) { return m[3] ? "kw" : "num"; });
  }

  function colourCss(text) {
    var out = "", buf = "", mode = "sel", stack = [], i = 0, n = text.length;

    function flush() {
      if (!buf) { return; }
      if (mode === "sel") { out += /^\s*@/.test(buf) ? colourWith(buf, /@[\w-]+/g, function () { return "kw"; }) : span("sel", buf); }
      else if (mode === "prop") { out += span("prop", buf); }
      else { out += colourCssValue(buf); }
      buf = "";
    }
    function afterClose() { mode = stack.length && stack[stack.length - 1] === "rule" ? "prop" : "sel"; }

    while (i < n) {
      var ch = text.charAt(i), two = text.substr(i, 2);
      if (two === "/*") {
        flush();
        var endC = text.indexOf("*/", i + 2);
        endC = endC === -1 ? n : endC + 2;
        out += span("com", text.slice(i, endC));
        i = endC;
      } else if (ch === "\"" || ch === "'") {
        var j = i + 1;
        while (j < n && text.charAt(j) !== ch && text.charAt(j) !== "\n") { j += text.charAt(j) === "\\" ? 2 : 1; }
        j = Math.min(n, j + (text.charAt(j) === ch ? 1 : 0));
        flush();
        out += span("str", text.slice(i, j));
        i = j;
      } else if (ch === "{") {
        var isGroup = mode === "sel" && CSS_GROUP_AT.test(buf);
        flush();
        out += "{";
        stack.push(isGroup ? "group" : "rule");
        mode = isGroup ? "sel" : "prop";
        i++;
      } else if (ch === "}") {
        flush();
        out += "}";
        stack.pop();
        afterClose();
        i++;
      } else if (ch === ":" && mode === "prop") {
        flush();
        out += ":";
        mode = "val";
        i++;
      } else if (ch === ";") {
        flush();
        out += ";";
        if (mode === "val") { mode = "prop"; }
        i++;
      } else {
        buf += ch;
        i++;
      }
    }
    flush();
    return out;
  }

  // HTML: comments, tags with their attributes, and the inside of <style> and <script> (coloured as CSS and JavaScript).
  var HTML_TOKEN_RE = /(<!--[\s\S]*?(?:-->|$))|(<(script|style)\b[^>]*>)([\s\S]*?)(<\/\3\s*>|$)|(<\/?[A-Za-z!][^>]*>?)/gi;
  var TAG_PART_RE = /^<\/?!?[A-Za-z0-9-]*|"[^"]*"?|'[^']*'?|[A-Za-z_:@][\w:.-]*/g;

  function colourTag(tag) {
    var first = true;
    return colourWith(tag, TAG_PART_RE, function (m) {
      if (first) { first = false; return "tag"; }
      return m[0].charAt(0) === "\"" || m[0].charAt(0) === "'" ? "str" : "attr";
    });
  }

  // colourWith cannot nest (a <style> block holds CSS), so HTML has its own loop.
  function colourHtml(text) {
    var out = "", last = 0, m;
    HTML_TOKEN_RE.lastIndex = 0;
    while ((m = HTML_TOKEN_RE.exec(text)) !== null) {
      if (m[0] === "") { HTML_TOKEN_RE.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      if (m[1] !== undefined) { out += span("com", m[1]); }
      else if (m[2] !== undefined) {
        out += colourTag(m[2]) + (m[3].toLowerCase() === "style" ? colourCss(m[4]) : colourJs(m[4])) + colourTag(m[5]);
      } else { out += colourTag(m[6]); }
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }


  /* ---------- 2. Check your code ---------- */

  // Every tag a beginner is likely to use, plus older tags (such as font and center) that browsers still show.
  var KNOWN = ("html head title body meta link style script base noscript template h1 h2 h3 h4 h5 h6 p br hr b i u s " +
    "strong em small mark sub sup del ins q blockquote cite code pre kbd samp var abbr span div a img figure figcaption " +
    "picture source audio video track iframe embed object param ul ol li dl dt dd table caption thead tbody tfoot tr th td " +
    "col colgroup form input textarea button select option optgroup label fieldset legend header footer nav main section " +
    "article aside address time details summary dialog canvas svg map area data meter progress output wbr ruby rt rp bdi bdo " +
    "center font big tt strike marquee").split(" ");
  // Empty elements: they have no closing tag
  var VOID = "area base br col embed hr img input link meta param source track wbr".split(" ");

  function lineAt(code, index) { return code.slice(0, index).split("\n").length; }
  function tagc(name, closing) { return "<code>&lt;" + (closing ? "/" : "") + name + "&gt;</code>"; }

  // How many single-letter changes turn a into b (used to guess a misspelt tag name)
  function distance(a, b) {
    var row = [], i, j;
    for (j = 0; j <= b.length; j++) { row.push(j); }
    for (i = 1; i <= a.length; i++) {
      var prev = row[0];
      row[0] = i;
      for (j = 1; j <= b.length; j++) {
        var keep = row[j];
        row[j] = Math.min(row[j] + 1, row[j - 1] + 1, prev + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
        prev = keep;
      }
    }
    return row[b.length];
  }
  function guessTag(name) {
    if (/^h[li]$/.test(name)) { return "h1"; }   // hl or hi typed for h1 (the letter l looks like the number 1)
    var best = "", score = 3;
    KNOWN.forEach(function (k) { var d = distance(name, k); if (d < score) { score = d; best = k; } });
    return best;
  }

  // Leftover quote marks in a tag, after every pair of "..." (then '...') is taken out
  function oddQuote(tag) {
    var rest = tag.replace(/"[^"]*"/g, "");
    if (rest.indexOf("\"") !== -1) { return "\""; }
    return rest.replace(/'[^']*'/g, "").indexOf("'") !== -1 ? "'" : "";
  }

  // A hex code or rgb() code that a browser cannot read, explained for a colour property. Returns "" when the value looks fine.
  function colourProblem(name, val) {
    var v = val.trim(), m;
    if (/^([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v)) {
      return "A hex colour code starts with <code>#</code>. Write <code>" + name + ": #" + escapeHtml(v) + "</code>.";
    }
    if (v.charAt(0) === "#") {
      var hex = v.slice(1);
      if (!/^[0-9a-f]*$/i.test(hex)) {
        return "A hex code can only use the digits 0 to 9 and the letters A to F, but <code>" + escapeHtml(v) + "</code> has other characters.";
      }
      if ([3, 4, 6, 8].indexOf(hex.length) === -1) {
        return "A hex code has six digits after the <code>#</code>, such as <code>#ff0000</code>. <code>" + escapeHtml(v) + "</code> has " + hex.length + ".";
      }
    }
    if (/^rgba?\(/i.test(v)) {
      if (v.indexOf(")") === -1) { return "Close the <code>rgb(</code> with a bracket: <code>rgb(255, 0, 0)</code>."; }
      m = /\(([^)]*)\)/.exec(v);
      if (m && m[1].split(/[\s,\/]+/).filter(Boolean).length < 3) {
        return "<code>rgb()</code> needs three numbers, for red, green and blue, like <code>rgb(255, 165, 0)</code>.";
      }
    }
    return "";
  }

  // Mistakes inside a style="..." attribute. Browsers skip a style they cannot read, without any message, so these are worth explaining.
  function styleProblems(tagText) {
    var m = /\sstyle\s*=\s*(?:"([^"]*)"|'([^']*)')/i.exec(tagText);
    if (!m) { return []; }
    var out = [];
    (m[1] != null ? m[1] : m[2]).split(";").forEach(function (part) {
      part = part.trim();
      if (!part) { return; }
      var colon = part.indexOf(":");
      if (colon === -1) {
        out.push(part.indexOf("=") !== -1
          ? "In a style, use a colon, not an equals sign: <code>" + escapeHtml(part.replace("=", ": ")) + "</code>."
          : "<code>" + escapeHtml(part) + "</code> needs a colon between the name and the value, like <code>color: red</code>.");
        return;
      }
      var name = part.slice(0, colon).trim().toLowerCase(), val = part.slice(colon + 1).trim();
      var colourMistake = name === "color" || name === "background-color" ? colourProblem(name, val) : "";
      if (val.indexOf(":") !== -1) {
        out.push("Two styles need a semicolon <code>;</code> between them, like <code>color: blue; font-size: 30px</code>.");
      } else if (name === "colour" || name === "background-colour") {
        out.push("Write <code>" + name.replace("colour", "color") + "</code>, the American spelling. <code>" + name + "</code> does not work in code.");
      } else if (colourMistake) {
        out.push(colourMistake);
      } else if (!val) {
        out.push("<code>" + escapeHtml(name) + ":</code> has no value after the colon." +
          (name === "font-family" ? " For a font name with spaces, use single quotes inside the double quotes, like <code>'Times New Roman'</code>." : ""));
      } else if (name === "font-size" && /^\d+(\.\d+)?$/.test(val)) {
        out.push("A size needs a unit after the number: <code>font-size: " + val + "px</code>, not <code>" + val + "</code>.");
      }
    });
    return out;
  }

  /* CSS help (HTML Course 2): mistakes in a <style> block or a .css file. Browsers skip CSS they cannot read without any
     message, so each of these is explained in plain words. add(index, html) records a problem at a place in the CSS text. */
  var CSS_PROPS = ("color background background-color background-image background-repeat background-size background-position " +
    "background-attachment font font-family font-size font-weight font-style font-variant line-height letter-spacing word-spacing " +
    "text-align text-decoration text-transform text-indent text-shadow vertical-align white-space word-break overflow-wrap " +
    "list-style list-style-type list-style-position list-style-image border border-top border-right border-bottom border-left " +
    "border-width border-style border-color border-radius border-collapse border-spacing margin margin-top margin-right " +
    "margin-bottom margin-left padding padding-top padding-right padding-bottom padding-left width height max-width min-width " +
    "max-height min-height box-sizing display position top right bottom left z-index float clear overflow overflow-x overflow-y " +
    "visibility opacity cursor flex flex-direction flex-wrap flex-flow justify-content align-items align-content align-self " +
    "flex-grow flex-shrink flex-basis gap row-gap column-gap order grid grid-template-columns grid-template-rows grid-template-areas " +
    "grid-column grid-row grid-area place-items object-fit object-position aspect-ratio box-shadow outline outline-offset " +
    "transition transform animation content caption-side table-layout empty-cells resize accent-color caret-color " +
    "scroll-behavior filter all user-select pointer-events src").split(" ");
  var CSS_SIZES = /^(font-size|width|height|max-width|min-width|max-height|min-height|margin(-top|-right|-bottom|-left)?|padding(-top|-right|-bottom|-left)?|border-width|border-radius|gap|row-gap|column-gap|top|left|right|bottom|letter-spacing|text-indent)$/;
  function knownProp(name) {
    return CSS_PROPS.indexOf(name) !== -1 || /^--/.test(name) || /^-(webkit|moz|ms)-/.test(name) ||
      /^border-(top|right|bottom|left)-(width|style|color|left-radius|right-radius)$/.test(name);
  }
  function guessProp(name) {
    var best = "", score = 3;
    CSS_PROPS.forEach(function (k) { var d = distance(name, k); if (d < score) { score = d; best = k; } });
    return best;
  }
  function cssDeclProblem(text, add, at) {   // one "name: value" between { } (text has no ;)
    var part = text.trim();
    if (!part) { return; }
    var lead = text.length - text.replace(/^\s+/, "").length;
    var colon = part.indexOf(":");
    if (colon === -1) {
      add(at + lead, part.indexOf("=") !== -1
        ? "In CSS, use a colon, not an equals sign: <code>" + escapeHtml(part.replace("=", ": ")) + "</code>."
        : "<code>" + escapeHtml(part) + "</code> needs a colon between the property and the value, like <code>color: red;</code>.");
      return;
    }
    var name = part.slice(0, colon).trim().toLowerCase(), val = part.slice(colon + 1).trim();
    var second = /(^|\s)([a-z-]+)\s*:/i.exec(val.replace(/url\([^)]*\)/gi, function (u) { return u.replace(/:/g, " "); }));
    if (second) {   // color: red  font-size: 20px  -> a ; is missing after red
      add(at + lead + colon + 1 + part.slice(colon + 1).indexOf(second[2]), "A semicolon <code>;</code> is missing before <code>" + escapeHtml(second[2]) +
        "</code>. Every property ends with a semicolon, like <code>color: red;</code>");
      return;
    }
    if (name === "colour" || name === "background-colour") {
      add(at + lead, "Write <code>" + name.replace("colour", "color") + "</code>, the American spelling. <code>" + name + "</code> does not work in code.");
      return;
    }
    if (!knownProp(name)) {
      var g = guessProp(name);
      add(at + lead, "<code>" + escapeHtml(name) + "</code> is not a CSS property, so the browser skips it." + (g ? " Did you mean <code>" + g + "</code>?" : " Check the spelling."));
      return;
    }
    if (!val) { add(at + lead, "<code>" + escapeHtml(name) + ":</code> has no value after the colon."); return; }
    var colourMistake = /^(color|background-color|border-color)$/.test(name) ? colourProblem(name, val) : "";
    if (colourMistake) { add(at + lead, colourMistake); return; }
    if (CSS_SIZES.test(name) && val.split(/\s+/).some(function (w) { return /^\d*\.?\d+$/.test(w) && parseFloat(w) !== 0; })) {
      add(at + lead, "A size needs a unit after the number, like <code>" + name + ": " + (val.match(/\d*\.?\d+/) || ["20"])[0] + "px;</code>");
    }
    if (/^transition(-duration)?$/.test(name) && /(^|[\s,])\d*\.?\d+(?=[\s,]|$)/.test(val.replace(/\([^)]*\)/g, "")) && !/\d(s|ms)\b/i.test(val)) {
      add(at + lead, "A time needs a unit after the number: <code>0.3s</code>, not <code>0.3</code>. The <code>s</code> means seconds.");
    }
  }
  function cssProblems(css, add) {
    var open = [], buf = "", bufAt = 0, i = 0, n = css.length;
    function startBuf(k) { if (!buf.trim()) { buf = ""; bufAt = k; } }
    while (i < n) {
      var ch = css.charAt(i);
      if (css.substr(i, 2) === "/*") {
        var e = css.indexOf("*/", i + 2);
        if (e === -1) { add(i, "A CSS comment starts here with <code>/*</code> but never ends, so everything after it is ignored. End it with <code>*/</code>."); return; }
        i = e + 2;
        continue;
      }
      if (ch === "\"" || ch === "'") {
        var j = css.indexOf(ch, i + 1);
        j = j === -1 ? n : j;
        startBuf(i);
        buf += css.slice(i, j + 1);
        i = j + 1;
        continue;
      }
      var inRule = open.length && open[open.length - 1].rule;
      if (ch === "{") {
        var sel = buf.trim();
        if (inRule) {   // a { inside a rule: the rule before was not closed
          add(open[open.length - 1].at, "The rule that starts on this line has no closing <code>}</code>. Add <code>}</code> after its last property.");
          open.pop();
        }
        if (!sel) { add(i, "There is a <code>{</code> here with no selector before it. Write the selector first, like <code>h1 {</code>."); }
        else if (/\.\s*\./.test(sel) || /^#\s/.test(sel)) { add(bufAt, "Check the selector <code>" + escapeHtml(sel) + "</code>. A class starts with one dot and an id with one #, with no space after it."); }
        else if (/:\s+(hover|focus|active|visited|(first|last|nth)-child)\b/i.test(sel)) { add(bufAt, "There is a space after the colon in <code>" + escapeHtml(sel) + "</code>. Write it with no space, like <code>button:hover</code>."); }
        open.push({ rule: !/^@(media|supports|container|layer)\b/i.test(sel), at: bufAt });
        buf = "";
        bufAt = i + 1;
        i++;
        continue;
      }
      if (ch === "}") {
        if (inRule) { cssDeclProblem(buf, add, bufAt); }
        else if (buf.trim()) { add(bufAt, "<code>" + escapeHtml(buf.trim()) + "</code> is not inside a rule. Put it between <code>{</code> and <code>}</code> after a selector."); }
        if (!open.length) { add(i, "There is a <code>}</code> here, but no rule is open. Delete it, or check the <code>{</code> before it."); }
        open.pop();
        buf = "";
        bufAt = i + 1;
        i++;
        continue;
      }
      if (ch === ";") {
        if (inRule) { cssDeclProblem(buf, add, bufAt); }
        else if (/^\s*[a-z-]+\s*:/i.test(buf) && !/^\s*@/.test(buf)) {
          add(bufAt + buf.length - buf.replace(/^\s+/, "").length, "<code>" + escapeHtml(buf.trim()) + "</code> is not inside a rule. Put it between <code>{</code> and <code>}</code> after a selector, like <code>p { " + escapeHtml(buf.trim()) + "; }</code>.");
        }
        buf = "";
        bufAt = i + 1;
        i++;
        continue;
      }
      startBuf(i);
      buf += ch;
      i++;
    }
    if (open.length && open[open.length - 1].rule && buf.trim()) { cssDeclProblem(buf, add, bufAt); }
    open.forEach(function (o) { add(o.at, (o.rule ? "The rule that starts on this line" : "The <code>@media</code> group that starts on this line") + " is never closed. Add <code>}</code> at its end."); });
  }
  // The problems in one .css file, in line order: { line, html }
  function checkCss(css) {
    var problems = [];
    cssProblems(css, function (index, html) { problems.push({ line: lineAt(css, index), html: html }); });
    problems.sort(function (a, b) { return a.line - b.line; });
    return problems;
  }
  // A path that only works on one computer (C:\..., file://..., /Users/...)
  function absolutePath(v) { return /^(file:|[a-z]:[\\\/]|\/(users|home)\/|\\\\)/i.test(v.trim()); }

  /* Returns a list of problems, in line order: { line, html }. The page usually still shows, because browsers guess what was
     meant, but each of these can break a page in ways that are hard to spot. */
  // files (HTML Course 2): every file of the website, so links to stylesheets, pages and pictures can be checked by name
  function checkCode(code, files) {
    var problems = [], stack = [], i = 0, inSvg = 0, seen = {};
    var ids = {}, hashLinks = [];   // every id on the page, and every link that jumps to one (href="#name")
    var unknown = {}, forced = [];   // misspelt names already reported; tags closed early because of a closing tag out of order
    function add(index, html) { problems.push({ line: lineAt(code, index), html: html }); }
    while (i < code.length) {
      var lt = code.indexOf("<", i);
      if (lt === -1) { break; }
      if (code.startsWith("<!--", lt)) {
        var endC = code.indexOf("-->", lt + 4);
        if (endC === -1) {
          add(lt, "A comment starts here with <code>&lt;!--</code> but never ends, so everything after it is hidden. End the comment with <code>--&gt;</code>.");
          break;
        }
        i = endC + 3;
        continue;
      }
      var m = /^<(\/?)([A-Za-z][A-Za-z0-9-]*)|^<!/.exec(code.slice(lt, lt + 40));
      if (!m) { i = lt + 1; continue; }   // a < that is not a tag, such as 3 < 5
      // The end of the tag: the next > (quote marks are allowed to hold a >), but never past the next <
      var j = lt + 1, quote = "", stop = -1;
      while (j < code.length) {
        var ch = code.charAt(j);
        if (quote) { if (ch === quote) { quote = ""; } else if (ch === "<" || ch === "\n" && /^\s*</.test(code.slice(j + 1))) { break; } }
        else if (ch === "\"" || ch === "'") { quote = ch; }
        else if (ch === ">") { stop = j; break; }
        else if (ch === "<") { break; }
        j++;
      }
      var lostQuote = false;
      if (stop === -1 && quote) {   // a quote mark was opened but not closed: the tag really ends at its first >
        var gt = code.indexOf(">", lt);
        if (gt !== -1 && gt < j) { stop = gt; lostQuote = true; }
      }
      var tagText = code.slice(lt, stop === -1 ? j : stop + 1);
      if (m[0] === "<!") {   // <!DOCTYPE html>
        if (stop === -1) { add(lt, "The <code>&lt;!DOCTYPE html</code> line has no <code>&gt;</code> at the end. Every tag ends with <code>&gt;</code>."); }
        i = stop === -1 ? j : stop + 1;
        continue;
      }
      var closing = m[1] === "/", name = m[2].toLowerCase(), shown = m[2];
      if (stop === -1) {
        add(lt, "The tag " + tagc(shown, closing).replace("&gt;</code>", "</code>") + " has no <code>&gt;</code> at the end. Every tag ends with <code>&gt;</code>.");
      } else if (lostQuote || oddQuote(tagText)) {
        add(lt, "A quote mark is missing in the tag " + tagc(shown, closing).replace("&gt;</code>", " …&gt;</code>") +
          ". Every value needs a quote mark at the start and at the end, like <code>name=\"value\"</code>.");
      }
      i = stop === -1 ? j : stop + 1;
      if (inSvg && name !== "svg") { continue; }   // drawings use their own tags (circle, path and so on)
      if (KNOWN.indexOf(name) === -1) {
        var guess = guessTag(name);
        if (!unknown[name]) { add(lt, tagc(shown, closing) + " is not an HTML tag, so the browser does not know what to do with it." +
          (guess ? " Did you mean " + tagc(guess, closing) + "?" : " Check the spelling.")); }
        unknown[name] = true;
        if (!guess) { continue; }
        name = guess;   // carry on as if it was spelt right, so its closing tag still matches
      }
      if (!closing) {
        if (stop !== -1) { styleProblems(tagText).forEach(function (h) { add(lt, h); }); }
        if (name === "svg") { inSvg++; }
        if (/^(html|head|body|title)$/.test(name)) {
          if (seen[name]) { add(lt, "This page has more than one " + tagc(name) + " tag. A page has only one."); }
          seen[name] = true;
        }
        if (name === "title" && !stack.some(function (t) { return t.name === "head"; }) && seen.head) {
          add(lt, "The " + tagc("title") + " must go inside the " + tagc("head") + ", between " + tagc("head") + " and " + tagc("head", true) + ".");
        }
        if (name === "img" && stop !== -1 && !/\ssrc\s*=/i.test(tagText)) {
          add(lt, "This " + tagc("img") + " has no <code>src</code>, so the browser does not know which picture to show. Add the file name, like <code>src=\"robot.png\"</code>.");
        }
        if (name === "img" && stop !== -1 && /\shref\s*=/i.test(tagText)) {
          add(lt, "An " + tagc("img") + " tag cannot be a link on its own. Put it between " + tagc("a") + " and " + tagc("a", true) + ", and move the <code>href</code> to the " + tagc("a") + " tag.");
        }
        if (name === "img" && stop !== -1 && !/\salt\s*=/i.test(tagText)) {
          add(lt, "This " + tagc("img") + " has no <code>alt</code> text. Add a few words that describe the picture, like <code>alt=\"A red bus\"</code>.");
        }
        if (stop !== -1) {
          var cls = /\s(class|id)\s*=\s*(["'])\s*([.#])([^"']*)\2/i.exec(tagText);
          if (cls) {
            add(lt, "Leave out the <code>" + cls[3] + "</code> here: write <code>" + cls[1].toLowerCase() + "=\"" + escapeHtml(cls[4]) +
              "\"</code>. The <code>" + cls[3] + "</code> is only used in CSS, to say that a selector is " + (cls[3] === "." ? "a class." : "an id."));
          }
          var pathM = /\s(src|href)\s*=\s*(["'])(.*?)\2/i.exec(tagText);
          if (pathM && absolutePath(pathM[3])) {
            add(lt, "<code>" + escapeHtml(pathM[3]) + "</code> is an absolute path: it says where the file is on one computer. " +
              "It will break when the website is moved. Use a relative path instead, like <code>" + escapeHtml(pathM[3].replace(/^.*[\\\/]/, "")) + "</code>.");
          } else if (pathM && files && !/^([a-z][a-z0-9+.-]*:|#|\/\/)/i.test(pathM[3].trim()) && pathM[3].trim()) {
            var want = cleanPath(pathM[3].split("#")[0]);
            var isPage = /\.(html?|css)$/i.test(want);
            // sample-page.html is a sample file of the course (an iframe shows it), so it is not a missing file
            if (isPage && want && !has(files, want) && SAMPLE_MEDIA.indexOf(want.replace(/^(images\/)?/, "")) === -1) {
              var near = Object.keys(files).filter(function (f) { return f.toLowerCase() === want.toLowerCase(); })[0];
              add(lt, "Your website has no file called <code>" + escapeHtml(want) + "</code>." + (near
                ? " There is <code>" + escapeHtml(near) + "</code>: file names must match exactly, capital letters included."
                : " Check that the name matches the file tab exactly."));
            }
          }
        }
        if (name === "a" && stop !== -1) {
          var hrefM = /\shref\s*=\s*(["'])(.*?)\1/i.exec(tagText), where = hrefM ? hrefM[2].trim() : "";
          if (!hrefM && !/\s(id|name)\s*=/i.test(tagText)) {
            add(lt, "This " + tagc("a") + " has no <code>href</code>, so it is not a link. Add where the link goes, like <code>href=\"https://www.nasa.gov\"</code>.");
          } else if (/^(www\.|[a-z0-9-]+\.(com|org|net|edu|gov|uk|io|info)(\/|$))/i.test(where)) {
            add(lt, "The address <code>" + escapeHtml(where) + "</code> needs <code>https://</code> at the start. Without it, the browser looks for a file with that name in your own folder, so the link is broken.");
          } else if (where.length > 1 && where.charAt(0) === "#") {
            hashLinks.push({ at: lt, id: where.slice(1) });
          }
          if (/\starget\s*=\s*(["']?)blank\1(\s|>|$)/i.test(tagText)) {
            add(lt, "The value <code>blank</code> should be <code>_blank</code>. The underscore is part of the name.");
          }
        }
        var idM = /\sid\s*=\s*(["'])(.*?)\1/i.exec(tagText);
        if (idM && stop !== -1) {
          if (ids[idM[2]]) { add(lt, "Two elements have <code>id=\"" + escapeHtml(idM[2]) + "\"</code>. Every id must be different, because it names just one place."); }
          ids[idM[2]] = true;
        }
        // Lists (HTML Course 2): items must sit inside their list, and a list inside a list goes inside an item
        var parent = stack.length ? stack[stack.length - 1].name : "";
        if (name === "li" && parent !== "ul" && parent !== "ol" && parent !== "menu" && parent !== "li") {   // li in li: "never closed" explains it
          add(lt, "An " + tagc("li") + " must go inside a " + tagc("ul") + " or an " + tagc("ol") + ". Put the list around your items.");
        }
        if ((name === "ul" || name === "ol") && (parent === "ul" || parent === "ol")) {
          add(lt, "A list inside a list must go inside an " + tagc("li") + ". Move " + tagc(name) + " before the " + tagc("li", true) + " of the item above it.");
        }
        if ((name === "dt" || name === "dd") && !/^(dl|div|dt|dd)$/.test(parent)) {   // in a dt or dd: "not closed" explains it
          add(lt, "A " + tagc(name) + " must go inside a " + tagc("dl") + ", the tag that starts a description list.");
        }
        if (VOID.indexOf(name) !== -1 || /\/>$/.test(tagText)) { continue; }
        if (name === "script" || name === "style") {   // their insides are not HTML: skip to the closing tag
          var endS = code.toLowerCase().indexOf("</" + name, i);
          if (endS === -1) { add(lt, "The " + tagc(name) + " tag is never closed. Add " + tagc(name, true) + " after it."); break; }
          if (name === "style") { var from = i; cssProblems(code.slice(i, endS), function (k, h) { add(from + k, h); }); }
          i = endS;
          stack.push({ name: name, at: lt });
          continue;
        }
        stack.push({ name: name, at: lt });
        continue;
      }
      // A closing tag
      if (name === "svg" && inSvg) { inSvg--; }
      if (VOID.indexOf(name) !== -1) {
        add(lt, tagc(name) + " is an empty tag: it has no closing tag, so delete " + tagc(name, true) + ".");
        continue;
      }
      var k = stack.length - 1;
      while (k >= 0 && stack[k].name !== name) { k--; }
      if (k === -1) {
        var early = forced.indexOf(name);
        if (early !== -1) { forced.splice(early, 1); continue; }   // its mistake was already reported
        add(lt, "There is a closing " + tagc(name, true) + " here, but no " + tagc(name) + " is open. Delete it, or add " + tagc(name) + " before it.");
        continue;
      }
      for (var n = stack.length - 1; n > k; n--) {
        add(stack[n].at, "The " + tagc(stack[n].name) + " on this line is not closed before " + tagc(name, true) +
          " (line " + lineAt(code, lt) + "). Close tags in the opposite order to the one you opened them: add " + tagc(stack[n].name, true) + " first.");
        forced.push(stack[n].name);
      }
      stack.length = k;
    }
    hashLinks.forEach(function (h) {
      if (!ids[h.id] && h.id.toLowerCase() !== "top") {
        add(h.at, "This link jumps to <code>#" + escapeHtml(h.id) + "</code>, but nothing on the page has <code>id=\"" + escapeHtml(h.id) +
          "\"</code>. The name after the # must match an id exactly, capital letters included.");
      }
    });
    stack.forEach(function (t) {
      add(t.at, "The " + tagc(t.name) + " on this line is never closed. Add " + tagc(t.name, true) + " where it should end.");
    });
    problems.sort(function (a, b) { return a.line - b.line; });
    return problems;
  }

  /* ---------- 3. Page checks for Submit ---------- */

  function stripComments(code) { return code.replace(/<!--[\s\S]*?(-->|$)/g, function (c) { return c.replace(/[^\n]/g, " "); }); }
  function squash(text) { return String(text).replace(/\s+/g, " ").trim().toLowerCase(); }

  /* Pictures in the preview. The preview page has no folder of its own, so a picture's file name is looked up here:
       - the sample pictures of the course (robot.png, sunset.jpg, tree.png, rocket.png, fish.gif, star.svg) load from this site,
         by their short name or by their full web address on computelounge.com (which also works on a test site);
       - a picture the learner added with the Add picture button loads under its own file name.
     Only the src of an img tag is changed. File names must match exactly, capitals included, as on a real web server.
     added: { "my-photo.jpg": "data:image/jpeg;base64,..." } */
  var SAMPLE_PICTURES = ["robot.png", "sunset.jpg", "tree.png", "rocket.png", "fish.gif", "star.svg"];
  var SAMPLE_DIR = "/images/html-course/samples/";
  var SITE_ADDRESS = "https://computelounge.com";
  /* HTML Course 2 adds a sound clip, a video, its captions and a poster picture (made by scripts/make_html2_media.py). Like the
     pictures they load by their short name, or inside an images/ folder (src="images/chime.mp3"), as a website with folders would. */
  var SAMPLE_MEDIA = ["chime.mp3", "ball.mp4", "ball.vtt", "ball-poster.png", "sample-page.html"];   // sample-page.html is shown by an iframe (Section 6)
  var MEDIA_DIR = "/images/html-course-2/";
  function has(obj, key) { return !!obj && Object.prototype.hasOwnProperty.call(obj, key); }
  function sampleUrl(v) {
    var short = v.replace(/^(\.\/)?(images\/)?/, "");
    if (SAMPLE_PICTURES.indexOf(short) !== -1) { return location.origin + SAMPLE_DIR + short; }
    if (SAMPLE_MEDIA.indexOf(short) !== -1) { return location.origin + MEDIA_DIR + short; }
    if (v.indexOf(SITE_ADDRESS + SAMPLE_DIR) === 0 || v.indexOf(SITE_ADDRESS + MEDIA_DIR) === 0) { return location.origin + v.slice(SITE_ADDRESS.length); }
    return "";
  }
  // added: pictures from Add picture, by file name. A path such as images/my-dog.jpg finds my-dog.jpg too.
  function addedUrl(v, added) {
    if (has(added, v)) { return added[v]; }
    var short = v.replace(/^(\.\/)?([\w-]+\/)*/, "");
    return has(added, short) ? added[short] : "";
  }
  function withPictures(code, added) {
    code = code.replace(/<(img|audio|video|source|track|iframe)\b[^>]*>/gi, function (tag) {
      return tag.replace(/(\s(?:src|poster)\s*=\s*)(["'])(.*?)\2/gi, function (all, before, quote, value) {
        var v = value.trim(), url = addedUrl(v, added) || sampleUrl(v);
        return url ? before + quote + url + quote : all;
      });
    });
    // CSS (HTML Course 2): url("star.svg") in a <style> block or a style attribute finds the same pictures
    return code.replace(/url\(\s*(["']?)([^"')]+?)\1\s*\)/gi, function (all, quote, value) {
      var v = value.trim(), url = addedUrl(v, added) || sampleUrl(v);
      return url ? "url(" + (quote || '"') + url + (quote || '"') + ")" : all;
    });
  }

  /* Links in the preview. The preview is a page inside the course page, so two things need help:
       - a link that jumps to a place on the same page (href="#facts") would load this whole website inside the preview.
         <base href="about:srcdoc"> makes it jump inside the preview instead;
       - a link to another website or file must not leave the editor. Its href is swapped for a jump to a short note that
         says where the link would go and whether it would open in a new tab. The note is shown with CSS only (:target),
         because the preview cannot run scripts. Jump links (href="#...") are left alone. */
  function withBase(code) {
    var base = "<base href=\"about:srcdoc\">";
    if (/<head\b[^>]*>/i.test(code)) { return code.replace(/<head\b[^>]*>/i, function (m) { return m + base; }); }
    if (/<html\b[^>]*>/i.test(code)) { return code.replace(/<html\b[^>]*>/i, function (m) { return m + "<head>" + base + "</head>"; }); }
    var doctype = /^\s*<!doctype[^>]*>/i.exec(code);   // the base tag must not come before the doctype, or the page is drawn in an older mode
    return doctype ? doctype[0] + base + code.slice(doctype[0].length) : base + code;
  }
  var NOTE_STYLE = "<style>hc-note{display:none}hc-note:target{display:block;position:fixed;left:6px;right:6px;bottom:6px;z-index:2147483647;" +
    "box-sizing:border-box;padding:10px 12px;border-radius:8px;background:#1e3a8a;color:#fff;font:16px/1.4 Arial,Helvetica,sans-serif;" +
    "text-align:left;box-shadow:0 2px 8px rgba(0,0,0,.4)}hc-note b{word-break:break-all}</style>";
  // pages (HTML Course 2): the names of the learner's own pages (file tabs). A link to one of them gets data-hc-page, and the
  // editor opens that page in the preview when it is clicked (see makeEditor, watchPreview).
  function withLinks(code, pages) {
    var notes = [];
    // <base target="..."> in the head (Section 9): the target of every link that has none of its own
    var baseTag = /<base\b[^>]*\starget\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))/i.exec(code);
    var baseTarget = baseTag ? (baseTag[1] || baseTag[2] || baseTag[3] || "").trim() : "";
    var out = code.replace(/<a\b[^>]*>/gi, function (tag) {
      var own = /\starget\s*=/i.test(tag) ? tag : baseTarget ? tag.replace(/^<a\b/i, "<a target=\"" + baseTarget + "\"") : tag;
      var newTab = /\starget\s*=\s*["']?_blank/i.test(own);
      var named = /\starget\s*=\s*["']?([^"'\s>_][^"'\s>]*)/i.exec(own);   // target="news": a named window
      // The preview may not open windows, so a target would make the click do nothing: it is left out of the preview only
      tag = tag.replace(/\starget\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/gi, "");
      return tag.replace(/(\shref\s*=\s*)(["'])(.*?)\2/i, function (all, before, quote, value) {
        var v = value.trim();
        if (v.charAt(0) === "#") { return all; }
        var page = v.replace(/^\.\//, "").split("#")[0];
        if (pages && pages.indexOf(page) !== -1) { return before + quote + "#hc-goto" + quote + " data-hc-page=" + quote + page + quote; }
        var id = "hc-link-" + (notes.length + 1);
        var where = /^mailto:/i.test(v)
          ? "On a real page, this link would open the visitor's email app, with a new email to this address."
          : "In this editor, links do not leave your page. On a real page, this link would open in " +
            (newTab ? "a <b>new tab</b>" : named ? "the window named <b>" + escapeHtml(named[1]) + "</b>" : "the <b>same tab</b>") + ".";
        notes.push("<hc-note id=\"" + id + "\"><b>" + (v ? v.replace(/</g, "&lt;").replace(/>/g, "&gt;") : "(no address)") + "</b><br>" +
          where + " <a href=\"#hc-close\" style=\"color:#fde68a;white-space:nowrap\">Close</a></hc-note>");
        return before + quote + "#" + id + quote;
      });
    });
    // The preview may not open windows, so a base target is left out of the preview too (the notes above already use it)
    out = out.replace(/<base\b[^>]*>/gi, function (tag) { return tag.replace(/\starget\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/gi, ""); });
    return notes.length ? out + NOTE_STYLE + notes.join("") : out;
  }

  /* HTML Course 2: a website of several files. files: { "index.html": "...", "styles.css": "...", "about.html": "..." }.
     A <link rel="stylesheet" href="styles.css"> to one of the files is swapped for a <style> holding that file, so the page
     looks as it would on a real web server. A link to a file that is not there is left alone (Check your code explains it). */
  function cleanPath(v) { return v.trim().replace(/^\.\//, ""); }
  function withStylesheets(code, files) {
    if (!files) { return code; }
    return code.replace(/<link\b[^>]*>/gi, function (tag) {
      var h = /\shref\s*=\s*(["'])(.*?)\1/i.exec(tag);
      if (!h || !/\srel\s*=\s*["']?stylesheet/i.test(tag)) { return tag; }
      var name = cleanPath(h[2]);
      return has(files, name) && /\.css$/i.test(name) ? "<style data-hc-file=\"" + escapeHtml(name) + "\">" + files[name].replace(/<\/style/gi, "<\\/style") + "</style>" : tag;
    });
  }
  function pageNames(files) { return files ? Object.keys(files).filter(function (k) { return /\.html?$/i.test(k); }) : null; }

  // The page the preview shows. With files, the stylesheets are put in and local page links marked.
  function buildPreview(code, files, pictures) {
    return withBase(withPictures(withLinks(withStylesheets(code, files), pageNames(files)), pictures));
  }

  /* "style" and "computed" checks need the styles the browser really uses, so the page is drawn in a hidden iframe.
     sandbox="allow-same-origin" without allow-scripts: this script can read the page, but the page's own scripts never run.
     width: how wide the page is drawn (800 unless an at_width check asks for another width). Calls back with its document,
     or null if it did not load within 3 seconds. */
  function drawHidden(code, callback, width) {
    var frame = document.createElement("iframe"), done = false;
    frame.setAttribute("sandbox", "allow-same-origin");
    frame.setAttribute("aria-hidden", "true");
    frame.tabIndex = -1;
    frame.style.cssText = "position:absolute;left:-10000px;top:0;width:" + (width || 800) + "px;height:600px;border:0;visibility:hidden";
    function finish(doc) {
      if (done) { return; }
      done = true;
      try { callback(doc); } finally { frame.remove(); }
    }
    frame.addEventListener("load", function () {
      var doc = null;
      try { doc = frame.contentDocument; } catch (e) { doc = null; }
      finish(doc && doc.body ? doc : null);
    });
    setTimeout(function () { finish(null); }, 3000);
    // Style checks never need the pictures or media themselves, and the page's load must not wait for them
    frame.srcdoc = code.replace(/<(img|audio|video|source|track|iframe)\b[^>]*>/gi, function (tag) { return tag.replace(/\s(src|poster)\s*=\s*(["']).*?\2/gi, ""); });
    document.body.appendChild(frame);
  }

  /* One "style" (or "computed") check on a drawn page. c: { selector, prop (a CSS property such as color, font-size, font-family,
     font-weight, font-style, display, border-top-style), count (how many matching elements must pass, default 1), and one test:
       is: a value such as "red", "#ff0000", "24px" or "flex". The browser turns it into its own form first, so red, #f00 and
           rgb(255, 0, 0) all match.
       changed: true passes when the value is not what the same tag has with no style (any colour the learner chose).
       contains: words the value must include, such as "arial" (capitals do not matter).
       min / max: numbers in px, for font-size, width, padding and so on.
       contrast: a number such as 4.5. Passes when the text colour and the background behind it (the nearest background
           colour on the element or the elements around it, or white) have at least that contrast ratio. Use prop "color". } */
  function styleOk(doc, c) {
    var win = doc.defaultView, list = [];
    try { list = Array.prototype.slice.call(doc.querySelectorAll(c.selector)); } catch (e) { return false; }
    function value(node) { return win.getComputedStyle(node).getPropertyValue(c.prop).trim(); }
    function rgbOf(text) {
      var m = /rgba?\(([^)]+)\)/.exec(text || "");
      if (!m) { return null; }
      var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);
      return p.length < 3 || p.slice(0, 3).some(isNaN) ? null : { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
    }
    function light(k) {   // how bright a colour is, from 0 (black) to 1 (white)
      function f(v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
      return 0.2126 * f(k.r) + 0.7152 * f(k.g) + 0.0722 * f(k.b);
    }
    function contrastOf(node) {
      var fg = rgbOf(win.getComputedStyle(node).getPropertyValue("color")), bg = { r: 255, g: 255, b: 255, a: 1 }, n = node;
      while (n && n.nodeType === 1) {
        var k = rgbOf(win.getComputedStyle(n).getPropertyValue("background-color"));
        if (k && k.a > 0.99) { bg = k; break; }
        n = n.parentNode;
      }
      if (!fg) { return 0; }
      var a = light(fg), b = light(bg);
      return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    }
    function probe(parent, tag, styleText) {   // a plain element in the same place, to see what a value turns into
      var p = doc.createElement(tag);
      if (styleText) { p.style.setProperty(c.prop, styleText); }
      parent.appendChild(p);
      var v = value(p);
      p.remove();
      return v;
    }
    var want = c.is != null ? probe(doc.body, "span", c.is) : null;
    var passing = list.filter(function (node) {
      if (c.contrast != null) { return contrastOf(node) >= c.contrast; }
      var v = value(node);
      if (want !== null) { return v === want; }
      if (c.changed) { return v !== probe(node.parentNode || doc.body, node.tagName.toLowerCase(), ""); }
      if (c.contains != null) { return v.toLowerCase().indexOf(String(c.contains).toLowerCase()) !== -1; }
      var num = parseFloat(v);
      return !isNaN(num) && (c.min == null || num >= c.min) && (c.max == null || num <= c.max);
    });
    return passing.length >= (c.count || 1);
  }

  /* The CSS of a page as a list of rules: { selectors: ["h1", "h2"], decls: { color: "red" }, media: "(max-width: 600px)" or "" }.
     It reads every <style> block and every linked stylesheet that is one of the files. */
  function squashCss(text) { return String(text).replace(/\s+/g, " ").replace(/\s*([,>+~(:)])\s*/g, "$1").trim().toLowerCase(); }
  // Selectors keep the spaces around a colon: "button :hover" and "button: hover" are not "button:hover"
  function squashSel(text) { return String(text).replace(/\s+/g, " ").replace(/\s*([,>+~()])\s*/g, "$1").trim().toLowerCase(); }
  function cssRules(css) {
    var rules = [], media = [];
    css = css.replace(/\/\*[\s\S]*?(\*\/|$)/g, " ");
    var re = /([^{}]*)\{|\}/g, m, body = null, sel = "";
    var depth = [];
    var last = 0;
    while ((m = re.exec(css)) !== null) {
      if (m[0] === "}") {
        if (body !== null) {
          var decls = {};
          css.slice(body, m.index).split(";").forEach(function (d) {
            var k = d.indexOf(":");
            if (k > 0) { decls[d.slice(0, k).trim().toLowerCase()] = d.slice(k + 1).replace(/!important/i, "").trim(); }
          });
          rules.push({ selectors: sel.split(",").map(squashSel).filter(Boolean), decls: decls, media: media.join(" and ") });
          body = null;
        } else { depth.pop(); media.pop(); }
        last = re.lastIndex;
        continue;
      }
      var head = m[1].trim();
      if (/^@/.test(head)) { depth.push(head); media.push(head.replace(/^@media\s*/i, "")); }
      else { sel = head; body = re.lastIndex; }
      last = re.lastIndex;
    }
    return rules;
  }
  function pageCss(code, files) {
    var out = [];
    stripComments(withStylesheets(code, files)).replace(/<style\b[^>]*>([\s\S]*?)<\/style\s*>/gi, function (all, css) { out.push(css); return all; });
    return out.join("\n");
  }

  /* checks: [{ type, label, fail, ... }]. Calls back with [{ ok, message }] in the same order. files (HTML Course 2) holds every file
     of the website by name; code is the main page. A check with "page" looks at that page instead, and css_rule / code_has /
     code_lacks with "file" look at that one file.
       code_has / code_lacks: { pattern, flags (default "i"), min (default 1), comments (true: look inside comments too), file }
       has, count: { selector, min (default 1, or 0 with max 0), max, text (the element must contain it; capitals and spaces do not matter) }
       valid: no problems found by Check your code (in every file of the website)
       style, computed: the style the browser really gives an element (see styleOk); "computed" is the HTML Course 2 name
       at_width: { width (px), then a computed check: selector, prop and one test }: the page drawn that wide, as on a phone
       css_rule: { selector, prop, value (optional, capitals and spaces do not matter) or contains, media (optional: the rule must
           be inside an @media whose condition contains this text), file (optional: only in this .css file) }
       attr: { selector, name, value (optional, exact) or contains }: an element has the attribute, such as colspan="2" or controls
       file_link: { href (optional) }: the page links to a stylesheet with a relative path (href="styles.css"), and the file exists
       meta: { name (a metatag name such as description or viewport) or charset: true, content (optional: words it must contain) } */
  var DRAWN = { style: 1, computed: 1, at_width: 1 };
  function runChecks(checks, code, callback, files) {
    var widths = [];
    checks.forEach(function (c) {
      if (DRAWN[c.type]) {
        var w = c.type === "at_width" ? c.width : 800;
        if (widths.indexOf(w) === -1) { widths.push(w); }
      }
    });
    var drawn = {}, pagesFor = {};
    checks.forEach(function (c) { pagesFor[c.page || ""] = true; });
    var jobs = [];
    Object.keys(pagesFor).forEach(function (page) {
      widths.forEach(function (w) { jobs.push({ page: page, width: w }); });
    });
    function next() {
      var job = jobs.shift();
      if (!job) { callback(markAll(checks, code, drawn, files)); return; }
      var src = job.page && files && has(files, job.page) ? files[job.page] : code;
      drawHidden(withStylesheets(src, files), function (doc) { drawn[job.page + "@" + job.width] = doc ? snapshot(doc, checks, job) : null; next(); }, job.width);
    }
    next();
  }
  // The answers a drawn page gives, worked out before the hidden iframe is removed
  function snapshot(doc, checks, job) {
    return checks.map(function (c) {
      if (!DRAWN[c.type] || (c.page || "") !== job.page || (c.type === "at_width" ? c.width : 800) !== job.width) { return null; }
      return styleOk(doc, c);
    });
  }

  function markAll(checks, code, drawn, files) {
    var docs = {};
    function docFor(page) {
      var key = page || "";
      if (!docs[key]) { docs[key] = new DOMParser().parseFromString(page && files && has(files, page) ? files[page] : code, "text/html"); }
      return docs[key];
    }
    function textFor(c) { return c.file && files && has(files, c.file) ? files[c.file] : c.page && files && has(files, c.page) ? files[c.page] : code; }
    var problems = null;
    return checks.map(function (c, k) {
      var ok = false, doc, list;
      if (c.type === "code_has" || c.type === "code_lacks") {
        var raw = textFor(c);
        var text = c.comments ? raw : /\.css$/i.test(c.file || "") ? raw.replace(/\/\*[\s\S]*?(\*\/|$)/g, " ") : stripComments(raw);
        var found = (text.match(new RegExp(c.pattern, (c.flags || "i").replace("g", "") + "g")) || []).length;
        ok = c.type === "code_has" ? found >= (c.min || 1) : found === 0;
      } else if (c.type === "has" || c.type === "count") {
        list = [];
        try { list = Array.prototype.slice.call(docFor(c.page).querySelectorAll(c.selector)); } catch (e) { list = []; }
        if (c.text) { list = list.filter(function (e) { return squash(e.textContent).indexOf(squash(c.text)) !== -1; }); }
        var least = c.min != null ? c.min : c.max === 0 ? 0 : 1;   // "max": 0 means "none of these"
        ok = list.length >= least && (c.max == null || list.length <= c.max);
      } else if (c.type === "valid") {
        problems = problems || siteProblems(code, files);
        ok = problems.length === 0;
      } else if (DRAWN[c.type]) {
        var d = drawn[(c.page || "") + "@" + (c.type === "at_width" ? c.width : 800)];
        ok = !!d && !!d[k];
      } else if (c.type === "css_rule" || c.type === "hover_rule") {   // hover_rule (CSS Basic): the same, on selector:hover
        var css = c.file && files ? (has(files, c.file) ? files[c.file] : "") : pageCss(textFor(c), files);
        var wantSel = squashSel(c.type === "hover_rule" ? c.selector + ":hover" : c.selector), wantProp = String(c.prop).toLowerCase();
        ok = cssRules(css).some(function (r) {
          if (r.selectors.indexOf(wantSel) === -1 || !has(r.decls, wantProp)) { return false; }
          if (c.media != null && squashCss(r.media).indexOf(squashCss(c.media)) === -1) { return false; }
          var v = squashCss(r.decls[wantProp]);
          if (c.value != null) { return v === squashCss(c.value); }
          if (c.contains != null) { return v.indexOf(squashCss(c.contains)) !== -1; }
          return true;
        });
      } else if (c.type === "attr") {
        list = [];
        try { list = Array.prototype.slice.call(docFor(c.page).querySelectorAll(c.selector)); } catch (e) { list = []; }
        ok = list.some(function (e) {
          if (!e.hasAttribute(c.name)) { return false; }
          var v = e.getAttribute(c.name).trim();
          if (c.value != null) { return v.toLowerCase() === String(c.value).toLowerCase(); }
          if (c.contains != null) { return v.toLowerCase().indexOf(String(c.contains).toLowerCase()) !== -1; }
          return true;
        });
      } else if (c.type === "file_link") {
        doc = docFor(c.page);
        ok = Array.prototype.some.call(doc.querySelectorAll("link[href]"), function (l) {
          if (!/\bstylesheet\b/i.test(l.getAttribute("rel") || "")) { return false; }
          var h = cleanPath(l.getAttribute("href"));
          if (absolutePath(h) || /^([a-z]+:|\/)/i.test(h)) { return false; }
          if (c.href != null && h !== c.href) { return false; }
          return !files || has(files, h);
        });
      } else if (c.type === "meta") {
        doc = docFor(c.page);
        var metas = Array.prototype.filter.call(doc.querySelectorAll("head meta, meta"), function (mt) {
          return c.charset ? mt.hasAttribute("charset") : (mt.getAttribute("name") || "").toLowerCase() === String(c.name).toLowerCase();
        });
        ok = metas.some(function (mt) {
          if (c.content == null) { return c.charset || !!(mt.getAttribute("content") || "").trim(); }
          var v = squash(c.charset ? mt.getAttribute("charset") : mt.getAttribute("content") || "");
          return String(c.content).toLowerCase().split(/\s*,\s*/).every(function (w) { return v.indexOf(squash(w)) !== -1; });
        });
      }
      return { ok: ok, message: ok ? "" : c.fail };
    });
  }

  // Check your code for every file of a website (or the one page): { file, line, html }, the main page first
  function siteProblems(code, files, main) {
    var out = checkCode(code, files).map(function (p) { p.file = main || ""; return p; });
    if (!files) { return out; }
    Object.keys(files).forEach(function (name) {
      if (name === main || (!main && files[name] === code)) { return; }
      var list = /\.css$/i.test(name) ? checkCss(files[name]) : /\.html?$/i.test(name) ? checkCode(files[name], files) : [];
      list.forEach(function (p) { p.file = name; out.push(p); });
    });
    return out;
  }

  /* ---------- 5. ZIP (HTML Course 2, Download ZIP): copied from makeZip in js/code-editor.js, a ZIP with no compression ---------- */

  var CRC_TABLE = (function () {
    var table = [];
    for (var n = 0; n < 256; n++) {
      var c = n;
      for (var k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    return table;
  })();

  function crc32(bytes) {
    var crc = 0xffffffff;
    for (var i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
  }

  // entries: [{ name, bytes (Uint8Array) }]. Returns a Uint8Array holding the ZIP file.
  function makeZip(entries) {
    var encoder = new TextEncoder();
    var now = new Date();
    var time = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    var date = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    var parts = [], central = [], offset = 0;

    function u16(v) { return [v & 255, (v >>> 8) & 255]; }
    function u32(v) { return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, (v >>> 24) & 255]; }

    entries.forEach(function (entry) {
      var name = encoder.encode(entry.name);
      var crc = crc32(entry.bytes);
      var size = entry.bytes.length;
      // bit 11 of the flags says the file name is UTF-8
      var local = [0x50, 0x4b, 3, 4].concat(u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc), u32(size), u32(size),
        u16(name.length), u16(0));
      parts.push(new Uint8Array(local), name, entry.bytes);
      central.push(new Uint8Array([0x50, 0x4b, 1, 2].concat(u16(20), u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc),
        u32(size), u32(size), u16(name.length), u16(0), u16(0), u16(0), u16(0), u32(0), u32(offset))), name);
      offset += local.length + name.length + size;
    });
    var centralSize = central.reduce(function (sum, p) { return sum + p.length; }, 0);
    var end = new Uint8Array([0x50, 0x4b, 5, 6].concat(u16(0), u16(0), u16(entries.length), u16(entries.length),
      u32(centralSize), u32(offset), u16(0)));
    var all = parts.concat(central, [end]);
    var out = new Uint8Array(all.reduce(function (sum, p) { return sum + p.length; }, 0));
    var at = 0;
    all.forEach(function (p) { out.set(p, at); at += p.length; });
    return out;
  }

  /* ---------- 4. The editor ---------- */

  var editorCount = 0;
  var LIVE_MS = 400;   // the preview updates this long after the last key

  // kit: helpers from js/py-course.js (el, progress, saveProgress, reveal, revealFinish, closeKeyboard, waitForSettle,
  // scrollFor, keyboardOpen, PHONE, COARSE, REDUCE). opts: { code, task, taskId, fileName, onPass }, as for the Python editor.
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task;
    // CSS Basic (data-course="css-course") uses every HTML Course 2 extra, plus: styles.css opens first and index.html is locked
    // (a task with "unlock" can change it), a Goal preview of the finished page, colour swatches and the hover hint.
    var CSSC = kit.course === "css-course";
    var C2 = kit.course === "html-course-2" || CSSC;   // HTML Course 2: file tabs, width buttons, the form catcher and a Save that makes a ZIP
    // JavaScript Basic (data-course="js-course", run by js/js-run.js). Console mode (no "files"): the code is script.js and its
    // output shows in a Console panel, run in a Web Worker. Page mode ("files" holds styles.css and script.js, the code is index.html):
    // script.js opens first, index.html and styles.css are locked, and the page runs in a preview that allows scripts but is not
    // the site's origin. A Stop button ends a run.
    var JSC = kit.course === "js-course" && !!window.JsRun, JR = window.JsRun;
    // SQL Basic, Intermediate and Advanced (data-course="sql-course", "sql-course-2" and "sql-course-3", run by js/sql-run.js and js/sql-worker.js): works like console mode, with the code in
    // query.sql and a Result panel (a table) in place of the console, a Tables panel and a Reset database button. Each editor has
    // its own database, made from opts.db or task.db (default shop-small) and kept between runs until Reset database.
    var SQLC = /^sql-course(-[23])?$/.test(kit.course) && !!window.SqlRun, SR = window.SqlRun;
    if (SQLC) { JSC = true; }   // every console-mode part of the editor is shared; the SQL parts below check SQLC first
    var PAGEJS = JSC && !SQLC && !!(opts.files && Object.keys(opts.files).length);
    // Markdown Basic (data-course="markdown-course", read by js/md-run.js): the code is page.md. Run turns it into a page for the same
    // preview (scripts stay off: sandbox=""). Extra parts: a Page / HTML switch over the preview, a Show spaces button, and long lines wrap.
    var MDC = kit.course === "markdown-course" && !!window.MdRun, MR = window.MdRun;
    // PHP Basic (data-course="php-course", run by js/php-run.js and js/php-worker.js): the code is index.php. Run sends it through real PHP in
    // a Web Worker. The preview has two views: Page (how it looks) and HTML sent (what the server sends). A Stop button ends a run, and PHP
    // (4 MB) downloads once, when the first editor of the page comes into view.
    // PHP and SQL ("php-course-2") is the same, with a shop database for the code to open and a third view, Database: the tables after the run.
    var PHPC = /^php-course(-2)?$/.test(kit.course) && !!window.PhpRun, PR = window.PhpRun, DBC = PHPC && kit.course === "php-course-2";
    if (DBC && !PR.hasShop) { PR.hasShop = true; PR.database({ "shop.db": "../files/sql-course/shop-small.db" + ((/\?.*$/.exec((document.querySelector("script[src*='php-run.js']") || {}).src || "") || [""])[0]) }); }
    var root = el("div", "ce py pc-editor pc-editor--html" + (MDC ? " hc-md ce--wrap" : "") + (PHPC ? " hc-php" : "") + (DBC ? " hc-db" : "") + (isTask ? " pc-editor--task" : "") + (C2 ? " hc-c2" : "") + (JSC ? " hc-js" + (PAGEJS ? " hc-js-page" : " hc-js-console") : "") + (SQLC ? " hc-sql" : ""));
    // File tabs: opts.files holds the other files of the website ({ "styles.css": "...", "about.html": "..." }); opts.code is the
    // main page. files is null for a page on its own (every HTML Course 1 editor).
    var mainName = opts.main || (MDC ? "page.md" : PHPC ? "index.php" : SQLC ? "query.sql" : JSC && !PAGEJS ? "script.js" : "index.html");
    var files = null, cur = mainName, previewPage = mainName;
    if (opts.files && Object.keys(opts.files).length) {
      files = {};
      files[mainName] = opts.code;
      Object.keys(opts.files).forEach(function (k) { if (k !== mainName) { files[k] = opts.files[k]; } });
    }
    var locked = {};   // CSS Basic: file name -> true for a file that is shown but cannot be changed
    if (CSSC && files && has(files, "styles.css")) {
      cur = "styles.css";
      if (!(opts.task && opts.task.unlock) && !opts.unlock) { locked[mainName] = true; }
    }
    if (PAGEJS && files && has(files, "script.js")) {
      cur = "script.js";
      if (!(opts.task && opts.task.unlock) && !opts.unlock) { locked[mainName] = true; if (has(files, "styles.css")) { locked["styles.css"] = true; } }
    }
    function isCss(name) { return /\.css$/i.test(name); }
    function isJs(name) { return /\.js$/i.test(name); }
    function isPhp(name) { return /\.php$/i.test(name); }
    function storeKey(name) { return name === mainName ? opts.taskId : opts.taskId + "|" + name; }

    // Buttons
    var bar = el("div", "pc-toolbar");
    var runBtn = el("button", "quiz-button py-run", "▶ Run");
    runBtn.type = "button";
    runBtn.title = SQLC ? "Run your query and show the result table" : JSC && !PAGEJS ? "Run your code and show its output in the console" : "Show your page in the preview";
    bar.appendChild(runBtn);
    var stopBtn = null;
    if (JSC || PHPC) {
      stopBtn = el("button", "quiz-button pdf-secondary hc-stopbtn", "■ Stop");
      stopBtn.type = "button";
      stopBtn.hidden = true;
      stopBtn.title = SQLC ? "Stop the query that is running" : "Stop the code that is running";
      bar.appendChild(stopBtn);
    }
    var dbName = SQLC ? String(opts.task && opts.task.db || opts.db || "shop-small") : "", dbKey = "ed" + n, dbBtn = null;
    // BIG: the big data set (Sections 3, 4, 5, 9), downloaded once for the whole page and read only, so it has no Reset database
    var BIG = SQLC && SR.needsData && SR.needsData(dbName);
    if (SQLC && !BIG) {   // Reset database: puts the shop data back as it was (Section 6 on changes the data)
      dbBtn = el("button", "quiz-button pdf-secondary hc-dbreset", "↺ Reset database");
      dbBtn.type = "button";
      dbBtn.title = "Put the database back as it was at the start";
      bar.appendChild(dbBtn);
    }
    // Add picture: shown when the code uses an img tag (or the task is about pictures). The picture is kept in memory under its file name.
    var pictures = {};
    var picInput = el("input", "visually-hidden py-fileinput");
    picInput.type = "file";
    picInput.id = "hc-pic-" + n;
    picInput.accept = "image/*";
    picInput.multiple = true;
    var picLabel = el("label", "quiz-button pdf-secondary hc-addpic", "Add picture");
    picLabel.htmlFor = picInput.id;
    picLabel.title = "Choose a picture from this device to use in your page";
    var PIC_CODE = MDC ? /!\[|<img\b/i : /<img\b/i;
    var wantsPictures = !!(opts.task && opts.task.pictures) || (!JSC && !PHPC && PIC_CODE.test(opts.code || ""));
    picLabel.hidden = !wantsPictures;
    bar.appendChild(picInput);
    bar.appendChild(picLabel);
    var submitBtn, saveBtn, fileInput;
    if (isTask) {
      submitBtn = el("button", "quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");   // gold while it is the next button to press
      submitBtn.type = "button";
      saveBtn = el("button", "quiz-button pdf-secondary", "Save");
      saveBtn.type = "button";
      saveBtn.title = PHPC ? "Save your code as a .php file on this device" : SQLC ? "Save your query as a .sql file on this device" : JSC ? "Save your code as a .js file on this device" : MDC ? "Save your Markdown as a .md file on this device" : "Save your page as an .html file on this device";
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file";
      fileInput.id = "hc-file-" + n;
      fileInput.accept = PHPC ? ".php,.txt,text/plain" : MDC ? ".md,.markdown,.txt,text/markdown,text/plain" : SQLC ? ".sql,.txt,text/plain" : JSC ? ".js,.txt,text/javascript,text/plain" : ".html,.htm,.txt,text/html,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id;
      upLabel.title = PHPC ? "Open a .php file from this device" : MDC ? "Open a .md file from this device" : SQLC ? "Open a .sql file from this device" : JSC ? "Open a .js file from this device" : "Open an .html file from this device";
      bar.appendChild(submitBtn);
      bar.appendChild(saveBtn);
      bar.appendChild(fileInput);
      bar.appendChild(upLabel);
    }
    var zipBtn = null;
    if (files) {   // a website of several files: Save makes one ZIP folder of every file, with the pictures (no separate Download ZIP button)
      zipBtn = saveBtn;
      if (!zipBtn) {
        zipBtn = el("button", "quiz-button pdf-secondary hc-zipbtn", "Save");
        zipBtn.type = "button";
        bar.appendChild(zipBtn);
      }
      zipBtn.title = "Save every file of your website, and its pictures, together in one ZIP folder";
    }
    // Full screen (tablets and larger): the editor, the preview and (in a task) the list of checks fill the window
    var fullBtn = el("button", "quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
    fullBtn.type = "button";
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = SQLC ? "Make the query box and the result bigger" : "Make the code box and the preview bigger";
    bar.appendChild(fullBtn);
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");

    // A heading above the code box, the same height as the Preview heading, so the two boxes start on the same line
    var codeHead = el("div", "hc-colhead hc-codehead");
    codeHead.appendChild(el("h3", "pc-label", MDC ? "Your Markdown" : "Your code"));
    root.appendChild(codeHead);
    var showSpaces = false;
    if (MDC) {   // Show spaces: every space in the code box as a dot, to see two spaces at the end of a line or how far a list is indented
      var spaceBtn = el("button", "hc-goalbtn hc-spacebtn", "Show spaces");
      spaceBtn.type = "button";
      spaceBtn.setAttribute("aria-pressed", "false");
      spaceBtn.title = "Show every space as a dot";
      spaceBtn.addEventListener("click", function () {
        showSpaces = !showSpaces;
        spaceBtn.setAttribute("aria-pressed", showSpaces ? "true" : "false");
        paint();
      });
      codeHead.appendChild(spaceBtn);
    }
    var tabBar = null;
    if (files) {
      tabBar = el("div", "hc-filetabs");
      tabBar.setAttribute("role", "tablist");
      tabBar.setAttribute("aria-label", "Files of your website");
      var order = Object.keys(files);
      if (CSSC) { order.sort(function (a, b) { return isCss(b) - isCss(a); }); }   // CSS Basic: the stylesheet tab first
      if (PAGEJS) { order.sort(function (a, b) { return isJs(b) - isJs(a); }); }   // JavaScript Basic: script.js first
      order.forEach(function (name) {
        var t = el("button", "hc-filetab" + (isCss(name) ? " hc-filetab--css" : "") + (isJs(name) ? " hc-filetab--js" : "") + (locked[name] ? " hc-filetab--locked" : ""), (locked[name] ? "🔒 " : "") + name);
        if (locked[name]) { t.title = name + " is given. You do not need to change it."; }
        t.type = "button";
        t.setAttribute("role", "tab");
        t.setAttribute("data-file", name);
        t.setAttribute("aria-selected", name === cur ? "true" : "false");
        t.addEventListener("click", function () { switchTo(name); });
        tabBar.appendChild(t);
      });
      codeHead.appendChild(tabBar);   // in the heading row, so the code box and the preview still start on the same line
    }

    // Code box: a transparent textarea over a coloured <pre>, with line numbers
    var panel = el("div", "ce-panel py-panel pc-panel");
    var gutter = el("pre", "ce-gutter");
    gutter.setAttribute("aria-hidden", "true");
    var wrap = el("div", "ce-codewrap");
    var pre = el("pre", "ce-highlight");
    pre.setAttribute("aria-hidden", "true");
    var area = el("textarea", "ce-area");
    area.setAttribute("aria-label", PHPC ? (isTask ? "Your PHP code" : "Example PHP code") : MDC ? (isTask ? "Your Markdown" : "Example Markdown") : SQLC ? (isTask ? "Your SQL query" : "Example SQL query") : JSC ? (isTask ? "Your JavaScript code" : "Example JavaScript code") : isTask ? "Your HTML code" : "Example HTML code");
    function labelArea() { if (files) { area.setAttribute("aria-label", (isTask ? "Your code: " : "Example code: ") + cur); } }
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    area.setAttribute("wrap", MDC ? "soft" : "off");
    wrap.appendChild(pre);
    wrap.appendChild(area);
    // Markdown Basic: long lines wrap. An invisible copy (.ce-measure, as in the Python Editor) counts the rows each line takes, so the
    // line numbers leave gaps. rows[i] is how many rows line i + 1 takes; rowsBefore(i) is how many rows come before it.
    var rows = null, measure = null;
    if (MDC) { measure = el("div", "ce-measure"); measure.setAttribute("aria-hidden", "true"); wrap.appendChild(measure); }
    function rowsBefore(i) { return rows ? rows.slice(0, i).reduce(function (a, b) { return a + b; }, 0) : i; }
    function countRows() {
      var cs = getComputedStyle(area), padL = parseFloat(cs.paddingLeft) || 0, padR = parseFloat(cs.paddingRight) || 0;
      var width = area.clientWidth - padL - padR;
      if (width <= 0) { rows = null; return; }   // the step is hidden: measured when it shows (ResizeObserver below)
      pre.style.paddingRight = (wrap.clientWidth - area.clientWidth + padR) + "px";
      measure.style.width = width + "px";
      ["fontFamily", "fontSize", "lineHeight", "letterSpacing", "tabSize"].forEach(function (k) { measure.style[k] = cs[k]; });
      measure.innerHTML = area.value.split("\n").map(function (l) { return "<div>" + (escapeHtml(l) || " ") + "</div>"; }).join("");
      var lh = parseFloat(cs.lineHeight) || 20;
      rows = Array.prototype.map.call(measure.children, function (d) { return Math.max(1, Math.round(d.offsetHeight / lh)); });
      measure.textContent = "";
    }
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    root.appendChild(panel);
    // CSS Basic: a line under the code box while a locked file is open, and the colour swatch row (click a colour in the code)
    var lockNote = null, swatch = null;
    if (CSSC || PAGEJS) {
      lockNote = el("p", "hc-locknote");
      lockNote.hidden = true;
      root.appendChild(lockNote);
    }
    if (CSSC) {
      swatch = el("p", "hc-swatch");
      swatch.hidden = true;
      swatch.setAttribute("aria-live", "polite");
      root.appendChild(swatch);
    }
    // SQL Basic: the Tables panel (the schema) under the code box: each table, its row count and its columns. Click a name to
    // put it in the query where the cursor is.
    var schemaBox = null, schemaList = null;
    if (SQLC) {
      schemaBox = el("details", "hc-schema");
      if (!kit.PHONE.matches) { schemaBox.open = true; }
      var schemaSum = el("summary", "hc-schema-title", "Tables in this database");
      schemaBox.appendChild(schemaSum);
      schemaList = el("div", "hc-schema-list");
      schemaList.appendChild(el("p", "hc-schema-note", "Loading the tables…"));
      schemaBox.appendChild(schemaList);
      schemaBox.appendChild(el("p", "hc-schema-note", "Click a name to add it to your query."));
    }
    root.appendChild(bar);      // the buttons sit under the code box, where the eyes are after typing
    root.appendChild(status);
    if (!kit.COARSE) { root.appendChild(el("p", "ce-keynote pc-keynote", "Tab adds two spaces. To move to the next button instead, press Esc, then Tab." + (JSC ? " Ctrl+Enter runs your code." : ""))); }
    var resetRow = null, resetBtn = null, undoBtn = null, beforeReset = null;
    if (isTask) {
      resetRow = el("p", "pc-reset-row");
      resetBtn = el("button", "py-linkbtn", "Reset code");
      resetBtn.type = "button";
      undoBtn = el("button", "py-linkbtn", "Undo reset");
      undoBtn.type = "button";
      undoBtn.hidden = true;
      resetRow.appendChild(resetBtn);
      resetRow.appendChild(undoBtn);
      root.appendChild(resetRow);
    }
    if (schemaBox) { root.appendChild(schemaBox); }   // SQL Basic: the Tables panel under the buttons

    // Phones: while the code box is being typed in, the button bar floats just above the keyboard (as in the Python course)
    var floatSpacer = null;
    function placeBar() {
      var vv = window.visualViewport;
      if (!vv || !floatSpacer) { return; }
      bar.style.top = Math.max(0, vv.offsetTop + vv.height - bar.offsetHeight) + "px";
    }
    function floatBar() {
      if (floatSpacer || !kit.PHONE.matches || !window.visualViewport || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      floatSpacer = el("div", "pc-toolbar-spacer");
      floatSpacer.style.height = (bar.offsetHeight + 8) + "px";
      bar.parentNode.insertBefore(floatSpacer, bar);
      bar.classList.add("pc-toolbar--float");
      placeBar();
    }
    function unfloatBar() {
      if (!floatSpacer) { return; }
      floatSpacer.remove();
      floatSpacer = null;
      bar.classList.remove("pc-toolbar--float");
      bar.style.top = "";
    }
    function keepCaretVisible(smooth) {   // phones: keeps the line being typed above the keyboard and the floating bar
      if (!kit.PHONE.matches || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      var cs = getComputedStyle(area);
      var lh = parseFloat(cs.lineHeight) || 20;
      var row = rowsBefore(area.value.slice(0, area.selectionStart).split("\n").length - 1);
      var box = area.getBoundingClientRect();
      var lineTop = box.top + (parseFloat(cs.paddingTop) || 0) + row * lh - area.scrollTop;
      var y = kit.scrollFor({ top: lineTop - lh, bottom: lineTop + 2 * lh, height: 3 * lh }, floatSpacer ? bar.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () {
      setTimeout(floatBar, 400);
      kit.waitForSettle(function () { floatBar(); keepCaretVisible(true); });
    });
    area.addEventListener("input", function () { requestAnimationFrame(function () { keepCaretVisible(false); }); });
    area.addEventListener("blur", unfloatBar);
    bar.addEventListener("mousedown", function (e) { if (floatSpacer) { e.preventDefault(); } });
    if (window.visualViewport) {
      var syncBar = function () {
        if (floatSpacer && (document.activeElement !== area || !kit.keyboardOpen())) { unfloatBar(); }
        else if (floatSpacer) { placeBar(); }
        else if (document.activeElement === area) { floatBar(); }
      };
      window.visualViewport.addEventListener("resize", syncBar);
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    // Check your code (help box) and the preview
    var outWrap = el("div", "pc-outputs");
    var help = el("div", "py-help pc-help hc-help");
    help.hidden = true;
    help.setAttribute("role", "status");
    var helpTitle = el("h3", "py-help-title", MDC ? "Check your Markdown" : "Check your code");
    help.appendChild(helpTitle);
    var helpList = el("ul", "hc-help-list");
    help.appendChild(helpList);
    var gotoBtn = el("button", "quiz-button pdf-secondary py-goto");
    gotoBtn.type = "button";
    gotoBtn.hidden = true;
    help.appendChild(gotoBtn);
    outWrap.appendChild(help);
    var previewBox = el("div", "hc-previewbox");
    var pLabel = el("h3", "pc-label", "Preview");
    pLabel.id = "hc-preview-" + n;
    var frame = el("iframe", "hc-preview");
    frame.title = "Preview of your web page";
    frame.setAttribute("sandbox", "");   // the page cannot run scripts, open windows or reach this site
    // HTML Course 2: this script reads the page (allow-same-origin, still no scripts) to catch forms and links to the learner's
    // other pages, and allow-forms lets a form check required boxes before it "sends"
    if (C2) { frame.setAttribute("sandbox", "allow-same-origin allow-forms"); }
    // The preview has no browser tab, so the page's <title> is shown beside the heading, drawn like a tab on top of the preview
    var previewHead = el("div", "hc-colhead");
    previewHead.appendChild(pLabel);
    previewBox.appendChild(previewHead);
    var tab = el("p", "hc-tab");
    tab.hidden = true;
    tab.appendChild(el("span", "visually-hidden", "Browser tab title: "));
    var tabText = el("span", "hc-tab-text");
    tab.appendChild(tabText);
    previewHead.appendChild(tab);
    // Side by side (1024px and up): the preview's heading row is made as tall as the code's (file tabs can wrap onto a second line),
    // so the code box and the preview start and end on the same line.
    if (window.ResizeObserver) {
      var syncHeads = function () { previewHead.style.minHeight = window.matchMedia("(min-width: 1024px)").matches ? codeHead.offsetHeight + "px" : ""; };
      new ResizeObserver(syncHeads).observe(codeHead);
      window.addEventListener("resize", syncHeads);
    }
    var frameWrap = el("div", "hc-framewrap");
    frameWrap.appendChild(frame);
    var mdHtml = null, dbBox = null;
    if (MDC || PHPC) {   // Page | HTML: the finished page, or the HTML that the Markdown or the PHP made
      mdHtml = el("pre", "hc-mdhtml");
      mdHtml.id = "hc-mdhtml-" + n;
      mdHtml.tabIndex = 0;
      mdHtml.hidden = true;
      frame.id = "hc-mdpage-" + n;
      frameWrap.appendChild(mdHtml);
      var viewBar = el("div", "hc-filetabs hc-mdviews");
      viewBar.setAttribute("role", "tablist");
      viewBar.setAttribute("aria-label", "What the preview shows");
      if (DBC) {
        dbBox = el("div", "hc-mdhtml hc-dbbox");
        dbBox.id = "hc-dbbox-" + n;
        dbBox.hidden = true;
        dbBox.setAttribute("role", "tabpanel");
        dbBox.setAttribute("aria-labelledby", "hc-mdview-" + n + "-2");
        dbBox.appendChild(el("p", "hc-sqlnote", "Press Run. Then this shows the tables in the database."));
        frameWrap.appendChild(dbBox);
      }
      var views = [["Page", frame], [PHPC ? "HTML sent" : "See the HTML", mdHtml]].concat(DBC ? [["Database", dbBox]] : []).map(function (v, k) {
        var b = el("button", "hc-filetab", v[0]);
        b.type = "button";
        b.id = "hc-mdview-" + n + "-" + k;
        b.setAttribute("role", "tab");
        b.setAttribute("aria-controls", v[1].id);
        b.setAttribute("aria-selected", k === 0 ? "true" : "false");
        b.addEventListener("click", function () {
          views.forEach(function (o) { o[0].setAttribute("aria-selected", o[0] === b ? "true" : "false"); o[1].hidden = o[0] !== b; });
        });
        viewBar.appendChild(b);
        return [b, v[1]];
      });
      mdHtml.setAttribute("role", "tabpanel");
      mdHtml.setAttribute("aria-labelledby", views[1][0].id);
      previewHead.appendChild(viewBar);
    }
    // PHP Basic, pages with a form: a pretend browser. Its address bar is part of the preview, and Send in the page runs the PHP file that
    // the form names, with the values (js/php-run.js, part 4). It shows as soon as the code has a form or uses $_GET or $_POST
    var webBar = null, webAddr = null, webBack = null, webPost = null, webOn = false, webAt = null, webPast = [];
    if (PHPC) {
      webBar = el("form", "hc-web");
      webBar.hidden = true;
      webBar.setAttribute("aria-label", "Pretend browser");
      webBack = webButton("←", "Back", function () { if (webPast.length) { openPage(webPast.pop(), true); } });
      webBack.disabled = true;
      webButton("↻", "Reload this page", function () { openPage(webAt || webStart(), true); });
      var webBox = el("label", "hc-web-box");
      webBox.appendChild(el("span", "visually-hidden", "Address: "));
      webBox.appendChild(el("span", "hc-web-host", PR.web.host + "/"));
      webAddr = el("input", "hc-web-addr");
      webAddr.type = "text";
      webAddr.autocomplete = "off";
      webAddr.spellcheck = false;
      webAddr.setAttribute("autocapitalize", "off");
      webAddr.setAttribute("autocorrect", "off");
      webAddr.setAttribute("enterkeyhint", "go");
      webAddr.value = opts.address || opts.task && opts.task.address || mainName;
      webBox.appendChild(webAddr);
      webBar.appendChild(webBox);
      var webGo = el("button", "hc-web-btn", "Go");
      webGo.type = "submit";
      webBar.appendChild(webGo);
      webBar.addEventListener("submit", function (e) { e.preventDefault(); kit.closeKeyboard(); openPage(PR.web.address(webAddr.value)); });
      previewBox.appendChild(webBar);
      webPost = el("p", "hc-web-post");   // goes under the page
      webPost.hidden = true;
      wantWeb();
    }
    function webButton(sign, name, fn) {
      var b = el("button", "hc-web-btn", sign);
      b.type = "button";
      b.title = name;
      b.setAttribute("aria-label", name);
      b.addEventListener("click", fn);
      webBar.appendChild(b);
      return b;
    }
    function webStart() { return PR.web.address(opts.address || opts.task && opts.task.address || mainName); }
    function wantWeb() {   // once it shows, it stays
      var all = files || {};
      webOn = webOn || !!opts.address || !!(opts.task && opts.task.address) || [opts.code, area && area.value].concat(Object.keys(all).map(function (k) { return all[k]; })).some(function (t) { return /<form\b|\$_(GET|POST|REQUEST)\b/i.test(t || ""); });
      webBar.hidden = !webOn;
      root.classList.toggle("hc-has-web", webOn);
      return webOn;
    }
    // Shows where the pretend browser is: the address, Back, and the values that were sent with POST
    // sent: the visit that the browser started with. went: the redirects after it, from header("Location: ...")
    // jar: the cookies that the browser keeps, { name: value }
    function drawWeb(sent0, went, jar) {
      var from = sent0 || webAt;
      went = went || [];
      var kept = Object.keys(jar || {});
      webAddr.value = webAt.file + (webAt.query ? "?" + webAt.query : "");
      webBack.disabled = !webPast.length;
      webPost.hidden = from.method !== "POST" && !went.length && !kept.length;
      webPost.textContent = "";
      if (webPost.hidden) { return; }
      var sent = Array.from(new URLSearchParams(from.body));
      if (from.method === "POST") {
        webPost.appendChild(el("strong", null, "Sent with POST: "));
        if (!sent.length) { webPost.appendChild(document.createTextNode("nothing")); }
      }
      sent.forEach(function (f, k) {
        var v = f[1].replace(/\s+/g, " ");
        webPost.appendChild(document.createTextNode(k ? ", " : ""));
        webPost.appendChild(el("code", null, f[0] + "=" + (/^(password|pass|pw|pin|token)$/i.test(f[0]) ? "•••" : v.length > 30 ? v.slice(0, 28) + "…" : v)));
      });
      went.forEach(function (w, k) {
        if (k || from.method === "POST") { webPost.appendChild(el("br")); }
        webPost.appendChild(el("strong", null, "Sent on: "));
        webPost.appendChild(el("code", null, w.from));
        webPost.appendChild(document.createTextNode(" told the browser to open "));
        webPost.appendChild(el("code", null, w.to));
      });
      if (kept.length) {
        if (webPost.firstChild) { webPost.appendChild(el("br")); }
        webPost.appendChild(el("strong", null, kept.length === 1 ? "Cookie in the browser: " : "Cookies in the browser: "));
        kept.forEach(function (n, k) {
          webPost.appendChild(document.createTextNode(k ? ", " : ""));
          webPost.appendChild(el("code", null, n + "=" + (jar[n].length > 12 ? jar[n].slice(0, 8) + "…" : jar[n])));
        });
      }
    }
    // Opens a page of the pretend website, as a link or a form does. stay: Back and Reload do not add to the list of visited pages
    function openPage(to, stay) {
      if (phpBusy || !to) { return; }
      if (to.outside) { say("That address is on another website. The pretend browser opens only the pages of this example.", true); return; }
      if (!stay && webAt) { webPast.push(webAt); }
      say("");
      startPhp(function (r) { phpSaid(r, showHelp()); }, to, true);
    }
    // Phones and tablets: scrolls the page so the form starts just under the site header while the visitor types in it. If the box is
    // further down than the free space, it scrolls on until the box is above the keyboard, with room for the next line.
    // A keyboard can take a second or more to open, so this waits for the screen to change size, not for a fixed time.
    var typeAt = null, typeTimer = null;   // typeAt: the lower edge of the box with the cursor, or null
    function showTyping(bottom) {
      typeAt = bottom;
      clearTimeout(typeTimer);
      if (typeAt !== null) { typeSoon(); }
    }
    function typeSoon() {
      if (typeAt === null) { return; }
      clearTimeout(typeTimer);
      typeTimer = setTimeout(function () { if (typeScroll()) { typeTimer = setTimeout(typeScroll, 700); } }, 200);   // the second time: the browser's own scrolling can stop the first
    }
    function typeScroll() {
      if (typeAt === null || !kit.keyboardOpen()) { return false; }
      var vv = window.visualViewport, header = document.querySelector(".site-header"), box = frame.getBoundingClientRect();
      var top = Math.max(vv ? vv.offsetTop : 0, header ? header.getBoundingClientRect().bottom : 0) + 6, end = vv ? vv.offsetTop + vv.height : window.innerHeight;
      var by = Math.max(box.top - top, box.top + Math.min(typeAt + 56, box.height) - end);
      if (Math.abs(by) > 8) { window.scrollBy({ top: by, behavior: kit.REDUCE ? "auto" : "smooth" }); }
      return true;
    }
    if (PHPC) {
      window.addEventListener("resize", typeSoon);
      if (window.visualViewport) { window.visualViewport.addEventListener("resize", typeSoon); }
    }
    function heard(d) {   // the visitor pressed Send, clicked a link or started to type in the preview
      if ("typing" in d) { showTyping(d.typing ? Number(d.bottom) || 0 : null); return; }
      showTyping(null);
      openPage(d.form ? PR.web.sending(webAt, String(d.method), String(d.action), d.fields) : PR.web.address(d.href, webAt));
    }

    var cover = el("p", "hc-cover");   // "Press Run" before the first run, then "Loading..." for a moment after each Run
    frameWrap.appendChild(cover);
    var widthRow = null, widthNote = null, shownWidth = 0;
    if (C2) {   // Phone / Tablet / Desktop: draw the page that wide, shrunk to fit the box, so media queries can be seen working
      widthRow = el("div", "hc-widths");
      widthRow.setAttribute("role", "group");
      widthRow.setAttribute("aria-label", "Preview width");
      [["Phone", 390], ["Tablet", 768], ["Desktop", 1280]].forEach(function (w) {
        var b = el("button", "hc-widthbtn", w[0]);
        b.type = "button";
        b.setAttribute("aria-pressed", "false");
        b.setAttribute("data-width", w[1]);
        b.title = "Show the page " + w[1] + " pixels wide, like a " + w[0].toLowerCase() + " screen";
        b.addEventListener("click", function () { setWidth(shownWidth === w[1] ? 0 : w[1]); });
        widthRow.appendChild(b);
      });
      widthNote = el("span", "hc-widthnote", "Fits the box");
      widthRow.appendChild(widthNote);
    }
    previewBox.appendChild(frameWrap);
    if (webPost) { previewBox.appendChild(webPost); }
    // CSS Basic: the hover hint (shown while the CSS has a :hover rule) and the Goal preview (a task's finished page, to match)
    var hoverHint = null, hoverOver = "the part you styled";
    if (CSSC) {
      (opts.task && opts.task.checks || []).forEach(function (c) { if (c.type === "hover_rule" && c.over) { hoverOver = c.over; } });
      hoverHint = el("p", "hc-hoverhint");
      hoverHint.hidden = true;
      hoverHint.textContent = (kit.COARSE ? "👆 Tap " : "🖱 Move your mouse over ") + hoverOver + " in the preview to see the hover style.";
      previewBox.appendChild(hoverHint);
    }
    if (CSSC && isTask && typeof opts.task.solution === "string" && opts.task.goal !== false) {
      var goalSite = {};
      goalSite[mainName] = opts.task.solution;
      Object.keys(opts.task.solutionFiles || {}).forEach(function (k) { goalSite[k] = opts.task.solutionFiles[k]; });
      var goalBox = el("div", "hc-goal");
      var goalHead = el("div", "hc-goalhead");
      goalHead.appendChild(el("h3", "pc-label", "Goal"));
      var goalBtn = el("button", "hc-goalbtn", "Hide goal");
      goalBtn.type = "button";
      goalBtn.setAttribute("aria-expanded", "true");
      goalHead.appendChild(goalBtn);
      goalBox.appendChild(goalHead);
      var goalWrap = el("div", "hc-goalwrap");
      var goalHover = (opts.task.checks || []).some(function (c) { return c.type === "hover_rule"; });
      var goalFrame = el("iframe", "hc-preview hc-goalframe" + (goalHover ? " is-live" : ""));
      goalFrame.title = "Goal: how your page should look when the task is done";
      goalFrame.setAttribute("sandbox", "");
      goalFrame.setAttribute("tabindex", "-1");
      goalFrame.srcdoc = buildPreview(goalSite[mainName], goalSite, {});
      goalWrap.appendChild(goalFrame);
      goalWrap.appendChild(el("p", "hc-goalnote", "Make your preview look like this. The goal cannot be changed." +
        (goalHover ? (kit.COARSE ? " Tap it" : " Move your mouse over it") + " to see the hover style." : "")));
      goalBox.appendChild(goalWrap);
      goalBtn.id = "hc-goalbtn-" + n;
      goalWrap.id = "hc-goal-" + n;
      goalBtn.setAttribute("aria-controls", goalWrap.id);
      goalBtn.addEventListener("click", function () {
        var show = goalWrap.hidden;
        goalWrap.hidden = !show;
        goalBtn.textContent = show ? "Hide goal" : "Show goal";
        goalBtn.setAttribute("aria-expanded", show ? "true" : "false");
      });
      previewBox.appendChild(goalBox);
    }
    // Under the preview, so the code box and the preview still start on the same line on laptops
    if (widthRow) { previewBox.appendChild(widthRow); }
    var formBox = null;
    if (C2) {
      formBox = el("div", "hc-formbox");
      formBox.hidden = true;
      formBox.setAttribute("role", "status");
      previewBox.appendChild(formBox);
    }
    // JavaScript Basic: the Console panel. Console mode shows it instead of the preview; page mode shows it under the preview.
    var conBlock = null, conBox = null;
    if (JSC) {
      conBlock = el("div", "hc-conblock");
      var conHead = el("div", "hc-colhead");
      var conLabel = el("h3", "pc-label", SQLC ? "Result" : "Console");
      conLabel.id = "hc-con-" + n;
      conHead.appendChild(conLabel);
      conBlock.appendChild(conHead);
      var conWrap = el("div", "hc-conwrap");
      conBox = el("div", SQLC ? "hc-sqlbox" : "py-console pc-console hc-console");
      conBox.setAttribute("role", SQLC ? "region" : "log");
      conBox.setAttribute("aria-labelledby", conLabel.id);
      conBox.tabIndex = 0;
      conWrap.appendChild(conBox);
      conBlock.appendChild(conWrap);
      if (!PAGEJS) {
        cover = el("p", "hc-cover hc-concover");   // "Press Run" and "Loading..." sit over the console instead of a preview
        conWrap.appendChild(cover);
        conBlock.appendChild(el("p", "hc-preview-note", SQLC ? "The result table shows the rows your query finds (the first " + SR.CAP + "). Press ▶ Run to run your latest query."
          : "The console shows what your code writes with console.log. Press ▶ Run to run your latest code."));
      } else {
        conBlock.appendChild(el("p", "hc-preview-note", "Messages from console.log in script.js show here."));
      }
    }
    if (!JSC || PAGEJS) {
      previewBox.appendChild(el("p", "hc-preview-note", PHPC ? "Page is how it looks in a browser. HTML sent is what the server sends." + (DBC ? " Database shows the tables after your code has run." : "") + (webOn ? " You can fill in the form and send it: nothing leaves this device." : "")
        : MDC ? "This is your Markdown as a finished page. Press ▶ Run to see your latest changes."
        : "This is how a browser shows your page. Press ▶ Run to see your latest code."));
      if (conBlock) { previewBox.appendChild(conBlock); }
      outWrap.appendChild(previewBox);
    } else {
      outWrap.appendChild(conBlock);
    }
    var PRESS = SQLC ? "Press ▶ Run to run your query." : JSC && !PAGEJS ? "Press ▶ Run to run your code." : "Press ▶ Run to see your page.";
    root.appendChild(outWrap);

    var result = null;
    if (isTask) {
      result = el("div", "pc-result");
      result.hidden = true;
      result.tabIndex = -1;
      root.appendChild(result);
    }
    // The big data set box, above the editor: a Download button, then a progress bar, then it hides (or an error and Try again)
    var dataBox = null;
    if (BIG) {
      dataBox = el("div", "hc-sqldata");
      dataBox.setAttribute("aria-live", "polite");
      mount.appendChild(dataBox);
    }
    // PHP Basic: the download of PHP, above the editor. It shows only while PHP downloads, or when that failed
    var phpBox = null, phpBusy = false, phpLast = null;
    if (PHPC) {
      phpBox = el("div", "hc-sqldata hc-phpdata");
      phpBox.hidden = true;
      mount.appendChild(phpBox);
      PR.watch(drawPhp);
    }
    mount.appendChild(root);
    if (PHPC) {   // a lesson with no code on the screen downloads nothing
      if (window.IntersectionObserver) {
        var seen = new IntersectionObserver(function (list) { if (list.some(function (x) { return x.isIntersecting; })) { seen.disconnect(); if (PR.state().state === "none") { PR.load(); } } });
        seen.observe(root);
      } else { PR.load(); }
    }
    function drawPhp(st) {
      var bad = st.state === "failed", busy = st.state === "loading" && st.total > 0;
      phpBox.hidden = !bad && !busy;
      phpBox.classList.toggle("is-err", bad);
      if (busy) {
        var bar3 = phpBox.querySelector("progress"), pct = Math.min(100, Math.round(st.loaded / st.total * 100));
        if (!bar3) {
          phpBox.textContent = "";
          phpBox.appendChild(el("p", "hc-sqldata-text"));
          bar3 = el("progress", "hc-sqldata-bar");
          bar3.max = 100;
          bar3.setAttribute("aria-label", "Download progress");
          phpBox.appendChild(bar3);
          phpBox.appendChild(el("p", "hc-sqldata-note", "This happens once. Your browser keeps PHP for next time. You can read on while you wait."));
        }
        phpBox.firstChild.textContent = "Downloading PHP: " + mb(st.loaded) + " of " + mb(st.total);
        bar3.value = pct;
      }
      if (bad) {
        phpBox.textContent = "";
        phpBox.appendChild(el("p", "hc-sqldata-text is-err", st.message));
        var retry = el("button", "quiz-button hc-sqldata-go", "Try again");
        retry.type = "button";
        retry.addEventListener("click", function () { PR.load(); });
        phpBox.appendChild(retry);
      }
    }
    function mb(bytes) { return (bytes / 1048576).toFixed(1) + " MB"; }
    function drawData(st) {
      if (!dataBox) { return; }
      dataBox.textContent = "";
      dataBox.classList.toggle("is-err", st.state === "error");
      if (st.state === "ready" || st.state === "checking") { dataBox.hidden = true; return; }
      dataBox.hidden = false;
      if (st.state === "loading") {
        var pct = st.total ? Math.min(100, Math.round(st.loaded / st.total * 100)) : 0;
        dataBox.appendChild(el("p", "hc-sqldata-text", pct >= 100 ? "Opening the data set…" : "Downloading the data set: " + mb(st.loaded) + " of " + mb(st.total) + " (" + pct + "%)"));
        var bar2 = el("progress", "hc-sqldata-bar");
        bar2.max = 100;
        bar2.value = pct;
        bar2.setAttribute("aria-label", "Download progress");
        dataBox.appendChild(bar2);
        return;
      }
      var p = el("p", "hc-sqldata-text" + (st.state === "error" ? " is-err" : ""));
      if (st.state === "error") { p.textContent = st.message; }
      else { p.innerHTML = "<strong>Big data set:</strong> this lesson searches the shop's big data: 1,000 games, 20,000 customers and 100,000 orders."; }
      dataBox.appendChild(p);
      var go = el("button", "quiz-button hc-sqldata-go", st.state === "error" ? "Try again" : "Download the data set (" + SR.dataLabel(dbName) + ")");
      go.type = "button";
      go.addEventListener("click", function () { SR.download(dbName); });
      dataBox.appendChild(go);
      if (st.state !== "error") { dataBox.appendChild(el("p", "hc-sqldata-note", "On a phone, use Wi-Fi if you can. The data is saved in your browser, so you only download it once. Pressing Run downloads it too.")); }
    }

    var errorLines = [];
    function paint() {
      if (MDC) { countRows(); }
      pre.innerHTML = (isPhp(cur) && PHPC ? PR.colour(area.value, colourHtml) : MDC ? MR.colour(area.value, showSpaces) : SQLC ? SR.colour(area.value) : isCss(cur) ? colourCss(area.value) : isJs(cur) ? colourJs(area.value) : colourHtml(area.value)) + "\n";
      var count = area.value.split("\n").length, nums = [];
      for (var i = 1; i <= count; i++) { nums.push(errorLines.indexOf(i) !== -1 ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); if (rows) { nums[i - 1] += "\n".repeat(rows[i - 1] - 1); } }
      gutter.innerHTML = nums.join("\n");
      root.style.setProperty("--pc-lines", Math.max(6, Math.min(18, rowsBefore(count) + 1)));
      sync();
    }
    function sync() {
      pre.scrollTop = area.scrollTop;
      pre.scrollLeft = area.scrollLeft;
      gutter.scrollTop = area.scrollTop;
    }
    function typeText(text) {
      var done = false;
      try { done = document.execCommand("insertText", false, text); } catch (e) { done = false; }
      if (!done) {
        area.setRangeText(text, area.selectionStart, area.selectionEnd, "end");
        area.dispatchEvent(new Event("input", { bubbles: true }));
      }
    }
    if (MDC && window.ResizeObserver) {   // the box shows, or changes width: the rows are counted again
      var areaWidth = 0;
      new ResizeObserver(function () { if (area.clientWidth !== areaWidth) { areaWidth = area.clientWidth; paint(); } }).observe(area);
    }
    var escapeArmed = false;
    area.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(); return; }
      if (area.readOnly) { return; }   // a locked file: Tab moves on, nothing is typed
      if (e.key === "Escape") { escapeArmed = true; return; }
      if (e.key === "Tab" && !e.ctrlKey && !e.altKey && !e.metaKey) {
        if (escapeArmed) { escapeArmed = false; return; }
        e.preventDefault();
        if (e.shiftKey) {
          var start = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
          var spaces = /^ {0,2}/.exec(area.value.slice(start))[0].length;
          if (spaces) {
            var keep = area.selectionStart;
            area.setSelectionRange(start, start + spaces);
            typeText("");
            area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
          }
        } else { typeText("  "); }
        return;
      }
      // Enter keeps the indent, and adds two spaces after an opening tag that is not closed on the same line (such as <body>)
      if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.ctrlKey && !e.metaKey && !e.isComposing) {
        var lineStart = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
        var before = area.value.slice(lineStart, area.selectionStart);
        var indent = /^[ \t]*/.exec(before)[0];
        var open = /<([a-z][a-z0-9]*)\b[^>]*>\s*$/i.exec(before);
        if (MDC) { open = null; }
        if (PHPC && isPhp(cur) && /[{([]\s*$/.test(before)) { indent += "  "; }
        if (isJs(cur) || isCss(cur) || SQLC) { open = null; if (/[{([]\s*$/.test(before)) { indent += "  "; } }
        if (open && VOID.indexOf(open[1].toLowerCase()) === -1 && !/\/>\s*$/.test(before) &&
            !new RegExp("</" + open[1] + "\\s*>", "i").test(before)) { indent += "  "; }
        e.preventDefault();
        typeText("\n" + indent);
        return;
      }
      escapeArmed = false;
    });
    area.addEventListener("blur", function () { escapeArmed = false; });
    area.addEventListener("scroll", sync);

    // The preview. The page is only drawn when Run (or Submit) is pressed, never while typing.
    var hasRun = false, runTimer = null;
    function render() {
      clearTimeout(runTimer);
      hasRun = true;
      cover.hidden = true;
      status.classList.remove("is-loading");
      runNext(false);
      syncFiles();
      if (files && !isCss(cur)) { previewPage = cur; }
      var page = MDC ? MR.page(area.value) : files ? files[previewPage] : area.value;
      if (mdHtml) { mdHtml.innerHTML = colourHtml(MR.toHtml(area.value)); }
      if (formBox) { formBox.hidden = true; }
      frame.srcdoc = C2 ? buildPreview(page, files, pictures) : withBase(withPictures(withLinks(page), pictures));
      var t = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(stripComments(page));
      var name = t ? t[1].replace(/\s+/g, " ").trim() : "";
      tabText.textContent = name;
      tab.hidden = !name;
      if (hoverHint) { hoverHint.hidden = !/:hover\b/i.test(files ? Object.keys(files).map(function (k) { return files[k]; }).join("\n") : area.value); }
    }
    area.addEventListener("input", function () {
      if (picLabel.hidden && !PHPC && PIC_CODE.test(area.value)) { picLabel.hidden = false; }
      if (errorLines.length) { errorLines = []; }
      paint();
      runNext(true);
      if (files) { files[cur] = area.value; }
      if (isTask) { kit.progress.code[storeKey(cur)] = area.value; kit.saveProgress(true); }
    });

    // Orange marks Run as the next button to press while the code has changed since the last run (js/py-course.js update()).
    function runNext(on) {
      if (on === runBtn.hasAttribute("data-runfirst")) { return; }
      if (on) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
      if (kit.refreshNext) { kit.refreshNext(); }
    }
    function setCode(code) {
      area.value = code;
      if (files) { files[cur] = code; }
      errorLines = [];
      area.scrollTop = 0;
      paint();
      if (!hasRun) { cover.textContent = PRESS; cover.hidden = false; }
      runNext(true);
      if (isTask) { kit.progress.code[storeKey(cur)] = code; kit.saveProgress(); }
    }
    // CSS Basic colour swatch: click (or move the cursor onto) a colour value such as red, #ff8800, rgb(...) or hsl(...) to see
    // the colour and the same colour written as hex, rgb and hsl. Read-only help: the code is not changed.
    var swatchCtx = null;
    function readColour(word) {   // the browser's own reading of a colour, or null if the word is not a colour
      if (/^(currentcolor|inherit|initial|unset|revert|none|auto)$/i.test(word)) { return null; }
      try { swatchCtx = swatchCtx || document.createElement("canvas").getContext("2d"); } catch (e) { return null; }
      if (!swatchCtx) { return null; }
      swatchCtx.fillStyle = "#010203"; swatchCtx.fillStyle = word; var a = String(swatchCtx.fillStyle);
      swatchCtx.fillStyle = "#040506"; swatchCtx.fillStyle = word; var b = String(swatchCtx.fillStyle);
      if (a !== b) { return null; }
      var m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(a);
      if (m) { return { r: parseInt(m[1], 16), g: parseInt(m[2], 16), b: parseInt(m[3], 16), a: 1 }; }
      m = /rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+))?\s*\)/i.exec(a);
      return m ? { r: +m[1], g: +m[2], b: +m[3], a: m[4] == null ? 1 : +m[4] } : null;
    }
    function hslOf(c) {
      var r = c.r / 255, g = c.g / 255, b = c.b / 255, max = Math.max(r, g, b), min = Math.min(r, g, b), l = (max + min) / 2, h = 0, sat = 0;
      if (max !== min) {
        var d = max - min;
        sat = l > 0.5 ? d / (2 - max - min) : d / (max + min);
        h = max === r ? (g - b) / d + (g < b ? 6 : 0) : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
        h *= 60;
      }
      return "hsl(" + Math.round(h) + ", " + Math.round(sat * 100) + "%, " + Math.round(l * 100) + "%)";
    }
    var COLOUR_WORD = /#[0-9a-f]{3,8}\b|(?:rgb|hsl)a?\([^)]*\)|[a-z]{3,}/gi;
    function showSwatch() {
      if (!swatch || area.readOnly) { return; }
      var v = area.value, at = area.selectionStart, ls = v.lastIndexOf("\n", at - 1) + 1, le = v.indexOf("\n", at);
      if (le === -1) { le = v.length; }
      var line = v.slice(ls, le), col = at - ls, m, word = null;
      COLOUR_WORD.lastIndex = 0;
      while ((m = COLOUR_WORD.exec(line)) !== null) {
        if (col >= m.index && col <= m.index + m[0].length && line.slice(0, m.index).indexOf(":") !== -1) { word = m[0]; break; }
      }
      var c = word && readColour(word);
      if (!c) { swatch.hidden = true; return; }
      var hex = "#" + [c.r, c.g, c.b].map(function (x) { return (x < 16 ? "0" : "") + x.toString(16); }).join("");
      swatch.innerHTML = "";
      var chip = el("span", "hc-swatch-chip");
      chip.style.background = "rgba(" + c.r + ", " + c.g + ", " + c.b + ", " + c.a + ")";
      chip.setAttribute("aria-hidden", "true");
      swatch.appendChild(chip);
      swatch.appendChild(el("span", "hc-swatch-text",
        word + " = " + hex + " = rgb(" + c.r + ", " + c.g + ", " + c.b + ") = " + hslOf(c) + (c.a < 1 ? " (see-through: alpha " + c.a + ")" : "")));
      swatch.hidden = false;
    }
    if (swatch) {
      area.addEventListener("click", showSwatch);
      area.addEventListener("keyup", function (e) { if (/^(Arrow|Home|End)/.test(e.key)) { showSwatch(); } });
      area.addEventListener("input", function () { swatch.hidden = true; });
    }

    // Files: keep the open tab's text in files, open another tab, and read or replace the whole website (Reset, the help ladder)
    function syncFiles() { if (files) { files[cur] = area.value; } }
    function mainCode() { syncFiles(); return files ? files[mainName] : area.value; }
    function switchTo(name, keepLines) {
      if (!files || !has(files, name) || name === cur) { return; }
      syncFiles();
      cur = name;
      area.value = files[cur];
      if (!keepLines) { errorLines = []; }
      area.scrollTop = 0;
      labelArea();
      tabBar.querySelectorAll(".hc-filetab").forEach(function (t) { t.setAttribute("aria-selected", t.getAttribute("data-file") === cur ? "true" : "false"); });
      if (fileInput) { fileInput.accept = isPhp(cur) ? ".php,.txt,text/plain" : isCss(cur) ? ".css,text/css,text/plain" : isJs(cur) ? ".js,.txt,text/javascript,text/plain" : ".html,.htm,.txt,text/html,text/plain"; }
      applyLock();
      paint();
    }
    // CSS Basic: a locked file can be read and run but not typed in
    function applyLock() {
      var lk = !!locked[cur];
      area.readOnly = lk;
      root.classList.toggle("hc-is-locked", lk);
      if (lockNote) {
        lockNote.hidden = !lk;
        lockNote.textContent = PAGEJS ? "🔒 " + cur + " is given. You do not need to change it. Write your code in the script.js tab."
          : "🔒 " + cur + " holds the page's HTML. You do not need to change this. Write your CSS in the styles.css tab.";
      }
      if (swatch && lk) { swatch.hidden = true; }
      [saveBtn, upLabel].forEach(function (b) { if (b) { b.hidden = lk; } });
    }
    function getSite() { syncFiles(); var all = {}; if (files) { Object.keys(files).forEach(function (k) { all[k] = files[k]; }); } else { all[mainName] = area.value; } return all; }
    function setSite(all) {
      if (!files) { setCode(all[mainName] != null ? all[mainName] : area.value); return; }
      var keep = cur;
      Object.keys(files).forEach(function (k) {
        if (all[k] == null) { return; }
        files[k] = all[k];
        if (isTask) { kit.progress.code[storeKey(k)] = all[k]; }
      });
      area.value = files[keep];
      errorLines = [];
      paint();
      if (!hasRun) { cover.textContent = PRESS; cover.hidden = false; }
      runNext(true);
      if (isTask) { kit.saveProgress(); }
    }

    function goToLine(line) {
      var lines = area.value.split("\n");
      line = Math.max(1, Math.min(line, lines.length));
      var start = 0;
      for (var i = 0; i < line - 1; i++) { start += lines[i].length + 1; }
      area.focus();
      area.setSelectionRange(start, start + lines[line - 1].length);
      var lh = parseFloat(getComputedStyle(area).lineHeight) || 20;
      area.scrollTop = Math.max(0, (rowsBefore(line - 1) - 2) * lh);
      sync();
    }
    gotoBtn.addEventListener("click", function () {
      var f = gotoBtn.getAttribute("data-file");
      if (f && files) { switchTo(f, true); }
      goToLine(Number(gotoBtn.getAttribute("data-line")) || 1);
    });

    function say(text, bad) {
      status.textContent = text;
      status.classList.toggle("ce-bad", !!bad);
    }

    // Add picture: read each chosen file, shrink big photos, and keep it under its own file name for Run
    function readPicture(file, done) {
      var small = file.size < 1200000 || /svg|gif/.test(file.type);
      var reader = new FileReader();
      reader.onload = function () {
        if (small) { done(reader.result); return; }
        var img = new Image();
        img.onload = function () {
          var k = Math.min(1, 1000 / Math.max(img.width, img.height));
          var c = document.createElement("canvas");
          c.width = Math.max(1, Math.round(img.width * k));
          c.height = Math.max(1, Math.round(img.height * k));
          c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
          done(c.toDataURL(file.type === "image/png" ? "image/png" : "image/jpeg", 0.85));
        };
        img.onerror = function () { done(null); };
        img.src = reader.result;
      };
      reader.onerror = function () { done(null); };
      reader.readAsDataURL(file);
    }
    picInput.addEventListener("change", function () {
      var files = Array.prototype.slice.call(picInput.files || []);
      picInput.value = "";
      files.forEach(function (file) {
        if (!/^image\//.test(file.type)) { say("\"" + file.name + "\" is not a picture. Choose a .jpg, .png, .gif or .svg file.", true); return; }
        readPicture(file, function (data) {
          if (!data) { say("Sorry, \"" + file.name + "\" could not be read. Try another picture.", true); return; }
          pictures[file.name] = data;
          var tip = /[A-Z ]/.test(file.name) ? " Tip: file names with capital letters or spaces are easy to get wrong. Rename the file with small letters and no spaces." : "";
          say("Added \"" + file.name + "\". " + (MDC ? "Write ![describe the picture](" + file.name + ")" : "In your code write src=\"" + file.name + "\"") + ", then press Run. Added pictures stay only while this page is open." + tip);
        });
      });
    });

    // Shows the Check your code box (at most 4 problems, the first gets "Show me line N"). Returns the number of problems.
    function showHelp() {
      if (PHPC) { return showPhpHelp(); }
      if (SQLC) { return showSqlHelp(); }
      if (JSC) { return showJsHelp(); }
      if (MDC) { return showMdHelp(); }
      var problems = C2 ? siteProblems(mainCode(), files, mainName) : checkCode(area.value);
      problems.forEach(function (p) { p.file = p.file || mainName; });
      helpList.textContent = "";
      errorLines = problems.filter(function (p) { return p.file === cur; }).map(function (p) { return p.line; });
      paint();
      if (!problems.length) { help.hidden = true; gotoBtn.hidden = true; return 0; }
      function where(p) { return files ? p.file + ", line " + p.line : "Line " + p.line; }
      problems.slice(0, 4).forEach(function (p) {
        var li = el("li");
        li.innerHTML = "<strong>" + escapeHtml(where(p)) + ":</strong> " + p.html;
        helpList.appendChild(li);
      });
      if (problems.length > 4) { helpList.appendChild(el("li", null, "…and " + (problems.length - 4) + " more. Fix these first, then click Run again.")); }
      gotoBtn.textContent = "Show me " + (files ? where(problems[0]) : "line " + problems[0].line);
      gotoBtn.setAttribute("data-line", problems[0].line);
      gotoBtn.setAttribute("data-file", files ? problems[0].file : "");
      gotoBtn.hidden = false;
      help.hidden = false;
      return problems.length;
    }

    // The yellow box for Markdown: marks that did not work (js/md-run.js), then tips, which are shown but not counted
    function showMdHelp() {
      var list = MR.problems(area.value), fixes = list.filter(function (p) { return !p.tip; });
      list = fixes.concat(list.filter(function (p) { return p.tip; }));
      helpList.textContent = "";
      errorLines = fixes.map(function (p) { return p.line; });
      paint();
      help.hidden = gotoBtn.hidden = !list.length;
      if (!list.length) { return 0; }
      list.slice(0, 4).forEach(function (p) {
        var li = el("li");
        li.innerHTML = "<strong>Line " + p.line + ":</strong> " + (p.tip ? "Tip: " : "") + p.html;
        helpList.appendChild(li);
      });
      if (list.length > 4) { helpList.appendChild(el("li", null, "…and " + (list.length - 4) + " more. Fix these first, then click Run again.")); }
      gotoBtn.textContent = "Show me line " + list[0].line;
      gotoBtn.setAttribute("data-line", list[0].line);
      gotoBtn.setAttribute("data-file", "");
      return fixes.length;
    }

    /* ---------- PHP Basic: running index.php (js/php-run.js) ---------- */
    // One PHP runs for the whole page, so a second editor waits for its turn. done() is called once the page is showing
    // to: the page to open in the pretend browser (with no "to", the page in its address bar)
    // visit: a page opened with Send, a link, Go, Back or Reload. It keeps the files that the site has saved (file_put_contents). Run starts with none
    function startPhp(done, to, visit) {
      clearTimeout(runTimer);
      syncFiles();
      var site = getSite(), job = { files: site, main: mainName };
      if (wantWeb()) {
        to = to || PR.web.address(webAddr.value) || webStart();
        if (to.outside) { to = webStart(); }
        webAt = to;
        drawWeb();
        job = { files: site, main: to.file, query: to.query, body: to.body, method: to.method, keep: !!visit && PR.disk === root };
        if (!has(site, to.file)) {   // what a real server answers
          finished({ html: "<h1>Not Found</h1><p>The server has no file with the name " + escapeHtml(to.file) + ".</p>", errors: [], ended: "", ms: 0, missing: to.file });
          return;
        }
      }
      var ready = PR.state().state === "ready";
      if (!ready) { cover.classList.remove("is-loading"); cover.textContent = "Getting PHP ready. Your code runs as soon as it is here."; cover.hidden = false; }
      function finished(r) {
        phpBusy = false;
        phpLast = r;
        stopBtn.hidden = true;
        cover.classList.remove("is-loading");
        if (r.ended === "engine" || r.ended === "stopped" && !hasRun) { cover.textContent = PRESS; cover.hidden = false; } else { cover.hidden = true; }
        if (r.ended !== "engine") {
          hasRun = true;
          runNext(false);
          if (webOn && r.at) { var began = webAt; webAt = r.at; drawWeb(began, r.went, r.cookies); }   // where the browser is after any redirects
          PR.show(frame, r.html, webOn ? heard : null);
          if (r.html) { mdHtml.innerHTML = colourHtml(r.html); } else { mdHtml.textContent = "(nothing was sent)"; }
          if (dbBox && !r.ended && !r.missing) {
            // Only the databases that the code names: the hotel project uses hotel.db, so shop.db would be in the way
            var used = (r.db || []).filter(function (f) { return Object.keys(site).some(function (n) { return site[n].indexOf(f.file) !== -1; }); });
            PR.showDb(dbBox, used.length ? used : r.db);
            if (webOn && r.db && r.db.length) {   // changes stay from page to page, so there is a way back to the start
              var again = el("button", "hc-dbbtn hc-dbreset", "Reset database");
              again.type = "button";
              again.addEventListener("click", function () { if (!phpBusy) { startPhp(function (r2) { phpSaid(r2, showHelp()); if (!r2.ended) { say("The database is as it was at the start."); } }, { file: webAt.file, query: webAt.query, method: "GET", body: "" }); } });
              var tables = dbBox.querySelector(".hc-dbbar");
              if (tables) { tables.after(again); } else { dbBox.appendChild(again); }
            }
          }
        }
        done(r);
      }
      if (!PR.run(job, finished)) { cover.hidden = true; submitDone(); say("Another example is still running. Wait a moment, then try again.", true); return; }
      PR.disk = root;   // whose saved files PHP has now: another example's files are never kept
      phpBusy = true;
      stopBtn.hidden = false;
    }
    function submitDone() { if (submitBtn) { submitBtn.disabled = false; } }
    // The yellow box for PHP: why the run was ended, or the errors PHP found, or tips for mistakes that give no error (not counted)
    function showPhpHelp() {
      var r = phpLast || { errors: [] }, site = getSite(), list = [], tips = false, open = webOn && webAt ? webAt.file : mainName;   // open: the page that ran
      if (r.ended) { if (r.ended !== "stopped" && r.ended !== "engine") { list = [{ line: 0, html: PR.ENDED[r.ended] }].concat(PR.tips(site[open], undefined, true, site).slice(0, 2)).map(inOpen); } }
      else if (r.missing) { list = [{ line: 0, html: "This site has no file with the name <code>" + escapeHtml(r.missing) + "</code>. Check the address, or the <code>action</code> of the form." }]; }
      else if (r.round) { list = [{ line: 0, html: "The pages send the browser round and round. Send it on only inside an <code>if</code>, such as after a form was sent." }]; }
      else if (r.errors.length) { list = PR.help(r.errors, site, r.db); }
      else { list = PR.tips(site[open], r.html, false, site, webOn && webAt, r.db).map(inOpen); (r.went || []).slice(0, 1).forEach(function (w) { if (w.from !== open) { list = PR.tips(site[w.from], undefined, false, site, null, r.db).map(function (p) { p.file = p.file || w.from; return p; }).concat(list); } }); list = list.slice(0, 3); tips = true; }
      function inOpen(p) { p.file = p.file || open; return p; }
      helpList.textContent = "";
      errorLines = tips ? [] : list.filter(function (p) { return (p.file || mainName) === cur; }).map(function (p) { return p.line; }).filter(Boolean);
      paint();
      help.hidden = !list.length;
      list.forEach(function (p) {
        var li = el("li");
        li.innerHTML = (p.line ? "<strong>" + escapeHtml((files ? (p.file || mainName) + ", line " : "Line ") + p.line) + ":</strong> " : "") + (tips ? "Tip: " : "") + p.html;
        helpList.appendChild(li);
      });
      var first = list.filter(function (p) { return p.line; })[0];
      gotoBtn.hidden = !first;
      if (first) {
        gotoBtn.textContent = "Show me line " + first.line;
        gotoBtn.setAttribute("data-line", first.line);
        gotoBtn.setAttribute("data-file", files ? first.file || mainName : "");
      }
      return tips ? 0 : list.length;
    }
    function phpSaid(r, count) {
      if (r.ended === "engine") { say(r.message, true); }
      else if (r.ended) { say(PR.ENDED[r.ended], r.ended !== "stopped"); }
      else { say(count ? "PHP found " + (count === 1 ? "a mistake" : count + " mistakes") + ". Read the yellow box." : "Your page is showing in the preview.", !!count); }
    }

    /* ---------- JavaScript Basic: running script.js (js/js-run.js) ---------- */
    var jsRun = null, jsLines = [], jsErr = null;
    function jsCode() { syncFiles(); return files ? files["script.js"] || "" : area.value; }
    function conLine(level, text) {
      var line = el("div", "hc-conline hc-con-" + level, text);
      conBox.appendChild(line);
      conBox.scrollTop = conBox.scrollHeight;
    }
    function buildPage(html) { return buildPreview(html, files, pictures); }
    function stopJs(quiet) {
      if (PHPC) { if (phpBusy) { PR.stop(); } return; }
      if (SQLC) { if (sqlBusy) { SR.stop(); } stopBtn.hidden = true; return; }
      if (jsRun) { jsRun.stop(); jsRun = null; }
      stopBtn.hidden = true;
      if (!quiet && PAGEJS) { frame.srcdoc = "<p style=\"font:16px sans-serif;color:#555\">Stopped. Press ▶ Run to start the page again.</p>"; }
    }
    // Runs the code; done() is called once a console program has finished (page mode: a moment after the page has loaded)
    function startJs(done) {
      if (SQLC) { return startSql(done); }
      stopJs(true);
      clearTimeout(runTimer);
      hasRun = true;
      cover.hidden = true;
      cover.classList.remove("is-loading");
      runNext(false);
      conBox.textContent = "";
      jsLines = [];
      jsErr = null;
      var finished = false;
      function finish() {
        if (finished) { return; }
        finished = true;
        if (!PAGEJS) {
          stopBtn.hidden = true;
          jsRun = null;
          if (!jsLines.length && !jsErr) { conLine("note", "Your code ran, but it did not show anything. Use console.log to show a message."); }
        }
        if (done) { done(); }
      }
      var on = {
        log: function (level, text) { if (level !== "note") { jsLines.push(text); } conLine(level, text); },
        clear: function () { conBox.textContent = ""; },
        error: function (err) {
          if (!jsErr) { jsErr = err; }
          conLine("err", JR.consoleText(err));
          if (PAGEJS && finished && err.name !== "Stopped") { showHelp(); }
        },
        done: finish
      };
      stopBtn.hidden = false;
      if (PAGEJS) {
        var page = files[mainName];
        jsRun = JR.runPage(frame, page, jsCode(), buildPage, on);
        var t = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(stripComments(page));
        tabText.textContent = t ? t[1].replace(/\s+/g, " ").trim() : "";
        tab.hidden = !tabText.textContent;
        setTimeout(finish, 500);
      } else {
        jsRun = JR.runConsole(jsCode(), on);
      }
    }
    // The yellow box for JavaScript: the error from the run first, then mistakes found by reading the code. Returns the number of
    // things to fix (tips, such as var instead of let, are shown but not counted).
    function showJsHelp() {
      var code = jsCode(), list = [];
      if (jsErr && jsErr.name !== "Stopped") { var x = JR.explain(jsErr, code); list.push({ line: x.line, html: x.html }); }
      JR.problems(code).forEach(function (p) {
        if (list.some(function (q) { return q.line === p.line; })) { return; }   // the run's own error already explains this line
        list.push({ line: p.line, html: (p.tip ? "Tip: " : "") + p.html, tip: !!p.tip });
      });
      helpList.textContent = "";
      var fixes = list.filter(function (p) { return !p.tip; });
      errorLines = cur === "script.js" || !files ? fixes.map(function (p) { return p.line; }).filter(Boolean) : [];
      paint();
      if (!list.length) { help.hidden = true; gotoBtn.hidden = true; return 0; }
      list.slice(0, 4).forEach(function (p) {
        var li = el("li");
        li.innerHTML = (p.line ? "<strong>" + escapeHtml((files ? "script.js, line " : "Line ") + p.line) + ":</strong> " : "") + p.html;
        helpList.appendChild(li);
      });
      if (list.length > 4) { helpList.appendChild(el("li", null, "…and " + (list.length - 4) + " more. Fix these first, then click Run again.")); }
      var first = list.filter(function (p) { return p.line; })[0];
      gotoBtn.hidden = !first;
      if (first) {
        gotoBtn.textContent = "Show me " + (files ? "script.js, line " : "line ") + first.line;
        gotoBtn.setAttribute("data-line", first.line);
        gotoBtn.setAttribute("data-file", files ? "script.js" : "");
      }
      help.hidden = false;
      return fixes.length;
    }
    /* ---------- SQL Basic: running query.sql (js/sql-run.js, js/sql-worker.js) ---------- */
    var sqlBusy = false, sqlLast = null;
    function cellText(v) { return v === null || v === undefined ? "NULL" : v instanceof Uint8Array ? "(data)" : String(v); }
    function nice(k) { return Number(k).toLocaleString("en-GB"); }
    // The Tables panel: one row per table (name and row count), then its columns (🔑 marks the primary key)
    function renderSchema(schema) {
      if (!schemaList || !schema) { return; }
      schemaList.textContent = "";
      if (!schema.tables.length) { schemaList.appendChild(el("p", "hc-schema-note", "This database has no tables yet.")); return; }
      if (schema.readOnly) { schemaList.appendChild(el("p", "hc-schema-note", "Read only: you can search this data, but not change it.")); }
      schema.tables.forEach(function (t) {
        var row = el("div", "hc-schema-table");
        var name = el("button", "hc-schema-name", t.name);
        name.type = "button";
        name.title = "Add " + t.name + " to your query";
        name.addEventListener("click", function () { insertName(t.name); });
        row.appendChild(name);
        row.appendChild(el("span", "hc-schema-count", nice(t.rows) + (t.rows === 1 ? " row" : " rows")));
        var cols = el("div", "hc-schema-cols");
        t.columns.forEach(function (c) {
          var b = el("button", "hc-schema-col" + (c.pk ? " is-key" : ""), (c.pk ? "🔑 " : "") + c.name);
          b.type = "button";
          b.title = c.name + (c.type ? " (" + c.type + ")" : "") + (c.pk ? ", the primary key" : "") + ". Click to add it to your query.";
          b.addEventListener("click", function () { insertName(c.name); });
          cols.appendChild(b);
        });
        row.appendChild(cols);
        schemaList.appendChild(row);
      });
      // SQL Intermediate: views (a saved query: name and columns) and indexes (which table and columns each one is on)
      (schema.views || []).forEach(function (v) {
        var row = el("div", "hc-schema-table"), name = el("button", "hc-schema-name", v.name);
        name.type = "button";
        name.title = "Add " + v.name + " to your query";
        name.addEventListener("click", function () { insertName(v.name); });
        row.appendChild(name);
        row.appendChild(el("span", "hc-schema-count", "view: " + (v.columns.map(function (c) { return c.name; }).join(", ") || "its table is gone")));
        schemaList.appendChild(row);
      });
      (schema.indexes || []).forEach(function (x) {
        schemaList.appendChild(el("p", "hc-schema-note", "Index " + x.name + " on " + x.table + " (" + x.columns.join(", ") + ")"));
      });
      // SQL Advanced: triggers (when each one runs, and on which table)
      (schema.triggers || []).forEach(function (t) {
        schemaList.appendChild(el("p", "hc-schema-note", "Trigger " + t.name + ": " + t.event + " ON " + t.table));
      });
    }
    function insertName(name) {
      if (area.readOnly) { return; }
      area.focus({ preventScroll: true });
      var before = area.value.slice(0, area.selectionStart);
      typeText((/[\w*]$/.test(before) ? " " : "") + name);
    }
    function sqlNote(cls, text) { conBox.appendChild(el("p", "hc-sqlnote " + cls, text)); }
    var sqlFoot = null;   // "40 rows in 0.01 s" under the Result box, so it shows however far the table is scrolled
    if (SQLC) {
      sqlFoot = el("p", "hc-sqlnote hc-sqlfoot");
      sqlFoot.setAttribute("aria-live", "polite");
      conWrap.parentNode.insertBefore(sqlFoot, conWrap.nextSibling);
    }
    // The Result panel: the last result table of the run (first SR.CAP rows), or what happened, and a footer line
    function renderResult(r) {
      conBox.textContent = "";
      sqlFoot.textContent = "";
      var sets = r.sets || [], last = sets[sets.length - 1];
      if (r.error && sets.length === 0) { sqlNote("is-err", SR.errorText(r.error)); openNote(r); return; }
      if (last) {
        if (sets.length > 1) { sqlNote("is-info", "Your code ran " + sets.length + " queries. This is the result of the last one."); }
        var wrapT = el("div", "hc-sqltable-wrap");
        wrapT.tabIndex = 0;
        wrapT.setAttribute("aria-label", "Result table");
        var table = el("table", "hc-sqltable"), thead = el("thead"), hr = el("tr");
        last.columns.forEach(function (c) { hr.appendChild(el("th", null, c)); });
        thead.appendChild(hr);
        table.appendChild(thead);
        var tbody = el("tbody");
        last.rows.forEach(function (row) {
          var tr = el("tr");
          row.forEach(function (v) {
            var td = el("td", v === null ? "is-null" : typeof v === "number" ? "is-num" : null, cellText(v));
            tr.appendChild(td);
          });
          tbody.appendChild(tr);
        });
        table.appendChild(tbody);
        wrapT.appendChild(table);
        conBox.appendChild(wrapT);
        var time = r.time == null ? "" : SR.madeRows(dbName) ? (r.time < 0.001 ? " in under 1 ms" : " in " + nice(Math.round(r.time * 1000)) + " ms")   // the visits table: ms, so the gain from an index shows
          : " in " + (r.time < 0.01 ? "0.01" : r.time.toFixed(2)) + " s";
        sqlFoot.textContent = ((last.total > last.rows.length ? "Showing " + nice(last.rows.length) + " of " + nice(last.total) + " rows" : nice(last.total) + (last.total === 1 ? " row" : " rows")) + time);
        if (!last.total) { sqlNote("is-info", "No rows matched. The query worked, but nothing in the table fits it."); }
      } else if (!r.error) {
        sqlNote("is-info", r.changes ? "Done. " + nice(r.changes) + (r.changes === 1 ? " row was changed." : " rows were changed.") + " Use SELECT to see the table."
          : /\bCREATE\s+(TEMP\w*\s+)?TRIGGER\b/i.test(SR.blank(area.value)) ? "Done. The trigger is ready. Now it waits for a change to its table. Look at the Tables panel to see it."
          : /\bDROP\s+TRIGGER\b/i.test(SR.blank(area.value)) ? "Done. The trigger is not there any more. Look at the Tables panel."
          : /\b(CREATE|DROP)\s+VIEW\b/i.test(SR.blank(area.value)) ? "Done. Look at the Tables panel. Use SELECT to see the rows of a view."
          : /\b(CREATE|DROP)\s+(UNIQUE\s+)?INDEX\b/i.test(SR.blank(area.value)) ? "Done. Look at the Tables panel to see the indexes."
          : /\b(CREATE|ALTER|DROP)\s+TABLE\b/i.test(SR.blank(area.value)) ? "Done. Your table change was made. Look at the Tables panel, and use SELECT to see the rows."
          : /\S/.test(SR.blank(area.value).replace(/;/g, "")) ? "Done. Your code ran, but it did not ask for any rows. Use SELECT to see data." : "Type a query first, such as SELECT * FROM games;");
      }
      if (r.error) { sqlNote("is-err", SR.errorText(r.error)); }
      openNote(r);
    }
    function openNote(r) { if (r.open) { sqlNote("is-info", "The transaction is still open. COMMIT keeps your changes. ROLLBACK undoes them."); } }
    function startSql(done) {
      clearTimeout(runTimer);
      hasRun = true;
      cover.hidden = true;
      cover.classList.remove("is-loading");
      runNext(false);
      conBox.textContent = "";
      sqlBusy = true;
      stopBtn.hidden = false;
      var waitNote = null, unwatch = null;
      if (BIG && SR.dataState(dbName).state !== "ready") {   // Run before the download: say so in the Result box while it comes
        waitNote = el("p", "hc-sqlnote is-info", "Getting the big data set first…");
        conBox.appendChild(waitNote);
        unwatch = SR.watch(dbName, function (st) {
          if (st.state === "loading" && st.total) { waitNote.textContent = "Getting the big data set first: " + Math.min(100, Math.round(st.loaded / st.total * 100)) + "%"; }
        });
      }
      if (SR.madeRows(dbName) && !madeOnce[dbName]) {   // SQL Intermediate: the first run makes the visits table
        madeOnce[dbName] = true;
        conBox.appendChild(el("p", "hc-sqlnote is-info", "Making " + nice(SR.madeRows(dbName)) + " rows first. This can take a few seconds…"));
      }
      SR.run(dbKey, dbName, area.value, function (r) {
        if (unwatch) { unwatch(); }
        sqlBusy = false;
        stopBtn.hidden = true;
        sqlLast = r;
        if (r.schema) { renderSchema(r.schema); } else if (r.reset) { loadSchema(); }
        renderResult(r);
        if (done) { done(); }
      });
    }
    function loadSchema() { SR.schema(dbKey, dbName, function (r) { if (r.schema) { renderSchema(r.schema); } else if (schemaList) { schemaList.textContent = ""; schemaList.appendChild(el("p", "hc-schema-note", SR.errorText(r.error))); } }); }
    function sqlSaid() {
      var r = sqlLast || {}, sets = r.sets || [], last = sets[sets.length - 1];
      if (r.error && (r.error.kind === "stopped" || r.error.kind === "time" || r.error.kind === "load" || r.error.kind === "data")) { return SR.errorText(r.error); }
      if (last) { return "Your query ran. " + (last.total === 1 ? "1 row is" : nice(last.total) + " rows are") + " in the result table."; }
      return "Your code ran.";
    }
    // The yellow box for SQL: the error from the run first, then mistakes found by reading the code
    function showSqlHelp() {
      var code = area.value, list = [], err = sqlLast && sqlLast.error;
      if (err && err.kind !== "stopped" && err.kind !== "data") {   // data: the big data set did not download (said in the Result box)
        var x = SR.explain(err, code, sqlLast.schema);
        list.push({ line: x.line, html: x.html });
      }
      SR.problems(code).forEach(function (p) {
        if (list.some(function (q) { return q.line && q.line === p.line && !p.tip; })) { return; }
        list.push({ line: p.line, html: (p.tip ? "Tip: " : "") + p.html, tip: !!p.tip });
      });
      helpList.textContent = "";
      var fixes = list.filter(function (p) { return !p.tip; });
      errorLines = fixes.map(function (p) { return p.line; }).filter(Boolean);
      paint();
      if (!list.length) { help.hidden = true; gotoBtn.hidden = true; return 0; }
      list.slice(0, 4).forEach(function (p) {
        var li = el("li");
        li.innerHTML = (p.line ? "<strong>Line " + p.line + ":</strong> " : "") + p.html;
        helpList.appendChild(li);
      });
      var first = list.filter(function (p) { return p.line; })[0];
      gotoBtn.hidden = !first;
      if (first) { gotoBtn.textContent = "Show me line " + first.line; gotoBtn.setAttribute("data-line", first.line); gotoBtn.setAttribute("data-file", ""); }
      help.hidden = false;
      return fixes.length;
    }
    // Submit: the learner's query and the solution each run on a fresh copy of the database, then the checks compare them
    function markSql(checks, cb) {
      SR.mark(dbName, area.value, opts.task.solution || "", checks, function (r) {
        if (r.marks) { cb(r.marks); return; }
        var why = r.error && r.error.kind === "time" ? "Your query took too long to check. " + (SR.endless(area.value) ? "A recursive query needs a stopping rule." : "Look for a mistake, then try again.") : SR.errorText(r.error);
        cb(checks.map(function () { return { ok: false, message: why }; }));
      });
    }
    if (SQLC) {
      if (dbBtn) dbBtn.addEventListener("click", function () {
        SR.reset(dbKey, dbName, function (r) {
          if (r.schema) { renderSchema(r.schema); }
          conBox.textContent = "";
          sqlFoot.textContent = "";
          say(r.error ? SR.errorText(r.error) : "The database is back as it was at the start.", !!r.error);
        });
      });
      if (BIG) {
        schemaList.textContent = "";
        schemaList.appendChild(el("p", "hc-schema-note", "The tables show here once the data set is ready."));
        SR.watch(dbName, function (st) { drawData(st); if (st.state === "ready") { loadSchema(); } });
        drawData(SR.dataState(dbName));
        SR.peek(dbName, function () { drawData(SR.dataState(dbName)); });
      } else {
        setTimeout(loadSchema, 200);
      }
    }
    if (stopBtn) {
      stopBtn.addEventListener("click", function () {
        stopJs(false);
        if (PHPC) { return; }   // the run's own ending has said it
        say("Stopped.");
      });
    }

    var RUN_WAIT = 700;   // ms of "Loading..." before the page shows and the screen glides to it
    function run() {
      if (phpBusy) { return; }
      var typing = kit.keyboardOpen();
      typing = kit.closeKeyboard() || typing;
      if (PHPC) {
        clearTimeout(runTimer);
        cover.textContent = "";
        cover.appendChild(el("span", "hc-dots", "Loading"));
        cover.classList.add("is-loading");
        cover.hidden = false;
        say("");
        runTimer = setTimeout(function () {
          startPhp(function (r) {
            var count = showHelp();
            phpSaid(r, count);
            kit.reveal(count ? help : previewBox, typing);
          });
        }, RUN_WAIT);
        return;
      }
      if (JSC) {
        stopJs(true);
        clearTimeout(runTimer);
        cover.textContent = "";
        cover.appendChild(el("span", "hc-dots", "Loading"));
        cover.classList.add("is-loading");
        cover.hidden = false;
        say("");
        runTimer = setTimeout(function () {
          startJs(function () {
            var count = showHelp();
            say(count ? "Your code ran, but " + (count === 1 ? "there is 1 thing" : "there are " + count + " things") + " to fix. Read the yellow box."
              : SQLC ? sqlSaid() : PAGEJS ? "Your page is showing in the preview." : "Your code ran. Its output is in the console.", !!count);
            kit.reveal(count ? help : PAGEJS ? previewBox : conBlock, typing);
          });
        }, RUN_WAIT);
        return;
      }
      clearTimeout(runTimer);
      cover.textContent = "";
      cover.appendChild(el("span", "hc-dots", "Loading"));
      cover.classList.add("is-loading");
      cover.hidden = false;
      say("");   // "Loading..." shows in the preview only
      runTimer = setTimeout(function () {
        cover.classList.remove("is-loading");
        render();
        var count = showHelp();
        say(count ? "Your page is showing, but " + (count === 1 ? "there is 1 thing" : "there are " + count + " things") + " to fix in your " + (MDC ? "Markdown" : "code") + ". Read the yellow box."
          : "Your page is showing in the preview.", !!count);
        kit.reveal(count ? help : previewBox, typing);
      }, RUN_WAIT);
    }
    runBtn.addEventListener("click", run);

    if (isTask) {
      var checkItems = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        if (phpBusy) { return; }
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        checkItems.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
        submitBtn.disabled = true;   // a style check draws the page first, which takes a moment
        if (PHPC) {   // run the page (shown as for Run), then mark the HTML it sent and the code
          if (webOn) { webPast = []; }
          startPhp(function (r) {
            var phpCount = showHelp();
            if (r.ended === "stopped" || r.ended === "engine") { submitDone(); phpSaid(r, phpCount); return; }
            result.hidden = true;
            PR.mark(opts.task.checks || [], { files: getSite(), main: mainName }, r, runChecks, function (marks) { PR.disk = null; showMarks(marks, phpCount, typing); });   // the checks saved files of their own
          }, wantWeb() ? webStart() : null);
          return;
        }
        if (JSC) {   // run the code (shown as for Run), then mark: console checks from that run, page checks on hidden copies of the page
          startJs(function () {
            var jsCount = showHelp(), checks = opts.task.checks || [];
            if (SQLC) { markSql(checks, function (marks) { showMarks(marks, jsCount, typing); }); }
            else if (PAGEJS) { result.hidden = true; say("Checking your page. This can take a few seconds."); JR.markPage(checks, files[mainName], jsCode(), buildPage, function (marks) { showMarks(marks, jsCount, typing); }); }
            else { showMarks(JR.markConsole(checks, jsCode(), jsLines, jsErr && jsErr.name !== "Stopped" ? jsErr : null), jsCount, typing); }
          });
          return;
        }
        render();
        var count = showHelp();
        if (MDC) { MR.mark(opts.task.checks || [], area.value, runChecks, function (marks) { showMarks(marks, count, typing); }); return; }
        runChecks(opts.task.checks || [], mainCode(), function (marks) { showMarks(marks, count, typing); }, C2 ? getSite() : undefined);
      });
      function showMarks(marks, count, typing) {
        submitBtn.disabled = false;
        var passed = marks.every(function (m) { return m.ok; });
        marks.forEach(function (m, k) {
          var li = checkItems[k];
          if (!li) { return; }
          li.classList.add(m.ok ? "is-pass" : "is-fail");
          if (!m.ok) {   // a fail note may mark code with <code> tags (the course files do this); every other < is shown as text
            var msg = el("span", "pc-check-msg");
            msg.innerHTML = escapeHtml(m.message || "").replace(/&lt;(\/?)code&gt;/g, "<$1code>");
            li.appendChild(msg);
          }
        });
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed
          ? "<p><strong>Great work!</strong> Your " + (SQLC ? "query" : JSC && !PAGEJS ? "code" : "page") + " passed every check." + (count ? " The yellow box still has tips to make your " + (MDC ? "Markdown" : "code") + " tidier." : "") + "</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (count ? " and the yellow box" : "") + ", change your " + (MDC ? "Markdown" : "code") + ", then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        if (passed && kit.PHONE.matches) { kit.revealFinish(JSC && !PAGEJS ? conBlock : previewBox); }
        else { kit.reveal(result, typing); }
      }
      resetBtn.addEventListener("click", function () {
        if (webOn) { webPast = []; webAt = webStart(); drawWeb(); }
        if (files) {
          beforeReset = getSite();
          var start = {};
          start[mainName] = opts.task.starter;
          Object.keys(opts.task.files || {}).forEach(function (k) { start[k] = opts.task.files[k]; });
          setSite(start);
          help.hidden = true;
          undoBtn.hidden = false;
          say("The starter code is back in every file. Click Undo reset to get your own code back.");
          return;
        }
        beforeReset = area.value;
        setCode(opts.task.starter);
        help.hidden = true;
        undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        if (files) { setSite(beforeReset); } else { setCode(beforeReset); }
        beforeReset = null;
        undoBtn.hidden = true;
        say("Your code is back.");
        area.focus();
      });
      area.addEventListener("input", function () { if (!undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; } });
      saveBtn.addEventListener("click", function () {
        if (files && Object.keys(getSite()).length > 1) { downloadZip(); return; }   // two or more files: one ZIP folder
        var saveName = files ? cur : opts.fileName;
        var url = URL.createObjectURL(new Blob([area.value], { type: PHPC ? "text/plain" : MDC ? "text/markdown" : SQLC ? "text/plain" : isCss(cur) ? "text/css" : isJs(cur) ? "text/javascript" : "text/html" }));
        var a = document.createElement("a");
        a.href = url;
        a.download = saveName;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
        say(PHPC ? "Saved as " + saveName + " in your downloads. Open it with a code editor. A web server with PHP can run it."
            : MDC ? "Saved as " + opts.fileName + " in your downloads. Open it with any text editor, or with an app that reads Markdown."
            : SQLC ? "Saved as " + opts.fileName + " in your downloads. Open it with any text editor, or with a database program such as DB Browser for SQLite."
            : JSC ? "Saved as " + opts.fileName + " in your downloads. Open it in a code editor, or paste it into the HTML, CSS and JavaScript Editor tool."
            : "Saved as " + opts.fileName + " in your downloads. Double-click it to open your page in a browser.");
      });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0];
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 500 * 1024) { say("That file is too big. Choose a" + (isPhp(cur) ? " .php" : MDC ? " .md" : SQLC ? " .sql" : isCss(cur) ? " .css" : isJs(cur) ? " .js" : "n .html") + " file smaller than 500 KB.", true); return; }
        var reader = new FileReader();
        reader.onload = function () {
          setCode(String(reader.result).replace(/\r\n?/g, "\n"));
          say(files ? "Opened “" + file.name + "” in the " + cur + " tab." : "Opened “" + file.name + "”.");
        };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
    }

    // Full screen. A task covers the window with its whole box (checks, hint, editor); an example covers it with the editor.
    // Nothing is rebuilt, so the code, the preview and the check marks stay as they are.
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      paint();
      if (on) { area.focus({ preventScroll: true }); } else { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
    });
    document.addEventListener("fullscreenchange", function () {   // Esc leaves the browser's full screen: leave ours too
      if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); }
    });
    document.addEventListener("keydown", function (e) {   // browsers without full screen: Esc outside the code box
      if (e.key === "Escape" && fullBox.classList.contains("hc-full") && !document.fullscreenElement && document.activeElement !== area) { setFull(false); }
    });

    /* ---------- HTML Course 2 extras ---------- */
    function setupC2() {
      // Preview width. The page is drawn W pixels wide (so its media queries see a phone, tablet or desktop) and shrunk to fit.
      function applyWidth() {
        frame.style.width = frame.style.height = frame.style.transform = frame.style.zoom = "";
        frameWrap.style.height = "";
        frameWrap.classList.toggle("hc-framewrap--sized", !!shownWidth);
        if (!shownWidth) { widthNote.textContent = "Fits the box"; return; }
        var h = frame.offsetHeight, room = frameWrap.clientWidth || 1, k = Math.min(1, room / shownWidth);
        frameWrap.style.height = h + "px";
        frame.style.zoom = "1";
        frame.style.width = shownWidth + "px";
        frame.style.height = (h / k) + "px";
        frame.style.transform = k < 1 ? "scale(" + k + ")" : "";
        widthNote.textContent = shownWidth + " px wide" + (k < 1 ? ", shrunk to fit" : "");
      }
      setWidth = function (w) {
        shownWidth = w;
        widthRow.querySelectorAll(".hc-widthbtn").forEach(function (b) { b.setAttribute("aria-pressed", Number(b.getAttribute("data-width")) === w ? "true" : "false"); });
        applyWidth();
      };
      var resizeTimer = null;
      window.addEventListener("resize", function () { clearTimeout(resizeTimer); resizeTimer = setTimeout(applyWidth, 150); });
      fullBtn.addEventListener("click", function () { setTimeout(applyWidth, 60); });

      // Forms and links inside the preview. The preview cannot run scripts, so this script listens to it from outside.
      frame.addEventListener("load", function () {
        var doc = null;
        try { doc = frame.contentDocument; } catch (e) { doc = null; }
        if (!doc) { return; }
        doc.addEventListener("click", function (e) {
          var a = e.target.closest && e.target.closest("a[data-hc-page]");
          if (!a) { return; }
          e.preventDefault();
          previewPage = a.getAttribute("data-hc-page");
          var page = files[previewPage];
          if (formBox) { formBox.hidden = true; }
          frame.srcdoc = buildPreview(page, files, pictures);
          var t = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(stripComments(page));
          tabText.textContent = t ? t[1].replace(/\s+/g, " ").trim() : "";
          tab.hidden = !tabText.textContent;
          say("The preview shows " + previewPage + ", the page your link goes to.");
        });
        doc.addEventListener("submit", function (e) {
          e.preventDefault();
          showForm(e.target, e.submitter);
        });
      });
      if (zipBtn && zipBtn !== saveBtn) { zipBtn.addEventListener("click", downloadZip); }   // a task editor's Save button already calls downloadZip
    }
    var setWidth = function () {};

    // The form catcher: what the form would send, as name=value pairs, instead of leaving the page
    function showForm(form, submitter) {
      var data;
      try { data = new FormData(form, submitter || undefined); } catch (e) { data = new FormData(form); }
      var pairs = [], unnamed = 0;
      data.forEach(function (value, key) {
        pairs.push([key, typeof value === "string" ? value : value.name ? value.name + " (a file)" : "(no file)"]);
      });
      form.querySelectorAll("input, select, textarea").forEach(function (f) {
        if (!f.name && !/^(submit|button|reset|image)$/i.test(f.type || "")) { unnamed++; }
      });
      formBox.textContent = "";
      var action = (form.getAttribute("action") || "").trim();
      var method = (form.getAttribute("method") || "get").trim().toUpperCase();
      var head = el("p", "hc-formbox-title");
      head.innerHTML = "<strong>Your form was caught before it left the page.</strong> On a real website it would send this" +
        (action ? " to <code>" + escapeHtml(action) + "</code>" : "") + " (method " + escapeHtml(method) + "):";
      formBox.appendChild(head);
      if (pairs.length) {
        var list = el("ul", "hc-formbox-list");
        pairs.forEach(function (p) {
          var li = el("li");
          li.appendChild(el("code", null, p[0] + "=" + p[1]));
          list.appendChild(li);
        });
        formBox.appendChild(list);
      } else {
        formBox.appendChild(el("p", null, "Nothing. Only boxes with a name attribute are sent."));
      }
      if (unnamed) {
        formBox.appendChild(el("p", "hc-formbox-note", unnamed === 1 ? "1 box has no name attribute, so it is not sent."
          : unnamed + " boxes have no name attribute, so they are not sent."));
      }
      formBox.hidden = false;
      say("Your form was caught. Read the box under the preview to see what it would send.");
      kit.reveal(formBox, false);
    }

    // Download ZIP: every file of the website, plus each picture, sound or video the pages use (samples and added pictures)
    function bytesOfDataUrl(url) {
      var bin = atob(url.slice(url.indexOf(",") + 1)), out = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) { out[i] = bin.charCodeAt(i); }
      return out;
    }
    function downloadZip() {
      var site = getSite(), enc = new TextEncoder(), entries = [], media = {}, waits = [];
      Object.keys(site).forEach(function (name) {
        entries.push({ name: name, bytes: enc.encode(site[name].replace(/\s*$/, "\n")) });
        if (isCss(name)) { return; }
        site[name].replace(/\s(?:src|poster)\s*=\s*(["'])(.*?)\1/gi, function (all, q, v) {
          v = cleanPath(v);
          if (!v || /^([a-z]+:|\/)/i.test(v) || media[v]) { return all; }
          var added = addedUrl(v, pictures), sample = sampleUrl(v);
          if (added) { media[v] = true; entries.push({ name: v, bytes: bytesOfDataUrl(added) }); }
          else if (sample) {
            media[v] = true;
            waits.push(fetch(sample).then(function (r) { return r.ok ? r.arrayBuffer() : null; })
              .then(function (buf) { if (buf) { entries.push({ name: v, bytes: new Uint8Array(buf) }); } })
              .catch(function () { /* left out: the ZIP still has the pages */ }));
          }
          return all;
        });
      });
      Promise.all(waits).then(function () {
        var url = URL.createObjectURL(new Blob([makeZip(entries)], { type: "application/zip" }));
        var a = document.createElement("a");
        a.href = url;
        a.download = "my-website.zip";
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
        say("Saved my-website.zip in your downloads, with " + entries.length + " files in one folder. " + (PHPC ? "A web server with PHP can run it." : "Unzip it and double-click " + mainName + " to open your website."));
      });
    }

    if (C2) { setupC2(); }
    labelArea();
    setCode(cur === mainName ? opts.code : files[cur]);   // CSS Basic opens on styles.css; opts.code is still index.html
    applyLock();
    var savedOther = files && isTask && Object.keys(opts.task.files || {}).some(function (k) { return has(files, k) && files[k] !== opts.task.files[k]; });
    if (isTask && (opts.task.starter !== opts.code || savedOther)) { say("Your saved code is back from last time."); }
    var api = { focus: function (quiet) { area.focus(quiet ? { preventScroll: true } : undefined); }, getSite: getSite, setSite: setSite, main: mainName };
    var taskBox = mount.closest("[data-pc-task]");
    if (taskBox) { taskBox.hcSite = api; }   // the help ladder (js/py-course.js) copies a solution of several files with it
    return api;
  }

  // The certificate on the last lesson of a course ("certificate": true in the section file): type a name, then print only the certificate.
  // Same markup and print rules as the Logo course (generate.py pc_certificate, css .lc-cert and body.lc-print-cert).
  function initCertificate() {
    var box = document.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]");
    var name = box.querySelector("[data-lc-cert-name]");
    var print = box.querySelector("[data-lc-cert-print]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      document.body.classList.remove("lc-print-cert");
      var old = document.querySelector(".lc-print-copy");
      if (old) { old.parentNode.removeChild(old); }
    }
    print.addEventListener("click", function () {
      var copy = document.createElement("div");
      copy.className = "lc-print-copy";
      copy.appendChild(box.querySelector("[data-lc-cert]").cloneNode(true));
      copy.querySelector("[data-lc-cert]").removeAttribute("data-lc-cert");
      document.body.appendChild(copy);
      document.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", initCertificate); } else { initCertificate(); }

  window.HtmlCourse = { colour: colourHtml, colourCss: colourCss, colourJs: colourJs, editor: makeEditor, checkCode: checkCode, checkCss: checkCss, siteProblems: siteProblems,
    runChecks: runChecks, withPictures: withPictures, buildPreview: buildPreview, cssRules: cssRules };
}());
