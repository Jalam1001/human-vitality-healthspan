# Contributing and Maintenance Guide

This guide is written for human authors and for future AI agents maintaining Human Vitality.

## Golden rules

1. `data/nodes.json` and `data/relationships.json` are the source of truth.
2. Never reuse, renumber or delete a permanent identifier. Preserve URLs; add redirects if restructuring (see ARCHITECTURE.md). The one approved exception is the one-time renumbering of the Mental Performance domain in v0.3.0 (see below).
3. Do not invent scientific content to fill sections. Leave **Under development** markers until reviewed content exists.
4. Qualify every scientific relationship with an evidence qualifier, assessed per outcome. Never present an association as causation.
5. Keep placeholder pages `noindex, follow` and out of the sitemap until they contain substantive content.
6. Run `python3 scripts/build.py && python3 scripts/build_static_pages.py && python3 scripts/validate.py` before committing. Do not re-run `scripts/seed_data.py` after data edits.
7. Existing applications should be linked and reused rather than recreated.

## Add a new capability module (e.g. M.09 or P.10)

1. Choose the next unused ID in the branch.
2. Append a node to `data/nodes.json` following `templates/node-metadata.json`, with `node_type: "capability_module"`, `parent_node: "MENTAL"` or `"PHYSICAL"`, `canonical_url` = base + `mental/m-09-<slug>/`, `publication_status: "under_development"`, `indexable: false`, dates, `keywords`, `tags`, and `sequence` = position in the branch.
3. Add a relationship `{"source": "M.09", "target": "MENTAL", "type": "is_component_of", "evidence_qualifier": "structural", ...}` to `data/relationships.json`, plus optional contextual links to supporting nodes (`is_associated_with`, `contextual_topic_link`).
4. Update `related_nodes` / `relationship_types` of affected nodes (informational fields).
5. Run `python3 scripts/build.py`. The page, branch listing, master index, previous/next chain, map and search pick it up automatically.
6. Run `python3 scripts/validate.py`, preview locally, commit, push.

## Add a supporting knowledge node (e.g. K.17)

Same as above with `node_type: "supporting_knowledge"`, `parent_node: "KNOWLEDGE"` (or another K node for a structural grouping), URL `knowledge/k-17-<slug>/`. Add contextual relationships from K.17 to relevant modules. Maintain the topic in this one canonical location; link to it from modules rather than duplicating text.

## Add content to an existing node

1. Write reviewed content into the relevant sections (see `templates/`). Include safety considerations and contraindications for practical interventions.
2. Record evidence assessments per outcome in `evidence_assessments` (e.g. `{"outcome": "...", "tier": "moderate", "finding_type": "human_functional", "notes": "..."}`) and references in `research_references`.
3. Update `last_updated_date`.
4. When the page is substantive, set `indexable: true`. Note: in v0.1.0 `build.py` sets robots from `indexable`, so rebuild after changing it.
5. Update CHANGELOG.md.

## Add a scientific paper

1. Copy `templates/research-paper-summary.html` to `research/r-001-<slug>/index.html` and fill it in; keep `noindex` until complete. Add the shared header/footer (copy from `research/index.html`).
2. Add a node with `node_type: "research_summary"`, `parent_node: "RESEARCH"`.
3. Add the ID to the supported node's `research_references` and add an `is_supported_by_research` relationship with an evidence qualifier.
4. Link the summary from section 6 (Research evidence) of the relevant pages.

## Add media

Place files in `media/images/`, `media/audio/` or `media/documents/`. Use the snippets in `templates/multimedia-resource.html` with descriptive alt text, captions and transcripts. Record the file in `associated_media_and_applications`.

## Link an application

Follow `templates/interactive-application.html`: add an `application` node (A.nn), a `has_practical_resource` relationship, list it in the target node's `associated_media_and_applications`, and add a card to `applications/index.html`.

## Update navigation indexes, map and sitemap

Automatic: `python3 scripts/build.py` regenerates branch pages, node pages, the Master Index and the sitemap; the map and search read the JSON at runtime; run `python3 scripts/build_static_pages.py` if the shared header or footer changed.

## Release checklist

- `validate.py` passes with 0 broken links.
- The sitemap equals the set of pages without `noindex`.
- CHANGELOG.md updated; tag `vX.Y.Z`; create a GitHub release.


## Publishing a module with the Part A / Part B architecture (v0.2.0)

