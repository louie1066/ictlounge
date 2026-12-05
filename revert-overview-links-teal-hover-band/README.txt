Header overview links, teal text-link hover, course menu heading band (2026-12-05)
Backed up (saved here as generate.py and styles.css, from the last published commit 2b3ced7):
  generate.py
  css/styles.css
Restore (run from the site source folder):
  cp revert-overview-links-teal-hover-band/generate.py generate.py
  cp revert-overview-links-teal-hover-band/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed:
  1. generate.py: desktop header course panel (nav_group) links each unit to its overview page
     (new OVERVIEW_TARGETS, overview_targets(), desktop_topic_url(); filled in main()). Units without an overview page
     keep their old link. The phone drawer is unchanged.
  2. css/styles.css, text-link hover (main p a:hover, main li a:hover): light theme #B84A00 -> #0f766e;
     dark theme #FFA66B -> #5eead4. Applies to body text and breadcrumbs.
  3. css/styles.css, desktop course menu card (1024px and up): new rule .quick-links-title { margin: 0 -10px 6px; padding: 10px; }
     so the heading band lines up with the link rows.
