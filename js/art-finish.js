/* Finish for the pictures of the Logic Gates and Flowcharts courses. The drawings are made of plain shapes with one flat colour each.
   This file gives them light and shade without a change to what they show. It is used by js/logic-scenes.js and js/flowchart-scenes.js
   (load it before them), and by scripts/finish_diagrams.js for the still diagrams.

   ArtFinish.finish(art, { id, backdrop })   SVG text in, SVG text out:
     - every shape of 8px or more gets a gradient of its own colour (a ball is lit from the top left, a box from the top)
     - a black outline becomes a dark version of the colour inside it
     - a wall or sky gets a soft gradient, and with backdrop also something behind the picture: "out" hills and clouds, "in" a skirting board and a floor,
       "deck" clouds and floor boards, "sea" waves, "sand" a sea bed, "bare" only a floor, "off" nothing, true: chosen from the colours
   Words, thin lines and shapes with an opacity are not changed. id must be different for each picture on a page. */
(function (root, make) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = make(); } else { root.ArtFinish = make(); }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var INK = "#1e293b", SKIN = ["#fcd9b6"], count = 0;

  // ---- colours, as [red, green, blue]
  function rgb(hex) { var h = hex.length === 4 ? hex.replace(/[0-9a-f]/gi, "$&$&") : hex; return [1, 3, 5].map(function (k) { return parseInt(h.substr(k, 2), 16); }); }
  function hex(c) { return "#" + c.map(function (v) { return ("0" + Math.max(0, Math.min(255, Math.round(v))).toString(16)).slice(-2); }).join(""); }
  function mix(a, b, k) { var p = rgb(a), q = rgb(b); return hex(p.map(function (v, n) { return v + (q[n] - v) * k; })); }
  function light(c) { var p = rgb(c); return (0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]) / 255; }
  function hue(c) {      // [hue 0 to 360, how strong the colour is 0 to 1]
    var p = rgb(c), top = Math.max(p[0], p[1], p[2]), low = Math.min(p[0], p[1], p[2]), d = top - low;
    if (!d) { return [0, 0]; }
    return [((top === p[0] ? (p[1] - p[2]) / d : top === p[1] ? 2 + (p[2] - p[0]) / d : 4 + (p[0] - p[1]) / d) * 60 + 360) % 360, d / top];
  }
  function shade(c, k) { return hue(c)[1] < 0.06 ? mix(c, "#64748b", k * 1.3) : hex(rgb(c).map(function (v) { return v * (1 - k); })); }      // darker, but the same colour
  function tint(c, k) { return mix(c, "#ffffff", k); }
  function outline(c) {      // dark enough to be seen on any background
    var o = light(c) > 0.9 ? "#475569" : hex(rgb(c).map(function (v) { return v * 0.42; }));
    return light(c) < 0.2 ? "#0f172a" : mix(o, INK, light(c) > 0.9 ? 0 : 0.25);
  }

  // ---- the gradients that one picture needs
  function Paints(id) { this.id = id; this.list = {}; this.defs = ""; }
  Paints.prototype.get = function (kind, c) {
    var key = kind + c.slice(1), stops, dark = light(c) < 0.25;
    if (!this.list[key]) {
      this.list[key] = this.id + key;
      var skin = SKIN.indexOf(c.toLowerCase()) >= 0, pale = light(c) > 0.93;
      stops = skin ? [[0, tint(c, 0.25)], [60, c], [100, shade(c, 0.08)]] : kind === "ball" ? [[0, tint(c, dark ? 0.24 : 0.42)], [45, c], [100, shade(c, pale ? 0.12 : 0.18)]] : kind === "sky" ? (dark ? [[0, shade(c, 0.35)], [100, tint(c, 0.13)]] : [[0, shade(c, pale ? 0.02 : 0.05)], [35, c], [100, tint(c, 0.5)]]) :
        kind === "floor" ? [[0, tint(c, 0.16)], [100, shade(c, 0.22)]] : kind === "card" ? [[0, tint(c, 0.62)], [100, c]] : kind === "badge" ? [[0, tint(c, 0.16)], [60, c], [100, shade(c, 0.1)]] : [[0, tint(c, dark ? 0.17 : 0.24)], [40, c], [100, shade(c, pale ? 0.05 : light(c) > 0.8 ? 0.09 : 0.16)]];
      stops = stops.map(function (s) { return '<stop offset="' + s[0] + '%" stop-color="' + s[1] + '"/>'; }).join("");
      this.defs += kind === "ball" ? '<radialGradient id="' + this.id + key + '" cx=".5" cy=".5" r=".62" fx=".34" fy=".28">' + stops + "</radialGradient>" : '<linearGradient id="' + this.id + key + '" x1="0" y1="0" x2="' + (kind === "box" ? ".12" : "0") + '" y2="1">' + stops + "</linearGradient>";
    }
    return "url(#" + this.list[key] + ")";
  };

  function num(tag, name) { var m = new RegExp(" " + name + '="(-?[\\d.]+)').exec(tag); return m ? +m[1] : 0; }
  function attr(tag, name) { var m = new RegExp(" " + name + '="([^"]*)"').exec(tag); return m ? m[1] : null; }
  function put(tag, name, v) { return attr(tag, name) === null ? tag.replace(/\/?>$/, ' ' + name + '="' + v + '"$&') : tag.replace(new RegExp(" " + name + '="[^"]*"'), " " + name + '="' + v + '"'); }
  function spread(d) {      // about how big a path is: the smaller side of the box around it
    var x = 0, y = 0, x1 = 1e9, x2 = -1e9, y1 = 1e9, y2 = -1e9, t, re = /([a-zA-Z])([^a-zA-Z]*)/g;
    function see() { x1 = Math.min(x1, x); x2 = Math.max(x2, x); y1 = Math.min(y1, y); y2 = Math.max(y2, y); }
    while ((t = re.exec(d))) {
      var c = t[1], C = c.toUpperCase(), rel = c !== C, n = (t[2].match(/-?\d*\.?\d+/g) || []).map(Number), size = { M: 2, L: 2, T: 2, H: 1, V: 1, C: 6, S: 4, Q: 4, A: 7 }[C];
      if (!size) { continue; }
      for (var k = 0; k + size <= n.length; k += size) {
        var a = n[k + size - 2], b = n[k + size - 1];
        if (C === "H") { x = rel ? x + b : b; } else if (C === "V") { y = rel ? y + b : b; } else { x = rel ? x + a : a; y = rel ? y + b : b; }
        see();
      }
    }
    return Math.min(x2 - x1, y2 - y1);
  }
  var isHex = /^#([0-9a-f]{3}|[0-9a-f]{6})$/i;

  // ---- what stands behind the picture. Quiet colours, so that words in front are easy to read
  function backdrop(wall, floor, y, kind) {
    var h = hue(floor), w = hue(wall), out = "", k, clouds = "", bright = light(wall) > 0.6, grass = h[1] > 0.25 && h[0] > 70 && h[0] < 170, blue = w[0] > 180 && w[0] < 225 && w[1] > 0.04, soil = h[0] < 50 && h[1] > 0.3;
    var before = "", after = "", dark = shade(floor, 0.45);
    if (kind === "off") { return ["", ""]; }
    if (kind === true) { kind = grass || (blue && h[1] < 0.35) ? "out" : "in"; }
    if (bright && blue && kind !== "in" && kind !== "bare") { clouds = '<g fill="#ffffff" opacity=".55"><path d="M36 30a9 9 0 0 1 4 -17a13 13 0 0 1 24 -2a10 10 0 0 1 8 19z"/><path d="M214 22a7 7 0 0 1 3 -13a10 10 0 0 1 19 -1a8 8 0 0 1 6 14z"/></g>'; }
    if (kind === "sea" || kind === "sand") {
      for (k = 0; k < 9; k++) { out += "M" + (k * 38 - 8 + (k % 2) * 9) + " " + (y + 5 + (k * 7) % 13) + (kind === "sea" ? "q6 -4 12 0t12 0" : "q9 -5 18 0"); }
      return [clouds, '<path d="M0 ' + (y + 1) + 'H320" stroke="#ffffff" stroke-width="2" opacity=".45"/><path d="' + out + '" stroke="' + (kind === "sea" ? "#ffffff" : dark) + '" stroke-width="1.6" opacity=".5" fill="none" stroke-linecap="round"/>'];
    }
    if (kind === "out") {
      before = clouds;
      if (light(wall) > 0.4) {
        before += '<path d="M0 ' + y + "V" + (y - 15) + "Q46 " + (y - 34) + " 104 " + (y - 11) + "Q168 " + (y - 38) + " 236 " + (y - 12) + "Q284 " + (y - 30) + " 320 " + (y - 17) + "V" + y + 'Z" fill="' + mix(wall, grass ? floor : "#64748b", 0.2) + '"/>' +
          '<path d="M0 ' + y + "V" + (y - 6) + "Q70 " + (y - 19) + " 150 " + (y - 5) + "Q230 " + (y - 21) + " 320 " + (y - 4) + "V" + y + 'Z" fill="' + mix(wall, grass ? floor : "#64748b", 0.34) + '"/>';
      }
      if (grass) { for (k = 0; k < 13; k++) { after += "M" + (8 + k * 25 + (k * 7) % 9) + " " + (y + 8 + (k * 5) % 11) + "l-2 -5m2 5l0 -6m0 6l2.5 -5"; } after = '<path d="' + after + '" stroke="' + dark + '" stroke-width="1.2" fill="none" opacity=".45" stroke-linecap="round"/>'; }
      else { after = '<path d="M0 ' + (y + 3) + 'H320" stroke="#ffffff" stroke-width="2" opacity=".3"/><path d="M40 ' + y + "l-12 40M120 " + y + "l-5 40M200 " + y + "l5 40M280 " + y + 'l12 40" stroke="' + dark + '" stroke-width="1.2" opacity=".3" fill="none"/>'; }
    } else {
      before = clouds;
      if (bright && kind === "in") {
        for (k = 0; k < 8; k++) { out += "M" + (k * 40 + 10) + " 0h20V" + y + "h-20z"; }
        before = '<path d="' + out + '" fill="#ffffff" opacity=".22"/><path d="M0 ' + (y - 7) + "H320V" + y + 'H0Z" fill="' + mix(wall, "#ffffff", 0.65) + '"/><path d="M0 ' + (y - 7) + 'H320" stroke="' + shade(wall, 0.22) + '" stroke-width="1" opacity=".6"/>';
      }
      after = soil ? '<path d="M0 ' + (y + 8) + "H320M0 " + (y + 16) + "H320M52 " + y + "v8M150 " + y + "v8M262 " + y + "v8M20 " + (y + 8) + "v8M104 " + (y + 8) + "v8M206 " + (y + 8) + "v8M298 " + (y + 8) + "v8M70 " + (y + 16) + "v9M176 " + (y + 16) + "v9M240 " + (y + 16) + 'v9" stroke="' + dark + '" stroke-width="1.1" opacity=".5" fill="none"/>' :
        '<path d="M0 ' + (y + 2) + 'H320" stroke="#ffffff" stroke-width="2.5" opacity=".22"/><path d="M24 ' + (y + 13) + "h70M150 " + (y + 9) + "h40M214 " + (y + 16) + 'h84" stroke="#ffffff" stroke-width="2" opacity=".14" stroke-linecap="round"/>';
    }
    return [before, after];
  }

  function finish(art, o) {
    o = o || {};
    var P = new Paints((o.id || "af" + (++count)) + "-"), wall = null, limb = null;
    // An arm or a leg is a wide black line with a narrower coloured line on it: the black line gets the colour's own outline
    art = art.replace(/(<path d="([^"]+)" fill="none" stroke=")#1e293b(" stroke-width="([\d.]+)"[^>]*\/>)(<path d="([^"]+)" fill="none" stroke="(#[0-9a-f]{6})" stroke-width="([\d.]+)")/gi, function (all, a, d, b, w, second, d2, c, w2) {
      return d === d2 && +w > +w2 ? a + outline(c) + b + second : all;
    });
    art = art.replace(/<(rect|circle|ellipse|path|polygon) [^>]*>/g, function (tag, kind) {
      var fill = attr(tag, "fill"), edge = attr(tag, "stroke"), size, wide, y, back, paint;
      if (!fill || !isHex.test(fill) || attr(tag, "data-flat") !== null) { return tag; }
      if (fill.length === 4) { fill = hex(rgb(fill)); }
      if (kind === "rect") {
        wide = num(tag, "width"); y = num(tag, "y"); size = Math.min(wide, num(tag, "height"));
        if (wide === 320 && num(tag, "x") === 0) {
          tag = put(tag, "stroke", "none");
          if (y === 0 && size >= 100) { wall = fill; return put(tag, "fill", P.get("sky", fill)); }
          back = o.backdrop && wall && y >= 100 ? backdrop(wall, fill, y, o.backdrop) : ["", ""];
          return back[0] + put(tag, "fill", P.get("floor", fill)) + back[1];
        }
      } else { size = kind === "circle" ? 2 * num(tag, "r") : kind === "ellipse" ? 2 * Math.min(num(tag, "rx"), num(tag, "ry")) : kind === "path" ? spread(attr(tag, "d")) : 20; }
      if (edge && edge.toLowerCase() === INK && size >= 3) { tag = put(tag, "stroke", outline(fill)); }
      if (size < 7.5 || attr(tag, "opacity") !== null) { return tag; }
      paint = o.paint ? o.paint(tag, kind, fill, size) : null;
      return paint === false ? tag : put(tag, "fill", P.get(paint || (kind === "circle" || kind === "ellipse" ? "ball" : "box"), fill));
    });
    return (P.defs ? "<defs>" + P.defs + "</defs>" : "") + art;
  }

  return { finish: finish, outline: outline, mix: mix, tint: tint, shade: shade, light: light };
});
