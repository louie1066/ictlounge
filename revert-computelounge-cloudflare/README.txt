Cloudflare Pages switch: PREPARED THEN REVERTED (6 Dec 2026)

STATUS
- Deferred. The site stays on GitHub Pages for now (Mark's decision). Nothing in the live site has changed.
- The working tree was restored to the GitHub Pages setup: .github/workflows/pages.yml is back and generate.py writes build/CNAME again.

WHAT WAS TRIED (not in the repo any more)
- Deleted .github/workflows/pages.yml (GitHub Actions publish to GitHub Pages).
- Removed the CNAME write in generate.py and changed the SITE_URL comment to say Cloudflare Pages.

BACKUPS
- backup/generate.py and backup/.github/workflows/pages.yml are the files restored by the revert.

WHEN MOVING TO CLOUDFLARE LATER
- Build command: python3 generate.py && python3 check.py
- Build output directory: build
- Environment variable PYTHON_VERSION = 3.13
- Custom domain: computelounge.com (move DNS to Cloudflare or add the records Cloudflare asks for).
- Then delete pages.yml and the CNAME write, as above.
