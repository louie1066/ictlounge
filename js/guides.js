// Web guides: the page menu is one scrolling row. Put the open page in the middle, fade the side that has more
// buttons, and scroll the row with the < and > buttons.
document.querySelectorAll('.sg-menu ul').forEach(function (row) {
  var here = row.querySelector('[aria-current="page"]');
  if (here) {
    var a = here.getBoundingClientRect(), b = row.getBoundingClientRect();
    row.scrollLeft += a.left + a.width / 2 - b.left - b.width / 2;
  }
  var arrows = row.parentNode.querySelectorAll('button[data-step]');
  arrows.forEach(function (arrow) {
    arrow.addEventListener('click', function () {
      var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      row.scrollBy({ left: arrow.dataset.step * row.clientWidth * 0.75, behavior: calm ? 'auto' : 'smooth' });
    });
  });
  function fade() {
    row.classList.toggle('more-left', row.scrollLeft > 2);
    row.classList.toggle('more-right', row.scrollLeft + row.clientWidth < row.scrollWidth - 2);
    arrows.forEach(function (arrow) {
      var off = !row.classList.contains(arrow.dataset.step < 0 ? 'more-left' : 'more-right');
      arrow.setAttribute('aria-disabled', off);
      arrow.classList.toggle('is-off', off);
    });
  }
  row.addEventListener('scroll', fade, { passive: true });
  window.addEventListener('resize', fade);
  fade();
});
