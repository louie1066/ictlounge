# Blog source files

One file per article: `content/blog/<category>/<slug>.html` (for example `content/blog/gaming-history/history-of-atari.html`).
`generate.py` builds `/blog/`, `/blog/<category>/` and `/blog/<category>/<slug>.html`, and adds them to the nav, drawer, home page,
site map, sitemap.xml and search. Generated pages are never edited by hand.

## Format
The file starts with one comment holding valid JSON, then the article body (no `<h1>`; the title comes from the JSON):

    <!--blog {"title": "70 characters or fewer", "summary": "90 to 170 characters.", "published": "2026-12-08", "image": "images/blog/hero.webp", "keywords": "optional, comma, list"} -->
    <h2>First section</h2>
    <p>Text with a citation.<sup class="cite"><a href="#src-1" aria-label="Source 1">[1]</a></sup></p>

Optional meta fields: `updated` (ISO date), `image_alt`. The "In this article" list is built from the `<h2>` headings.

## Rules (the build stops if they are broken)
- At least 3 numbered sources in `<h2 id="sources">Sources</h2>` as `<ol><li id="src-N">`; every `[N]` citation must exist.
- Every picture is a `<figure class="lesson-figure">` with alt text of 25+ characters and a caption that contains "Photo:" and an https link to the author or licence page.
- No SVG: no `<svg>` and no `.svg` pictures in articles. Photos only, from Wikimedia Commons (CC or public domain), Unsplash (free Unsplash License only, never Unsplash+) or Mark's own.
  Exception (Mark's request, 19 Dec 2026): the `video-game-articles` category may also use ComputeLounge's own genre scenes
  from `images/blog/genre/*.svg`, in `<figure class="lesson-figure genre-art">` with an "Illustration:" caption. They show the
  type of game only: never a game's own characters, logos, items or scenes (made by `scripts/make_genre_svgs.py`).
  On these articles the category's article list is the sticky right-hand card (`STICKY_CATEGORY_CARD` in generate.py).
- Pictures: 4:3, 1200x900 webp, stored in `images/blog/`; the `image` meta (hero) must be one of them. Avoid identifiable private people and children.
- Record every picture in `content/blog/photo-licences.md`.
- Write in our own words (British English); quotes under 15 words, one per source. Say where sources disagree.
- Write so the article reads as if a human wrote it (Mark's instruction, 10 Dec 2026). Use British English, and say where sources disagree.
- Give each source's full name the first time it appears in the article text, then abbreviate it (for example, "British Film Institute (BFI)", then "BFI"). The same applies to the Sources list.
- The "at a glance" facts are a bulleted list (`<ul class="blog-facts">`), each item starting with a bold label, not a definition list. `check.py` stops the build on a definition list.
- Checks before any PR: re-check every fact and paraphrase against the full source pages, and build a per-claim table in the PR body (claim, source URL, supporting sentence, change made). Do not say checks are done unless every row is resolved.
- Title 70 characters or fewer; summary 90 to 170 characters.

## Adding a category
Add an entry to `BLOG_CATEGORIES` in `generate.py` (key, label, description, intro), then create `content/blog/<key>/`.

## Article idea lists (weekly blog tasks)
`content/blog/ideas/computing-history-ideas.csv` and `gaming-history-ideas.csv` hold 52 ideas each (columns: id, status, category, slug, title, summary, era, topics_to_cover, key people, dates, sources, Wikimedia search terms, image slots, notes, published_date).
- A weekly task picks one row with status `Idea` AT RANDOM (never in CSV order), writes the article, and sets that row's `status` to `Written` and `published_date` to the article date. A row Mark has filled with his own images (image_N columns) is used with those images.
- Branches for the weekly blog tasks are named `blog-computing-YYYY-MM-DD` and `blog-gaming-YYYY-MM-DD`; `.github/workflows/news-automerge.yml` merges them about 20 hours after the pull request opens unless it is closed or labelled `hold`.

## Timelines
Each timeline is a folder `content/blog/<slug>/` that builds `/blog/<slug>/`: an intro page with a sideways-scrolling timeline
(js/timeline.js; snake layout from 1024px) and one short page per development. Current timelines:
`computing-history-timeline` (Computing History Timeline) and `gaming-history-timeline` (Gaming History Timeline;
batch 1 has 5 rows, later batches 7). They are listed in `TIMELINES` in `generate.py` (slug, title,
summary, menu_blurb, page_title, aria_label), and the menu panel, phone drawer, Blog index, site map and search follow that order.
A timeline with no entry files is not built or linked.

To add a timeline: add its dict to `TIMELINES`, an icon to `BLOG_ICONS` under the same slug, and the folder with
`timeline.json` (`intro`: list of HTML paragraphs; `eras`: key, label, years, hue, in year order so the era bands do not split),
`plan.csv` (every planned development in order and batch; set `status` to `Written` when built) and the entry files.

Rules shared by every timeline:
- Each entry file starts with `<!--timeline {"title", "date_label", "sort_year", "era", "summary", "image", "image_alt", "published"} -->`,
  optional `"read_more"` (a full blog article on the same subject, e.g. `blog/computing-history/colossus.html`).
  Then 2 or 3 short paragraphs (the last starts `<strong>Why it matters:</strong>`), exactly one picture, and at least 2 sources.
- Keep the text short (about 150 to 200 words) so the description and picture fit on one desktop screen.
- `sort_year` orders the timeline (BCE years are negative; add .5 to order two events in the same year).
- The same fact, paraphrase and per-claim checks as articles apply before the PR is opened.
- Layout checks: entry pages at 1280, 768 and 390px; the index at 1440, 1280, 1024, 768 and 390px (no clipped text, no
  label or card clashes, no stacked cards).

## No first person (Mark, 28 Dec 2026)
The site describes what it offers. Articles and pages never refer to the writer or site owner (no "I", "my", "a teacher").
