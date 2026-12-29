/* Activity "term": a practice command window (contract: js/pc-lab.js). Used by Computer Basics Intermediate and Advanced. Nothing here runs a real command.
   config: {"lab":"term", "title": "Administrator: Command Prompt", "prompt": "C:\\Windows\\System32>", "vars": {...}, "words": ["sfc /scannow", ...],
     "intro": [lines shown at the start],
     "commands": [{"like": "^sfc /scannow$", "cases": [case]}],          "like" is a pattern for the whole line; upper and lower case are the same, extra spaces are taken out
     "tips": [{"like": pattern, "tip": text}],                            help for a likely mistake, when no command fits
     "disks": [...] turns on diskpart       "files": {...} turns on dir, mkdir, del, ffmpeg, ffprobe and for loops}
   Case: {"if": condition, "out": [lines], "bad": true (an error message), "tip": text (a note from the course), "set": {...}, "add": {...}, "prompt": new prompt}. Conditions as in js/pc-lab-tool.js.
     In "out" and "tip", {name} is a var. The first case that holds is used.
   disks: [{"n":0,"gb":238,"name":"the PC's own drive","boot":true,"parts":[{"fs":"NTFS","label":"Windows","letter":"C","gb":237}]}, {"n":1,"gb":29,"name":"the USB stick","parts":[...]}]
     Optional "fat32max": 32 (GB) for an older Windows; without it 2048, the limit since the April 2026 update. state: disks, sel (chosen disk number or null), wiped [numbers of disks that were cleaned].
   files: {"garden.mov": {"w":1920,"h":1080,"fps":30,"sec":120,"v":"hevc","a":"aac","vk":16000,"ak":192}}   sizes are worked out from the numbers. "notes.txt": {} is any other file.
     Folders: "small/": {}. ffmpeg knows -i -y -n -c -c:v -c:a -crf -preset -vf scale=W:H -ss -to -t -an -vn -b:v -b:a -r -hide_banner.
     state: files{name: {w,h,fps,sec,v,a,vk,ak,mb}}. A path uses / in state ("small/a.mp4") and either slash when typed.
   acts: type{line} (also answers a question such as Overwrite? [y/N]).
   state: v, lines [{k:"in"|"out"|"bad"|"tip", t}], mode ""|"diskpart"|"ask", ran [good command lines in small letters], disks, sel, wiped, files.
   Checks: check("is", ..., what="ran", has="sfc /scannow") or what="v.fixed", is_=True, or what="disks.1.parts.0.fs", is_="FAT32". */
