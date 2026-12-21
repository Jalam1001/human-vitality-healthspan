# Architecture — Human Vitality (current: v0.3.2)

## 1. Concept

The knowledge network is the primary work; the static website is its navigable representation. Structured metadata in `data/` is the source of truth from which pages, navigation, the master index, search, the knowledge map and the sitemap are derived.

```
            Human Vitality (HV.00, front page)
            ├── Mental Performance (MENTAL) ── M.01 … M.10 (functional objectives, v0.3.0)
            ├── Physical Performance (PHYSICAL) ── P.01 … P.09
            └── Supporting infrastructure
                 ├── Shared Supporting Knowledge (KNOWLEDGE) ── K.01 … K.16
                 │     └── structural groupings: K.02 ⊃ K.03 ⊃ K.04, K.02 ⊃ K.06 ⊃ K.07
                 ├── Research Library (RESEARCH)
                 └── Applications and Resources (APPLICATIONS) ── A.01 … A.05 (existing external apps)
```

Only Mental Performance and Physical Performance are primary subject branches. Supporting knowledge, research and applications are secondary infrastructure.

## 2. Identifiers and URLs

| Type | ID pattern | URL pattern |
|---|---|---|
| Root | `HV.00` | `/` |
| Primary branch | `MENTAL`, `PHYSICAL` | `/mental/`, `/physical/` |
| Capability module / functional objective | `M.01`–`M.10`, `P.01`–`P.09` | `/mental/m-01-memory/`, `/physical/p-01-muscular-strength/` |
| Supporting collection / node | `KNOWLEDGE`, `K.01`–`K.16` | `/knowledge/`, `/knowledge/k-01-mitochondrial-biology-and-bioenergetics/` |
| Research / Applications | `RESEARCH`, `APPLICATIONS`, `A.nn` | `/research/`, `/applications/`, external URL for existing apps |
| Navigation | `NAV.INDEX`, `NAV.MAP`, `NAV.SEARCH`, `NAV.EVIDENCE` | `/navigation/`, `/navigation/knowledge-map.html`, … |

Permanent identifiers are never reused or renumbered. URLs are directory-style, lowercase and human-readable. Every page is a real static file, so direct entry from search engines or social media works without client-side routing; browser back/forward work normally.

### Restructuring and redirects
If a URL must change, keep the old directory and place a redirect page there:

```html
<link rel="canonical" href="NEW_URL">
<meta http-equiv="refresh" content="0; url=NEW_URL">
<meta name="robots" content="noindex">
<p>This page moved to <a href="NEW_URL">NEW_URL</a>.</p>
```

Keep the permanent ID unchanged in `data/nodes.json` and update only `canonical_url`.

## 3. Metadata model

`data/nodes.json` — every node has: `id`, `title`, `description`, `node_type`, `parent_node`, `canonical_url`, `publication_status`, `indexable`, `created_date`, `last_updated_date`, `keywords`, `tags`, `related_nodes`, `relationship_types`, `research_references`, `evidence_assessments`, `associated_media_and_applications` (plus `sequence` for ordered lists and `external`/`repository_url`/`resource_kind` for external applications).

`publication_status`: `published`, `under_development`, `published_external`. `indexable: true` means the page is canonical, substantive and listed in the sitemap.

`data/relationships.json` — `relationships[]` with `id`, `source`, `target`, `type`, `evidence_qualifier`, `note`, `origin`. Direction: source —type→ target (e.g. `M.01 is_component_of MENTAL`).

Relationship types: `is_component_of`, `supports`, `influences`, `is_measured_by`, `is_associated_with`, `is_addressed_by`, `is_supported_by_research`, `has_practical_resource`.

Evidence qualifiers: `structural`, `contextual_topic_link`, `existing_resource_link`, `established`, `moderate`, `preliminary`, `mechanistic_hypothesis`, `traditional_practice`, `unsupported_or_contradicted`.