1. Store the approved sources verbatim in `content/<slug>/` as `theory-abstract.source.html.txt`, `theory.source.html.txt`,
   `action-abstract.source.html.txt`, `action.source.html.txt`, and the two posters once in `media/images/<slug>/`.
2. Add a generator modelled on `scripts/build_m01.py` (wrap sources in the site shell; scope supplied styles under
   `.hv-publication`; add poster, cross-navigation, canonical, `og:image`) and add the module id to `CUSTOM_MODULES` in `scripts/build.py`.
3. In `data/nodes.json` set the module to `publication_status: "published"`, `indexable: true`, and add its `publications` list;
   add four `module_publication` nodes (`parent_node` = module id, `indexable: true`, `og_image` = corresponding poster).
   Add `is_component_of` relationships in `data/relationships.json`.
4. Run `python3 scripts/build.py && python3 scripts/build_static_pages.py && python3 scripts/validate.py`.
   Validation checks that each M.01 publication still contains its approved source body verbatim.
5. Keep the video slot as "forthcoming" until the YouTube video exists. Do not generate PDFs or speculative content.

## Mental Performance functional sections (v0.3.0)

- Mental Performance uses ten functional objectives, M.01–M.10, generated by scripts/build_mental.py. Edit objective descriptions and supporting links there, and metadata in data/nodes.json.
- Use the six-part functional section structure (templates/mental-functional-section.html). Distinguish validated clinical assessments from educational games/experimental self-assessments, and independent daily practices from clinician-supervised and investigational treatments.
- Supporting research areas (metabolic psychiatry and brain energetics, breathwork, relaxation response, mindfulness, experience-dependent neuroplasticity, psychedelic-assisted therapeutic research, cognitive training and rehabilitation, psychometrics) are supporting modalities linked from functional sections, not primary navigation categories.
- Supporting research articles: follow templates/research-article-architecture.md. Store approved sources verbatim in content/<module>/, keep one canonical bibliography (normally at #references in the long form), store each poster once, and do not publish PDF versions.
- Keep redirect pages for retired URLs; do not delete them.

## Approved one-time renumbering of Mental Performance (v0.3.0)

In v0.3.0 the project owner approved a one-time renumbering of the Mental Performance domain, from the eight v0.1.0 modules to the ten functional objectives M.01–M.10. This was an explicit, approved exception to golden rule 2 and does not set a precedent for future renumbering.

- The exact mapping from the old identifiers to the new functional objectives is recorded in ARCHITECTURE.md ("Mental Performance refactoring (v0.3.0)").
- Backward-compatible redirect pages are retained at every retired v0.1.0 Mental URL (m-03-cognitive-processing-speed, m-05-learning-and-neuroplasticity, m-06-emotional-and-psychological-well-being, m-07-sensory-and-perceptual-performance, m-08-cognitive-aging-and-neurological-decline). Do not delete them.
- Since v0.3.1, all navigation labels and links across the site use the current M.01–M.10 identifiers and URLs. scripts/validate.py flags any outdated v0.1.0 Mental label or URL outside the redirect pages.

## Canonical module template — mandatory (v0.3.2)

M.01 — Memory is the canonical structural and visual template for modules. **Every module developed from v0.3.2 onward must use the
canonical module template** `templates/canonical-module-template.html` through the shared builder `scripts/canonical_module.py`
(see ARCHITECTURE.md, "Canonical module architecture (v0.3.2)").

1. Landing page: module sub-navigation, then the **Part A — Knowledge** and **Part B — Action** cards side by side, each with its
   designated **poster**, **short form**, **long form** and **scientific references** slots; then the **educational video**
   (`#educational-video`) and **interactive applications** (`#apps`) sections; then related knowledge, disclaimer and Previous/Next.
2. Publication pages carry the same module sub-navigation and the Part A / Part B part navigation.
3. Add a small descriptor (modelled on `scripts/build_m03_canonical.py`) that supplies the module's approved content and links to the
   shared builder; do not write a bespoke one-off renderer.
4. Where approved content (poster, article, references, video, application) is not available, use the template's clearly labelled
   placeholders ("Under development" / "Awaiting approved content"). Never generate speculative content to fill a slot.
5. Keep existing URLs, approved article text, posters and references verbatim, and retain backward-compatible redirects.
6. Do not modify M.01 — Memory except for site-wide maintenance such as the footer version.
7. After `python3 scripts/build_static_pages.py`, run the header-id preservation if header search ids change
   (`python3 -c "import sys; sys.path.insert(0,'scripts'); import build; build.preserve_header_ids()"`), then validate.
