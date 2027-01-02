// Web guides: the page menu is one scrolling row. Put the open page in the middle and fade the side that has more buttons.
// When the links do not all fit, < and > scroll the row. When they all fit, < and > stay links to the previous and next page.
document.querySelectorAll('.sg-menu ul').forEach(function (row) {
  var here = row.querySelector('[aria-current="page"]');
  if (here) {
    var a = here.getBoundingClientRect(), b = row.getBoundingClientRect();
    row.scrollLeft += a.left + a.width / 2 - b.left - b.width / 2;
  }
  var pageArrows = row.parentNode.querySelectorAll('.credit-arrow');
  function scrollButton(sign, label, direction) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'credit-arrow';
    button.textContent = sign;
    button.setAttribute('aria-label', label);
    button.addEventListener('click', function () {
      // Nearly one row at a time: the links under the faded edges stay in view.
      row.scrollBy({ left: direction * Math.max(row.clientWidth / 2, row.clientWidth - 80),
        behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
    return button;
  }
  function setOff(button, off) {
    button.classList.toggle('is-off', off);
    button.setAttribute('aria-disabled', off);
  }
  var back = scrollButton('<', 'Scroll back through the links', -1), on = scrollButton('>', 'Scroll on through the links', 1);
  row.before(back);
  row.after(on);
  function fade() {
    var scrolls = row.scrollWidth > row.clientWidth + 2;
    pageArrows.forEach(function (arrow) { arrow.hidden = scrolls; });
    back.hidden = on.hidden = !scrolls;
    row.classList.toggle('more-left', row.scrollLeft > 2);
    row.classList.toggle('more-right', row.scrollLeft + row.clientWidth < row.scrollWidth - 2);
    setOff(back, !row.classList.contains('more-left'));
    setOff(on, !row.classList.contains('more-right'));
  }
  row.addEventListener('scroll', fade, { passive: true });
  window.addEventListener('resize', fade);
  fade();
});

// The complete code of a web guide (.sg-copy): a Copy button for each box. Code that is selected by hand is copied without extra empty lines too.
(function () {
  var boxes = document.querySelectorAll('.sg-copy');
  if (!boxes.length) { return; }
  var live = document.createElement('p');
  live.className = 'visually-hidden';
  live.setAttribute('role', 'status');
  document.body.appendChild(live);

  function clean(text) { return text.replace(/^ $/gm, ''); }   // an empty line holds one space on the page
  function oldCopy(text) {   // for browsers that do not allow the clipboard
    var area = document.createElement('textarea'), had = document.activeElement, ok = false;
    area.value = text;
    area.setAttribute('readonly', '');
    area.className = 'visually-hidden';
    document.body.appendChild(area);
    area.select();
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    area.remove();
    if (had && had.focus) { had.focus({ preventScroll: true }); }
    return ok;
  }
  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return oldCopy(text); });
    }
    return Promise.resolve(oldCopy(text));
  }

  boxes.forEach(function (box) {
    var head = box.querySelector('figcaption'), code = box.querySelector('code'), button = document.createElement('button'), timer;
    var name = head.textContent.replace(' tab', '');
    button.type = 'button';
    button.className = 'sg-copy-button';
    button.textContent = 'Copy';
    button.setAttribute('aria-label', 'Copy the ' + name + ' code');
    button.addEventListener('click', function () {
      copy(clean(code.textContent).replace(/\n$/, '')).then(function (ok) {
        button.textContent = ok ? 'Copied' : 'Not copied';
        live.textContent = ok ? name + ' code copied.' : 'The code was not copied. Select it and copy it yourself.';
        clearTimeout(timer);
        timer = setTimeout(function () { button.textContent = 'Copy'; live.textContent = ''; }, 2000);
      });
    });
    head.appendChild(button);
    box.addEventListener('copy', function (event) {
      var picked = window.getSelection();
      if (!picked.rangeCount || !event.clipboardData) { return; }
      event.clipboardData.setData('text/plain', clean(picked.getRangeAt(0).cloneContents().textContent));
      event.preventDefault();
    });
  });
})();