In v0.1.0, module ↔ supporting-topic links use `is_associated_with` + `contextual_topic_link`: they are navigation aids and assert no scientific relationship. When content is written, replace or supplement them with evidence-qualified relationships assessed per outcome. A preliminary association must never be presented as established or causal.

## 4. Page generation

- `scripts/build.py` generates `mental/index.html`, `physical/index.html`, `knowledge/index.html`, all module and supporting node pages, `navigation/index.html` (Master Index) and `sitemap.xml`.
- `scripts/build_static_pages.py` writes hand-authored pages (front page, map, search, evidence framework, research, applications, 404) with the same shared header, footer and metadata functions from `build.py`.
- `scripts/validate.py` checks internal links and fragments, unique titles, descriptions, canonical URLs, OG/Twitter tags, single `h1`, JSON-LD, skip link/breadcrumbs/Home control, the seven module sections, metadata completeness, relationship integrity, master index completeness, and that `sitemap.xml` equals exactly the set of pages without `noindex`.
- `scripts/seed_data.py` documents how the v0.1.0 data was seeded. **Do not re-run it after editing the JSON**, or edits will be overwritten.

Generated pages embed their scaffolding text from `build.py`. When real content is written for a module, either (a) extend `build.py` with a content source, or (b) edit the HTML directly and exclude that page from regeneration (record this in CHANGELOG). Recommended for v0.2: add `content/<id>.html` fragments that `build.py` inserts into each section, so authored content and generated navigation stay separate.

## 5. Page templates

Capability modules (seven sections): 1. Understanding the capability · 2. Aging and deterioration · 3. Assessment and measurement · 4. Practical improvement · 5. Biological mechanisms · 6. Research evidence · 7. Resources and applications — followed by Related knowledge, disclaimer and Previous/Next controls.

Supporting knowledge nodes (six sections): Overview; Biological basis and systems context; Relevance to mental and physical performance; Practical considerations and safety; Research evidence; Resources and applications.

## 6. Navigation

Every page includes: skip link; persistent **Home** control (site root); global links to Mental Performance and Physical Performance; utility links to Master Index, Knowledge Map and Search plus a quick search form; breadcrumbs (with `BreadcrumbList` JSON-LD); within-page section navigation ("On this page"); contextual related links rendered in static HTML (crawlable without JavaScript); Previous/Next sequential reading controls (Home → Mental → M.01–M.08 → Physical → P.01–P.09 → Supporting Knowledge → K.01–K.16 → Master Index); footer navigation.

## 7. Knowledge map

`assets/js/knowledge-map.js` fetches `data/nodes.json` and `data/relationships.json`, computes a layout from node types and parent relationships (three columns on wide screens; stacked groups on narrow screens), and draws SVG. Supports click/tap selection with a detail panel and open link, double-click/double-tap to open, drag to pan, wheel/pinch/buttons to zoom, filters, reset view, keyboard operation, and a text index alternative on the same page. New nodes of existing types appear automatically.

## 8. Search

`assets/js/search.js` loads `data/nodes.json` and matches identifiers, titles, descriptions, keywords and tags, with type filters. The header search form submits to `navigation/search.html?q=…`. Without JavaScript the Master Index lists every node.

## 9. SEO

Unique titles and descriptions, canonical URLs, Open Graph and Twitter metadata, author and created/modified dates, JSON-LD (`WebSite` + `SearchAction` on the home page, `BreadcrumbList`, `Article`/`WebPage`), semantic headings, crawlable HTML, `robots.txt` and `sitemap.xml`. Placeholder pages (17 modules, 16 supporting nodes, research, applications) use `noindex, follow` and are excluded from the sitemap. When a page gains substantive reviewed content, change its robots meta to `index, follow`, set `indexable: true` in `data/nodes.json`, rebuild and validate.

Search Console / Bing submission steps are in README.md. No submission or indexing has been performed or verified.

