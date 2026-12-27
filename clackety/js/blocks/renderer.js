// js/blocks/renderer.js
// Owner: task 4. The 'clackety' block renderer: square corners, small notches, and a pointed tab
// for true/false inputs. Browser only (needs Blockly). C.Renderer.install(Blockly) once.
(function (C) {
  'use strict';

  let installedWith = null;

  function install(Blockly) {
    if (installedWith) return;
    installedWith = Blockly;

    class ClackConstants extends Blockly.blockRendering.ConstantProvider {
      constructor() {
        super();
        this.CORNER_RADIUS = 5;
        this.NOTCH_WIDTH = 18;
        this.NOTCH_HEIGHT = 5;
        this.NOTCH_OFFSET_LEFT = 16;
        this.TAB_WIDTH = 7;
        this.TAB_HEIGHT = 16;
        this.FIELD_BORDER_RECT_RADIUS = 4;
        this.FIELD_BORDER_RECT_HEIGHT = 22;
        this.FIELD_DROPDOWN_BORDER_RECT_HEIGHT = 22;
        this.DUMMY_INPUT_MIN_HEIGHT = 26;
        this.EMPTY_INLINE_INPUT_HEIGHT = 26;
        this.EMPTY_STATEMENT_INPUT_HEIGHT = 30;
      }

      // A square notch for statements: a step down and back up.
      makeNotch() {
        const w = this.NOTCH_WIDTH;
        const h = this.NOTCH_HEIGHT;
        return {
          type: this.SHAPES.NOTCH,
          width: w,
          height: h,
          pathLeft: 'v ' + h + ' h ' + w + ' v ' + (-h),
          pathRight: 'v ' + h + ' h ' + (-w) + ' v ' + (-h)
        };
      }

      // A square tab for values.
      makePuzzleTab() {
        const w = this.TAB_WIDTH;
        const h = this.TAB_HEIGHT;
        return {
          type: this.SHAPES.PUZZLE,
          width: w,
          height: h,
          pathDown: 'h ' + (-w) + ' v ' + h + ' h ' + w,
          pathUp: 'h ' + (-w) + ' v ' + (-h) + ' h ' + w
        };
      }

      // A pointed tab for true/false values only (their input and output check is exactly Boolean).
      makeBooleanTab() {
        const w = this.TAB_WIDTH;
        const h = this.TAB_HEIGHT;
        return {
          type: this.SHAPES.PUZZLE,
          width: w,
          height: h,
          pathDown: 'l ' + (-w) + ',' + (h / 2) + ' l ' + w + ',' + (h / 2),
          pathUp: 'l ' + (-w) + ',' + (-h / 2) + ' l ' + w + ',' + (-h / 2)
        };
      }

      shapeFor(connection) {
        const check = connection.getCheck ? connection.getCheck() : null;
        const isValue = connection.type === Blockly.ConnectionType.INPUT_VALUE ||
          connection.type === Blockly.ConnectionType.OUTPUT_VALUE;
        if (isValue && Array.isArray(check) && check.length === 1 && check[0] === 'Boolean') {
          return this.makeBooleanTab();
        }
        return super.shapeFor(connection);
      }
    }

    class ClackRenderer extends Blockly.thrasos.Renderer {
      makeConstants_() {
        return new ClackConstants();
      }
    }

    Blockly.blockRendering.register('clackety', ClackRenderer);
  }

  C.Renderer = { install: install };
})(globalThis.Clackety = globalThis.Clackety || {});
