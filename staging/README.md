# Radical Therapy — local staging review

Selected logo: 01 Local prompt. Branch: `staging/developer-rebrand`. Production is built separately from this local review workspace.

## Current scope

Survival Kit is the single editorial home: written articles, practical guides, field notes and future video versions. There is no separate Blog navigation item or separate gated kit. The homepage and Teams copy now emphasize local task-driven automation, bounded assistance, and human review.

Review routes:

- `http://127.0.0.1:4173/staging/`
- `http://127.0.0.1:4173/staging/teams/`
- `http://127.0.0.1:4173/staging/survival-kit/`

## Build and preview

Requires Python 3 and the dependency pinned in `staging/requirements.txt` (Markdown 3.10).

```sh
# Explicitly include drafts for LOCAL editorial review only:
python3 staging/build.py --include-drafts
# Serve from the repository root to preserve the existing book page/cover links:
python3 -m http.server 4173 --bind 127.0.0.1
```

The default `python3 staging/build.py` excludes drafts. Rebuilding without the review flag removes only previously generated draft output listed in the generation manifest; Markdown source is never removed. `--output /tmp/rt-build-check` can be used for a separate check build. Alternate output directories contain generated HTML/feed only; shared assets and the legacy book page remain in the repository. They are not ready-to-deploy bundles.

## Content and templates

- `content/posts/*.md`: five launch drafts. JSON metadata between `---` delimiters, followed by ordinary Markdown.
- `kit.py`: articles, categories, tags, reading-time estimate, author bio, video section and RSS.
- `layout.py`: common header, navigation, footer, RSS discovery link and noindex directive.
- `build.py`, `src/`: homepage and Teams; recovered historical pricing remains unchanged.
- `assets/`: local fonts/licenses, original SVG logo/illustration, styles and menu behavior.
- `review.html`: decisions and sources for the wider website.

Metadata includes `status`, `published`, `updated`, `last_tested`, `test_environment`, `sources_checked`, tags, series and chapter order. Reading time is explicitly an estimate at 200 words/minute, including code. Null test dates render as “Not yet tested”; they are not replaced with the build date.

A post remains `draft` until Gregory Lind approves it. Changing status to `published` also requires `approved_at` and `published` dates, removal of unresolved editorial markers, and an actual test date for how-to posts. These fields record human approval; the build does not grant approval. No publication metadata has been set for the five drafts.

The RSS feed at `survival-kit/feed.xml` includes only published posts, even in review builds. It is currently valid but empty. The site URL defaults to localhost for review; choose the approved canonical hostname with `--site-url` only when preparing a future launch. Noindex remains on all staging pages.

## Video versions

Each draft has a planned-video section and a specific three-part recording outline. The metadata reserves `buildly_url`, `open_build_url`, `transcript_url`, and caption status. Use verified HTTPS episode links when recording is complete; until then, leave them null. No player, autoplay, tracking embed or made-up episode is included. The written article remains independently useful.

The Buildly channel is @buildlyio, linked by its official video hub. Open Build's exact channel and the Stone & Spark podcast deep link are still pending confirmation. The user-supplied Open Build chat supplied project/mentoring context but no channel URL.

## Content verification

Technical sources are linked beside relevant claims. Linux steps were checked against documentation but not run end to end on Linux; no model was installed or pulled for this task. Shell examples pass `bash -n` (syntax only). The cost worksheet executes and matches its explicitly hypothetical arithmetic; it is not a benchmark or provider quote. Provider shortlists do not claim current pricing or availability. Book metadata remains marked for Gregory Lind's confirmation.

## Checks

```sh
python3 -m unittest discover -s staging/tests -v
```

Six tests cover default draft exclusion, review-to-default cleanup, published-only RSS, approval gating, cost arithmetic, and shell syntax. Local links and anchors were checked across 28 pages. Desktop and mobile UI review covered the article layout, 320px/390px overflow, expandable video outlines and tag navigation. Fixed code-block overflow so wide code/tables scroll within their own regions. Full accessibility certification and real Linux/provider testing are not claimed.

## Preservation and deployment boundary

Original site pages, pricing, legal text and purchase links remain unchanged. Historical coaching source: `319f203^:index.html`; rates remain Bronze $50/hour, Silver $500/week, Gold $2000/week, Platinum $4000/week. Current credentials and service scope remain pending confirmation.

