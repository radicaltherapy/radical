# Brand review — stage 2

The sitemap and moving coaching to Teams were approved by Gregory Lind on December 10, 2026. Gregory Lind selected 01 — Local prompt for the staging site. Other concepts remain archived review options. Nothing has been published.

## Review files

- `logo-directions.png` / `.svg`: all three concepts, light/dark reversals and actual 32px marks.
- `brand-guide.png` / `.svg`: one-page visual brand guide.
- `logos/`: each direction as an outlined SVG wordmark plus mark, standalone mark and 32px favicon, in Ink and Paper. PNG favicon copies included. SVG paths eliminate installed-font dependencies.
- `contrast.json`: computed contrast pairs; these are solid-color text measurements, not a claim of complete website WCAG conformance.
- `fonts/`: original, unmodified font binaries and bundled OFL notices; preview assets make no remote font requests.

## 01 — Local prompt

A terminal prompt inside a local display makes developer control explicit. The base gives the terminal a physical home: your machine. Best if local-first tooling is the dominant identity. Tradeoff: terminal symbols are common, so the wordmark and editorial voice must carry more recognition.

## 02 — Code couch (recommended)

A compact seat enclosed in code braces connects the existing Therapy name with developers and human-centered work. It gives the brand a friendly, memorable symbol without presenting AI as a threat. Best umbrella for the blog, book and coaching. The drawing is intentionally simple and reads as a chair at small sizes; the full name supplies the therapy context.

## 03 — Survival signal

An open, four-part lifebuoy emphasizes preparedness and support. Best for a field guide, kit badge and blog identity. Tradeoff: the ring is less specifically about software. Keep the full brand name with it outside established contexts.

## Naming recommendation

Keep **Radical Therapy for Developers**: it preserves continuity and broadens beyond team consulting. The blog remains **How to Survive the AI Apocalypse**, with the practical promise “Use AI. Keep your independence.” Two alternatives for comparison: **Independent Developer Therapy** (more explicit independence, less continuity), and **Radical Developer Field Guide** (strong editorial fit, weaker coaching connection). Neither is proposed as an automatic rename.

## Color and type

Use Paper for primary reading surfaces, Ink for text, Forest for primary actions, Rust for occasional editorial emphasis and Mint as a dark-surface accent. White provides secondary surfaces. Muted remains readable for metadata. Use only the listed text/background pairs until additional pairs are measured; light colors are not text on white. Underline links and use labels as well as color for state.

IBM Plex Sans: 400 for body, 600 for titles. IBM Plex Mono: 400 for code and metadata. Both use SIL OFL 1.1. Original downloaded files and licenses are included. Do not remove notices when shipping fonts. Prefer local assets and font-display: swap. Production font optimization, loading and browser checks belong to the implementation stage.

Official sources:
- https://github.com/IBM/plex
- https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/OFL.txt
- https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/OFL.txt

## Usage and accessibility

Use the Ink logo on light backgrounds and Paper on dark backgrounds. Maintain clear space of half the mark width around the complete logo. Keep the lockup at least 240 CSS pixels wide; use the standalone mark at 32 pixels for smaller contexts. Transparent SVGs need a contrasting background. Do not stretch, shadow, add gradients or combine competing marks. On a linked site logo, use an accessible name such as “Radical Therapy for Developers — home”; decorative duplicates get empty alternative text.

Original geometric marks were drawn for this project, not taken from stock or vendor logos. No third-party endorsement is implied. No trademark clearance has been performed; distinctiveness and final name remain [CONFIRM WITH GREGORY LIND].

## Verification

Rendered and visually inspected the three-direction board and one-page guide. Checked light/dark variants and actual 32px samples. Parsed all exported SVGs. Eight approved foreground/background pairs pass the 4.5:1 normal-text threshold (lowest 5.75:1). Full UI accessibility and mobile behavior will be verified after implementation.

## Rebuilding

`python3 docs/rebrand/brand/build_previews.py` requires fontTools and CairoSVG with Cairo available. On this Mac: `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib python3 docs/rebrand/brand/build_previews.py`. Fonts are read locally; no network needed to regenerate.
