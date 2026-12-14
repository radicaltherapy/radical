# Stage 4 — Survival Kit draft review

December 10, 2026. Unpublished, local-only review.

## Approved direction carried forward

Gregory Lind selected Local prompt (01). The latest direction centers on local, task-driven automation engines and smart assistance rather than AI boosterism or superintelligence narratives. Blog and Survival Kit are now one product: **Survival Kit**. “How to Survive the AI Apocalypse” remains the series subtitle. The standalone Blog navigation item is removed.

## Five drafts

| Draft | Focus | Verification still needed |
| --- | --- | --- |
| Keep the task. Own the workflow. | Manifesto through a small issue-labeling task; rules first, replaceable inference, explicit boundaries | Gregory Lind's voice/content approval |
| A local task runner on Linux: one job, one model | Ollama local-only settings, one local request, response validation, llama.cpp alternative | Run on a named Linux environment; record versions and test date |
| Local vs. API: price the task, including the cleanup | Cost formulas, deliberately hypothetical example, review labor and acceptance criteria | Real workload measurement if replacing illustrative assumptions |
| Independent cloud: choose a task host, keep an exit | Hetzner/Scaleway/OVHcloud candidates by job, staged migration, rollback | Provider deployment, region/terms/limits and restore rehearsal |
| Radical transparency for assisted work | PR template, evidence, bounded tool access, learning exercise | Book details, author approval and any real examples |

All are Markdown-backed drafts with explicit status, category, tags, author, updated date, estimated reading time and a video outline. How-to posts display “Not yet tested.” No date is invented. Specific source links are in the text. No statistics, benchmarks, quotes, or endorsements are presented as measured findings. The cost example is an original hypothetical calculation, verified as arithmetic only.

## Routes supersede stage 1 proposal

- `/survival-kit/` — unified article and video hub.
- `/survival-kit/<slug>/` — guide with sources, table of contents and video space.
- `/survival-kit/category/<slug>/` and `/survival-kit/tag/<slug>/` — browsable collections.
- `/survival-kit/feed.xml` — published-only RSS; currently empty.
- Original homepage `#blog` anchor retained as an alias to the Survival Kit section for local preview links.
- Earlier proposed `/blog/` routes were never published; no live redirect has been installed.

In local review these URLs are prefixed with `/staging`. Legacy `articles.html` should ultimately redirect to `/survival-kit/` after publication approval; `starter-kit.html` now has the same proposed destination. No existing URL has been removed.

## Editorial production model

Each task has a written guide first. Its video metadata reserves Buildly and Open Build episode links, transcript and caption status; the visible planned-video section contains a tailored recording outline. Until footage exists there is no player or fake thumbnail. Stone & Spark podcast links and CollabHub community links stay relevant to the work. Direct Open Build YouTube/podcast URLs remain pending.

Default builds omit draft routes and listings. Review builds require `--include-drafts`. RSS never exposes drafts. Publication also requires approval/date fields and resolved editorial markers; how-to publication requires a test date. All actual posts remain draft, with null publication dates.

## Validation and limits

Six automated tests pass: draft exclusion, stale generated-draft cleanup, RSS inclusion rules, publication approval gate, cost arithmetic and shell syntax. Local links/anchors validated across 28 pages. Browser review found and fixed mobile code overflow; 320px comparison tables scroll locally without widening the page. Video disclosure and tag navigation work. No Linux inference, external migration, model download, email signup, video upload, push or deployment was performed.