## 10. Design and accessibility

Mobile-first responsive CSS, system font stack, WCAG AA contrast, visible focus styles, skip link, keyboard-operable menu and map. Branch identities: Mental Performance indigo (`#343a8f`), Physical Performance teal (`#0b6357`), Shared Supporting Knowledge warm brown (`#6b4f2a`). No ads, pop-ups or decorative animation.

## 11. Deployment

GitHub Pages serves the `main` branch, root folder. `.nojekyll` disables Jekyll processing. Push to `main` to deploy.


## v0.2.0 — Standardized module publication architecture

From v0.2.0 each performance module is organized into two complementary parts, each with three depths
(visual poster, concise abstract, detailed article), plus one educational video:

- **Part A — Knowledge**: Poster 1, Abstract (`theory-abstract.html`), Detailed Theory (`theory.html`).
- **Part B — Action**: Poster 2, Abstract (`action-abstract.html`), Detailed Action Guide (`action.html`).
- **Educational video**: YouTube-hosted, linked from the module landing page (a "forthcoming" slot until available).

The module landing page keeps its canonical URL (`<branch>/<id>-<slug>/`) and links to all four publications.
Per module: 4 HTML publications, 2 posters, 1 video; projected across 17 modules: 68 / 34 / 17
(excluding supporting knowledge nodes and applications). Supporting knowledge nodes may keep simpler structures.

M.01 — Memory is the first published module. Its approved sources are stored verbatim in `content/m-01/`
(`*.source.html.txt`), posters once in `media/images/memory/`, and `scripts/build_m01.py` (invoked by
`scripts/build.py`; M.01 is listed in `CUSTOM_MODULES`) wraps them in the site shell with scoped styles.
In metadata, M.01 remains the single conceptual Knowledge Map node (`publications` lists its representations);
the four publications are `module_publication` nodes with `parent_node: "M.01"`, indexed by Search, the Master
Index and `sitemap.xml` but not drawn as separate map nodes. See `templates/module-publication-architecture.md`.

## Mental Performance refactoring (v0.3.0)

Mental Performance is an action-oriented knowledge system organized around ten functional objectives (M.01–M.10), each answering six questions:
what is the functionality; what affects, impairs or degrades it; how to assess current performance; what actions maintain, improve or restore it;
how to measure improvement; and where to find additional scientific information. M.01 — Memory is the reference implementation.

Standard six-part functional section (Mental Performance scaffolds M.02–M.10): 1. Functional introduction · 2. Factors affecting performance ·
3. Assessment (validated clinical assessments distinguished from educational games and experimental self-assessments) · 4. Action plan (independent daily
practices distinguished from clinician-supervised treatments and investigational therapies) · 5. Progress evaluation · 6. Supporting knowledge.
Undeveloped sections stay noindex, follow and out of sitemap.xml, and carry no speculative action plans. Physical Performance keeps its seven-section template.

Supporting research articles attached to a functional section use a short form / long form pair (see templates/research-article-architecture.md).
M.03 — Learning and Adaptability publishes *Reopening the Brain's Learning Windows*: short form reopening-learning-windows-short.html, long form
reopening-learning-windows.html with the single canonical bibliography at #references; approved sources are stored verbatim in content/m-03/
and the poster once in media/images/learning/. scripts/build_mental.py (invoked by scripts/build.py) generates the Mental landing page,
M.02–M.10, the article pages and the redirect pages, and scripts/validate.py verifies verbatim preservation.

Identifier mapping from v0.1.0/v0.2.x (requested by the v0.3.0 refactoring PRD): old M.03 Cognitive Processing Speed → Mental Performance overview;
old M.05 Learning and Neuroplasticity → M.03 Learning and Adaptability; old M.06 Emotional and Psychological Well-being → M.08 Mood and Psychological
Well-being (and M.06 Stress and Emotional Regulation); old M.07 Sensory and Perceptual Performance → M.09; old M.08 Cognitive Aging and Neurological
Decline → M.10 Cognitive Longevity. Old URLs serve static redirect pages (meta refresh, noindex, follow, canonical to the new page, clickable link).

