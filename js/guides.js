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
