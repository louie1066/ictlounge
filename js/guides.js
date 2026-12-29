// Web guides: the page menu is one scrolling row. Put the open page in the middle and fade the side that has more buttons.
document.querySelectorAll('.sg-menu ul').forEach(function (row) {
  var here = row.querySelector('[aria-current="page"]');
  if (here) {
    var a = here.getBoundingClientRect(), b = row.getBoundingClientRect();
    row.scrollLeft += a.left + a.width / 2 - b.left - b.width / 2;
  }
  function fade() {
    row.classList.toggle('more-left', row.scrollLeft > 2);
    row.classList.toggle('more-right', row.scrollLeft + row.clientWidth < row.scrollWidth - 2);
  }
  row.addEventListener('scroll', fade, { passive: true });
  window.addEventListener('resize', fade);
  fade();
});
