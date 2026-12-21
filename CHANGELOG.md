# Changelog

All notable changes to Human Vitality are documented here.

## [0.3.2] — 2026-12-21

Module architecture standardization: M.01 Memory as the canonical module template.

### Added
- `templates/canonical-module-template.html`: the M.01 Memory landing-page and publication architecture extracted into reusable template blocks.
- `scripts/canonical_module.py`: shared builder that fills the canonical template (landing page, module sub-navigation, Part A / Part B cards, poster and placeholder slots, educational video and interactive applications sections, publication pages).
- `scripts/build_m03_canonical.py`: describes M.03 — Learning and Adaptability in canonical terms and renders it through the shared builder.
- ARCHITECTURE.md documents the canonical module architecture; CONTRIBUTING.md makes the canonical module template mandatory for all future developed modules.

### Changed
- M.03 — Learning and Adaptability landing page refactored to the M.01 architecture: module sub-navigation; Part A — Knowledge card with the approved poster, short form (reopening-learning-windows-short.html), long form (reopening-learning-windows.html) and references (reopening-learning-windows.html#references); Part B — Action card with labelled placeholder slots for poster, short form, long form and scientific references; educational video (#educational-video) and interactive applications (#apps) placeholder sections in the M.01 positions; related knowledge. The former six-part functional scaffold and "On this page" sidebar were removed from this page.
- M.03 short-form and long-form pages: the article navigation was replaced by the canonical module sub-navigation (overview, Part A short form, Part A long form, Part A references, Part B action, educational video); part navigation labelled "Part A — Knowledge". Approved article text, poster and references are unchanged, and the v0.3.1 `<h2 id="references">` fix is retained. All M.03 URLs are unchanged.
- M.01 Memory is unchanged apart from the footer version.
- Footer version updated consistently to Version 0.3.2 on every page.
- scripts/validate.py checks the canonical M.03 structure and sub-navigation and the Version 0.3.2 footer.
- Backward-compatible redirects for the five retired v0.1.0 Mental Performance URLs retained.

## [0.3.1] — 2026-12-21

Minor maintenance release.

### Fixed
- M.03 long-form article (reopening-learning-windows.html): the references title, supplied as <h1> in the approved references source, is now rendered as <h2 id="references">, so the page has exactly one <h1>. The duplicate site heading "Scientific and Historical References" above it was removed. The heading text and all references content are unchanged; the approved source in content/m-03/ is kept verbatim. scripts/validate.py now requires exactly one <h1> on this page and verifies the references apart from this heading-tag change.
- Outdated v0.1.0 Mental Performance labels and links updated to the v0.3.0 objectives: on the M.01 Memory overview ("M.05 Learning and Neuroplasticity" → "M.03 Learning and Adaptability"; "M.08 Cognitive Aging and Neurological Decline" → "M.10 Cognitive Longevity"), on P.09 and in the Physical Performance previous/next navigation. The backward-compatible redirect pages for the five retired v0.1.0 Mental URLs are retained.
- Footer version updated consistently to Version 0.3.1 on every page (it previously still read 0.2.0). The v0.3.0 safeguard that froze physical/ and the M.01 pages during rebuilds was removed so these maintenance updates apply.

### Changed
- CONTRIBUTING.md acknowledges the approved one-time renumbering of Mental Performance in v0.3.0, references the mapping in ARCHITECTURE.md, and records the policy of retaining backward-compatible redirects.
- scripts/validate.py checks for outdated v0.1.0 Mental labels/URLs outside the redirect pages and for the Version 0.3.1 footer on every page.

## [0.3.0] — 2026-12-21

Mental Performance domain refactoring into ten action-oriented functional objectives, and publication of the M.03 supporting research article.

### Changed
- Mental Performance landing page (/mental/) rewritten as a comprehensive introduction: purpose and organization around brain functionalities and practical problems, the six core questions, all ten functional objectives M.01–M.10 with descriptions, status badges and links, expandability, and the eight supporting research areas/intervention modalities (not primary navigation categories).
- Mental Performance reorganized: M.01 Memory (preserved) · M.02 Attention and Concentration · M.03 Learning and Adaptability · M.04 Reasoning and Executive Function · M.05 Mental Energy and Alertness · M.06 Stress and Emotional Regulation · M.07 Sleep and Mental Recovery · M.08 Mood and Psychological Well-being · M.09 Sensory, Motor and Neurological Function · M.10 Cognitive Longevity.
- Mental scaffolds use the standard six-part functional section architecture; undeveloped sections are marked Under development, noindex, follow, excluded from the sitemap, and contain no speculative action plans.
- Metadata (data/nodes.json, data/relationships.json) updated; v0.1.0 mental identifiers remapped; Knowledge Map, Master Index and Search list the ten objectives.
- Front page Mental Performance descriptions updated (two primary branches unchanged). Physical Performance pages and M.01 Memory pages unchanged.

### Added
- M.03 supporting research article *Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience*: short form, long form with the canonical references at #references, and poster (stored once), generated from approved sources in content/m-03/.
- Cross-links from M.08 and M.09 to the M.03 article (short form, long form, references).
- Compatibility redirects for retired v0.1.0 Mental URLs.
- Templates: templates/mental-functional-section.html, templates/research-article-architecture.md.

## [0.2.1] — 2026-12-18

M.01 Memory educational video integration.

### Added
- Embedded the MuseBot-produced educational video (YouTube `h8t27PH4uwI`) in place of the "Forthcoming" video placeholder on the M.01 Memory overview page, in a responsive 16:9 privacy-enhanced (`youtube-nocookie.com`) iframe with standard controls and fullscreen; no autoplay; no video file stored in the repository.
- Optional "Watch on YouTube" link and MuseBot audiovisual production credit beneath the player; stable anchor `#educational-video`.
- "Educational video" item in the M.01 publication navigation on the overview and all four Part A / Part B pages, linking to `#educational-video`.
- M.01 metadata: video publication and associated media marked published with YouTube URL, embed URL and MuseBot credit; Knowledge Map detail panel links to the video section.

 — 2026-12-18

M.01 Memory integration and knowledge architecture update.

### Added
- M.01 Memory published at its existing canonical URL `/mental/m-01-memory/`: landing page linking Part A — Knowledge (Poster 1, Abstract, Detailed Theory), Part B — Action (Poster 2, Abstract, Detailed Action Guide), a forthcoming educational video slot (YouTube), related knowledge nodes and Memory in Old Age.
- Four approved publications integrated verbatim: `theory-abstract.html`, `theory.html`, `action-abstract.html`, `action.html`, with posters, M.01 cross-navigation and Knowledge ↔ Action links; supplied styles scoped under `.hv-publication`; interactive calculator, progress visualizations and action checklist preserved.
- Posters stored once in `media/images/memory/`; approved sources stored verbatim in `content/m-01/`; generator `scripts/build_m01.py` called from `scripts/build.py`.
- Metadata: M.01 published and indexable with `publications`; four `module_publication` nodes; contextual links from K.02, K.03, K.08 and M.08 to M.01. Knowledge Map detail panel lists a module's publications.
- SEO: M.01 pages indexable and in `sitemap.xml`; poster social preview images (`summary_large_image`).
- Templates and documentation for the standardized Part A / Part B architecture.

### Fixed
- Knowledge Map top-level pill labels now render white on dark fills.

## [0.1.0] — 2026-12-18

Initial release: knowledge architecture and navigational infrastructure.

### Added
- Front page with introductory narrative (WHO definition of health, functional definition of health, the body as a living complex dynamic system, mental and physical performance, aging/lifespan/healthspan, vitality/resilience/adaptive capacity, measuring and improving performance, navigation instructions) and exactly two primary entry points: Mental Performance and Physical Performance.
- Mental Performance branch with modules M.01–M.08 and Physical Performance branch with modules P.01–P.09, each on a stable URL with a permanent identifier and the standard seven-section template; unpopulated sections marked Under development.
- Shared Supporting Knowledge collection with canonical nodes K.01–K.16 and contextual links to and from related modules.
- Research Library and Applications infrastructure; existing applications linked and reused: Memory in Old Age, Visual Perception Lab, The Energy of Life, BreathWork and BreathWork (Hindi).
- Structured metadata: `data/nodes.json` (48 nodes) and `data/relationships.json` (119 typed, evidence-qualified relationships).
- Navigation: persistent Home, global branch navigation, breadcrumbs, master index, client-side search, previous/next sequential reading, within-page contents, contextual related links in static HTML, interactive knowledge map with text alternative.
- Technical SEO: titles, descriptions, canonical URLs, Open Graph/Twitter metadata, JSON-LD, robots.txt, sitemap.xml listing only indexable pages; placeholders set to `noindex, follow`.
- Templates for capability modules, supporting nodes, research summaries, multimedia and applications.
- Documentation: README, ARCHITECTURE, CONTRIBUTING, CHANGELOG.
- Zero-dependency Python scripts to build and validate the site.

### Not included (by design)
- Comprehensive scientific content. Search engine submission has not been performed.