(function (G) {
  "use strict";
  var Lab = G.PcLab || (typeof window !== "undefined" && window.PcLab), LIMIT = 260;

  /* ---------- 1. Small helpers ---------- */

  function test(value, want) {
    if (want === null || typeof want !== "object") { return value === want; }
    return Object.keys(want).every(function (k) {
      var w = want[k];
      switch (k) { case "not": return value !== w; case "min": return value >= w; case "max": return value <= w; case "in": return w.indexOf(value) >= 0; case "has": return String(value).toLowerCase().indexOf(String(w).toLowerCase()) >= 0; }
      throw new Error("The term activity does not know the condition " + k);
    });
  }
  function holds(cond, v) {
    if (cond === undefined) { return true; }
    if (Array.isArray(cond)) { return cond.some(function (c) { return holds(c, v); }); }
    return Object.keys(cond).every(function (k) { if (!(k in v)) { throw new Error("The term activity has no var called " + k); } return test(v[k], cond[k]); });
  }
  function fillIn(t, v) { return String(t).replace(/\{([a-z]\w*)\}/gi, function (all, k) { return k in v ? v[k] : all; }); }
  function print(s, k, t) { (Array.isArray(t) ? t : [t]).forEach(function (x) { s.lines.push({ k: k, t: x }); }); if (s.lines.length > LIMIT) { s.lines = s.lines.slice(-LIMIT); } }
  function pad(t, n) { t = String(t); while (t.length < n) { t += " "; } return t; }
  function left(t, n) { t = String(t); while (t.length < n) { t = " " + t; } return t; }
  function good(s, line) { s.ran.push(line.toLowerCase()); }
  function pattern(p) { return new RegExp(p, "i"); }

  /* ---------- 2. diskpart ---------- */

  function disk(s) { return s.disks.filter(function (d) { return d.n === s.sel; })[0]; }
  function used(d) { return d.parts.reduce(function (n, p) { return n + p.gb; }, 0); }
  function diskpart(s, line, cfg) {
    var l = line.toLowerCase(), d = disk(s), m, p, max = cfg.fat32max || 2048;
    function out(t) { print(s, "out", t); good(s, line); }
    function bad(t, tip) { print(s, "bad", t); if (tip) { print(s, "tip", tip); } }
    function need() { if (d) { return true; } bad("There is no disk selected. Please select a disk and try again.", "Type list disk, look at the sizes, then type select disk and the number."); return false; }
    if (l === "exit") { s.mode = ""; out("Leaving DiskPart..."); return; }
    if (/^(list|lis) disk$/.test(l)) {
      out(["", "  Disk ###  Status  Size    Free", "  --------  ------  ------  ------"].concat(s.disks.map(function (x) {
        var free = Math.max(0, x.gb - used(x));
        return (x.n === s.sel ? "* " : "  ") + pad("Disk " + x.n, 10) + pad("Online", 8) + left(x.gb + " GB", 6) + "  " + left(free ? free + " GB" : "0 B", 6);
      }), "")); return;
    }
    if (/^list (vol|volume)$/.test(l)) {
      var n = 0;
      out(["", "  Volume    Ltr Label      Fs    Size"].concat([].concat.apply([], s.disks.map(function (x) { return x.parts.filter(function (q) { return q.fs !== "RAW"; }).map(function (q) { return "  " + pad("Volume " + n++, 10) + pad(q.letter || "", 4) + pad((q.label || "").slice(0, 10), 11) + pad(q.fs, 6) + q.gb + " GB"; }); })), "")); return;
    }
    if ((m = /^sel(?:ect)? disk[ =]*(\S+)$/.exec(l))) {
      if (!s.disks.some(function (x) { return String(x.n) === m[1]; })) { bad("The disk you specified is not valid. There is no disk selected."); s.sel = null; return; }
      s.sel = Number(m[1]); s.part = null; out("Disk " + s.sel + " is now the selected disk."); return;
    }
    if (l === "list partition" || l === "detail disk") {
      if (!need()) { return; }
      out(l === "detail disk" ? ["", "Disk " + d.n + ": " + d.gb + " GB", "Boot Disk: " + (d.boot ? "Yes" : "No")].concat(d.parts.map(function (q) { return "  Volume " + (q.letter || "-") + "  " + (q.label || "") + "  " + q.fs + "  " + q.gb + " GB"; }), "")
        : d.parts.length ? ["", "  Partition ###  Type      Size"].concat(d.parts.map(function (q, i) { return "  Partition " + (i + 1) + "    Primary   " + q.gb + " GB"; }), "") : "There are no partitions on this disk to show."); return;
    }
    if (l === "clean") {
      if (!need()) { return; }
      if (d.boot) { bad("Virtual Disk Service error: Clean is not allowed on the disk containing the current boot, system, pagefile, crashdump or hibernation volume.", "That is the drive with Windows on it. This time DiskPart stopped you. It does not protect your other drives."); return; }
      d.parts = []; s.part = null; d.gpt = false; s.wiped.push(d.n); out("DiskPart succeeded in cleaning the disk."); print(s, "tip", "Everything on Disk " + d.n + " (" + d.name + ") is gone. There is no undo."); return;
    }
    if ((m = /^convert (gpt|mbr)$/.exec(l))) {
      if (!need()) { return; }
      if (d.parts.length) { bad("Virtual Disk Service error: The specified disk is not convertible.", "The disk must be empty first."); return; }
      d.gpt = m[1] === "gpt"; out("DiskPart successfully converted the selected disk to " + m[1].toUpperCase() + " format."); return;
    }
    if ((m = /^create part(?:ition)? pri(?:mary)?(?: size=(\d+))?$/.exec(l))) {
      if (!need()) { return; }
      var free = d.gb - used(d), gb = m[1] ? Math.round(m[1] / 1024) : free;
      if (free < 1) { bad("No usable free extent could be found.", "The disk is full of partitions. On the USB stick, clean comes first."); return; }
      if (gb < 1 || gb > free) { bad("Virtual Disk Service error: There is not enough usable space for this operation."); return; }
      d.parts.push({ fs: "RAW", label: "", letter: "", gb: gb }); s.part = d.parts.length - 1; out("DiskPart succeeded in creating the specified partition."); return;
    }
    if (/^(format|assign|active)\b/.test(l)) {
      if (!need()) { return; }
      p = s.part === null ? null : d.parts[s.part];
      if (!p || d.boot) { bad("There is no volume selected. Please select a volume and try again.", "Make a partition first with create partition primary."); return; }
      if ((m = /^assign(?: letter=([a-z]):?)?$/.exec(l))) {
        var taken = [].concat.apply([], s.disks.map(function (x) { return x.parts.map(function (q) { return q.letter; }); })), want = m[1] ? m[1].toUpperCase() : "EFGHIJKLMNOPQRSTUVWXYZ".split("").filter(function (c) { return taken.indexOf(c) < 0; })[0];
        if (taken.indexOf(want) >= 0 && p.letter !== want) { bad("The specified drive letter is not free to be assigned."); return; }
        p.letter = want; out("DiskPart successfully assigned the drive letter or mount point."); return;
      }
      if (l === "active") {
        if (d.gpt) { bad("The selected disk is not a fixed MBR disk. The ACTIVE command can only be used on fixed MBR disks.", "This disk is GPT, so it does not need active."); return; }
        p.active = true; out("DiskPart marked the current partition as active."); return;
      }
      if ((m = /^format(?=.*\bfs=(fat32|ntfs|exfat)\b)(?:\s+(?:fs=\w+|quick|label=(?:"[^"]*"|\S+)))+$/.exec(l))) {
        if (m[1] === "fat32" && p.gb > max) { bad("Virtual Disk Service error: The volume size is too big.", "This tool could not make a FAT32 partition of " + p.gb + " GB. Make a smaller partition, or choose another format."); return; }
        p.fs = m[1] === "exfat" ? "exFAT" : m[1].toUpperCase(); m = /label=(?:"([^"]*)"|(\S+))/i.exec(line); p.label = m ? m[1] || m[2] : "";
        out(["  100 percent completed", "", "DiskPart successfully formatted the volume."]);
        if (!/\bquick\b/.test(l)) { print(s, "tip", "It worked. Without the word quick, a real stick can take a very long time."); }
        return;
      }
    }
    bad("Microsoft DiskPart does not know that command.", "Check the spelling. Useful ones here: list disk, select disk 1, clean, create partition primary, format fs=fat32 quick, assign, exit.");
  }

  /* ---------- 3. Files and ffmpeg ---------- */

  function size(f) { return Math.max(0.1, Math.round(((f.v ? f.vk : 0) + (f.a ? f.ak : 0)) * f.sec / 8000 * 10) / 10); }
  function clean(p) { return p.replace(/^"|"$/g, "").replace(/\\/g, "/").replace(/^\.\//, ""); }
  function find(s, p) { p = p.toLowerCase(); return Object.keys(s.files).filter(function (k) { return k.toLowerCase() === p; })[0]; }
  function words(line) { return (line.match(/"[^"]*"|\S+/g) || []); }
  function clock(t) { var m = /^(?:(\d+):)?(\d+):(\d+(?:\.\d+)?)$/.exec(t); return m ? (m[1] || 0) * 3600 + m[2] * 60 + Number(m[3]) : /^\d+(\.\d+)?$/.test(t) ? Number(t) : null; }
  function hms(t) { t = Math.round(t); function two(n) { return (n < 10 ? "0" : "") + n; } return two(Math.floor(t / 3600)) + ":" + two(Math.floor(t / 60) % 60) + ":" + two(t % 60) + ".00"; }
  function streams(f) { return (f.v ? ["  Stream #0:0: Video: " + f.v + ", " + f.w + "x" + f.h + ", " + f.fps + " fps"] : []).concat(f.a ? ["  Stream #0:" + (f.v ? 1 : 0) + ": Audio: " + f.a + ", " + f.ak + " kb/s"] : []); }
  function ext(p) { return (/\.(\w+)$/.exec(p) || ["", ""])[1].toLowerCase(); }
  var CODEC = { libx264: "h264", libx265: "hevc", "libvpx-vp9": "vp9", libsvtav1: "av1" }, SOUND = { aac: "aac", libmp3lame: "mp3", libopus: "opus" }, WEIGHT = { h264: 1, hevc: 0.62, vp9: 0.65, av1: 0.52 }, USUAL = { h264: 23, hevc: 28, vp9: 32, av1: 35 };
  function kbps(o) { return Math.round(5200 * Math.pow(o.w * o.h / 2073600, 0.78) * Math.pow(o.fps / 30, 0.6) * WEIGHT[o.v] * Math.pow(2, (USUAL[o.v] - o.crf) / 6)); }

  function ffmpeg(s, line, sure) {   // true when it worked
    var a = words(line).slice(1).map(function (w) { return w.replace(/^"|"$/g, ""); }), opt = {}, inp = null, out = null, i, before = {}, w, src, o, key;
    function bad(t, tip) { print(s, "bad", t); if (tip) { print(s, "tip", tip); } return false; }
    var takes = ["-c", "-c:v", "-c:a", "-vcodec", "-acodec", "-crf", "-preset", "-vf", "-ss", "-to", "-t", "-b:v", "-b:a", "-r", "-loglevel", "-movflags", "-pix_fmt"], bare = ["-y", "-n", "-an", "-vn", "-hide_banner"];
    if (a.length === 1 && a[0] === "-version") { print(s, "out", ["ffmpeg version 8.0 Copyright (c) 2000-2026 the FFmpeg developers"]); return true; }
    if (!a.length) { print(s, "out", ["ffmpeg version 8.0", "Use -h to get full help."]); print(s, "tip", "FFmpeg is installed. It needs an input file, written as -i and the name."); return true; }
    for (i = 0; i < a.length; i++) {
      w = a[i];
      if (w === "-i") { if (a[i + 1] === undefined) { return bad("Missing argument for option 'i'."); } inp = clean(a[++i]); before = opt; opt = {}; }
      else if (bare.indexOf(w) >= 0) { opt[w] = true; }
      else if (takes.indexOf(w) >= 0) { if (a[i + 1] === undefined) { return bad("Missing argument for option '" + w.slice(1) + "'."); } opt[w === "-vcodec" ? "-c:v" : w === "-acodec" ? "-c:a" : w] = a[++i]; }
      else if (w.charAt(0) === "-" && w.length > 1) { return bad(["Unrecognized option '" + w.slice(1) + "'.", "Error splitting the argument list: Option not found"], "Check the spelling of " + w + ". It may also be a real option that this practice window does not know."); }
      else if (out !== null) { return bad("Error opening output file: too many file names.", "If a file name has a space in it, put the whole name in quotation marks."); }
      else { out = clean(w); }
    }
    ["-ss", "-to", "-t", "-y", "-n"].forEach(function (k) { if (before[k] !== undefined && opt[k] === undefined) { opt[k] = before[k]; } });
    if (inp === null) { return bad(["Output file does not contain any stream", "Error opening output file " + out + "."], "The input file needs -i in front of it."); }
    key = find(s, inp);
    if (!key) { return bad(["Error opening input: No such file or directory", "Error opening input file " + inp + "."], "Type dir to see the names. Names with a space need quotation marks."); }
    src = s.files[key];
    if (!src.sec) { return bad(inp + ": Invalid data found when processing input", "That file is not a video or a sound."); }
    print(s, "out", ["Input #0, " + ext(inp) + ", from '" + inp + "':", "  Duration: " + hms(src.sec) + ", bitrate: " + ((src.v ? src.vk : 0) + (src.a ? src.ak : 0)) + " kb/s"].concat(streams(src)));
    if (out === null) { print(s, "bad", "At least one output file must be specified"); print(s, "tip", "FFmpeg showed you the facts about the file. That message is normal when you give no output file."); return true; }
    if (clean(out).toLowerCase() === key.toLowerCase()) { return bad(["Output " + out + " same as Input #0 - exiting", "FFmpeg cannot edit existing files in-place."], "Give the new file another name. Your original stays safe."); }
    if (!ext(out)) { return bad("Unable to choose an output format for '" + out + "'.", "The new name needs an ending, such as .mp4."); }
    if (out.indexOf("/") >= 0 && !find(s, out.replace(/\/[^/]*$/, "/"))) { return bad("Error opening output " + out + ": No such file or directory", "That folder is not there yet. Make it first with mkdir."); }
    if (find(s, out) && !opt["-y"] && !sure) {
      if (opt["-n"]) { return bad("File '" + out + "' already exists. Exiting."); }
      s.ask = { line: line }; s.mode = "ask"; print(s, "out", "File '" + out + "' already exists. Overwrite? [y/N]"); return false;
    }
    o = { w: src.w, h: src.h, fps: src.fps, sec: src.sec, v: src.v, a: src.a, vk: src.vk, ak: src.ak };
    var cv = opt["-c:v"] || opt["-c"], ca = opt["-c:a"] || opt["-c"], e = ext(out), audio = ["mp3", "m4a", "wav", "aac"].indexOf(e) >= 0, from = opt["-ss"] === undefined ? 0 : clock(opt["-ss"]), end, m;
    if (opt["-an"]) { o.a = ""; }
    if (opt["-vn"] || audio) { o.v = ""; }
    if (from === null || (opt["-to"] !== undefined && clock(opt["-to"]) === null) || (opt["-t"] !== undefined && clock(opt["-t"]) === null)) { return bad("Invalid duration specification.", "Write a time as 00:01:30, or as a number of seconds."); }
    end = opt["-to"] !== undefined ? clock(opt["-to"]) : opt["-t"] !== undefined ? from + clock(opt["-t"]) : src.sec;
    o.sec = Math.min(end, src.sec) - from;
    if (o.sec <= 0) { return bad("-to value smaller than -ss; aborting.", "The end must be later than the start, and inside the video."); }
    if (o.v && cv === "copy") {
      if (opt["-vf"]) { return bad("Filtergraph 'scale' was specified, but codec copy was selected. Filtering and streamcopy cannot be used together.", "To change the picture, FFmpeg must encode it again. Use -c:v libx264."); }
      if (e === "webm" && ["vp9", "av1"].indexOf(o.v) < 0) { return bad("Only VP8 or VP9 or AV1 video and Vorbis or Opus audio and WebVTT subtitles are supported for WebM.", "This container cannot hold that codec."); }
    } else if (o.v) {
      cv = cv || (e === "webm" ? "libvpx-vp9" : "libx264");
      if (!CODEC[cv]) { return bad("Unknown encoder '" + cv + "'", "Check the name. The H.264 encoder is called libx264."); }
      if (opt["-vf"]) {
        m = /^scale=(-?\d+):(-?\d+)$/.exec(opt["-vf"]);
        if (!m) { return bad("Error parsing filterchain '" + opt["-vf"] + "'.", "Write it as scale=-2:720."); }
        var W = Number(m[1]), H = Number(m[2]), step;
        if (W < 0 && H < 0) { W = src.w; H = src.h; }
        if (W < 0) { step = W === -2 ? 2 : 1; W = Math.round(H * src.w / src.h / step) * step; } else if (H < 0) { step = H === -2 ? 2 : 1; H = Math.round(W * src.h / src.w / step) * step; }
        o.w = W; o.h = H;
        if (o.w % 2 || o.h % 2) { return bad("[" + cv + "] " + (o.w % 2 ? "width" : "height") + " not divisible by 2 (" + o.w + "x" + o.h + ")", "Use -2 in place of -1. Then FFmpeg picks an even number."); }
      }
      if (opt["-r"]) { o.fps = Number(opt["-r"]) || o.fps; }
      o.v = CODEC[cv]; o.crf = opt["-crf"] === undefined ? USUAL[o.v] : Number(opt["-crf"]);
      if (isNaN(o.crf) || o.crf < 0 || o.crf > (o.v === "h264" || o.v === "hevc" ? 51 : 63)) { return bad("Value " + opt["-crf"] + " for parameter 'crf' out of range", "For H.264, use a number from 18 to 28."); }
      if (opt["-preset"] && cv !== "libsvtav1" && ["ultrafast", "superfast", "veryfast", "faster", "fast", "medium", "slow", "slower", "veryslow"].indexOf(opt["-preset"]) < 0) { return bad("Error setting option preset to value " + opt["-preset"] + ".", "Try medium or slow."); }
      o.vk = opt["-b:v"] ? Math.round(parseFloat(opt["-b:v"]) * (/m$/i.test(opt["-b:v"]) ? 1000 : 1)) : kbps(o);
      if (!opt["-b:v"] && opt["-preset"]) { o.vk = Math.round(o.vk * ({ ultrafast: 1.7, superfast: 1.35, veryfast: 1.05, slow: 0.95, slower: 0.92, veryslow: 0.9 }[opt["-preset"]] || 1)); }
      delete o.crf;
    }
    if (o.a && ca !== "copy") {
      ca = ca || (e === "webm" ? "libopus" : e === "mp3" ? "libmp3lame" : "aac");
      if (!SOUND[ca]) { return bad("Unknown encoder '" + ca + "'", "For MP4 files, use aac."); }
      o.a = SOUND[ca]; o.ak = opt["-b:a"] ? parseInt(opt["-b:a"], 10) : 128;
      if (!o.ak) { return bad("Unable to parse \"b\" option value \"" + opt["-b:a"] + "\"", "Write it as 128k."); }
    }
    if (!o.v) { delete o.w; delete o.h; delete o.fps; delete o.vk; } if (!o.a) { delete o.ak; }
    if (!o.v && !o.a) { return bad("Output file does not contain any stream", "You took out both the picture and the sound."); }
    o.mb = size(o);
    s.files[find(s, out) || out] = o;
    print(s, "out", ["Output #0, " + e + ", to '" + out + "':"].concat(streams(o), ["time=" + hms(o.sec) + " size: " + o.mb + " MB"]));
    print(s, "tip", inp + " is " + src.mb + " MB. " + out + " is " + o.mb + " MB." + (cv === "copy" || opt["-c"] === "copy" ? " Nothing was encoded again, so this was quick and no quality was lost." : ""));
    return true;
  }

  function filesLine(s, line) {   // true: this was a file command, done or refused
    var l = line.toLowerCase(), m, k, list;
    function bad(t, tip) { print(s, "bad", t); if (tip) { print(s, "tip", tip); } return true; }
    function inside(dir) { return Object.keys(s.files).filter(function (f) { return f !== dir && f.toLowerCase().indexOf(dir.toLowerCase()) === 0 && !/\/./.test(f.slice(dir.length)); }).sort(); }
    if ((m = /^dir(?:\s+(.+))?$/i.exec(line))) {
      k = m[1] ? clean(m[1]).replace(/\/$/, "") : "";
      list = k && /[*?]/.test(k) ? inside(k.indexOf("/") >= 0 ? k.replace(/[^/]*$/, "") : "").filter(function (f) { return wild(k).test(f); }) : inside(k ? k + "/" : "");
      if (k && !/[*?]/.test(k) && !find(s, k + "/")) { list = find(s, k) ? [find(s, k)] : []; }
      if (!list.length) { return bad("File Not Found"); }
      print(s, "out", list.map(function (f) { var x = s.files[f], name = f.replace(/\/$/, "").split("/").pop(); return /\/$/.test(f) ? pad("<DIR>", 14) + name : left(x.mb ? x.mb + " MB" : "1 KB", 11) + "   " + name; }));
      good(s, line); return true;
    }
    if ((m = /^(?:md|mkdir)\s+(.+)$/i.exec(line))) {
      k = clean(m[1]).replace(/\/$/, "");
      if (find(s, k + "/")) { return bad("A subdirectory or file " + k + " already exists."); }
      s.files[k + "/"] = {}; good(s, line); return true;
    }
    if ((m = /^(?:del|erase)\s+(.+)$/i.exec(line))) {
      k = find(s, clean(m[1]));
      if (!k || /\/$/.test(k)) { return bad("Could Not Find " + m[1], /[*?]/.test(m[1]) ? "This practice window deletes one file at a time." : ""); }
      delete s.files[k]; print(s, "tip", "del does not use the Recycle Bin."); good(s, line); return true;
    }
    if ((m = /^ffprobe\s+(?:-hide_banner\s+)?(?:-i\s+)?(".+?"|\S+)$/i.exec(line))) {
      k = find(s, clean(m[1]));
      if (!k || !s.files[k].sec) { return bad(clean(m[1]) + ": " + (k ? "Invalid data found when processing input" : "No such file or directory")); }
      print(s, "out", ["Input #0, " + ext(k) + ", from '" + k + "':", "  Duration: " + hms(s.files[k].sec)].concat(streams(s.files[k]))); good(s, line); return true;
    }
    if (/^for\b/.test(l)) {
      if (/%%/.test(line)) { return bad("%%f was unexpected at this time.", "Two percent signs are for batch files. At the prompt, use one."); }
      m = /^for\s+%([a-z])\s+in\s+\(([^)]+)\)\s+do\s+(ffmpeg\s.+)$/i.exec(line);
      if (!m) { return bad("The syntax of the command is incorrect.", 'The pattern is: for %f in (*.mov) do ffmpeg -i "%f" "small\\%~nf.mp4"'); }
      list = Object.keys(s.files).filter(function (f) { return s.files[f].sec && wild(clean(m[2])).test(f); }).sort();
      if (!list.length) { print(s, "tip", "No file fits " + m[2] + ", so nothing happened."); return true; }
      var all = list.every(function (f) {
        var name = f.split("/").pop(), stem = name.replace(/\.\w+$/, ""), one = m[3].replace(new RegExp("%~n" + m[1], "gi"), stem).replace(new RegExp("%~x" + m[1], "gi"), name.slice(stem.length)).replace(new RegExp("%" + m[1] + "(?![a-z])", "gi"), f);
        print(s, "in", one);
        return ffmpeg(s, one, false);
      });
      if (all) { good(s, line); } return true;
    }
    if (/^ffmpeg(\s|$)/.test(l)) { if (ffmpeg(s, line, false)) { good(s, line); } return true; }
    return false;
  }
  function wild(p) { return new RegExp("^" + p.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*/g, "[^/]*").replace(/\?/g, "[^/]") + "$", "i"); }

  /* ---------- 4. One line ---------- */

  function type(s, a, cfg) {
    var line = String(a.line || "").trim().replace(/[\u201c\u201d]/g, '"').replace(/\s+/g, " "), l = line.toLowerCase(), hit, c, t;
    print(s, "in", (s.mode === "ask" ? "" : s.mode === "diskpart" ? "DISKPART> " : s.prompt + " ") + line);
    if (s.mode === "ask") {
      var again = s.ask.line; s.ask = null; s.mode = "";
      if (/^y/.test(l)) { if (ffmpeg(s, again, true)) { good(s, again); } } else { print(s, "bad", "Not overwriting - exiting"); }
      return;
    }
    if (!line) { return; }
    if (s.mode === "diskpart") { diskpart(s, line, cfg); return; }
    if (l === "cls" || l === "clear") { s.lines = []; return; }
    hit = cfg.commands.filter(function (x) { return pattern(x.like).test(line); })[0];
    if (hit) {
      c = hit.cases.filter(function (x) { return holds(x["if"], s.v); })[0];
      if (!c) { throw new Error("No case fits the command " + line); }
      Object.keys(c.set || {}).concat(Object.keys(c.add || {})).forEach(function (k) { if (!(k in s.v)) { throw new Error("The term activity has no var called " + k); } });
      Object.keys(c.set || {}).forEach(function (k) { s.v[k] = c.set[k]; });
      Object.keys(c.add || {}).forEach(function (k) { s.v[k] += c.add[k]; });
      if (c.out) { print(s, c.bad ? "bad" : "out", c.out.map(function (x) { return fillIn(x, s.v); })); }
      if (c.tip) { print(s, "tip", fillIn(c.tip, s.v)); }
      if (c.prompt) { s.prompt = c.prompt; }
      if (!c.bad) { good(s, line); }
      return;
    }
    if (s.disks && l === "diskpart") { s.mode = "diskpart"; print(s, "out", ["Microsoft DiskPart", "On computer: PRACTICE-PC"]); good(s, line); return; }
    if (cfg.files && filesLine(s, line)) { return; }
    print(s, "bad", ["'" + line.split(" ")[0] + "' is not recognized as an internal or external command,", "operable program or batch file."]);
    t = (cfg.tips || []).filter(function (x) { return pattern(x.like).test(line); })[0];
    print(s, "tip", t ? t.tip : "Check the spelling and the spaces. This practice window knows only the commands of this lesson.");
  }

  /* ---------- 5. Drawing ---------- */

  function draw(box, ui) {
    var el = ui.el, D = G.document, win = el("div", "term"), out = el("div", "term-out"), form = el("form"), prompt = el("label", "term-prompt"), field = el("input"), run = el("button", "term-run", "Enter"), row = el("div", "term-words"), id = "term-" + Math.random().toString(36).slice(2, 8);
    var cfg = ui.cfg, past = [], at = 0;
    out.tabIndex = 0; out.setAttribute("role", "log"); out.setAttribute("aria-label", "Command window");
    field.type = "text"; field.id = prompt.htmlFor = id; field.autocomplete = "off"; field.spellcheck = false; field.setAttribute("autocapitalize", "off"); field.setAttribute("autocorrect", "off"); field.setAttribute("enterkeyhint", "go");
    field.setAttribute("aria-label", "Type a command");
    run.type = "submit"; form.appendChild(prompt); form.appendChild(field); form.appendChild(run);
    form.addEventListener("submit", function (e) { e.preventDefault(); var t = field.value; field.value = ""; if (t.trim()) { past.push(t); at = past.length; } ui.act("type", { line: t }); });
    field.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowUp" && e.key !== "ArrowDown") { return; }
      e.preventDefault(); at = Math.max(0, Math.min(past.length, at + (e.key === "ArrowUp" ? -1 : 1))); field.value = past[at] || "";
    });
    win.appendChild(el("div", "term-bar", cfg.title || "Administrator: Command Prompt")); win.appendChild(out); win.appendChild(form);
    if (cfg.words) {   // pieces to tap, for phones
      row.appendChild(el("span", "", "Tap to add:"));
      cfg.words.forEach(function (w) { row.appendChild(ui.button("term-word", w, function () { field.value = (field.value ? field.value.replace(/\s*$/, " ") : "") + w; if (!(G.matchMedia && G.matchMedia("(pointer: coarse)").matches)) { field.focus(); } })); });
      win.appendChild(row);
    }
    box.appendChild(win);
    box.termParts = { out: out, prompt: prompt, D: D };
  }
  function update(box, ui) {
    var d = box.termParts, s = ui.s;
    d.out.textContent = "";
    s.lines.forEach(function (l) { d.out.appendChild(ui.el("div", "is-" + l.k, l.t)); });
    d.prompt.textContent = s.mode === "ask" ? "[y/N]" : s.mode === "diskpart" ? "DISKPART>" : s.prompt;
    d.out.scrollTop = d.out.scrollHeight;
  }

  Lab.add("term", {
    init: function (cfg) {
      cfg.commands = cfg.commands || [];
      var s = { v: cfg.vars || {}, lines: [], mode: "", prompt: cfg.prompt || "C:\\Windows\\System32>", ran: [], ask: null };
      cfg.commands.forEach(function (c) { pattern(c.like); c.cases.forEach(function (x) { holds(x["if"], s.v); }); });
      if (cfg.disks) { s.disks = cfg.disks; s.sel = null; s.part = null; s.wiped = []; }
      if (cfg.files) { s.files = cfg.files; Object.keys(s.files).forEach(function (k) { if (s.files[k].sec) { s.files[k].mb = size(s.files[k]); } }); }
      if (cfg.intro) { print(s, "out", cfg.intro); }
      return s;
    },
    acts: { type: function (s, a, cfg) { if (!cfg.commands) { cfg.commands = []; } type(s, a, cfg); return ""; } },
    draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
