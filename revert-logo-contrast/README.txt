Revert: header logo contrast (desktop)

What changed
- New file images/brand/computelounge-logo-header.svg: the desktop header logo with brighter colour bars
  (red #ff5252, orange #ff9f1c, amber #ffd60a, green #4ade80, blue #22d3ee; bars 10 units tall instead of 8)
  and a lighter "Lounge" word (#e2e8f0 instead of #94a3b8).
- templates/layout.html: the full header logo now points to computelounge-logo-header.svg instead of
  computelounge-logo-dark.svg (the old file is unchanged and still in the site).

Restore before publishing (nothing published yet)
  git checkout -- templates/layout.html
  rm images/brand/computelounge-logo-header.svg

Restore after publishing
  cp backup/templates/layout.html templates/layout.html
  git rm images/brand/computelounge-logo-header.svg
  then run python3 generate.py and push to main.

Favicon (same change, 2026-12-07)
- New files: images/brand/computelounge-favicon-v2.svg (bigger CL letters, less space at the edge, brighter bars), computelounge-favicon-v2-32.png and computelounge-apple-touch-v2.png (rebuilt from the v2 SVG; the old PNGs were showing as broken images).
- templates/layout.html lines 9-11 now point to the v2 files.
- To revert: put back the old three lines (computelounge-favicon.svg, computelounge-favicon-32.png, computelounge-apple-touch-icon.png) and delete the three v2 files.

Logo, second brighter pass (2026-12-07)
- New file images/brand/computelounge-logo-header-v2.svg: bars a little brighter (red #ff6b6b, orange #ffad33, amber #ffe033, green #6ee78a, blue #5ff0ff); "Compute" white #ffffff (was #f1f5f9); "Lounge" #f1f5f9 (was #e2e8f0).
- templates/layout.html now links computelounge-logo-header-v2.svg instead of computelounge-logo-header.svg.
- To revert: point layout.html back to computelounge-logo-header.svg (the first version, kept in the repo).

Logo, third pass (2026-12-07)
- New file images/brand/computelounge-logo-header-v3.svg: bars brighter again (red #ff8585, orange #ffbf55, amber #fff05a, green #8ff7a4, blue #7cf7ff); both words white #ffffff.
- templates/layout.html now links the v3 file. To revert, point it back to computelounge-logo-header-v2.svg (live).

Logo, fourth pass (2026-12-07)
- New file images/brand/computelounge-logo-header-v4.svg: same as v3, but "Lounge" is pale blue #e0f2fe (was white). "Compute" stays white.
- templates/layout.html now links the v4 file. To revert, point it back to computelounge-logo-header-v3.svg (live).
