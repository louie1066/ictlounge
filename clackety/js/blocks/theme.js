// js/blocks/theme.js
// Owner: task 4. C.BlockTheme: the Blockly theme for light and dark mode. Category colours are the
// same in both modes; only the workspace and its parts change. Browser only (needs Blockly).
(function (C) {
  'use strict';

  const OUTLINE = '#1B2430';
  const SLOT = '#FFFDF8';

  // Workspace colours, from UI.md (--canvas, --surface, --line, --hl).
  const PAPER = {
    light: { canvas: '#FBF7EE', surface: '#FFFDF8', line: '#7D776B', accent: '#D81B60' },
    dark: { canvas: '#1C2026', surface: '#22262D', line: '#8A8779', accent: '#FFD34D' }
  };

  function blockStyles() {
    const styles = {};
    C.Blocks.categories.forEach(function (cat) {
      styles['cl_' + cat.id] = {
        colourPrimary: cat.colour,
        colourSecondary: cat.colour,
        colourTertiary: OUTLINE
      };
    });
    styles.cl_slot = { colourPrimary: SLOT, colourSecondary: SLOT, colourTertiary: OUTLINE };
    return styles;
  }

  function make(mode, Blockly) {
    const B = Blockly || globalThis.Blockly;
    const name = mode === 'dark' ? 'dark' : 'light';
    const p = PAPER[name];
    return new B.Theme('clackety-' + name, blockStyles(), {}, {
      workspaceBackgroundColour: p.canvas,
      toolboxBackgroundColour: p.surface,
      toolboxForegroundColour: p.line,
      flyoutBackgroundColour: p.surface,
      flyoutForegroundColour: p.line,
      flyoutOpacity: 1,
      scrollbarColour: p.line,
      scrollbarOpacity: 0.6,
      insertionMarkerColour: p.line,
      insertionMarkerOpacity: 0.6,
      cursorColour: p.accent,
      selectedGlowColour: p.accent,
      selectedGlowOpacity: 1,
      replacementGlowColour: p.accent,
      replacementGlowOpacity: 1
    });
  }

  C.BlockTheme = { make: make, OUTLINE: OUTLINE };
})(globalThis.Clackety = globalThis.Clackety || {});
