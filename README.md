# stackhidden.com

Personal portfolio of Vishnuvardhan Reddy Kaithapuram, Software Development Engineer at Amazon Advertising, New York.

**Live site:** https://stackhidden.com
**Repository:** https://github.com/vishuvardhan16/stackhidden.com (this repo, and the only repo that serves the site)

The site is a hand-built static page: plain HTML, CSS, and JavaScript. No framework, no build step, no external scripts, fonts, CDNs, or trackers. What you see in this repo is exactly what the server sends.

---

## Project details

### What the site does

| Area | What it is |
| --- | --- |
| Hero | Name, current role (Software Development Engineer, Advertising Analytics and Insights at Amazon), his tech stack in his own words: Back-End Engineering, Java, APIs, Big Data. Live New York clock, the animated data hero figure, and the At a glance panel with the animated lineage core. The hero's lines rise into place once on load. Since Nov 8, 2026 a looping lineage-network video runs behind the whole top of the page, in the theme's colours. |
| About | Short professional summary aligned with his LinkedIn profile. |
| Experience | Full verified timeline from LinkedIn: Amazon (Sep 2022 to present), Uptycs intern, TA Digital associate and intern, Augmented Byte intern. It opens with the career as a trace: every role since 2019, and the graduate degree, as a span on a year axis that ends at today. Selecting a row gives its length and place, with a link to the full entry. |
| Engineering Work | Four case files from his Amazon record: insight ingestion orchestration, the Insights API, custom brands (ICM) in the Insights Store, and the Mosaic and Kaleidoscope agents. Each opens in place and answers to a `#case=` deep link. |
| Lineage, drawn out | An interactive SVG lineage graph that draws itself along the data flow on first view. Hover, tap, or keyboard-focus a stage to trace its upstream and downstream edges. Send a clean or a bad record through it and watch the quality gate route the bad one to Flagged anomalies, with a pipeline log. Labelled on the page as an illustrative diagram. |
| Writing / Featured In | Published Writing is a 5-second carousel of seven pieces, newest first, each under a publisher masthead with the publisher's logo, with the site's build log as a card below it. Featured In is a 5-second carousel of 46 expert quotes, newest first. Each slide leads with the same masthead, the date, and the article's headline, linked to the live article; the quote itself opens from "Read my quote". Both carousels have a pause button, then their position as a counter and a thin meter, then two arrow buttons. |
| Conference Talks / Contact | Two cards under the same masthead, newest first: the paper accepted at NICE-TEAS ASIA 2026, presented digitally, and the Marketplace Risk New York 2026 talk. The section was named Speaking until Nov 28, 2026; its id is still `#speaking`, and the header link reads "Talks". Contact by email (Gmail) or LinkedIn. |
| Query this page | A SQL console over seven tables built from the page's own HTML at load. Trace jumps from a result row to its source on the page; `#q=` links run a query on arrival. |

### Files

| File | Role |
| --- | --- |
| `index.html` | All content and structure. Architecture, content rules, and accessibility notes are documented in comments at the top of the file and on each section. |
| `style.css` | The dual light/dark theme system (CSS custom properties) and all layout. The theme system is documented in the stylesheet header. |
| `app.js` | Theme toggle (persisted), New York clock, background lineage canvas, lineage explorer and send-a-record, the writing and quotes carousels, the hero background video, scrollspy and scroll progress, the query console (tables, lexer, parser, executor), and the first-view reveals. Each feature is documented where it lives. |
| `assets/favicon.svg` | The only brand mark. |
| `assets/apple-touch-icon.png` | The home-screen icon: the favicon drawn full-bleed at 180px. `scripts/render-touch-icon.py` renders it from the favicon. |
| `assets/quote-eu-ai-act.webp`, `assets/quote-golden-dataset.webp` | Screenshots of the published Label Your Data quote blocks. Lossless WebP (v5): every pixel of the original PNG, at less than half the size. The Featured In carousel showed them until Nov 6, 2026, when its slides went headline first; they stay in `assets/`, unreferenced, as the record of each published quote. |
| `assets/quote-informatics-access-privacy.webp`, `assets/quote-informatics-everyday-decisions.webp`, `assets/quote-cto-sync-technical-debt.webp`, `assets/quote-tech-magazine-customer-requests.webp` | The quote cards for the two Informatics Magazine quotes, the CTO Sync quote, and the Tech Magazine quote, made in the style of the screenshots by `scripts/render-quote-card.py`. Lossless WebP. Unreferenced since Nov 6, 2026, like the screenshots. |
| `assets/data-hero.webp`, `assets/data-hero-loop.mp4` | The hero figure: the still is the video's poster. |
| `assets/hero-network-*.mp4`, `assets/hero-network-*.webp` | The hero background (Nov 8, 2026): a 10-second lineage-network loop per theme, at 1920x1080 for desktop and 720x1080 for 920px and under, each with its first frame as a WebP still. `scripts/render-hero-network.py` renders all eight. See `docs/the-hero-background.md`. |
| `assets/corner-friend.webp` | The corner friend (Nov 8, 2026): the owner's own drawing, cut out of its golden backdrop and cropped to a 240px square, with transparency, so the page shows round him. `scripts/cut-corner-friend.py` makes it from his original. An illustration, not a photograph. See `docs/the-cursor-bot.md`. |
| `assets/og-card.png` | The social share card. |
| `assets/logos/` | Official publisher logos, added by the owner on Nov 2, 2026. See `docs/publisher-logos.md`. |
| `404.html` | The page GitHub Pages serves, with status 404, for any address that has no file. Self-contained, with absolute URLs, because Pages serves it at any depth. |
| `robots.txt`, `sitemap.xml` | Crawl rules (everything allowed) and the one canonical URL. |
| `CNAME` | The custom domain for GitHub Pages: `stackhidden.com`. |

