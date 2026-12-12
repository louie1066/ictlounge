/* Image Converter (content/tools/image-converter.html).
   Opens a picture from the visitor's device, draws it on a canvas and saves it again as PNG, JPEG or WebP.
   Changes run as soon as the visitor picks a file, a format or a quality. Nothing is uploaded. */
(function () {
  "use strict";

  var root = document.querySelector("[data-imageconv]");
  if (!root || typeof HTMLCanvasElement === "undefined") { return; }
  root.hidden = false;

  var fileInput = root.querySelector("[data-file]");
  var format = root.querySelector("[data-format]");
  var qualityWrap = root.querySelector("[data-quality-wrap]");
  var quality = root.querySelector("[data-quality]");
  var qualityOut = root.querySelector("[data-quality-out]");
  var reset = root.querySelector("[data-reset]");
  var message = root.querySelector("[data-message]");
  var resultWrap = root.querySelector("[data-result-wrap]");
  var preview = root.querySelector("[data-preview]");
  var orig = root.querySelector("[data-orig]");
  var created = root.querySelector("[data-new]");
  var dims = root.querySelector("[data-dims]");
  var download = root.querySelector("[data-download]");
  var note = root.querySelector("[data-note]");

  var EXTENSION = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp" };
  var NOTES = {
    "image/png": "PNG keeps every pixel exactly, so the file can be large.",
    "image/jpeg": "JPEG has no see-through parts, so any see-through areas are filled with white.",
    "image/webp": "WebP makes small files and keeps see-through parts. Some older programs cannot open it."
  };

  var file = null;
  var outputUrl = null;
  var run = 0;   // counts the conversions, so a slow one cannot overwrite a newer one

  function bytesText(n) {
    if (n < 1024) { return n + " bytes"; }
    if (n < 1024 * 1024) { return (n / 1024).toFixed(1) + " KB"; }
    return (n / (1024 * 1024)).toFixed(2) + " MB";
  }

  function setMessage(text, isError) {
    message.textContent = text;
    message.classList.toggle("nt-error", !!isError);
  }

  function convert() {
    var current = ++run;
    resultWrap.hidden = true;
    note.textContent = "";
    qualityOut.textContent = quality.value;
    qualityWrap.hidden = format.value === "image/png";
    if (!file) { setMessage("Choose a picture to convert it."); return; }
    setMessage("Converting the picture...");

    var baseName = file.name.replace(/\.[^.]+$/, "") || "picture";
    var sourceUrl = URL.createObjectURL(file);
    var img = new Image();
    img.onerror = function () {
      URL.revokeObjectURL(sourceUrl);
      if (current === run) { setMessage("This browser cannot open that file as a picture. Choose a PNG, JPEG, WebP or BMP file.", true); }
    };
    img.onload = function () {
      URL.revokeObjectURL(sourceUrl);
      var canvas = document.createElement("canvas");
      canvas.width = img.naturalWidth;
      canvas.height = img.naturalHeight;
      var ctx = canvas.getContext("2d");
      if (format.value === "image/jpeg") {
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
      }
      ctx.drawImage(img, 0, 0);
      var q = format.value === "image/png" ? undefined : Number(quality.value) / 100;
      canvas.toBlob(function (blob) {
        if (current !== run) { return; }
        if (!blob) { setMessage("This browser cannot save the picture in that format. Try PNG.", true); return; }
        if (outputUrl) { URL.revokeObjectURL(outputUrl); }
        outputUrl = URL.createObjectURL(blob);
        preview.src = outputUrl;
        preview.alt = "The picture " + baseName + ", converted to " + EXTENSION[format.value].toUpperCase();
        orig.textContent = bytesText(file.size) + " (" + (file.type || "unknown type") + ")";
        created.textContent = bytesText(blob.size) + " (" + format.value + ")";
        dims.textContent = img.naturalWidth + " by " + img.naturalHeight + " pixels";
        download.href = outputUrl;
        download.setAttribute("download", baseName + "." + EXTENSION[format.value]);
        note.textContent = NOTES[format.value];
        setMessage("");
        resultWrap.hidden = false;
      }, format.value, q);
    };
    img.src = sourceUrl;
  }

  fileInput.addEventListener("change", function () {
    file = fileInput.files && fileInput.files[0] ? fileInput.files[0] : null;
    convert();
  });
  format.addEventListener("change", convert);
  quality.addEventListener("input", convert);
  reset.addEventListener("click", function () {
    file = null;
    fileInput.value = "";
    format.value = "image/png";
    quality.value = "80";
    if (outputUrl) { URL.revokeObjectURL(outputUrl); outputUrl = null; }
    convert();
    fileInput.focus();
  });
  convert();
})();
