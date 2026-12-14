# Deliverable 1 — audit, sitemap, and redirect proposal

Status: awaiting Gregory Lind's approval. Date: December 10, 2026. Branch: `staging/developer-rebrand`. No site content, prices, legal copy, purchase links, or deployment configuration changed.

## Scope and evidence

Inspected all 23 root HTML files, their headings, section IDs, links, forms, shared assets, sitemap, robots file, and GitHub Pages workflow. The full page/section inventory follows below; machine-readable evidence is in `inventory.json`. This is a source/content audit, not a completed accessibility or browser QA assessment.

Attempted the homepage and all 11 distinct primary HTML URLs on https://radicaltherapy.dev/. Web retrieval returned the homepage, articles, and book, with different crawl ages; nine other routes could not be retrieved by that tool. Those failures do not establish HTTP 404s. Local source is the authoritative evidence for this report pending production confirmation. The returned articles page differs from the local version; deployment parity remains [CONFIRM WITH GREGORY LIND].

References: [home](https://radicaltherapy.dev/), [articles](https://radicaltherapy.dev/articles.html), [book](https://radicaltherapy.dev/book.html). The local workflow `.github/workflows/static.yml` deploys the entire repository on pushes to main and permits manual dispatch. Keep this branch unpushed and do not dispatch deployment without approval.

## Main findings

- The current homepage is an AI/RAD Process and Buildly funnel, not the older two-week coaching site described in the brief. It promotes a starter kit and hosted GPT coach. Rewrite the main promise around developer independence; retain useful team material under Teams.
- Bronze/Silver/Gold/Platinum pricing and the original two-week lesson plan were not found in the current root HTML. The brief's $50/hr–$4000/wk range is context, not enough to reconstruct packages. Recover the approved original from Git history or Gregory Lind before implementing pricing. Do not invent intermediate rates, inclusions, or billing terms.
- Existing material uses inconsistent book titles. Preserve the Springer purchase URL and verify the official title, subtitle, authors, year, cover, table of contents, and preview permissions before rewriting. The brief identifies Gregory Lind and Maryna Mishchenko; existing pages do not consistently credit them. Book statistics, sample excerpts, and transformation claims need verification [SOURCE NEEDED].
- The homepage contains `g-YOUR-GPT-ID`. Keep the resource available during migration, but do not present a placeholder as working access. Hosted GPT is optional, with an explicit dependency disclosure; it must not be required to use the kit.
- `starter-kit.html` embeds a Kit/ConvertKit subscription form (8876739), with modal configuration. Its success message asks users to confirm email; that does not verify double opt-in settings or delivery. Existing Substack links also exist. Provider, migration, consent, and list ownership are [CONFIRM WITH GREGORY LIND]. Do not subscribe anyone or submit test email addresses during this audit.
- Google Fonts, Tailwind's remote runtime, and a CDN presentation library create external asset dependencies. Replace with self-hosted, licensed fonts and compiled/local assets during the approved implementation.
- ForgeWeb analytics sends path, referring hostname, campaign parameters, and screen width to a workers.dev collector. The client avoids cookies/storage, but collector ownership, retention, server logs, and privacy guarantees are unverified [CONFIRM WITH GREGORY LIND]. Do not call it self-hosted solely because of the code comment.
- Sitemap and robots reference radicaltherapy.github.io/radical; CNAME specifies www.radicaltherapy.dev. Choose one canonical hostname before regenerating metadata and redirects [CONFIRM WITH GREGORY LIND].
- Old navigation links to homepage sections that no longer exist, including about/features/partners. Root-level backups and alternate pages are included by the current whole-repository deploy. Preserve them pending approval, then exclude archival material from production builds without deleting source history.
- Portfolio detail content includes template/example copy. It is not a verified case study. Do not turn it into a customer success story.
- Existing parody material includes named performers. Flag possible mistaken endorsement/reputational concerns; no legal conclusion is made. Recommend anonymous, explicitly fictional parody or omission only after approval. Request permissioned real quotes, names, roles, and attribution before filling the real-testimonial slot.

## Proposed navigation and sitemap

Home | Blog | Survival Kit | Book | Teams | About | Newsletter

| Route | Purpose and sections |
| --- | --- |
| `/` | One-line promise: “Use AI. Keep your independence.” Three entry points: read, build locally, work with us. Latest published posts, optional newsletter, existing book callout. |
| `/blog/` | How to Survive the AI Apocalypse; featured and recent articles; category and tag filters. |
| `/blog/<slug>/` | Markdown-backed articles; author, published/updated dates, reading time, category, tags, references, code blocks. How-tos show actual last-tested date and environment, or “Not yet tested.” |
| `/blog/category/<slug>/` | Local AI, Independent Cloud, Tools and Stacks, Team Practices, Field Notes. |
| `/blog/tag/<slug>/` | Topic tags; distinguish taxonomy from the book's chapter order. |
| `/blog/series/ai-survival-book/` | Blog-derived book chapters in editorial order. |
| `/feed.xml` | RSS containing published posts only. |
| `/survival-kit/` | Ungated download and template repository link; setup guides, checklist, provider comparison, prerequisites and maintenance status. No gating without approval. |
| `/book/` | Verified existing edition and unchanged purchase link; separate updated-edition waitlist. |
| `/book/in-progress/` | Public outline for the blog-derived book; clearly separate it from the updated edition; links to approved chapters. |
| `/teams/` | Coaching, restored two-week plan, bootcamp, assessment booking, unchanged confirmed pricing, optional parody and real testimonial slots. Add AI tool selection, local workflows, data boundaries and review of AI-generated code. |
| `/teams/development-practices/` | Preserve/revise branching, releases, code review and AI collaboration guidance. |
| `/teams/primer/`, `/teams/rad-process/` | Retain useful process education, temper sweeping claims and remove required vendor dependencies only with copy approval. |
| `/teams/assessment/` | Transparent self-assessment; distinguish self-assessment from booking a consultation. |
| `/teams/presentations/` | Existing presentation and PDF resources. |
| `/teams/ai-coach/` | Existing hosted coach, only with confirmed working URL and dependency notice. |
| `/teams/case-studies/` | Reserved pending real evidence; do not publish empty or fabricated case studies. |
| `/about/` | Gregory Lind, mission, author credits, disclosures, contact and partners. |
| `/about/partners/buildly/` | Existing Buildly material after factual review. |
| `/newsletter/` | Purpose, frequency, approved provider, double opt-in and unsubscribe expectations. |
| `/privacy/` | Draft for explicit approval, based on actual data flows. |
| `/404.html`, `/sitemap.xml`, `/robots.txt` | Accessible recovery page and canonical crawl metadata. |

## Content decisions proposed for approval

| Existing content | Proposed disposition |
| --- | --- |
| Home hero, problem, principles, audience and credibility | Rewrite for pro-AI, anti-dependency positioning; move deeper team guidance to Teams; verify unsupported claims. |
| Buildly and RAD Process promotions | Move to Teams and disclosed partner pages; preserve relevant outbound URLs until approved. |
| GPT coach | Move to optional Teams resource; confirm working link and training claims. |
| Starter-kit funnel | Separate existing team resources from the new local-first kit; keep old resources reachable and propose ungated access. |
| Articles and external newsletter links | Keep original links; add native blog rather than silently importing third-party articles. Confirm ownership and migration rights. |
| Book page, cover, purchase links, previews | Keep assets/links; rewrite verified metadata and attribution after confirmation. |
| Branching/release guides and presentation | Keep and modernize; preserve downloadable PDF and presentation functionality. |
| Coaching, bootcamp, lesson plan, pricing | Restore approved originals; move to Teams; preserve prices exactly. Confirm session lengths, currency, weekly commitment and package scope. |
| Partners | Keep existing relationships subject to verification. Add Buildly, CollabHub Forge, and ProductLabs.app as distinct entries. Disclose Gregory Lind's involvement, verify URLs/roles and marketplace relationship. GetMotivated.AI and Oregon Software details need recovery/confirmation. |
| Parody testimonials and standup jokes | Preserve source; propose clearly labeled, useful humor within Teams. Real testimonials stay empty until supplied and approved. |
| Placeholder portfolio | Preserve but propose excluding from launch until supported by evidence; redirect only after an equivalent destination exists. |
| Backup/new/clean HTML variants | Preserve source and URLs during review; after approval consolidate to canonical pages with mapped equivalents. No deletions in this stage. |

## Redirect and preservation rules

See `redirect-plan.csv` for every root HTML file. All rows are proposals, not active redirects. Publish destinations first; no redirect to a missing page. Preserve query strings where appropriate and purchase/booking links exactly. Keep PDF, JSON and other download URLs unchanged unless separately approved.

GitHub Pages cannot be assumed to support server-configured 301 rules. After host confirmation, use real server/CDN redirects if supported; otherwise retain static compatibility pages with canonical links, visible destination links, and a documented client/meta redirect fallback. Do not claim those fallbacks are HTTP 301s.

Fragments are not sent to servers. Legacy homepage anchors need retained alias anchors or a tiny client-side fragment mapping; the CSV maps known fragment IDs. Validate both `/#fragment` and `/index.html#fragment`, including old about/services/partners/pricing links. Avoid blanket redirects to Home. Keep legacy pages until destination equivalence is approved. External Substack and GitHub Pages-domain redirects depend on control of those hosts [CONFIRM WITH GREGORY LIND].

## Implementation plan and acceptance gates

1. Approve this audit, route decisions and preservation plan.
2. Present three original SVG logo directions, one-page brand guide, accessible palette measurements and two open-source self-hosted font choices. Working name: Radical Therapy for Developers. Alternatives for consideration: Independent Developer Therapy; Radical Developer Field Guide. Wait for the logo choice before applying it across the site.
3. Build homepage/navigation/Teams on staging with shared styles and mobile-first layout. Keep all prices and external purchase targets unchanged. Review on keyboard, small screens, reduced motion and zoom; measure contrast, focus visibility, layout shifts and asset weight.
4. Add Markdown blog, RSS, category/tag/series routes and five review-only launch drafts: manifesto; Linux local stack; local/API cost worksheet; independent cloud and migration; team transparency. Source technical claims from primary docs; no untested commands labeled tested, no fabricated costs/benchmarks. Drafts excluded from public build, RSS and sitemap.
5. Add verified Book hub, separate waitlists, ungated Survival Kit and GitHub-template source. Export series-tagged Markdown with explicit chapter ordering; exclude drafts by default. Activate forms only after provider/privacy approval and double opt-in verification.
6. Launch review: host/DNS/canonical redirects; old URLs and fragments; analytics data flow; newsletter confirmation/unsubscribe; social cards; Article/Book structured data; sitemap/robots/404; licensing; browser/accessibility checks; performance; rollback. Explicit approval before publishing.

Proposed architecture: a small static build with reusable templates and Markdown content, preserving static hosting. Select tooling during implementation after checking deployment constraints. Stage locally or on an approved protected preview; noindex alone is not access control for unpublished drafts. No production deploy or external repo creation in this stage.

## Decisions and material needed from Gregory Lind

- Approve the sitemap and moving coaching to Teams; identify any routes or offers that must stay prominent.
- Confirm production host/canonical www vs apex and whether the repository matches deployed production. Confirm staging destination.
- Supply/identify the approved original pricing and two-week plan; confirm booking URL and currency. No prices will change without approval.
- Confirm official book metadata, authors, preview permission and purchase destinations. Existing purchase links remain unchanged.
- Confirm whether to retain Kit, migrate Substack, or choose another provider. Confirm analytics collector ownership and retention; ungated kit is the proposed default.
- Provide partner URLs, Gregory Lind's exact involvement/disclosure language, and verified product descriptions, especially Forge and ProductLabs.app.
- Provide real testimonials with permission, or approve leaving that section out of launch. Decide whether named parody stays.

These do not all block logo exploration; provider and legal decisions block activation/publishing of those features.

## Complete local page and section inventory

Titles, headings and section IDs below are extracted from source; they are not verified factual claims or endorsements. The CSV covers each file's proposed destination. All existing content is preserved pending approval.

### articles.html

- Cloud Native AI & Agile Development Articles | Vibe Coding Resources
- AI Development Articles
- The Future of AI-Enhanced Development Teams
- AI Code Review Best Practices
- Building Transparent AI Teams
- Measuring AI Development Impact
- CI/CD with AI Integration
- Stay Updated
- Radical Therapy Dev

Section/element IDs: none.

### articles_backup.html

- Radical Therapy for Teams
- Developer Articles
- Latest Developer Articles
- Radical Therapy Dev

Section/element IDs: `navbar`, `main`, `articles-list`, `paginated-list-container`, `footer`, `preloader`.

### articles_new.html

- AI Development Articles - Radical Therapy for Teams
- AI Development Articles
- The Future of AI-Enhanced Development Teams
- AI Code Review Best Practices
- Building Transparent AI Teams
- Measuring AI Development Impact
- CI/CD with AI Integration
- Stay Updated
- Radical Therapy Dev

Section/element IDs: none.

### assessment.html

- AI Readiness Self-Assessment - Radical Therapy
- AI Readiness Self-Assessment
- How Ready Is Your Team for RAD Process?
- 1. Does your team use AI coding tools (Copilot, Claude, ChatGPT) regularly?
- 2. Does your current process (Agile/Scrum) account for AI-accelerated development?
- 3. How much coordination overhead does your team have (standups, sprint planning, status updates)?
- 4. Could AI automate most of your coordination work?
- 5. Do you measure your team's success by velocity metrics or actual outcomes?
- 6. How often do your sprint commitments get disrupted?
- 7. Does your team struggle to maintain flow state?
- 8. Would your team benefit from AI-assisted planning and coordination?
- 9. Is your current PM/project management tool AI-native or legacy with AI bolted on?
- 10. Are you ready to move beyond Agile to an AI-powered methodology?
- Your AI Readiness Score

Section/element IDs: `assessment-form`, `q1a`, `q1b`, `q1c`, `q2a`, `q2b`, `q2c`, `q3a`, `q3b`, `q3c`, `q4a`, `q4b`, `q4c`, `q5a`, `q5b`, `q5c`, `q6a`, `q6b`, `q6c`, `q7a`, `q7b`, `q7c`, `q8a`, `q8b`, `q8c`, `q9a`, `q9b`, `q9c`, `q10a`, `q10b`, `q10c`, `results`, `score-display`, `score-interpretation`, `recommendations`.

### book.html

- Cloud Native AI Development Book | Agile Project Management Guide | Vibe Coding
- Get the Book
- Radical Therapy for AI-Enhanced Teams
- What You'll Learn
- Book Preview
- About the Author
- Ready to Transform Your Team?
- Radical Therapy Dev

Section/element IDs: `preview`.

### book_backup.html

- Radical Therapy for Teams
- Book Preview
- Radical Therapy for Teams - Book Release
- Book Summary
- Radical Therapy Dev

Section/element IDs: `navbar`, `main`, `about`, `paginated-list-container`, `footer`, `preloader`.

### book_new.html

- Radical Therapy Book - AI-Enhanced Development Teams
- Get the Book
- Radical Therapy for AI-Enhanced Teams
- What You'll Learn
- Book Preview
- About the Author
- Ready to Transform Your Team?
- Radical Therapy Dev

Section/element IDs: `preview`.

### branch.html

- Cloud Native Development Practices | Agile Workflows | Vibe Coding Methodologies
- Development Practices
- AI-Enhanced Development Workflows
- Core Development Practices
- AI-Enhanced Development Workflow
- Recommended Tools & Platforms
- Ready to Implement These Practices?
- Radical Therapy Dev

Section/element IDs: `practices`.

### branch_backup.html

- Radical Therapy for Teams
- Effective Development Practices
- Semantic Versioning
- Branch Management
- Pull Requests
- Typical Release Process
- Radical Therapy Dev

Section/element IDs: `navbar`, `main`, `development-practices`, `semantic-versioning`, `branch-management`, `pull-requests`, `release-process`, `footer`, `preloader`.

### branch_new.html

- AI Development Practices - Radical Therapy for Teams
- Development Practices
- AI-Enhanced Development Workflows
- Core Development Practices
- AI-Enhanced Development Workflow
- Recommended Tools & Platforms
- Ready to Implement These Practices?
- Radical Therapy Dev

Section/element IDs: `practices`.

### buildly-intro.html

- Buildly Labs + RAD Process - See It In Action
- See RAD Process in Action
- What Is Buildly Labs?
- What You'll See in Buildly Labs
- 🤖 RAD Process in Action
- ⚡ Automated Coordination
- 🔍 Radical Transparency
- 👥 Human-in-the-Loop Decision Making
- Why Buildly Labs?
- Who Uses Buildly Labs?
- Founders & CTOs
- Product Leaders
- Engineering Teams
- Distributed Teams
- Ready to Try RAD Process?
- Continue Your Journey
- 📋 Learn RAD Process
- 📖 Read the Primer
- 🤖 Ask the GPT
- 📊 Assess Your Readiness
- About Buildly Labs

Section/element IDs: none.

### gpt-access.html

- Radical Therapy GPT Coach - Your AI Transition Coach
- Radical Therapy GPT Coach
- Your Interactive AI Coach
- ✅ It's designed to:
- ❌ Not designed to:
- Access the Radical Therapy GPT
- 5 High-Leverage Starter Prompts
- The AI-Agile Mismatch
- The Transition Plan
- RAD Process vs. Agile
- Buildly Labs Automation
- Radical Transparency Implementation
- How to Get the Most from the GPT
- Be Specific
- Iterate
- Share Your Context
- Test Ideas
- Know the Limits
- Example Conversations
- Continue Your Journey
- 📖 Read the Full Primer
- 📋 Learn RAD Process
- ⚡ Explore Buildly Labs
- 📊 Assess Your Readiness

Section/element IDs: `copy-notification`.

### index.html

- Radical Therapy for Software Teams | Flow Over Frameworks
- AI and automation didn't just change how we build software.They made Agile obsolete.
- Powered by Buildly
- Why Agile Can't Keep Up with AI-Powered Development
- AI writes code faster than your sprint planning
- Automation eliminates the coordination Agile was built to solve
- Your process is now your bottleneck
- Radical Therapy + RAD Process: Built for AI-Powered Teams
- Radical Therapy: Three Core Principles
- RAD Process: The AI-Native Methodology
- From Principles to Practice: Buildly Labs + RAD Process
- Implements RAD Process automatically
- Automates coordination that Agile ceremonies used to handle
- Enables radical transparency by default
- Amplifies human judgment, doesn't replace it
- Who Radical Therapy Is For
- Founders
- Product Leaders
- Engineering Teams
- Distributed / Remote Orgs
- Your RAD Process Coach,On Demand
- It's trained on:
- Use it to:
- It won't:
- Credibility, Not Hype
- Published by Apress / Springer Nature
- Built in the real world
- Delivered via speaking, coaching, and tooling
- Start with the Radical Therapy Starter Kit
- What's Inside:
- What happens next?
- Radical Therapy

Section/element IDs: `problem`, `what-is-rt`, `buildly`, `gpt`, `starter-kit`.

### index_backup.html

- Radical Therapy for Teams
- Radical Transparency for Software Teams
- Inspired by Modern Teams
- AI-Enhanced Radical Transparency
- Benefits for AI-Powered Teams
- AI-Powered Development Practices
- Our Partners & Ecosystem
- Radical Therapy Dev
- Andy Kaufman (again)
- Presentations
- Standups
- Radical Therapy Dev
- Radical Therapy Dev

Section/element IDs: `main`, `about`, `features`, `partners`, `presentations`, `stanup`, `joke1`, `joke2`, `joke3`, `footer`.

### index_backup_20251215.html

- Cloud Native AI Development | Agile Project Management | Vibe Coding - Radical Therapy
- Cloud Native AI Development meets Post-Agile Remote Team Management
- Cloud Native AI & Agile Excellence
- Cloud Native AI with Agile Excellence
- Microservices & Container Orchestration
- AI-Enhanced Agile Project Management
- Vibe Coding & AI Pair Programming
- Cloud Native AI & Agile Development Practices
- Cloud Native Architecture
- Agile Project Management
- Vibe Coding & AI Pairing
- DevOps Automation
- Cloud Native AI Development Ecosystem
- Buildly
- Labs.Buildly
- Open Source Mentoring
- Radical Therapy Dev

Section/element IDs: `about`, `features`, `partners`.

### index_clean.html

- Radical Therapy for Teams - AI-Enhanced Development
- Radical Transparency meets AI Development
- Inspired by Leading AI Platforms
- AI-Enhanced Radical Transparency
- AI-Human Collaboration
- Transparent AI Processes
- Accelerated Development
- AI-Powered Development Practices
- AI Code Reviews
- Continuous AI Integration
- Performance Analytics
- Team Collaboration
- Our AI Development Ecosystem
- Buildly
- Labs.Buildly
- Open Source Mentoring
- Radical Therapy Dev

Section/element IDs: `about`, `features`, `partners`.

### index_new_funnel.html

- Radical Therapy for Software Teams | Flow Over Frameworks
- AI and automation didn't just change how we build software.They made Agile obsolete.
- Powered by Buildly
- Why Agile Can't Keep Up with AI-Powered Development
- AI writes code faster than your sprint planning
- Automation eliminates the coordination Agile was built to solve
- Your process is now your bottleneck
- Radical Therapy + RAD Process: Built for AI-Powered Teams
- Radical Therapy: Three Core Principles
- RAD Process: The AI-Native Methodology
- From Principles to Practice: Buildly Labs + RAD Process
- Implements RAD Process automatically
- Automates coordination that Agile ceremonies used to handle
- Enables radical transparency by default
- Amplifies human judgment, doesn't replace it
- Who Radical Therapy Is For
- Founders
- Product Leaders
- Engineering Teams
- Distributed / Remote Orgs
- Your RAD Process Coach,On Demand
- It's trained on:
- Use it to:
- It won't:
- Credibility, Not Hype
- Published by Apress / Springer Nature
- Built in the real world
- Delivered via speaking, coaching, and tooling
- Start with the Radical Therapy Starter Kit
- What's Inside:
- What happens next?
- Radical Therapy

Section/element IDs: `problem`, `what-is-rt`, `buildly`, `gpt`, `starter-kit`.

### portfolio-details.html

- Cloud Native AI Portfolio | Agile Project Management Cases | Vibe Coding Examples
- Project Information
- This is an example of portfolio detail
- Project information
- This is an example of portfolio detail
- Techie

Section/element IDs: `header`, `navbar`, `main`, `portfolio-details`, `footer`, `preloader`.

### portfolio-details_new.html

- AI Portfolio Showcase - Radical Therapy for Teams
- Portfolio Showcase
- Buildly AI Platform Integration
- Project Gallery
- Challenge & Solution
- Technologies & Tools
- Results & Impact
- More Projects
- Ready to Transform Your Team?
- Radical Therapy Dev

Section/element IDs: none.

### presentation.html

- Buildly · Radical Therapy in the AI Age
- Radical Transparency × AI-Driven Development
- From the book
- Why now: AI has changed how we build
- Principles that scale with AI
- Transparency
- Data-driven
- Continuous feedback
- Inclusivity & diversity
- A little Radical Humor
- The Radical Process (AI‑ready)
- Evolving Agile & requirements
- Therapy break 🛋️
- Buildly: the stack
- Labs
- Core
- Foundry
- Five key steps
- Standup joke of the day
- Team health & inclusion
- Diversity
- Morale
- Stakeholder inclusion
- Cloud‑native patterns (Core)
- Next steps

Section/element IDs: `controls`, `prevBtn`, `nextBtn`, `counter`, `printBtn`, `pptBtn`, `helpBtn`, `deck`, `progress`, `progressBar`.

### primer.html

- Radical Therapy Primer - Why AI Made Agile Obsolete
- Radical Therapy Primer
- Section 1: Why Frameworks Fail
- Process Theater vs. Real Work
- The Illusion of Predictability
- Why Compliance Kills Creativity
- Section 2: The Three Foundations of Radical Therapy
- 1. Flow Over Frameworks
- 2. Human-in-the-Loop
- 3. Radical Transparency
- Section 3: Principles in Practice
- How Radical Therapy Changes Planning
- How It Transforms Standups and Retros
- How It Changes Roadmaps
- Section 4: Your Next Step
- 📋 Implement RAD Process Planning
- ⚡ Explore Buildly Labs
- 🤖 Ask the Radical Therapy GPT
- 📊 Assess Your Process
- About Radical Therapy

Section/element IDs: none.

### rad-process-guide.html

- RAD Process Planning Guide - Replace Sprints with AI-Adaptive Delivery
- RAD Process Planning Guide
- What Is RAD Process Planning?
- The 5-Step RAD Process Workflow
- Define Outcomes, Not Features
- Let AI Map Dependencies and Risks
- Adaptive Prioritization
- Maintain Flow, Not Sprint Cadence
- AI-Generated Insights, Not Manual Retros
- Why Buildly Labs?
- 🤖 AI-Automated Coordination
- 📊 Adaptive Planning
- 🔍 Radical Transparency
- 👥 Human-in-the-Loop
- Ready to Try RAD Process?
- Quick Start: Implement RAD Process This Week
- Your Next Step
- 🤖 Ask the Radical Therapy GPT
- 📖 Read the Full Primer
- 📊 Assess Your Readiness
- About RAD Process

Section/element IDs: none.

### starter-kit.html

- Get the Radical Therapy Starter Kit (Free) | RAD Process for AI-Powered Teams
- Get the Radical Therapy Starter Kit
- What's Inside the Starter Kit:
- Get Instant Access (Free)
- Radical Therapy StarterKit

Section/element IDs: none.
