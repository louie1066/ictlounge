// js/runtime/pen.js
// Owner: task 7. C.PenLayer: the sheet the pen draws on, twice the stage's size so lines stay sharp.
(function (C) {
  'use strict';

  const SCALE = 2;

  function create() {
    const canvas = document.createElement('canvas');
    canvas.width = C.STAGE.W * SCALE;
    canvas.height = C.STAGE.H * SCALE;
    const g = canvas.getContext('2d');
    g.setTransform(SCALE, 0, 0, SCALE, 0, 0);
    let version = 0;   // goes up with every change, so the stage knows to draw again

    return {
      canvas: canvas,
      get version() { return version; },
      clear: function () {
        g.clearRect(0, 0, C.STAGE.W, C.STAGE.H);
        version++;
      },
      line: function (x1, y1, x2, y2, colour, width) {
        const ax = C.STAGE.HALF_W + x1, ay = C.STAGE.HALF_H - y1;
        const bx = C.STAGE.HALF_W + x2, by = C.STAGE.HALF_H - y2;
        g.beginPath();
        if (ax === bx && ay === by) {          // a dot: a line with no length draws nothing
          g.fillStyle = colour;
          g.arc(ax, ay, width / 2, 0, Math.PI * 2);
          g.fill();
        } else {
          g.strokeStyle = colour;
          g.lineWidth = width;
          g.lineCap = 'round';
          g.moveTo(ax, ay);
          g.lineTo(bx, by);
          g.stroke();
        }
        version++;
      },
      stamp: function (target) {
        C.Images.draw(g, target);
        version++;
      }
    };
  }

  C.PenLayer = { create: create };
})(globalThis.Clackety = globalThis.Clackety || {});
