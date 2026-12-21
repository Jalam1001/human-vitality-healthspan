# Human Vitality — Health, Healthy Aging and Human Performance

> **[Explore the Human Vitality Knowledge Space](https://jalam1001.github.io/human-vitality-healthspan/)**

*Intellectual title: The Science and Practice of Human Vitality*

An open, evidence-oriented, continuously expanding health knowledge system focused on mental performance, physical performance, healthy aging, vitality and healthspan.

- **Live website:** https://jalam1001.github.io/human-vitality-healthspan/
- **Repository:** https://github.com/Jalam1001/human-vitality-healthspan
- **Project owner:** Javed Alam
- **Current version:** 0.3.2 — module architecture standardization (M.01 Memory as the canonical module template; M.03 Learning and Adaptability refactored to it)

## Purpose

This project builds an extensible hypermedia knowledge system rather than a conventional linear electronic book. The knowledge network is the primary intellectual work; the website is its navigable representation. Version 0.1.0 establishes the conceptual architecture, knowledge structure, navigation system and publishing infrastructure. Comprehensive content population is deliberately outside this release, and unpopulated sections are clearly marked **Under development**.

Governing philosophy: *organize around human objectives, explain through biology, recommend through scientific evidence and evaluate through measurable performance.*

## Structure

The front page presents exactly two primary subject entry points:

| Branch | Modules |
|---|---|
| **Mental Performance** | Ten functional objectives (v0.3.0): M.01 Memory · M.02 Attention and Concentration · M.03 Learning and Adaptability · M.04 Reasoning and Executive Function · M.05 Mental Energy and Alertness · M.06 Stress and Emotional Regulation · M.07 Sleep and Mental Recovery · M.08 Mood and Psychological Well-being · M.09 Sensory, Motor and Neurological Function · M.10 Cognitive Longevity |
| **Physical Performance** | P.01 Muscular Strength · P.02 Muscular Power · P.03 Muscle, Bone and Body Composition · P.04 Endurance and Cardiorespiratory Fitness · P.05 Mobility, Flexibility and Joint Function · P.06 Balance, Coordination and Reaction · P.07 Metabolic Performance and Energy Regulation · P.08 Recovery, Repair and Adaptive Capacity · P.09 Physical Aging and Functional Independence |

**Shared Supporting Knowledge** (supporting infrastructure, not a primary branch): K.01 Mitochondrial Biology and Bioenergetics · K.02 Complex Biological Systems · K.03 Interorgan and Intercellular Crosstalk · K.04 Muscle–Bone Crosstalk · K.05 Metabolism and Metabolic Flexibility · K.06 Homeostasis and Biological Regulation · K.07 Hormesis and Adaptive Stress · K.08 Nutrition and Fasting · K.09 Exercise and Physical Activity · K.10 Light and Photobiomodulation · K.11 Water and Hydration · K.12 Sound, Music and Mechanical Vibration · K.13 Heat and Cold Exposure · K.14 Respiration and Environmental Influences · K.15 Sleep, Recovery and Regeneration · K.16 Adaptogens and Traditional Health Practices.

Each supporting topic has one canonical page and is linked contextually from relevant modules (and back).

Navigation tools: [Master Index](https://jalam1001.github.io/human-vitality-healthspan/navigation/), [Knowledge Map](https://jalam1001.github.io/human-vitality-healthspan/navigation/knowledge-map.html), [Search](https://jalam1001.github.io/human-vitality-healthspan/navigation/search.html), [Evidence Framework](https://jalam1001.github.io/human-vitality-healthspan/navigation/evidence-framework.html).

## Repository layout

```
human-vitality-healthspan/
├── index.html                 Front page
├── 404.html
├── mental/                    Mental Performance branch + M.01–M.10 functional objectives (generated); redirects for retired v0.1.0 URLs
├── physical/                  Physical Performance branch + P.01–P.09 (generated)
├── knowledge/                 Shared Supporting Knowledge + K.01–K.16 (generated)
├── research/                  Research library (infrastructure)
├── applications/              Applications and resources (links existing apps)
├── media/{images,audio,documents}/
├── data/nodes.json            Source of truth: node metadata
├── data/relationships.json    Source of truth: typed, evidence-qualified relationships
├── navigation/                Master index (generated), knowledge map, search, evidence framework
├── templates/                 Capability, supporting node, research summary, multimedia, application templates
├── assets/{css,js}/           Stylesheet and vanilla JS (search, knowledge map, menu)
├── scripts/                   build.py, build_m01.py, build_mental.py, build_static_pages.py, validate.py, seed_data.py
├── sitemap.xml, robots.txt
└── README.md, ARCHITECTURE.md, CONTRIBUTING.md, CHANGELOG.md
```

Technology: pure static HTML, CSS and vanilla JavaScript. No backend, database, build toolchain, external fonts or CDN dependencies. Hosted on GitHub Pages from `main` / root.

## Build and validate

Requires only Python 3 (standard library).

```bash
python3 scripts/build.py               # regenerate branch, module, knowledge, master index pages and sitemap.xml
python3 scripts/build_static_pages.py  # re-apply shared header/footer to hand-authored pages
python3 scripts/validate.py            # check links, fragments, metadata, SEO, noindex/sitemap consistency
python3 -m http.server 8000            # preview at http://localhost:8000/
```

## Adding content

See [CONTRIBUTING.md](CONTRIBUTING.md) for step-by-step instructions for human authors and AI agents, and [ARCHITECTURE.md](ARCHITECTURE.md) for design details.

## Search engine submission (not yet performed)

The site has **not** been submitted to Google Search Console or Bing Webmaster Tools, and indexing has not been verified. When the owner decides to submit:

**Google Search Console**
1. Sign in at https://search.google.com/search-console with the owner's Google account.
2. Add a property. Choose **URL prefix** and enter `https://jalam1001.github.io/human-vitality-healthspan/` (the Domain option requires DNS control of github.io, which is not available).
3. Verify ownership with the **HTML tag** method: Google provides a `<meta name="google-site-verification" ...>` tag; add it to the `<head>` of `index.html` (via `home()` in `scripts/build_static_pages.py`, or extend the page template), rebuild, commit, wait for deployment, then click Verify. Alternatively upload the provided HTML verification file to the repository root.
4. Open **Sitemaps**, enter `sitemap.xml`, and submit.
5. Use **URL Inspection** on the home page and request indexing if desired.

**Bing Webmaster Tools**
1. Sign in at https://www.bing.com/webmasters.
2. Either import the verified site from Google Search Console, or add `https://jalam1001.github.io/human-vitality-healthspan/` manually and verify (meta tag `msvalidate.01`, XML file, or Google Search Console import).
3. Under **Sitemaps**, submit `https://jalam1001.github.io/human-vitality-healthspan/sitemap.xml`.

Only canonical, substantive pages are listed in `sitemap.xml`. Placeholder pages carry `noindex, follow` until they contain reviewed content.

## Disclaimer

Human Vitality is an educational and research resource, not a substitute for individualized medical diagnosis or treatment.


## M.01 Memory — published (v0.2.0)

- [M.01 Memory overview](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/)
- Part A — Knowledge: [Understanding Memory — Abstract](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/theory-abstract.html) · [Detailed Theory](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/theory.html)
- Part B — Action: [Assessing, Preserving and Improving Memory — Abstract](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/action-abstract.html) · [Detailed Action Guide](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/action.html)

Performance modules now follow a standard Part A — Knowledge / Part B — Action architecture (4 HTML publications, 2 posters and 1 educational video per module). See [ARCHITECTURE.md](ARCHITECTURE.md).

## Mental Performance — ten functional objectives (v0.3.0)

The Mental Performance domain is organized around brain functionalities and practical problems, not scientific disciplines. See [Mental Performance](https://jalam1001.github.io/human-vitality-healthspan/mental/).

| ID | Functional objective | Status |
|---|---|---|
| M.01 | [Memory](https://jalam1001.github.io/human-vitality-healthspan/mental/m-01-memory/) | Published |
| M.02 | [Attention and Concentration](https://jalam1001.github.io/human-vitality-healthspan/mental/m-02-attention-and-concentration/) | Under development |
| M.03 | [Learning and Adaptability](https://jalam1001.github.io/human-vitality-healthspan/mental/m-03-learning-and-adaptability/) | Initial research published |
| M.04 | [Reasoning and Executive Function](https://jalam1001.github.io/human-vitality-healthspan/mental/m-04-reasoning-and-executive-function/) | Under development |
| M.05 | [Mental Energy and Alertness](https://jalam1001.github.io/human-vitality-healthspan/mental/m-05-mental-energy-and-alertness/) | Under development |
| M.06 | [Stress and Emotional Regulation](https://jalam1001.github.io/human-vitality-healthspan/mental/m-06-stress-and-emotional-regulation/) | Under development |
| M.07 | [Sleep and Mental Recovery](https://jalam1001.github.io/human-vitality-healthspan/mental/m-07-sleep-and-mental-recovery/) | Under development |
| M.08 | [Mood and Psychological Well-being](https://jalam1001.github.io/human-vitality-healthspan/mental/m-08-mood-and-psychological-well-being/) | Under development |
| M.09 | [Sensory, Motor and Neurological Function](https://jalam1001.github.io/human-vitality-healthspan/mental/m-09-sensory-motor-and-neurological-function/) | Under development |
| M.10 | [Cognitive Longevity](https://jalam1001.github.io/human-vitality-healthspan/mental/m-10-cognitive-longevity/) | Under development |

M.03 supporting research article — *Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience*:
[Short form](https://jalam1001.github.io/human-vitality-healthspan/mental/m-03-learning-and-adaptability/reopening-learning-windows-short.html) · [Long form](https://jalam1001.github.io/human-vitality-healthspan/mental/m-03-learning-and-adaptability/reopening-learning-windows.html) · [References](https://jalam1001.github.io/human-vitality-healthspan/mental/m-03-learning-and-adaptability/reopening-learning-windows.html#references) · [Poster](https://jalam1001.github.io/human-vitality-healthspan/media/images/learning/reopening-learning-windows.png)

Retired v0.1.0 Mental URLs (m-03-cognitive-processing-speed, m-05-learning-and-neuroplasticity, m-06-emotional-and-psychological-well-being, m-07-sensory-and-perceptual-performance, m-08-cognitive-aging-and-neurological-decline) remain as noindex redirect pages.
