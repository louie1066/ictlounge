// js/ui/theme.js
// C.Theme: light or dark. Follows the device until the learner chooses with #btn-theme.
(function (C) {
  'use strict';

  const KEY = /[?&]course\b/.test(window.location.search) ? 'clackety-course.theme' : 'clackety.theme'; // ?course: inside a course lesson
  let mode = 'light';
  let query = null;

  function stored() {
    try {
      const value = window.localStorage.getItem(KEY);
      return value === 'light' || value === 'dark' ? value : null;
    } catch (err) {
      return null;
    }
  }

  function apply(next) {
    mode = next;
    document.documentElement.setAttribute('data-theme', mode);
    const button = document.getElementById('btn-theme');
    if (button) {
      // The button says what pressing it will give.
      const label = mode === 'dark' ? 'Light mode' : 'Dark mode';
      button.setAttribute('aria-label', label);
      button.setAttribute('title', label);
      button.setAttribute('data-icon', mode === 'dark' ? 'sun' : 'moon');
      const text = button.querySelector('.label');
      if (text) text.textContent = label;
      C.Icons.fill(button);
    }
    C.Bus.emit('ui:theme', { theme: mode });
  }

  function toggle() {
    const next = mode === 'dark' ? 'light' : 'dark';
    try {
      window.localStorage.setItem(KEY, next);
    } catch (err) {
      // Private browsing or blocked storage: the choice lasts until the page is closed.
    }
    apply(next);
  }

  function init() {
    query = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    const button = document.getElementById('btn-theme');
    if (button) button.addEventListener('click', toggle);
    if (query && query.addEventListener) {
      query.addEventListener('change', function () {
        if (!stored()) apply(query.matches ? 'dark' : 'light');
      });
    }
    apply(stored() || (query && query.matches ? 'dark' : 'light'));
  }

  C.Theme = {
    init: init,
    toggle: toggle,
    get mode() { return mode; }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
