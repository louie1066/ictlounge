# Gaming News source files

One file per week, named by its date: `content/gaming/YYYY-MM-DD.html` (for example `2026-12-13.html`).
`generate.py` builds `/gaming/index.html` and `/gaming/<date>.html` from these files, newest first, and adds
them to the nav, footer, site map, sitemap.xml and search. The index is never edited by hand.

## Format
The file starts with one comment holding valid JSON, then one `<section class="news-story">` per story:

    <!--news {"title": "Gaming News: week ending 13 December 2026", "summary": "One sentence, about 150 characters.", "start": "2026-12-07", "end": "2026-12-13"} -->
    <section class="news-story">
    <h2>Story headline</h2>
    <h3>What happened</h3>
    <p>Short paragraphs in our own words.</p>
    <h3 class="section-divider">Why it matters</h3>
    <p>...</p>
    <p class="news-caveat"><strong>Not confirmed:</strong> anything uncertain.</p>
    <p class="news-source">Source: <a href="https://..." target="_blank" rel="noopener noreferrer">Outlet: short description<span class="visually-hidden"> (opens in a new tab)</span></a> (date)</p>
    <figure class="lesson-figure"><img src="{{root}}images/gaming/YYYY-MM-DD-topic.webp" alt="Describe the picture"><figcaption>Photo: Author, licence, via Wikimedia Commons</figcaption></figure>
    </section>

## Rules
- Exactly one `<figure>` per story and a source link starting `https://`; the build stops otherwise.
- The first `<h3>` in a story has no class; later ones use `class="section-divider"`.
- Pictures: every story uses a real photo from Wikimedia Commons. No SVG diagrams and no drawn pictures on gaming pages. The photo must show something that is actually part of the story (the hardware, event, place, company's own sign or product). A generic stock-style photo (for example a desktop PC on a story about a game) does not count.
- Search Commons hard before giving up on a story. Try at least six different search terms, in turn: the exact product or hardware name, the company name, the place, the event, the generic technology name (for example "handheld console" or "games convention"), and synonyms or related category pages. Open each candidate, check its licence and that it shows the story's subject. The Commons API rate-limits requests (HTTP 429): make one request at a time and wait between them.
- If no fitting photo is found after that search, drop the story and replace it with the next-ranked lead that has a photo, so the page keeps about 7 stories with one photo each. In the PR body, list each dropped story and the search terms that failed.
- Photo rules: use only public-domain or Creative Commons photos (for example Wikimedia Commons) whose licence allows reuse; never copy news-site photos. Download a copy (no hotlinking), crop to 4:3, resize to 1200x900, strip camera data, save as `images/gaming/YYYY-MM-DD-topic.webp` (or .jpg), and write real alt text. The caption must end with a credit, `Photo: Author, licence, via site` (the build stops without "Photo:"). Add one line per photo to `content/gaming/photo-licences.md`: file, page URL, author, licence and date checked. If attribution is required, the credit is it.
- Photos of identifiable private people or children are not used. Logos: a photo may show the story's own company name or logo (a sign on its building, its product, its stand), which is how a reader can tell the photo is about the story. Avoid a photo where another company's logo or advert is the main subject; if a different brand is visible but minor, say so in the caption. Avoid photos whose main subject is a poster or artwork (the designer holds that copyright). Never draw a logo in an SVG.
- No coloured cards on news pages: no `callout` boxes of any colour (the blue, green and yellow cards are for lesson pages). A caveat is a `<p class="news-caveat">` with a bold label. A definition is written inline in the paragraph: the term in regular quotation marks and italic, for example: <em>"slopaganda"</em> means ... The build stops if a news page contains a `callout`.
- Paraphrase; never copy article text (quotes under 15 words, one per source). Leave out any story that cannot be checked against a source.
- Desktop: picture in the right third beside the text. Phones and tablets: picture under the story. `generate.py` makes both copies.

## Story order (ranked by reach)
Put the stories in order of reach, highest first. Reach means how many readers a story affects and how widely independent outlets covered it. Judge in this order:
1. **People affected:** a change to a major platform, product or game used by millions ranks above a niche, single-title or industry-insider story.
2. **Coverage:** the number of independent outlets that reported it during the week (more outlets first). Count only separate newsrooms, not copies of the same report.
3. **Tie-break:** if still level, the story with the later date goes first.
Keep a spread of topics when choosing which stories to include, but do not move a lower-reach story up the page just to vary the topics. The "This week's stories" list follows the same order, because it is built from the page. In the PR body, list the stories in the order used and give a one-line reason for each position (for example: "affects all Switch 2 owners, reported by 6 outlets").

## Publishing
The weekly task opens a pull request on a branch named `gaming-YYYY-MM-DD`. The workflow `.github/workflows/news-automerge.yml` merges it automatically about 20 hours later and starts the deploy, if the build and `check.py` pass and the PR changes only `content/gaming/` and `images/gaming/` files. To stop a week going out: close the pull request, or add the label `hold` to it. To publish sooner: merge it yourself.

## Gaming-specific rules
- Topics: PC, console and mobile gaming news; releases and delays; hardware (consoles, handhelds, graphics cards, controllers); the games industry (studios, deals, layoffs, regulation); esports; retro and indie news. Keep it for a general audience, not only players.
- Sources: outlets that report their own news (Eurogamer, PC Gamer, Rock Paper Shotgun, IGN, GamesIndustry.biz) plus the platform and publisher newsrooms (Nintendo, PlayStation Blog, Xbox Wire, Steam news). No aggregator sites. Use a publisher's own announcement as the primary source whenever there is one.
- Rumours and leaks: leave them out. Only report a release date, price or feature if an official source or a reputable outlet with a named source confirms it. Mark anything not yet official with a `news-caveat` line.
- No review scores or review text copied from outlets. A story may say that an outlet reviewed a game, and link to it.
- Pictures: game screenshots, key art, box art, logos and characters are copyrighted, so they are not used. Use Wikimedia Commons photos only (consoles, controllers, handhelds, hardware, gaming events with no identifiable private people) with the credit rule above. No SVG pictures are drawn for gaming stories. If Mark supplies his own photos or licensed images, record them in `content/gaming/photo-licences.md` with where they came from and the licence.
- Each story keeps the same length as Tech News: 150 to 220 words, about 7 stories and about 1,500 words a page.
