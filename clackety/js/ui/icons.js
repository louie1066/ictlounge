// js/ui/icons.js
// Owner: task 5. C.Icons: every icon, drawn here as 24×24 line art (2px strokes, round ends, currentColor).
(function (C) {
  'use strict';

  const SVG = 'http://www.w3.org/2000/svg';

  // A dot is a zero-length line: the round end makes it round.
  const PATHS = {
    go: 'M7 4.5 19.5 12 7 19.5Z',
    stop: 'M7 6h10a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1Z',
    fullscreen: 'M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5',
    'exit-fullscreen': 'M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5',
    keys: 'M4 6h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1ZM7 10h0M10.3 10h0M13.7 10h0M17 10h0M8 14h8',
    undo: 'M9 5 4 10l5 5M4 10h10a6 6 0 0 1 0 12h-3',
    redo: 'M15 5l5 5-5 5M20 10H10a6 6 0 0 0 0 12h3',
    'zoom-in': 'M10.5 4a6.5 6.5 0 1 1 0 13 6.5 6.5 0 0 1 0-13ZM15.5 15.500 21 21M8 10.500h5M10.500 8v5',
    'zoom-out': 'M10.5 4a6.5 6.5 0 1 1 0 13 6.5 6.5 0 0 1 0-13ZM15.5 15.500 21 21M8 10.500h5',
    tidy: 'M4 5h16M4 10h10M4 15h13M4 20h7',
    comment: 'M4 5h16v11H11l-5 4v-4H4ZM8 9h8M8 12h5',
    project: 'M3 7V5h6l2 2h10v12H3Z',
    learn: 'M12 6C9.500 4 6 4 3 5v13c3-1 6.500-1 9 1 2.500-2 6-2 9-1V5c-3-1-6.500-1-9 1ZM12 6v13',
    teacher: 'M2 9l10-5 10 5-10 5ZM6 11v5c3.500 3 8.500 3 12 0v-5M22 9v6',
    help: 'M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18ZM9.5 9.5a2.500 2.500 0 1 1 3.500 2.300c-.7.3-1 .9-1 1.700M12 17h0',
    sun: 'M12 8a4 4 0 1 1 0 8 4 4 0 0 1 0-8ZM12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500 19 19M19 5l-1.500 1.500M6.500 17.500 5 19',
    moon: 'M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500Z',
    close: 'M6 6l12 12M18 6 6 18',
    plus: 'M12 5v14M5 12h14',
    trash: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5',
    copy: 'M9 9h11v11H9ZM5 15H4V4h11v1',
    edit: 'M4 20l1-4L16 5l3 3L8 19ZM14 7l3 3M13 20h7',
    upload: 'M12 16V4M7 9l5-5 5 5M4 16v4h16v-4',
    download: 'M12 4v12M7 11l5 5 5-5M4 16v4h16v-4',
    link: 'M10 14a4 4 0 0 0 6 .5l3-3A4 4 0 0 0 13.500 6L12 7.500M14 10a4 4 0 0 0-6-.5l-3 3A4 4 0 0 0 10.500 18l1.500-1.500',
    tick: 'M4 12.500 9.500 18 20 6.500',
    cross: 'M7 7l10 10M17 7 7 17',
    bug: 'M8 10a4 4 0 0 1 8 0v5a4 4 0 0 1-8 0ZM9.500 7 8 4M14.500 7 16 4M8 12H3M16 12h5M8 16l-4 3M16 16l4 3M12 11v8',
    hint: 'M9 16c0-2-3-3.500-3-7a6 6 0 0 1 12 0c0 3.500-3 5-3 7ZM9 19h6M10 22h4',
    step: 'M5 5l9 7-9 7ZM18 5v14',
    slow: 'M12 4a8 8 0 1 1 0 16 8 8 0 0 1 0-16ZM12 8v4l3 2',
    pause: 'M8 5v14M16 5v14',
    stage: 'M3 5h18M5 5v14h14V5M9 16l3-6 3 6Z',
    blocks: 'M4 4h4v2h4V4h8v7h-8v2H8v-2H4ZM4 15h4v2h4v-2h8v5H4Z',
    panel: 'M3 4h18v16H3ZM3 14h18M6 17h4',
    'chevron-down': 'M6 9l6 6 6-6',
    eye: 'M2 12c3-5 6.500-7 10-7s7 2 10 7c-3 5-6.500 7-10 7s-7-2-10-7ZM12 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6Z',
    pen: 'M4 20l2-6L16 4l4 4L10 18ZM14 6l4 4',
    line: 'M5 19 19 5M5 19h0M19 5h0',
    box: 'M4 6h16v12H4Z',
    circle: 'M12 4a8 8 0 1 1 0 16 8 8 0 0 1 0-16Z',
    fill: 'M11 3l8 8-8 8-7-7ZM4.500 12h14M20 15c1.500 2 2 3 2 4a2 2 0 0 1-4 0c0-1 .5-2 2-4Z',
    eraser: 'M14 4l6 6-9 9H8l-4-4ZM9 9l6 6M11 19h9',
    move: 'M12 3v18M3 12h18M9 6l3-3 3 3M9 18l3 3 3-3M6 9l-3 3 3 3M18 9l3 3-3 3',
    more: 'M5 12h0M12 12h0M19 12h0',
    'cat-events': 'M13 3 5 13h6l-1 8 9-11h-6Z',
    'cat-motion': 'M4 19c0-7 4-11 13-11M13 4l5 4-5 4',
    'cat-looks': 'M2 12c3-5 6.500-7 10-7s7 2 10 7c-3 5-6.500 7-10 7s-7-2-10-7ZM12 9a3 3 0 1 1 0 6 3 3 0 0 1 0-6Z',
    'cat-sound': 'M4 9h3l5-4v14l-5-4H4ZM16 9a4 4 0 0 1 0 6M18.500 6.500a8 8 0 0 1 0 11',
    'cat-control': 'M19 8a8 8 0 1 0 1 6M20 3v5h-5',
    'cat-sensing': 'M12 4h0M8 7c-.5-5 8.500-5 8 0M10 20l-4-6 2-1 2 2V8a1.500 1.500 0 0 1 3 0v5l5 1v3l-2 4',
    'cat-operators': 'M4 8h7M7.500 4.500v7M13 15h7M13 19h7',
    'cat-data': 'M3 8l9-4 9 4v9l-9 4-9-4ZM3 8l9 4 9-4M12 12v9',
    'cat-myblocks': 'M3 5h5v2h5V5h8v14H3ZM12 9l1.300 2.600 2.900.4-2.100 2 .5 2.900-2.600-1.400-2.600 1.400.5-2.900-2.100-2 2.900-.4Z',
    'cat-pen': 'M12 3l7 11-4 4H9l-4-4ZM12 3v9M12 12h0M9 21h6'
  };

  function get(name) {
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('width', '24');
    svg.setAttribute('height', '24');
    svg.setAttribute('fill', 'none');
    svg.setAttribute('stroke', 'currentColor');
    svg.setAttribute('stroke-width', '2');
    svg.setAttribute('stroke-linecap', 'round');
    svg.setAttribute('stroke-linejoin', 'round');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('focusable', 'false');
    svg.setAttribute('class', 'icon');
    const path = document.createElementNS(SVG, 'path');
    path.setAttribute('d', PATHS[name] || '');
    if (name === 'go' || name === 'stop') path.setAttribute('fill', 'currentColor');
    svg.appendChild(path);
    return svg;
  }

  // Puts the named icon at the start of every element with data-icon (once; call again after changing the name).
  function fill(root) {
    const list = Array.prototype.slice.call((root || document).querySelectorAll('[data-icon]'));
    if (root && root.matches && root.matches('[data-icon]')) list.push(root);
    list.forEach(function (node) {
      const old = node.querySelector(':scope > svg.icon');
      if (old) old.remove();
      node.insertBefore(get(node.getAttribute('data-icon')), node.firstChild);
    });
  }

  C.Icons = { get: get, fill: fill, names: function () { return Object.keys(PATHS); } };
})(globalThis.Clackety = globalThis.Clackety || {});
