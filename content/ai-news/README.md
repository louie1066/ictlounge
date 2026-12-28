# AI News source files

One file per week, named by its date: `content/ai-news/YYYY-MM-DD.html` (for example `2026-12-13.html`).
`generate.py` builds `/ai-news/index.html` and `/ai-news/<date>.html` from these files, newest first, and adds
them to the nav, footer, site map, sitemap.xml and search. The index is never edited by hand.

## Format
The file starts with one comment holding valid JSON, then one `<section class="news-story">` per story:

    <!--news {"title": "AI News: week ending 13 December 2026", "summary": "One sentence, about 150 characters.", "start": "2026-12-07", "end": "2026-12-13"} -->
    <section class="news-story">
    <h2>Story headline</h2>
    <h3>What happened</h3>
    <p>Short paragraphs in our own words.</p>
    <h3 class="section-divider">Why it matters</h3>
    <p>...</p>
    <p class="news-caveat"><strong>Not confirmed:</strong> anything uncertain.</p>
    <p class="news-source">Source: <a href="https://..." target="_blank" rel="noopener noreferrer">Outlet: short description<span class="visually-hidden"> (opens in a new tab)</span></a> (date)</p>
    <figure class="lesson-figure"><img src="{{root}}images/ai-news/YYYY-MM-DD-topic.svg" alt="Describe the picture"><figcaption>Short caption</figcaption></figure>
    </section>

## Rules
- Exactly one `<figure>` per story and a source link starting `https://`; the build stops otherwise.
- The first `<h3>` in a story has no class; later ones use `class="section-divider"`.
- Pictures: use a web photo only if it shows something that is actually part of the story (the hardware, event or place involved). A generic stock-style photo (for example a laptop on a story about a new law) does not count. If no photo fits, or none can be downloaded, draw a small SVG diagram that explains something about the story (a timeline, a comparison, how something works; viewBox 0 0 400 300, text 17px or larger, `<title>` and `<desc>`; no known characters, logos or mascots). Say in the PR body which stories got a diagram and why. Search Wikimedia Commons and Unsplash properly before falling back to a diagram (try the product, company, place and event). Diagrams must not all look the same: pick a design that suits the story (timeline, bar chart, big-number callout, comparison cards, checklist, settings switches, date window, merger diagram) and vary colours, so no two stories on a page share a design.
- Photo rules: use only photos from Wikimedia Commons and Unsplash (free Unsplash License only, never Unsplash+): on Wikimedia Commons public-domain or Creative Commons photos whose licence allows reuse; never copy news-site photos. Download a copy (no hotlinking), crop to 4:3, resize to 1200x900, strip camera data, save as `images/ai-news/YYYY-MM-DD-topic.webp` (or .jpg), and write real alt text. The caption must end with a credit, `Photo: Author, licence, via site` (the build stops without "Photo:"). Add one line per photo to `content/ai-news/photo-licences.md`: file, page URL, author, licence and date checked. If attribution is required, the credit is it. For Unsplash photos the licence is `Unsplash License`, linked to https://unsplash.com/license; never use Unsplash+ photos.
- Photos of identifiable private people or children are not used. Logos: a photo may show the story's own company name or logo (a sign on its building, its product, its stand), which is how a reader can tell the photo is about the story. Avoid a photo where another company's logo or advert is the main subject; if a different brand is visible but minor, say so in the caption. Avoid photos whose main subject is a poster or artwork (the designer holds that copyright). Never draw a logo in an SVG.
- No coloured cards on news pages: no `callout` boxes of any colour (the blue, green and yellow cards are for lesson pages). A caveat is a `<p class="news-caveat">` with a bold label. A definition is written inline in the paragraph: the term in regular quotation marks and italic, for example: <em>"slopaganda"</em> means ... The build stops if a news page contains a `callout`.
- Paraphrase; never copy article text (quotes under 15 words, one per source). Leave out any story that cannot be checked against a source.
- Desktop: picture in the right third beside the text. Phones and tablets: picture under the story. `generate.py` makes both copies.

## Story order (ranked by reach)
Put the stories in order of reach, highest first. Reach means how many readers a story affects and how widely independent outlets covered it. Judge in this order:
1. **People affected:** a change to a major platform, product or law affecting millions ranks above a niche, single-product or industry-insider story.
2. **Coverage:** the number of independent outlets that reported it during the week (more outlets first). Count only separate newsrooms, not copies of the same report.
3. **Tie-break:** if still level, the story with the later date goes first.
Keep a spread of topics when choosing which stories to include, but do not move a lower-reach story up the page just to vary the topics. The "This week's stories" list follows the same order, because it is built from the page. In the PR body, list the stories in the order used and give a one-line reason for each position (for example: "affects everyone using a widely used chatbot, reported by 6 outlets").

## Publishing
The weekly task opens a pull request on a branch named `ai-news-YYYY-MM-DD`. The workflow `.github/workflows/news-automerge.yml` merges it automatically about 20 hours later and starts the deploy, if the build and `check.py` pass and the PR changes only `content/ai-news/` and `images/ai-news/` files. To stop a week going out: close the pull request, or add the label `hold` to it. To publish sooner: merge it yourself.

## AI-specific rules
- Topics: new AI models and tools; research; AI in education; safety; law and regulation; business and chips; everyday uses. Keep it for a general audience, not only specialists.
- Sources: outlets that report their own news (MIT Technology Review, Ars Technica, The Verge, Wired, Reuters, BBC, Nature news, The Register, IEEE Spectrum, Tes, EdSurge, Schools Week) plus primary sources: company newsrooms (OpenAI, Google and DeepMind, Anthropic, Microsoft, Meta, Nvidia and others), research papers and regulators (European Commission, UK AI Security Institute, NIST). No aggregators, rumour sites or social media posts.
- Company claims (benchmark scores, "best", "first", safety claims) are attributed to the company in the text, never stated as fact, and independent evidence is given when there is any. Treat every AI company the same, including Anthropic. A preprint is called "not yet peer reviewed".
- No repeats: skip any story already in that week's Tech News page (`content/news/`, or its open pull request on branch `news-YYYY-MM-DD`) or in earlier AI News pages, unless there is a real new development.
- Rumours and leaks: leave them out. Give prices, dates and features only from an official source or a named-source report. Mark anything not yet official with a `news-caveat` line.
- Pictures: real hardware, buildings, devices, robots or places that are part of the story. No AI-generated pictures, no glowing-brain or humanoid-robot stock pictures, and no screenshots of products. Use Wikimedia Commons or Unsplash (Unsplash License only, never Unsplash+) with the credit rule above, and fall back to a simple SVG drawn in code. If Mark supplies his own photos or licensed images, record them in `content/ai-news/photo-licences.md` with where they came from and the licence.
- Each story keeps the same length as Tech News: 150 to 220 words, about 7 stories and about 1,500 words a page.

## Fortnightly issues and saved leads (from January 2027)
A new page comes out every two weeks and covers 14 days (Monday to Sunday, twice). Where this file says "week", read it as that two-week period.
On the Sunday in between, a separate run saves leads for the first week in `ai-news-candidates.md` on the branch `origin/news-candidates` (never on main). Before researching, run `git fetch origin news-candidates` and `git show origin/news-candidates:ai-news-candidates.md`. Use it as leads only: check every story against its source again, then give the second week real attention. A story from the last weekend before the period may be included if the previous issue missed it.
