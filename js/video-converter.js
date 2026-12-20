/* Video Converter (content/tools/video-converter.html).
   Re-encodes old videos (AVI, MPEG, WMV, FLV, MOV ...) to H.264 or H.265 in an MP4 file, using FFmpeg compiled to
   WebAssembly (ffmpeg.wasm, multi-thread build, in js/vendor/ffmpeg/, see LICENSE.md there). Nothing is uploaded: the video
   is read straight from the visitor's file (WORKERFS), converted in web workers, and the new file is offered as a download.
   The multi-thread build needs SharedArrayBuffer, so the page must be "cross-origin isolated". GitHub Pages cannot send the
   headers for that, so tools/coi-sw.js (js/coi-sw.js) adds them; on the first visit the page reloads once to turn it on.
   (x265 hangs in the single-thread build, so that build cannot be used.)
   The 32 MB converter is stored gzip-compressed (10 MB) because Cloudflare Pages only allows files up to 25 MiB; it is
   downloaded the first time Convert is pressed and unzipped here with DecompressionStream. */
(function () {
  "use strict";

  var root = document.querySelector("[data-videoconv]");
  if (!root || typeof Worker === "undefined" || typeof WebAssembly === "undefined") { return; }
  root.hidden = false;

  var VENDOR = new URL("vendor/ffmpeg/", document.currentScript.src);
  var WASM_SIZE = 10272200;              // size of ffmpeg-core.wasm.gz.bin, for the download bar if no Content-Length
  var MAX_BYTES = 2 * 1024 * 1024 * 1024;
  // codec: [ffmpeg encoder, name in the FFmpeg log, default CRF, preset for Faster, preset for Slower]
  var CODECS = { h264: ["libx264", "h264", 23, "veryfast", "medium"], h265: ["libx265", "hevc", 28, "ultrafast", "fast"] };
  var QUALITY = { small: 4, balanced: 0, high: -4 };      // added to the CRF (a lower CRF means a better picture)

  // Threads: more threads than this crash x264 in ffmpeg.wasm (its worker pool has 32 workers)
  var CORES = Math.max(1, Math.min(4, navigator.hardwareConcurrency || 2));

  // Turn on cross-origin isolation with the service worker (once per tab; the guard stops a reload loop)
  if (!window.crossOriginIsolated && "serviceWorker" in navigator && window.isSecureContext) {
    navigator.serviceWorker.register(new URL("../tools/coi-sw.js", document.currentScript.src).href, { scope: "./" })
      .then(function () { return navigator.serviceWorker.ready; })
      .then(function () {
        var key = "vc-coi-reload";
        try { if (sessionStorage.getItem(key)) { return; } sessionStorage.setItem(key, "1"); } catch (e) { return; }
        location.reload();
      }).catch(function () { return null; });
  }

  var q = function (sel) { return root.querySelector(sel); };
  var fileInput = q("[data-file]"), codecSel = q("[data-codec]"), qualitySel = q("[data-quality]");
  var sizeSel = q("[data-size]"), speedSel = q("[data-speed]");
  var startBtn = q("[data-start]"), stopBtn = q("[data-stop]"), resetBtn = q("[data-reset]");
  var message = q("[data-message]"), progress = q("[data-progress]"), bar = q("[data-bar]");
  var track = progress.querySelector(".pdf-bar"), progressText = q("[data-progress-text]");
  var listWrap = q("[data-list-wrap]"), list = q("[data-list]");
  var details = q("[data-details]"), logBox = q("[data-log]");

  var ffmpeg = null;          // the FFmpeg object once it is loaded
  var coreUrls = null;        // { coreURL, wasmURL }: kept so a Stop (which ends the worker) can reload quickly
  var items = [];             // { file, row, url }
  var busy = false, stopped = false;
  var logLines = [], onLog = null;

  function bytesText(n) {
    if (n < 1024 * 1024) { return (n / 1024).toFixed(0) + " KB"; }
    if (n < 1024 * 1024 * 1024) { return (n / (1024 * 1024)).toFixed(1) + " MB"; }
    return (n / (1024 * 1024 * 1024)).toFixed(2) + " GB";
  }

  function timeText(s) {
    s = Math.max(0, Math.round(s));
    var h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, sec = s % 60;
    return (h ? h + " h " : "") + (h || m ? m + " min " : "") + sec + " s";
  }

  function setMessage(text, isError) {
    message.textContent = text;
    message.classList.toggle("nt-error", !!isError);
  }

  function setBar(fraction, text) {
    var pct = Math.round(Math.max(0, Math.min(1, fraction)) * 100);
    bar.style.width = pct + "%";
    track.setAttribute("aria-valuenow", String(pct));
    progressText.textContent = text;
  }

  // ---------- Loading the converter ----------

  function fetchWasm() {
    return fetch(new URL("ffmpeg-core.wasm.gz.bin", VENDOR)).then(function (res) {
      if (!res.ok) { throw new Error("The converter could not be downloaded (error " + res.status + ")."); }
      var total = Number(res.headers.get("Content-Length")) || WASM_SIZE;
      if (!res.body || !res.body.getReader) { return res.arrayBuffer(); }
      var reader = res.body.getReader(), chunks = [], got = 0;
      function pump() {
        return reader.read().then(function (r) {
          if (r.done) { return new Blob(chunks).arrayBuffer(); }
          chunks.push(r.value); got += r.value.length;
          setBar(got / total, "Downloading the converter: " + bytesText(got) + " of about " + bytesText(total));
          return pump();
        });
      }
      return pump();
    }).then(function (buf) {
      var head = new Uint8Array(buf, 0, 4);
      if (head[0] === 0x00 && head[1] === 0x61) { return buf; }        // already unzipped on the way (starts with "\0asm")
      if (typeof DecompressionStream === "undefined") {
        throw new Error("This browser is too old for this tool. Update it, or try Chrome, Edge, Firefox or Safari.");
      }
      setBar(1, "Unpacking the converter...");
      return new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
    });
  }

  function loadFFmpeg() {
    if (ffmpeg) { return Promise.resolve(ffmpeg); }
    if (!window.crossOriginIsolated) {
      return Promise.reject(new Error("This browser blocked a feature the converter needs. Reload the page and try again. " +
        "If it still does not work, open the page in a normal (not private) window in Chrome, Edge, Firefox or Safari."));
    }
    // The two worker scripts are started from blob URLs: a blob worker takes on the page's cross-origin isolation, while a
    // worker loaded from its own URL would need the isolation headers itself (which only this page gets, from coi-sw.js).
    var js = function (text) { return URL.createObjectURL(new Blob([text], { type: "text/javascript" })); };
    var urls = coreUrls ? Promise.resolve(coreUrls) : Promise.all([
      fetchWasm(),
      fetch(new URL("ffmpeg-core.worker.js", VENDOR)).then(function (res) { return res.text(); })
    ]).then(function (r) {
      coreUrls = {
        coreURL: new URL("ffmpeg-core.js", VENDOR).href,
        workerURL: js(r[1]),
        wasmURL: URL.createObjectURL(new Blob([r[0]], { type: "application/wasm" })),
        classWorkerURL: js("import " + JSON.stringify(new URL("worker.js", VENDOR).href) + ";")
      };
      return coreUrls;
    });
    return Promise.all([urls, import(new URL("index.js", VENDOR).href)]).then(function (r) {
      setBar(1, "Starting the converter...");
      var ff = new r[1].FFmpeg();
      ff.on("log", function (e) {
        logLines.push(e.message);
        if (logLines.length > 400) { logLines.splice(0, 100); }
        if (onLog) { onLog(e.message); }
      });
      return ff.load(r[0]).then(function () { ffmpeg = ff; return ff; });
    });
  }

  // ---------- Reading what is in a video ----------

  // FFmpeg prints the streams when it opens a file. With no output file it then stops with an error, which is expected.
  function probe(path) {
    var lines = [];
    onLog = function (m) { lines.push(m); };
    return ffmpeg.exec(["-hide_banner", "-i", path]).then(function () {
      onLog = null;
      var text = lines.join("\n"), info = { duration: 0, vcodec: null, interlaced: false, w: 0, h: 0, acodec: null, channels: 2 };
      var d = /Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)/.exec(text);
      if (d) { info.duration = Number(d[1]) * 3600 + Number(d[2]) * 60 + Number(d[3]); }
      lines.forEach(function (line) {
        var v = /Stream #.*?Video:\s*([A-Za-z0-9_]+)(.*)/.exec(line);
        if (v && !info.vcodec && line.indexOf("attached pic") < 0) {
          info.vcodec = v[1];
          info.interlaced = /(top|bottom)( coded)? first/.test(v[2]);
          var s = /\s(\d{2,5})x(\d{2,5})[\s,]/.exec(v[2]);
          if (s) { info.w = Number(s[1]); info.h = Number(s[2]); }
        }
        var a = /Stream #.*?Audio:\s*([A-Za-z0-9_]+)(.*)/.exec(line);
        if (a && !info.acodec) {
          info.acodec = a[1];
          var ch = /,\s*(mono|stereo|[\d.]+(?:\(side\))?|\d+ channels)\s*,/.exec(a[2]);
          info.channels = !ch ? 2 : ch[1] === "mono" ? 1 : ch[1] === "stereo" ? 2 : parseFloat(ch[1]) > 2 ? 6 : 2;
        }
      });
      if (!info.vcodec) { throw new Error("No video was found in this file, or the file type is not supported."); }
      return info;
    });
  }

  // ---------- The FFmpeg command ----------

  function buildArgs(input, output, info) {
    var c = CODECS[codecSel.value];
    var crf = c[2] + QUALITY[qualitySel.value];
    var preset = speedSel.value === "small" ? c[4] : c[3];
    var vf = [];
    // Interlaced video (DVD, TV, camcorder) has stripes on moving things: yadif removes them from flagged frames only
    if (info.interlaced || info.vcodec === "mpeg2video" || info.vcodec === "dvvideo") { vf.push("yadif=mode=0:deint=interlaced"); }
    var maxH = Number(sizeSel.value);
    if (maxH && info.h > maxH) { vf.push("scale=-2:" + maxH); }
    else { vf.push("scale=trunc(iw/2)*2:trunc(ih/2)*2"); }   // the yuv420p picture format needs an even width and height
    var args = ["-hide_banner", "-filter_threads", "1", "-threads", "2", "-fflags", "+genpts", "-i", input, "-map", "0:v:0", "-map", "0:a?", "-map_metadata", "0",
                "-vf", vf.join(","), "-c:v", c[0], "-crf", String(crf), "-preset", preset, "-pix_fmt", "yuv420p"];
    if (codecSel.value === "h265") {   // hvc1: plays on Apple devices
      args.push("-x265-params", "log-level=error:pools=" + CORES + ":frame-threads=" + (CORES > 2 ? 2 : 1), "-tag:v", "hvc1");
    } else {
      args.push("-threads", String(CORES));
    }
    if (info.acodec === "aac") { args.push("-c:a", "copy"); }
    else if (info.acodec) { args.push("-c:a", "aac", "-b:a", info.channels > 2 ? "384k" : "160k"); }
    args.push("-movflags", "+faststart", output);   // faststart: the video starts playing before it has fully downloaded
    return args;
  }

  // ---------- The list of videos ----------

  function cell(row, i, text) { row.cells[i].textContent = text; }

  function showList() {
    list.textContent = "";
    items.forEach(function (it) {
      var tr = document.createElement("tr");
      tr.innerHTML = "<td></td><td></td><td></td><td></td>";
      cell(tr, 0, it.file.name);
      cell(tr, 1, bytesText(it.file.size));
      cell(tr, 2, "-");
      cell(tr, 3, it.file.size > MAX_BYTES ? "Too big (over 2 GB)" : "Waiting");
      it.row = tr;
      list.appendChild(tr);
    });
    listWrap.hidden = !items.length;
  }

  function clearDownloads() {
    items.forEach(function (it) { if (it.url) { URL.revokeObjectURL(it.url); } });
  }

  // ---------- Converting ----------

  function convertOne(it, index) {
    var file = it.file, c = CODECS[codecSel.value];
    var label = "Video " + (index + 1) + " of " + items.length + ": " + file.name;
    if (file.size > MAX_BYTES) { return Promise.resolve(); }
    var out = "/out.mp4", started = Date.now();
    cell(it.row, 3, "Reading...");
    setBar(0, label + " - reading the video");
    return ffmpeg.createDir("/in").catch(function () { return null; }).then(function () {
      return ffmpeg.mount("WORKERFS", { files: [file] }, "/in");
    }).then(function () {
      return probe("/in/" + file.name);
    }).then(function (info) {
      if (info.vcodec === c[1]) {
        cell(it.row, 3, "Already " + (codecSel.value === "h265" ? "H.265" : "H.264") + ", not changed");
        return null;
      }
      cell(it.row, 3, "Converting...");
      onLog = function (m) {
        var t = /time=\s*(\d+):(\d+):(\d+(?:\.\d+)?)/.exec(m);
        if (!t || !info.duration) { return; }
        var done = (Number(t[1]) * 3600 + Number(t[2]) * 60 + Number(t[3])) / info.duration;
        var spent = (Date.now() - started) / 1000;
        var left = done > 0.02 ? spent / done - spent : 0;
        setBar(done, label + " - " + Math.round(Math.min(done, 1) * 100) + "%" + (left ? ", about " + timeText(left) + " left" : ""));
      };
      return ffmpeg.exec(buildArgs("/in/" + file.name, out, info)).then(function (code) {
        onLog = null;
        if (code !== 0) { throw new Error("FFmpeg could not convert this video."); }
        return ffmpeg.readFile(out);
      }).then(function (data) {
        ffmpeg.deleteFile(out).catch(function () { return null; });
        var blob = new Blob([data], { type: "video/mp4" });
        var name = (file.name.replace(/\.[^.]+$/, "") || "video") + "_" + codecSel.value + ".mp4";
        it.url = URL.createObjectURL(blob);
        cell(it.row, 2, bytesText(blob.size) + " (" + Math.round(blob.size / file.size * 100) + "%)");
        it.row.cells[3].textContent = "";
        var a = document.createElement("a");
        a.className = "quiz-button pdf-secondary vc-download";
        a.href = it.url;
        a.download = name;
        a.textContent = "Download";
        a.setAttribute("aria-label", "Download " + name);
        it.row.cells[3].appendChild(a);
        it.row.cells[3].appendChild(document.createTextNode(" " + timeText((Date.now() - started) / 1000)));
      });
    }).catch(function (err) {
      onLog = null;
      if (stopped) { throw err; }
      cell(it.row, 3, "Failed: " + (err && err.message ? err.message : "unknown error") + " (see the technical details)");
      showLog();
    }).then(function () {
      if (ffmpeg && !stopped) { return ffmpeg.unmount("/in").catch(function () { return null; }); }
    });
  }

  function showLog() {
    logBox.textContent = logLines.slice(-60).join("\n");
    details.hidden = !logLines.length;
  }

  function setBusy(on) {
    busy = on;
    startBtn.hidden = on;
    stopBtn.hidden = !on;
    [fileInput, codecSel, qualitySel, sizeSel, speedSel].forEach(function (el) { el.disabled = on; });
    progress.hidden = !on;
  }

  function start() {
    if (busy || !items.length) { return; }
    stopped = false;
    logLines = [];
    details.hidden = true;
    clearDownloads();
    showList();
    setBusy(true);
    setMessage("");
    progress.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "nearest" });
    setBar(0, coreUrls ? "Starting the converter..." : "Getting the converter ready (about 10 MB, only the first time)...");
    var chain = loadFFmpeg();
    items.forEach(function (it, i) { chain = chain.then(function () { if (!stopped) { return convertOne(it, i); } }); });
    chain.then(function () {
      setBusy(false);
      var ok = items.filter(function (it) { return it.url; }).length;
      setMessage(ok ? "Finished. Click Download next to each new video." : "Finished, but no new videos were made. See the list.");
    }).catch(function (err) {
      setBusy(false);
      if (stopped) { return; }
      setMessage((err && err.message) || "The converter could not start.", true);
      showLog();
    });
  }

  function stop() {
    if (!busy) { return; }
    stopped = true;
    onLog = null;
    if (ffmpeg) { ffmpeg.terminate(); ffmpeg = null; }   // ends the worker at once; the next Convert reloads it from memory
    items.forEach(function (it) { if (!it.url && /\.\.\.$/.test(it.row.cells[3].textContent)) { cell(it.row, 3, "Stopped"); } });
    setBusy(false);
    setMessage("Stopped. Videos that had finished can still be downloaded.");
  }

  fileInput.addEventListener("change", function () {
    clearDownloads();
    items = Array.prototype.map.call(fileInput.files || [], function (f) { return { file: f, row: null, url: null }; });
    showList();
    startBtn.disabled = !items.length;
    var big = items.some(function (it) { return it.file.size > MAX_BYTES; });
    setMessage(!items.length ? "" : big ? "Videos over 2 GB are too big for a browser and will be skipped."
      : items.length + (items.length === 1 ? " video" : " videos") + " ready. Choose the settings, then click Convert.", big);
  });
  startBtn.addEventListener("click", start);
  stopBtn.addEventListener("click", stop);
  resetBtn.addEventListener("click", function () {
    stop();
    clearDownloads();
    items = [];
    fileInput.value = "";
    codecSel.value = "h264"; qualitySel.value = "balanced"; sizeSel.value = "0"; speedSel.value = "fast";
    showList();
    details.hidden = true;
    startBtn.disabled = true;
    setMessage("");
    fileInput.focus();
  });
  window.addEventListener("beforeunload", function (e) { if (busy) { e.preventDefault(); e.returnValue = ""; } });
})();