Keep this branch local until review. The existing production workflow publishes the whole repository on main or manual dispatch. Do not push/merge to main or run deployment for this review. Before launch, change publication packaging to exclude staging source, drafts and review material; a clean default build alone does not make the whole repository safe to publish. Noindex is not access control.

## ForgeWeb editorial connection

Always use **Gregory Lind** as the author’s full name in copy and metadata.

Run `python3 staging/forgeweb.py` from the repository root, then open
<http://127.0.0.1:8417/admin/>. This adapter uses the adjacent ForgeWeb server
with a Survival Kit editor that writes the original Markdown drafts, preserves
video outlines and metadata, and rebuilds the local review preview on save.
Choose an article, edit its title, introduction, or Markdown, select **Save draft
& rebuild preview**, then open **Preview article**. Reload the preview after saving.
Unsaved changes prompt before leaving; stale versions are rejected on save.

Use this launcher for Survival Kit editing rather than ForgeWeb’s generic HTML
editor: generated HTML is replaced on rebuild. Save rebuilds the local preview. To publish, review the saved revision, resolve
editorial markers, enter the test date for a walkthrough, then click Publish
selected article and confirm its title and URL. Check deployment opens GitHub
Actions. Git SSH access to radicaltherapy/radical is required. The publisher
uses a temporary main checkout and refuses conflicts with changed public files.
Editing a published article creates a local draft and keeps its approved version
in content/approved. Do not commit private sources to the public repository.
It requires the existing `ForgeWeb/admin/file-api.py` checkout and its Python
dependencies (including Jinja2), plus `staging/requirements.txt`. It listens only
on `127.0.0.1:8417`. Stop it with Ctrl+C. Do not include this local admin adapter,
its editor template, or draft sources in a production deployment.

## Author voice and Teams sources

Use Gregory Lind’s supplied book as the voice reference:
`/Users/greglind/Desktop/Library/Radical Therapy/Radical Therapy Book/Radical Therapy for Software Teams.docx`.
Gregory Lind confirmed that its prose represents his voice and humor; Maryna
mostly worked on visuals. Preserve existing book credits; this is editorial
voice guidance, not a change to authorship attribution.

The Teams revision draws on chapter 1 (forward-looking standups, daily summaries,
review as workload), chapter 6 (business requirements, technical estimates,
small check-ins), chapter 8 (specific positive feedback), chapter 10 (process
overhead), chapter 12 (AI as information with human oversight), and chapters
14–15 (joint planning, estimates, and documented course corrections).
The two-week packaging and katas come from the old site. AI-worker handoffs,
review-inclusive estimates, and the new therapist exchange adapt these ideas
to Gregory Lind’s current request; they are not quotations from the book.
The Chapter 1 standup quotation is verbatim. Avoid carrying over unverified
statistics, illustrative case studies as customer evidence, or dated product
claims. The original manuscript remains untouched and outside the website.

Voice: conversational explanations, practical examples, skeptical questions,
and humor about process absurdities. Keep warmth toward teammates; direct the
joke at wasted ceremony or misplaced confidence. Use the two-therapist device
sparingly and identify new exchanges. Avoid generic consulting slogans,
invented personal anecdotes, and treating AI as a person. Future Survival Kit
edits should follow this reference too; the five launch drafts received a book-based voice revision on 2026-12-11,
with their technical examples and video plans preserved.

## Current positioning

No advertised coaching rates, prices, or tiered packages. Prioritize open and
transparent teams, open-source tools, open-weight models, and local task-driven
AI. Hosted models such as Claude are an option when needed, with visible data
boundaries, costs, human review, and portable workflows. The book grounds the
voice and team practices; current AI positioning comes from Gregory Lind’s
updated direction. Do not restore historic prices from audit notes.

Booking calendars and appointment calls to action are removed from staging. Do not restore the historical calendar link.

## Production release

Production now deploys only `public-site/` on `main`, through GitHub Pages.
The initial public-only release is commit `45847d5` (2026-12-11).
Build a fresh empty package with `python3 staging/production.py /tmp/new-public-site`.
Review that package before copying it into `public-site/` in a checkout of the
latest production branch. Never deploy the repository root or copy staging into
production: staging contains unpublished articles and the local ForgeWeb editor.
The five drafts stay local and must receive explicit article approval before
publication. Local ForgeWeb saves rebuild the local preview. Only Publish pushes a release.
