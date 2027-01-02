/* Image to STL (tools/image-to-stl.html): finds the main object in a picture, away from the page so nothing freezes.
   Runs the small U2-Net model (js/vendor/cutout/u2netp.onnx) with ONNX Runtime Web. The picture stays in this browser.
   Message in: { id, pixels: 320 x 320 RGBA }. Messages out: { ready }, then { id, map: Float32Array of 320 x 320 values, 0 = background, 1 = object }
   or { id, error }. */
"use strict";
const HOME = new URL("vendor/cutout/", self.location.href).href, SIDE = 320, MEAN = [0.485, 0.456, 0.406], SPREAD = [0.229, 0.224, 0.225];
importScripts(HOME + "ort.wasm.min.js");
self.ort.env.wasm.wasmPaths = HOME;
self.ort.env.wasm.numThreads = 1;            // more threads need special page headers that the site does not send
const session = self.ort.InferenceSession.create(HOME + "u2netp.onnx", { executionProviders: ["wasm"] });
session.then(function () { self.postMessage({ ready: true }); }, function () {});

self.onmessage = async function (e) {
  const id = e.data.id, px = e.data.pixels;
  try {
    const model = await session, n = SIDE * SIDE, input = new Float32Array(n * 3);
    let top = 1;
    for (let i = 0; i < n * 4; i++) { if (i % 4 !== 3 && px[i] > top) { top = px[i]; } }
    for (let i = 0; i < n; i++) { for (let c = 0; c < 3; c++) { input[c * n + i] = (px[i * 4 + c] / top - MEAN[c]) / SPREAD[c]; } }
    const out = await model.run({ [model.inputNames[0]]: new self.ort.Tensor("float32", input, [1, 3, SIDE, SIDE]) });
    const map = new Float32Array(out[model.outputNames[0]].data);
    self.postMessage({ id: id, map: map }, [map.buffer]);
  } catch (error) { self.postMessage({ id: id, error: String(error && error.message || error) }); }
};
