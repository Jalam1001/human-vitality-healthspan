# Changelog

All notable changes to Human Vitality are documented here.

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