### Content rules (owner's standing instructions)

1. No photo of Vishnu anywhere on the site, including in screenshots used on it and in social preview tags.
2. Every claim traces to a verified source: his LinkedIn profile read live, his published articles, or a real build artefact. Titles, dates, roles, and stacks are never invented.
3. Do not name the Journal of Big Data in any bio or profile text.
4. He is a Software Engineer. Never title him a Data Engineer.
5. The site presents his current role and record only. No future-role aspiration is stated anywhere on the site.

### Project structure

| Folder | What it holds |
| --- | --- |
| `assets/` | The site's images and videos: the favicon and home-screen icon, the data hero figure, the hero background loops and their stills, the share card, the lineage core artwork, the six quote images (unreferenced since Nov 6, 2026), and the publisher logos. |
| `tests/` | The automated test suite: one module per area, plus shared browser helpers. `docs/test-plan.md` says what each module protects. |
| `scripts/` | `run-tests.sh`, the one command that runs the whole suite locally; `render-touch-icon.py`, which renders the home-screen icon from the favicon; `render-quote-card.py`, which renders a Featured In quote card; `render-hero-network.py`, which renders the hero background's videos and stills; `cut-corner-friend.py`, which cuts the corner friend out of the owner's drawing; and `stamp-assets.py`, which stamps the stylesheet and script links in `index.html` with each file's content version. |
| `docs/` | The working documents, kept in the repo: how the site works, motion, the query console, publisher logos, the cursor bot (the corner friend), the lineage core, the hero background, the content rules, deployment, testing, and the test plan. |
| `.github/workflows/` | The CI workflow (`site-checks`) that runs the same suite on every push and pull request. |

---

## Project design

### How the site is served

```mermaid
flowchart LR
    V[Visitor] -->|https://stackhidden.com| DNS
    subgraph Hostinger["Hostinger (domain registration + DNS only)"]
        DNS["DNS records<br/>A / AAAA to GitHub Pages<br/>CNAME www to vishuvardhan16.github.io"]
    end
    DNS --> GH["GitHub Pages<br/>repo vishuvardhan16/stackhidden.com<br/>main branch, root folder"]
    GH -->|index.html + style.css + app.js + assets| V
```

The domain registration stays at Hostinger because GitHub is not a domain registrar. Hosting, files, and HTTPS are entirely GitHub Pages. Enforce HTTPS is on; the certificate was issued on Oct 26, 2026.

### Page structure

```mermaid
flowchart TD
    H["Header: brand, section nav, theme toggle, scroll progress"]
    H --> Hero["Hero: role, tech stack, stats, animated lineage core, intro, network loop behind it"]
    Hero --> About
    About --> Experience["Experience: career trace, then the LinkedIn-verified entries"]
    Experience --> Work["Engineering Work: four case files"]
    Work --> Scope["Engineering Scope"]
    Scope --> Lineage["Lineage, drawn out: interactive SVG graph"]
    Lineage --> Writing["Published Writing: article carousel, mastheads"]
    Writing --> Featured["Featured In: quote carousel, 5s, mastheads"]
    Featured --> Speaking["Conference Talks: talk cards, mastheads"]
    Speaking --> Query["Query this page: SQL over the page itself"]
    Query --> Contact["Contact: email + LinkedIn"]
```