scripts/build.py keeps physical/ and the M.01 Memory pages byte-identical to the committed versions on every rebuild, and keeps the committed
header search-label ids so rebuilds are deterministic.

## Canonical module architecture (v0.3.2)

M.01 — Memory (/mental/m-01-memory/) is the canonical structural and visual template for every module.
Its architecture is extracted into a reusable template and a single shared builder:

- **Template:** `templates/canonical-module-template.html` — named markup blocks (`<!-- BEGIN NAME -->` … `<!-- END NAME -->`):
  LANDING, SUBNAV, PART_CARD, POSTER, POSTER_PLACEHOLDER, VIDEO_PUBLISHED, VIDEO_PLACEHOLDER, APPS, APPS_PLACEHOLDER.
- **Shared builder:** `scripts/canonical_module.py` — loads the template blocks and exposes `landing()`, `subnav()`,
  `part_card()`, `poster()`, `poster_placeholder()`, `video_published()`, `video_placeholder()`, `apps_published()`,
  `apps_placeholder()`, `pubnav()` and `publication()`.
- **Build usage:** `scripts/build.py` → `scripts/build_mental.py` → `scripts/build_m03_canonical.py`, which describes
  M.03 — Learning and Adaptability in canonical terms and renders it through `canonical_module`. Future developed modules
  add a similar small descriptor module that calls the same shared builder.
- M.01 itself is still generated by `scripts/build_m01.py` and is deliberately left unchanged (it is the reference implementation).

### Canonical landing page (`<branch>/<id>-<slug>/`)

1. Eyebrow (e.g. "Mental Performance · Capability module"), `<h1>` with module id and title, meta line with status badges.
2. Module sub-navigation (`nav.m01-nav`): module overview · Part A short form · Part A long form · Part A references ·
   Part B short form · Part B long form · Educational video (`#educational-video`). Where a Part B publication does not yet
   exist, the sub-navigation links to the Part B card (`#part-b`) and labels it "under development". The same sub-navigation
   appears on every publication page of the module, with the current page marked `aria-current="page"`.
3. Lede: the module is organized in two complementary parts; each part provides a poster, a short form, a long form and scientific references.
4. `div.m01-parts`: **Part A — Knowledge** card (`section.m01-part-card.part-a`, `#part-a`) and **Part B — Action** card
   (`section.m01-part-card.part-b`, `#part-b`) side by side on wide screens, stacked on phones. Each card holds:
   - the **poster** (linked to the full-size image), or a labelled poster placeholder;
   - `ul.m01-links` with the **short form**, **long form** and **scientific references** of that part, or labelled placeholders.
5. **Educational video** (`section.m01-video#educational-video`): embedded video, or the "forthcoming" video slot.
6. **Interactive applications** (`section` with `h2#apps`): linked applications, or a labelled placeholder.
7. Related knowledge · disclaimer · Previous/Next sequential navigation. The canonical landing page has no "On this page" sidebar.

### Canonical publication pages (short form / long form of each part)

Scoped supplied publication styles · module sub-navigation · poster · part navigation (top and bottom, `nav.m01-pubnav`) ·
approved content verbatim · disclaimer.

### M.03 — Learning and Adaptability (v0.3.2)

- Part A — Knowledge: poster `media/images/learning/reopening-learning-windows.png`, short form
  `reopening-learning-windows-short.html`, long form `reopening-learning-windows.html`, references
  `reopening-learning-windows.html#references` (existing URLs unchanged; approved text and references preserved verbatim,
  references title `<h2 id="references">`).
- Part B — Action, educational video and interactive applications: clearly labelled placeholders ("Under development",
  "Awaiting approved content"); no pages or content were created for them.
