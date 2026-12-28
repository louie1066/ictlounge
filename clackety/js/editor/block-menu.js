// js/editor/block-menu.js
// C.BlockMenu: the menu that opens on a right click or a long press, in plain words.
(function (C) {
  'use strict';

  const WORDS = {
    DUPLICATE_BLOCK: 'Duplicate',
    DUPLICATE_COMMENT: 'Duplicate comment',
    ADD_COMMENT: 'Add a comment',
    REMOVE_COMMENT: 'Delete comment',
    CLEAN_UP: 'Tidy blocks',
    DELETE_BLOCK: 'Delete block',
    DELETE_X_BLOCKS: 'Delete %1 blocks'
  };
  // Options that mean nothing to a learner here, or that the workspace has switched off.
  const HIDDEN = ['blockInline', 'blockCollapseExpand', 'blockDisable', 'blockHelp', 'collapseWorkspace', 'expandWorkspace'];

  // The block and what is inside it, but not the blocks under it or the white boxes for numbers and words.
  function countOf(block) {
    const real = function (b) { return b.getDescendants(false).filter(function (d) { return !d.isShadow(); }).length; };
    const next = block.getNextBlock();
    return real(block) - (next ? real(next) : 0);
  }

  function install(B) {
    Object.assign(B.Msg, WORDS);
    const registry = B.ContextMenuRegistry.registry;
    HIDDEN.forEach(function (id) { if (registry.getItem(id)) registry.unregister(id); });
    const words = function (n) {
      return n === 1 ? B.Msg.DELETE_BLOCK : B.Msg.DELETE_X_BLOCKS.replace('%1', String(n));
    };
    registry.getItem('blockDelete').displayText = function (scope) { return words(countOf(scope.block)); };
    registry.getItem('workspaceDelete').displayText = function (scope) {
      return words(scope.workspace.getAllBlocks(false).filter(function (b) { return !b.isShadow(); }).length);
    };
  }

  C.BlockMenu = { install: install };
})(globalThis.Clackety = globalThis.Clackety || {});