### The lineage diagram's subject

The interactive graph on the page draws the pipeline architecture his writing describes:

```mermaid
flowchart LR
    F[Advertiser feeds] --> I[Ingest]
    C[Clickstream] --> I
    I --> T[Spark transform]
    T --> G[Quality gate]
    G --> L[Data lake]
    G -. flagged .-> A[Flagged anomalies]
    L --> API[Data lake API]
    API --> AN[Advertiser analytics]
```

### Theme design

Both themes are one layout driven by CSS custom properties (`--bg`, `--panel`, `--card`, `--text`, `--muted`, `--accent`, `--accent2`, `--border`). The toggle flips `data-theme` on the root element and persists the choice in `localStorage`; a small inline script in the document head applies the saved theme before first paint so there is no flash of the wrong theme. The background canvas reads the same theme and re-palettes itself.

---

## How to test

### Running the checks

```bash
scripts/run-tests.sh
```

One command runs the automated suite: the static content-rule checks first, then the browser modules against the local files (theme, palette, case files, carousel, explorer, layout, motion, regressions, query console, records, animations, publishers, career, finishing touches, loading, the hero background, and the corner friend's look; `docs/test-plan.md` says what each protects), with a pass/fail line per module and a non-zero exit if anything fails. The browser modules need Playwright; the script uses the venv at `/tmp/pwenv` when it is present, and python3 otherwise. CI (`.github/workflows/ci.yml`) runs the same suite on every push and pull request, against the site served locally in the runner.

### Run it locally

```bash
cd stackhidden.com              # this repo, cloned
python3 -m http.server 8000     # then open http://localhost:8000
```

No build step. Editing a file and refreshing the browser is the whole loop.

### Pre-push checklist (every item must pass)

0. **Versions.** If `style.css` or `app.js` changed, run `python3 scripts/stamp-assets.py` (the static tests fail until you do).
1. **HTML structure.** Parse `index.html` (for example with Python's `html.parser`): zero errors, nothing unclosed, exactly one `h1`, landmarks present (`header`, `nav`, `main`, `footer`), every section has a heading.
2. **JavaScript syntax.** `node --check app.js` passes.
3. **Structured data.** The JSON-LD block in the head parses as valid JSON.
4. **Assets resolve.** Serve locally and confirm `index.html`, `style.css`, `app.js`, `404.html`, `robots.txt`, `sitemap.xml`, `assets/favicon.svg`, `assets/apple-touch-icon.png`, the eight `assets/hero-network-*` files, and every publisher logo return HTTP 200.
5. **No photo.** `grep -ri "profile.jpg" .` over the site files returns nothing, and no image of the owner exists in `assets/`.
6. **No forbidden wording.** `grep -ri "journal of big data" index.html` returns nothing; `grep -c "Senior" index.html` is 0; his title is never written as Data Engineer.
7. **Links.** Every external link is `https://` and has been opened and verified live (the three trade pieces, both Label Your Data articles, the Informatics Magazine Q&A, both speaking links, LinkedIn).
8. **Both themes.** Load the page, toggle light and dark: layout identical, all text readable in both, the secondary (outline) button label clearly visible in dark mode, the canvas and the lineage graph recolour.
9. **Widths.** Check at 360px, 480px, 768px, and desktop: no horizontal scrolling at any width (`document.documentElement.scrollWidth` equals the viewport width).
10. **Motion.** With `prefers-reduced-motion` on, and again with the footer's Reduce motion: the canvases are still, the hero intro does not play, the hero background shows its still and downloads no video, the career chart and graph are drawn in place, and the carousels do not auto-advance. With it off: the hero background plays and swaps to the other theme's file on a theme flip; the carousel advances every 5 seconds, moving left to right, pauses on hover and on keyboard focus, and holds while a quote is open. `docs/motion.md` lists every moving piece.
11. **Keyboard.** Tab through the page: the skip link (the first stop), theme toggle, career rows (the arrow keys move between them), lineage stages, the send-a-record buttons, the showing slide's headline and "Read my quote" (never a slide that is off stage), the carousel arrows, and the query console (editor, Run, examples, Trace buttons) are all reachable and operable with Enter or Space.
12. **Accessibility audit.** For a visual change, run axe-core over the changed sections in both themes. It must report no violations.

### Verify the live site after a push

```bash
curl -s -o /dev/null -w "%{http_code} %{size_download}\n" https://stackhidden.com/
curl -s https://stackhidden.com/ | grep -c "For opportunities or questions about my work"
curl -s -o /dev/null -w "%{http_code}\n" https://stackhidden.com/assets/profile.jpg   # must be 404
curl -s https://stackhidden.com/no-such-page | grep -c "Page not found"           # must be 1: the site's own 404 page
curl -s -o /dev/null -w "%{http_code} %{content_type}\n" https://stackhidden.com/assets/hero-network-dark.mp4   # 200 video/mp4
curl -s https://api.github.com/repos/vishuvardhan16/stackhidden.com/commits?per_page=5
```

GitHub Pages usually rebuilds within a minute or two of a push. The repo's Actions tab shows two runs per push, `site-checks` (the test suite) and `pages build and deployment`; both must succeed. The bare domain can be served from cache for a few minutes after a deploy, so if it looks stale, check `https://stackhidden.com/index.html` before changing anything.

---

## Deployment and repository rules

- **Scope rule (owner):** work happens in this repository only. No other repository of his is opened or changed for this project.
- **Commit convention:** small, separate, detailed commits. Every commit has a summary line with a type, optionally scoped (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `ci:`, `chore:`, `revert:`; for example `fix(copy):`), and a description that says what changed, why, and how it was verified. Squashed or vague commits are not acceptable on this project.
- **Access:** the owner is the only collaborator. Repository interaction limits are set so non-collaborators cannot open issues or pull requests. The code is public because GitHub Pages on this plan serves public repositories; that visibility does not grant anyone write access, and nothing merges without the owner. Claude sessions push through the Claude GitHub App, installed on this repository only; Claude is not a collaborator (see `docs/deployment.md`).
- **DNS (at Hostinger, set Oct 26, 2026, all TTL 14400):** A `@` to 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153; AAAA `@` to 2606:50c0:8000::153 through 8003::153; CNAME `www` to `vishuvardhan16.github.io`. MX (Titan Email) and TXT (SPF, DKIM) records are unrelated to the site and must not be touched.
- **Domain renewal:** the registration renews at Hostinger on Nov 1, 2026 ($20.19 plus tax); the domain expires Nov 28, 2026 if not renewed. Do not cancel the registration: the live site depends on it.

## V4 (October 2026)

Design pass driven by a study of the best engineer portfolios (Jared
Chester's site in particular). What changed:

- **Case files** in Engineering Work now follow a fixed template:
  lede, impact row, the problem, what I built, named **Decisions**,
  and a stack line. Content is from the owner's own Amazon record.
  Each file expands in place and answers to a deep link
  (`#case=icm`, `#case=mosaic`, and so on).
- **Command palette**: Ctrl or Cmd + K (or the header button) opens a
  filterable command list: section jumps, opening case files, copy
  email, print, theme, and motion controls.
- **Pointer, scroll, and click graphics**: a soft glow trails the
  cursor (fine pointers only), a ring-and-sparks burst fires on
  background clicks, and sections reveal as they scroll into view.
- **Print resume mode**: `@media print` flattens the page to a clean
  document with every case file open and all interactive layers off.
- **Reduce motion control** in the footer mirrors
  `prefers-reduced-motion` and persists per visitor.
- Stats are sentence fragments with the numbers up front, each 2026
  trace row carries its result, and Writing gained a short build log,
  "How This Site Works."

Extra pre-push checks for v4: open and close each case file, follow a
`#case=` link, run two palette commands by keyboard, click the page
background for the burst, toggle Reduce motion and confirm the canvas
and packets stop, and print-preview to confirm case files print open.

## V5 (November 2026)

Two features a visitor does, not more motion that plays on its own,
plus fixes for bugs that had shipped silently.

- **Query this page.** A SQL console (SELECT with WHERE, GROUP BY,
  ORDER BY, LIMIT, DISTINCT, aggregates, and a few functions, plus
  SHOW TABLES, DESCRIBE, HELP) over eight tables built from the page's
  HTML at load. Every run shows its plan. Trace jumps from a row to its
  source element. Tab completes names, errors suggest the nearest
  table or column, and the query lives in the URL as `#q=` (via
  replaceState, after Datasette, so Back is never trapped). The Cmd+K
  palette runs SQL typed into it.
- **Send a record.** Clean and bad records travel the lineage graph; the
  gate holds the bad one in Flagged anomalies, and a log records every
  stage.
- **Fixes.** The background canvas painted nothing until a resize (a
  shared `var nodes` in app.js), and hovering the explorer threw after a
  resize. Scrollspy matched no links, and Contact could never light up.
  The footer Reduce motion control did not stop the carousel, and the
  hero core stayed frozen after motion was turned back on. Each toggle
  stacked another canvas loop. The hero video border used an undefined
  variable. The amber packet flowed into the data lake.
- **Phones.** The header went from 146px to 90px tall (links scroll in
  one row), and the lineage graph keeps legible labels and scrolls
  sideways.
- **Tests.** Three new modules: `test_regressions` (each test failed on
  the pre-v5 code first), `test_query`, and `test_records`. The suite
  is 11 modules, 49 tests.

Extra pre-push checks for v5: run two example queries and a typo, Trace
a featured quote, open a `#q=` link, send one clean and one bad record,
and check the header and lineage graph at 360px.

## V5, second pass (November 2026)

- **Motion.** Three one-shot animations, each skipped under reduced motion and each cleaning up after itself: the hero intro (the page's one load moment), the 2026 trace rendering its bars in date order, and the lineage graph drawing itself along the data flow. The head script now applies a stored Reduce motion choice before first paint. `docs/motion.md` is an inventory of every moving piece.
- **Trace accuracy.** The 2026 bars now end on their real dates on a Jul 1 to Dec 1 axis, with month notches. Before, Oct 23 and Nov 2 both drew at 100%.
- **Publisher mastheads.** Published Writing, Speaking (now two cards), and the Featured In captions open with the publisher's name, a kind pill, and the date, plus a slot for official logos the owner adds (`docs/publisher-logos.md`). Links in a row of cards now share a baseline.
- **Carousel fit.** The quote carousel sizes itself to its slides. On phones, captions used to run about 50px under the arrows and dots.
- **Copy.** Grammar and spelling fixes (American English throughout), Published Writing in date order, the trace note and the Marketplace Risk superlative made accurate, and an updated build log card.
- **Tests.** Two new modules, `test_animations` and `test_publishers`. The suite is 13 modules, 65 tests.

Extra pre-push checks for this pass: load the page and watch the hero intro once; scroll to the trace and the graph and watch each reveal; turn Reduce motion on and confirm none of them play; check the Featured carousel at 360px.

## V5, third pass (November 2026)

- **Career, as a trace.** Experience opens with every role since 2019, and the graduate degree, as a span on a year axis, after the interactive timeline on jaredmchester.com. app.js recomputes each bar from its dates, so the Amazon span ends at today and the axis gains a year each January. Select a row, or move with the arrow keys, for its length (counted as LinkedIn counts) and place, with a link to the full entry. The spans render in date order on first view. Every date restates the entries below it.
- **Jumps land below the header.** Every nav link used to put its section's top under the sticky header, and a section that had not revealed yet then rose 22px further, so the Writing heading ended above the viewport. Jumps now stop 12px below the header at every width.
- **Finishing touches.** A skip link as the first Tab stop; the browser's bar matches the header in each theme; a home-screen icon; a 404 page in the query console's voice ("0 rows. Did you mean /?"); robots.txt and a sitemap.
- **Mobile loading.** Every image is lazy and declares its size. The three quote screenshots are lossless WebP: the same pixels, 83 KB instead of 191 KB. The carousel loads all its slides together, so none shows blank. The hero loop downloads only when it will play, so never under reduced motion, Data Saver, or 2G. Mobile Lighthouse went from 89 to 95 (LCP 3.8s to 2.9s, page weight 602 KB to 372 KB); desktop from 99 to 100.
- **Tests.** Three new modules, `test_career`, `test_finishing`, and `test_loading`, plus new static and regression checks. The suite is 16 modules, 127 tests.

Extra pre-push checks for this pass: Tab once from the top and confirm the skip link shows; click Writing in the nav and confirm its heading sits below the header; select a career row with the keyboard; open a missing address (for example `/nope`) and confirm the 404 page; check the career chart at 360px in both themes.

## Featured In, headline first (November 6, 2026)

- **What changed.** Each Featured In slide now leads with the article: the masthead, the date, and the headline, linked to the live article. The quote opens from "Read my quote", a native `<details>`, as text, word for word as published. The screenshots and quote cards, with the owner's name and title on every slide, are off the page; the files stay in `assets/`.
- **Why.** The owner found the quote cards too much.
- **Credit.** The two-sentence note under the carousel is gone too. Karyna Naminas, who wrote both Label Your Data articles, is credited on those two slides instead, as a byline on the date line ("By Karyna Naminas"); every slide's "Expert quote" pill says the piece quoted him.
- **Behaviour.** An open quote holds its slide, so the carousel never moves on from someone reading it. A slide that leaves closes its quote, and the stage settles back to its closed height. Off-stage slides are inert, so Tab never lands on a link that is not showing. A printed page carries every quote.
- **Tests.** `test_carousel` grows from 1 test to 8, with new checks in `test_publishers`, `test_loading`, and `test_static`. Each new check failed against a matching mutation before it was trusted. The suite is 16 modules, 141 tests.

Extra pre-push checks for this change: open and close a quote with the mouse and with Enter, at 360px and on desktop, in both themes; leave a quote open with motion on and confirm the slide holds.

## Two layout fixes (November 7, 2026)

- **Lineage, drawn out.** Flagged anomalies sat on top of the Data lake, its label touching its border; the gate's edge to the lake stopped short of it; the dashed edge, the amber packet, and a bad record all crossed the lake, which the gate exists to prevent; and the clickstream edge grazed Advertiser analytics. Now the Quality gate sits in line with Ingest and Spark transform, the Data lake directly under it, and Flagged anomalies branches up out of the gate. The graph's frame is 270 units tall instead of 300, so the margins match top and bottom. The labels use each visitor's system font, so the boxes are sized to give every label 10 units of room on each side in DejaVu Sans, the widest common system font (the site-checks runner uses it); the first push of this fix passed here in Inter but failed there, with three labels 6 units from their borders.
- **The phone link row.** Once the row had scrolled, its left edge cut a link in half with no fade ("ting" of Writing), and back at the top from Contact, Contact stayed lit and the row stayed scrolled to the end (on desktop too, Contact stayed lit). Now the row fades at each end that has more links past it and always rests with a link starting where the left fade ends. Above About, no link is lit and the row starts over.
- **Tests.** `test_explorer` grows from 1 test to 8 and `test_regressions` gains 6; the suite is 16 modules, 154 tests. Each new check failed on the code before the fix, and each part of the fix was broken in turn to confirm a check catches it.
- **A flaky test, fixed.** The in-page jump test reloaded a page scrolled to the previous target, and when the machine was busy the browser's scroll restore landed after the test's click: about 1 run in 6 failed under load, on code from before this change too. Each check now starts from a fresh load. It passed 24 runs of 24 under the same load and still fails when the scroll padding it guards is removed.

## Hero background (November 8, 2026)

- **What changed.** A looping video now runs behind the top of the page: a lineage network of thin blue lines between scattered nodes, with violet and cyan records travelling it and one amber record, the flagged one. It runs edge to edge from under the header to below the At a glance panel and fades into the page. The action-figure video keeps playing in front of it. The faint graph-paper grid that used to sit behind the hero is gone.
- **Why.** The owner liked the looping video background on aiasplus.org and asked for something like it. He chose to keep both videos moving, and picked this look from three original options, each shown to him on the page: data streams, drifting light, and the lineage network.
- **How it loads.** A visitor downloads one still and at most one video, the one for their theme and width: about 1 MB on desktop, 0.4 MB on a phone. The video is given its file only when it may play, after the page has loaded, so it never downloads under reduced motion, the footer's Reduce motion, Data Saver, or 2G. It pauses off screen and in a hidden tab, and swaps files when the theme flips or the width crosses 920px. The still waits for app.js and then fades in: loaded with the stylesheet, it shared a slow phone's bandwidth with app.js and held back the first paint by about 170ms. Now the largest paint on a phone on slow 4G is 2.43s, against 2.39s before this change; desktop stays under a quarter of a second. Without JavaScript the still shows at once.
- **Readability.** A tint keeps every line of hero text at WCAG AA over every moment of the loop, measured frame by frame at 360, 390, 768, and 1440px in both themes.
- **The rings.** The rings around the lineage core in the At a glance panel go round twice as fast: a lap now takes about 22 to 39 seconds, where it took 45 to 79. The owner found them too slow to notice.
- **Tests.** A new module, `test_background` (24 tests), and two new static checks. The suite is 17 modules, 180 tests. Each new check failed against a matching mutation before it was trusted, and the module passes with every video replaced by bytes no decoder accepts, since CI's browser may not decode H.264. `docs/the-hero-background.md` covers the files, the build, and how to change it.

- **Live, the first ten minutes.** Just after the deploy, the owner's browser ran the new page with its cached stylesheet from before it, and the hero fell apart: the unstyled background layer took the first column, his name and intro moved right, and the panel dropped below, until the cache ran out. Two fixes: `index.html` now asks for `style.css` and `app.js` by content version (`?v=`, stamped by `scripts/stamp-assets.py` and checked by `test_static`), so a fresh page always loads its own files; and the layer carries its position inline, so even an older stylesheet leaves the hero whole (`test_background` checks it). The suite is 17 modules, 182 tests.

Extra pre-push checks for this change: load the page in both themes at desktop and phone size and watch the background play; flip the theme and confirm the other file takes over with no flash of the old picture; turn on Reduce motion and confirm the still stays and no `hero-network-*.mp4` is requested.

## The corner friend (November 8, 2026)

- **What changed.** The terminal bot in the bottom-right corner is now the owner's own drawing: an anime-style boy with messy brown hair and a big smile, in a round frame with a white edge and an accent ring. It leans and shifts toward the pointer, breathes, blinks, laughs (eyes squinting into happy crescents, with a little hop) every so often and whenever the pointer comes near, and sparkles twinkle round it. Under reduced motion it holds still, dims, and shows "z z".
- **Why.** The owner wanted an anime character there instead of the bot, and gave his own drawing for it. He then asked for it to blink and smile.
- **How the eyes move.** The drawing is one image, so the closed lids and the crescents are painted over its eyes in an SVG in the image's own pixel space, with colours sampled from the skin round each eye. Between blinks they are invisible. `docs/the-cursor-bot.md` has the details, and what to redo for a new drawing.
- **Tests.** `test_motion` now checks the friend's lean, laugh, blink, and sleep, each against a matching mutation. The lean eases by elapsed time rather than per frame, which also removed a flaky check. The suite is 17 modules, 184 tests.
- **Blending into the page (later the same day).** In its round frame the drawing looked stuck on: its golden, sunlit backdrop was the warmest, brightest thing on a cool blue page, and the white edge framed it like a sticker. The owner asked for it to blend in, and from four options shown on the real page in both themes he chose no frame at all. The boy is cut out of the backdrop by `scripts/cut-corner-friend.py`, with a segmentation model trained on anime art, and the gold that had bled into his hair edges is taken back out, so the page shows round him. Behind him sits a soft glow in the page's accent over a pool of the page's own colour (invisible on bare page, it fades text out before it runs into his hair where the text column ends under him at 1280px), under him a shadow that follows his silhouette, and his crown and shoulders, where the drawing's edge cuts them, fade into the page. Asleep he still dims: fading him instead let the page show through his face. The picture has a new name, `corner-friend.webp`, so a cached copy of the old framed one never meets the frameless style.
- **Tests.** A new module, `test_friend` (8 tests), compares the page with and without him, pixel by pixel, wherever the drawing is clear, in both themes, at phone size, and asleep; it also pins the glow's colour per theme, the pool against the live page colour, and the shadow. A static check keeps the picture a 240px WebP with real transparency, under 24KB. Ten mutations each failed: the old gold picture, the white edge and ring, a disc behind him, no glow, the dark glow in the light theme, no pool, the dark pool in the light theme, a new page colour that leaves the pool behind, no shadow, and a picture that fails to load. One check was fixed on the way: "he is really there" first asked every pixel of him to stand out, and passed only because the glow lifts the page behind his near-black hair; it now asks the middle of them to. The suite is 18 modules, 193 tests.

## 2026 trace removed, carousel controls (November 26, 2026)

- **2026, as a trace, removed.** At 54 spans the section had become a 2,900px list, a fifth of the page, repeating what Published Writing and Featured In already show. The owner asked for it to go. Its nav link, palette command, query table (`spans`), first-view reveal, styles, and tests went with it, and the About text no longer points to it. The console's examples now count quotes by outlet instead.
- **Carousel controls.** With 46 quotes, Featured In drew 46 dots in a row: clutter on a laptop, and on a phone the row ran past the panel and pushed both arrows out of reach. Both carousels now show a counter ("12 / 46") and a thin meter that fills to the position, then two 44px arrow buttons with drawn chevrons. The counter reads "Quote 12 of 46" to a screen reader, and it speaks only when the visitor presses an arrow, never on auto-advance.
- **Slide bleed, fixed.** A slide that had just left slid all the way back across the stage on the next move, behind the new one, so mid-move three slides showed at once, cut off at both edges (the owner's screenshot). Now only the arriving and the leaving slide ever show; the rest wait hidden.
- **Writing cards, padded again.** The carousel's 6px slide padding beat the card's 24px, so each article's logo sat against the card's border.
- **Trace to an article.** The query console's Trace brought a quote slide forward but not an article, so tracing an article that was not showing outlined a hidden card. Both carousels now answer to `goToSlide(n)`.
- **Without JavaScript, and in print.** Both carousels showed nothing without JavaScript, since every slide waited off stage. A `<noscript>` style now lists every slide, and print lists them one after another instead of stacking them in the carousel's shared grid cell.
- **About.** The paragraph that named all 46 quote topics one by one now says "more than forty expert quotes" and names the four outlets that quoted him most. The Featured In section has the full list.
- **Tests.** A new module, `test_carousel_controls` (8 tests), plus new checks in `test_query`, `test_animations`, and `test_carousel`. Each new check failed on the code before the change. The suite is 20 modules, 205 tests.

Extra pre-push checks for this change: at 320px, 390px, and desktop, in both themes, step through both carousels with the arrows and confirm the counter, meter, and slide agree; press Previous on the first slide and land on the last; let Featured In auto-advance with the pointer elsewhere and confirm only two slides ever show mid-move.

## Newest first, a pause button, and two small fixes (November 26, 2026, later)

- **Newest first.** Both carousels open on their latest piece, at the owner's request; Featured In used to open on Sep 30, with the latest quote 45 clicks away. The slides are reversed in `index.html`, so the page, the query console, print, and the no-JavaScript view share one order.
- **Pause.** The controls row opens with a pause button, like a media player. It stops auto-advance until it is pressed again, so a visitor on a phone, with no hover to hold a slide, can read at their own pace (WCAG 2.2.2). The arrows still work while paused. It is hidden while motion is off, since then nothing advances.
- **The corner friend loads at once.** He is fixed in the corner, always on screen, so lazy loading only made him arrive late: on a phone he was the first view's largest paint. He now starts downloading with the page, about 290ms sooner in Lighthouse's trace; Lighthouse's simulated mobile score stays around 84, held by the page's animation work, not by him.
- **Every header section is one jump away.** The command palette gained "Go to Speaking" and the 404 page gained Featured; a static check now compares both against the header.
- **Audit.** HTML validates (the validator does not know the two video attributes `disablepictureinpicture` and `disableremoteplayback`, which browsers support). axe-core is clean on the whole home page and the 404 page at 1288px and 390px in both themes. Lighthouse: accessibility, best practices, and SEO 100 on mobile and desktop; performance 99 on desktop.
- **Tests.** New checks in `test_carousel_controls` (order and pause) and `test_static` (nav, image loading); each failed on the code before. Tests that found a slide by its place now find it by what it holds. The suite is 20 modules, 211 tests.

Later, on Nov 28, 2026: "Speaking" became "Conference Talks" at the owner's request ("Talks" in the header and on the 404 page; the palette command is "Go to Conference Talks"), its two cards run newest first, and the About pillar says "conference talks". The id stays `#speaking`, so links already shared keep working. A static check pins the name and the order.

Extra pre-push checks for this change: with motion on, press pause on Featured In on a phone and confirm the slide holds; turn on Reduce motion and confirm the pause button goes; open `/nope` and confirm Featured is in the list.

## License and artwork

The site's code is released under the MIT License (see `LICENSE`),
copyright Vishnuvardhan Reddy Kaithapuram. The license covers the
code only; the words, record, and published material on the page are
the owner's own.

The hero artwork (`assets/lineage-core-dark.png` and
`assets/lineage-core-light.png`) was generated for this site: a
halftone core with orbiting graph nodes, drawn from the owner's
lineage work, one version per theme. Since Oct 26, 2026 the page draws the core live on a canvas (`docs/the-lineage-core.md`); the two PNGs stay in `assets/`, unreferenced, as the static originals.
Contact is links only (Email me, LinkedIn) by the owner's direction;
the print stylesheet remains so a visitor's own print stays clean.
