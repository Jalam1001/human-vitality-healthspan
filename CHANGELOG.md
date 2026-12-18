# Changelog

All notable changes to Human Vitality are documented here.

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
