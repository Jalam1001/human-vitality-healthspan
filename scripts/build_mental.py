#!/usr/bin/env python3
"""Generate the v0.3.0 Mental Performance pages:
  - /mental/ landing page with the ten functional objectives (M.01-M.10)
  - six-part functional section scaffolds M.02, M.04-M.10 and the M.03 landing page
  - the M.03 supporting research article "Reopening the Brain's Learning Windows" (short form, long form + references)
    from the approved sources stored verbatim in content/m-03/
  - compatibility redirects for retired v0.1.0 Mental URLs
Called by build.py. Only technical integration is applied to the approved article sources; their body markup is embedded byte-for-byte.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import build_m01 as M1

E = B.E
SRC = B.ROOT/"content/m-03"
POSTER = "media/images/learning/reopening-learning-windows.png"
PW, PH = 1199, 1312
POSTER_ALT = ("Poster — Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience. Visual overview of Indigenous knowledge "
              "traditions, neuroplasticity, metaplasticity, developmental critical periods and research on reopening learning windows.")
ART_TITLE = "Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience"
SHORT = "reopening-learning-windows-short.html"
LONG = "reopening-learning-windows.html"
M03REL = "mental/m-03-learning-and-adaptability/"

MENTAL_IDS = [f"M.{i:02d}" for i in range(1, 11)]
OBJECTIVES = {
 "M.01": "Improve information retention, storage and recall.",
 "M.02": "Improve sustained attention, concentration and resistance to distraction.",
 "M.03": "Improve learning capacity, skill acquisition, behavioral adaptation and experience-dependent neuroplasticity.",
 "M.04": "Improve problem-solving, decision-making, planning and cognitive flexibility.",
 "M.05": "Address mental fatigue, brain fog, reduced alertness and impaired cognitive endurance. Incorporates relevant research on brain energetics, mitochondrial function and metabolic health.",
 "M.06": "Improve stress tolerance, relaxation and emotional self-regulation. Incorporates breathwork, the relaxation response, meditation and mindfulness.",
 "M.07": "Improve sleep quality, circadian regulation, mental recovery and restorative brain function.",
 "M.08": "Maintain psychological health and investigate evidence-based approaches to depression, anxiety, PTSD, addiction and other psychiatric disorders.",
 "M.09": "Maintain sensory and motor capabilities and investigate restoration of impaired neurological function, including stroke rehabilitation.",
 "M.10": "Maintain cognitive function throughout life and investigate interventions relevant to age-related cognitive decline, Alzheimer's disease and Parkinson's disease.",
}
QUESTIONS = [
 "What is the functionality?",
 "What affects, impairs or degrades it?",
 "How can we assess its current performance?",
 "What actions can maintain, improve or restore it?",
 "How can we measure improvement?",
 "Where can readers obtain additional scientific information?",
]
FUTURE = [
 ("Metabolic psychiatry and brain energetics", "M.05"),
 ("Breathwork and respiratory physiology", "M.06"),
 ("Relaxation response and autonomic regulation", "M.06"),
 ("Mindfulness and meditation", "M.06"),
 ("Experience-dependent neuroplasticity", "M.03"),
 ("Psychedelic-assisted therapeutic research", "M.03"),
 ("Cognitive training and neurological rehabilitation", "M.09"),
 ("Psychometrics and interactive functional assessments", None),
]
SIX = [
 ("functional-introduction", "1. Functional introduction", "What is the functionality? A concise explanation of the capability and its importance."),
 ("factors-affecting-performance", "2. Factors affecting performance", "What affects, impairs or degrades it? Biological, environmental, behavioral and pathological influences."),
 ("assessment", "3. Assessment", "How can we assess its current performance? Interactive tests, validated instruments or appropriate functional measurements."),
 ("action-plan", "4. Action plan", "What actions can maintain, improve or restore it? Specific, evidence-supported practices and interventions, including frequency, duration and safety considerations."),
 ("progress-evaluation", "5. Progress evaluation", "How can we measure improvement?"),
 ("supporting-knowledge", "6. Supporting knowledge", "Where can readers obtain additional scientific information?"),
]
EXT = {
 "A.03": "The Energy of Life: Bioenergetics, Health, and Healing",
}

def status_badge(n):
    s = n["publication_status"]
    if s == "under_development": return '<span class="badge badge-dev">Under development</span>'
    if s == "part_a_published":  # M.02: Part A, Part B and educational video published; apps under development
        return '<span class="badge badge-live">Part A, Part B &amp; educational video published</span> <span class="badge badge-dev">Interactive apps under development</span>'
    if s == "part_a_knowledge_published":  # M.04: Part A, Part B and educational video published; apps under development
        return '<span class="badge badge-live">Part A, Part B &amp; educational video published</span> <span class="badge badge-dev">Interactive apps under development</span>'
    if s == "initial_research_published":  # M.03: Part A and Part B published (approved cleanup, Dec 22, 2026)
        return '<span class="badge badge-live">Part A &amp; Part B published</span> <span class="badge badge-dev">Video &amp; apps under development</span>'
    return '<span class="badge badge-live">Published</span>'

def meta_line(n):
    return (f'<p class="meta-line">By {B.AUTHOR} · Created <time datetime="{n["created_date"]}">{B.fmt_date(n["created_date"])}</time> · '
            f'Last updated <time datetime="{n["last_updated_date"]}">{B.fmt_date(n["last_updated_date"])}</time> · {status_badge(n)}</p>')

def klink(rel, i, label=None):
    o = B.BY[i]
    ext = ' class="ext" rel="noopener"' if o.get("external") else ""
    return f'<a href="{B.link(rel,o)}"{ext}><span class="node-id">{i}</span>{E(label or o["title"])}</a>'

def objective_nav(rel, current=None):
    lis = []
    for i in MENTAL_IDS:
        o = B.BY[i]
        cur = ' aria-current="page"' if i == current else ""
        lis.append(f'<li><a href="{B.link(rel,o)}"{cur}><span class="node-id">{i}</span>{E(o["title"])}</a></li>')
    return ('<nav class="mental-objectives-nav" aria-label="Mental Performance functional objectives"><p class="m01-part">Mental Performance functional objectives</p><ol>'
            + "".join(lis) + f'</ol><p><a href="{B.depth_root(rel)}mental/">Mental Performance overview</a></p></nav>')

# ---------------- landing ----------------
def build_landing():
    n = B.BY["MENTAL"]; rel = "mental/"; r = "../"
    title = "Mental Performance — Ten Functional Objectives for Brain Function | Human Vitality"
    desc = ("Mental Performance in Human Vitality: an action-oriented knowledge system for maintaining, improving and restoring brain function, organized into ten functional "
            "objectives from memory, attention and learning to mental energy, stress, sleep, mood, neurological function and cognitive longevity.")
    cards = []
    for i in MENTAL_IDS:
        o = B.BY[i]
        extra = ""
        if i == "M.01":
            extra = '<p class="card-links">Part A — Knowledge · Part B — Action · posters · educational video · interactive tools</p>'
        if i == "M.03":
            extra = (f'<p class="card-links">Supporting research: <a href="m-03-learning-and-adaptability/{SHORT}">Reopening the Brain\'s Learning Windows — short form</a> · '
                     f'<a href="m-03-learning-and-adaptability/{LONG}">long form</a> · <a href="m-03-learning-and-adaptability/{LONG}#references">references</a></p>')
        cards.append(f'<li class="card mental objective-card" id="{i.lower().replace(".","-")}"><h3><a class="stretched" href="{B.link(rel,o)}"><span class="node-id">{i}</span>{E(o["title"])}</a></h3>'
                     f'<p>{E(OBJECTIVES[i])}</p><p>{status_badge(o)}</p>{extra}</li>')
    fut = []
    for name, mid in FUTURE:
        where = f' — relevant to {klink(rel, mid)}' if mid else ""
        fut.append(f"<li>{E(name)}{where}</li>")
    toc = [("purpose","Purpose and organization"),("objectives","Ten functional objectives"),("architecture","Standard functional section architecture"),
           ("expandability","Expandability and future research integration"),("supporting","Supporting knowledge")]
    parts = [
      '<p class="eyebrow">Primary subject branch</p>', '<h1>Mental Performance</h1>', B.meta_line(n),
      '<section aria-labelledby="purpose"><h2 id="purpose">Purpose and organization</h2>',
      '<p class="lede">The Mental Performance domain is an action-oriented, incrementally expandable knowledge system focused on maintaining, improving and restoring human brain function. '
      'It is not intended to become a neuroscience textbook: scientific knowledge is introduced where it supports practical objectives, functional assessment and evidence-based action.</p>',
      '<p>Content is organized around specific brain functionalities and practical problems — remembering, concentrating, learning, reasoning, staying mentally energized, regulating stress and mood, sleeping and recovering, '
      'and keeping sensory, motor and cognitive function across life — rather than around scientific disciplines, biological mechanisms or therapeutic modalities.</p>',
      '<p>Every developed functional section answers six questions:</p>',
      '<ol class="core-questions">' + "".join(f"<li>{E(q)}</li>" for q in QUESTIONS) + '</ol>',
      '<p>The published <a href="m-01-memory/">M.01 — Memory</a> chapter is the reference implementation for developing subsequent sections.</p></section>',
      '<section aria-labelledby="objectives"><h2 id="objectives">Ten functional objectives</h2>'
      '<p>Select an objective to open its functional section. Sections marked <em>Under development</em> are structural scaffolds awaiting reviewed content; no action plans are published for them yet.</p>'
      '<ul class="card-grid objectives-grid">' + "".join(cards) + '</ul></section>',
      '<section aria-labelledby="architecture"><h2 id="architecture">Standard functional section architecture</h2>'
      '<p>Each functional section follows the same six-part structure, modeled on the Memory chapter:</p><ol>'
      + "".join(f"<li><strong>{E(lbl.split('. ',1)[1])}.</strong> {E(scope)}</li>" for _,lbl,scope in SIX) + '</ol>'
      '<p>Assessments distinguish validated clinical instruments from educational games and experimental self-assessments. Action plans distinguish independent daily practices from clinician-supervised treatments and investigational therapies. '
      'Each article and bibliography is maintained once, in a single canonical location, and linked from elsewhere rather than duplicated.</p></section>',
      '<section aria-labelledby="expandability"><h2 id="expandability">Expandability and future research integration</h2>'
      '<p>These categories are expandable. Additional functional objectives may be introduced as the monograph develops.</p>'
      '<p>The architecture accommodates future material in the following supporting research areas and intervention modalities. They support the functional objectives above; they are not separate primary navigation categories:</p>'
      '<ul class="future-areas">' + "".join(fut) + '</ul>'
      '<p>Where relevant, functional sections link to existing external knowledge projects rather than reconstructing their contents, for example '
      f'{klink(rel,"A.04")}, {klink(rel,"A.05")}, {klink(rel,"A.03")}, {klink(rel,"A.01")} and {klink(rel,"A.02")}.</p></section>',
      '<section aria-labelledby="supporting"><h2 id="supporting">Supporting knowledge</h2>'
      f'<p>Biological, environmental and practice topics that support these capabilities are maintained in the <a href="{r}knowledge/">Shared Supporting Knowledge</a> collection and linked contextually from each functional section.</p>'
      f'<p>See also the complementary branch: <a href="{r}physical/">Physical Performance</a>.</p></section>',
      B.seq_nav(rel, "MENTAL"),
    ]
    B.write(rel, B.page(rel, n, title, desc, "\n".join(parts), B.trail_for(n), toc=toc))

# ---------------- functional sections ----------------
SUPPORT = {  # supporting knowledge and resources shown in section 6, plus contextual blocks
 "M.05": '<p>Relevant supporting knowledge and existing projects:</p><ul class="related-list">'
         '<li>{K.01} — brain energetics and mitochondrial function.</li><li>{K.05} — metabolic health and metabolic flexibility.</li>'
         '<li>{A.03} — existing monograph by Javed Alam on bioenergetics, health and healing (independent project).</li></ul>',
 "M.06": '<p>Relevant supporting knowledge and existing projects:</p><ul class="related-list">'
         '<li>{K.14} — respiration and environmental influences.</li>'
         '<li>{A.04} — existing breathwork website by Javed Alam (independent project).</li>'
         '<li>{A.05} — Hindi edition of BreathWork (independent project).</li></ul>',
 "M.07": '<p>Relevant supporting knowledge:</p><ul class="related-list"><li>{K.15} — sleep, recovery and regeneration.</li></ul>',
 "M.09": '<p>Relevant existing projects:</p><ul class="related-list"><li>{A.02} — existing interactive website, PWA and Android app about how humans see (independent project).</li></ul>',
 "M.10": '<p>Related functional section and existing projects:</p><ul class="related-list"><li>{M.01} — the published Memory chapter.</li>'
         '<li>{A.01} — existing interactive memory website by Javed Alam (independent project).</li></ul>',
}
def fill(rel, tpl):
    return re.sub(r"\{([AKMP]\.\d\d)\}", lambda m: klink(rel, m.group(1)), tpl)

def research_block(rel, short_href, long_href, heading_level="h3"):
    p = B.depth_root(rel) + POSTER
    return (f'<div class="research-feature"><figure class="hv-poster research-poster"><a href="{p}" target="_blank" rel="noopener" aria-label="Open the poster Reopening the Brain\'s Learning Windows full size in a new tab">'
            f'<img src="{p}" width="{PW}" height="{PH}" alt="{E(POSTER_ALT)}" loading="lazy" decoding="async"></a>'
            f'<figcaption>Poster · <a href="{p}" target="_blank" rel="noopener">Tap or click the poster to enlarge it</a></figcaption></figure>'
            f'<div class="research-text"><p class="eyebrow">Supporting research article</p><{heading_level}>{E(ART_TITLE)}</{heading_level}>'
            '<p>Indigenous knowledge, neuroplasticity, metaplasticity and developmental critical periods, and the emerging science of psychedelic-assisted therapy, '
            'with scientific qualifications concerning animal studies, preliminary clinical findings and investigational treatments.</p>'
            f'<ul class="m01-links"><li><a class="btn-link" href="{short_href}">Short form</a></li><li><a class="btn-link" href="{long_href}">Long form (detailed article)</a></li>'
            f'<li><a href="{long_href}#references">Scientific and historical references</a></li></ul></div></div>')

def crosslink_block(rel):
    s = B.depth_root(rel) + M03REL
    return ('<aside class="notice crosslink-research" aria-labelledby="related-research"><h3 id="related-research">Related supporting research (M.03 — Learning and Adaptability)</h3>'
            f'<p><strong>{E(ART_TITLE)}</strong> discusses neuroplasticity, metaplasticity and critical periods, and reviews psychedelic-assisted therapeutic research as investigational. '
            'It does not present psychedelic use as an established treatment or as a self-treatment protocol.</p>'
            f'<p><a href="{s}{SHORT}">Short form</a> · <a href="{s}{LONG}">Long form</a> · <a href="{s}{LONG}#references">References</a> · <a href="{s}">M.03 — Learning and Adaptability</a></p></aside>')

def build_section(n):
    rel = B.path_of(n); r = B.depth_root(rel)
    k = n["id"]
    is03 = k == "M.03"
    title = f'{k} {n["title"]} — Mental Performance | Human Vitality'
    if is03:
        desc = ("M.03 Learning and Adaptability: improving learning capacity, skill acquisition, behavioral adaptation and experience-dependent neuroplasticity. "
                "Includes the supporting research article Reopening the Brain's Learning Windows (short form, long form, poster and references).")
    else:
        desc = f'{n["title"]}: Mental Performance functional objective {k}. {OBJECTIVES[k]} Six-part functional section; content under development.'
    toc = [(sid, lbl) for sid, lbl, _ in SIX]
    if is03: toc = [("supporting-research", "Supporting research article")] + toc
    toc = toc + [("related-objectives", "Related functional objectives")]
    parts = ['<p class="eyebrow">Mental Performance · Functional objective</p>',
             f'<h1><span class="node-id">{k}</span>{E(n["title"])}</h1>',
             meta_line(n),
             f'<p class="lede"><strong>{k} — {E(n["title"])}.</strong> {E(OBJECTIVES[k])}</p>']
    if is03:
        parts.append('<div class="under-development"><strong>Functional section under development.</strong> The six-part functional section for M.03 is awaiting reviewed content. '
                     'The supporting research article below is published.</div>')
        parts.append('<section aria-labelledby="supporting-research"><h2 id="supporting-research">Supporting research article</h2>'
                     + research_block(rel, SHORT, LONG) + '</section>')
    else:
        parts.append('<div class="under-development"><strong>Under development.</strong> This functional section is a structural scaffold awaiting reviewed content. No action plan or scientific claims are published here yet.</div>')
    parts.append('<div class="notice"><strong>Evidence note:</strong> As content is added, claims will be classified by evidence tier, assessed for specific outcomes, '
                 'and distinguished as laboratory findings, biomarker changes or demonstrated improvements in human functional performance. '
                 f'<a href="{r}navigation/evidence-framework.html">Read the evidence framework</a>.</div>')
    related = [o for o, rr in B.related(n) if o["node_type"] in ("supporting_knowledge", "capability_module", "application")]
    for sid, lbl, scope in SIX:
        parts.append(f'<section aria-labelledby="{sid}"><h2 id="{sid}">{lbl}</h2><p class="rel-note">Scope: {E(scope)}</p>')
        name = lbl.split(". ", 1)[1]
        if sid == "assessment":
            parts.append(f'<div class="under-development"><strong>Under development.</strong> {name} content has not yet been populated with reviewed content. No scientific claims are made here.</div>')
            parts.append('<p class="rel-note">When developed, this section will distinguish validated clinical assessments from educational games and experimental self-assessments.</p>')
        elif sid == "action-plan":
            parts.append(f'<div class="under-development"><strong>Under development.</strong> No action plan has been published for this section. Reviewed, evidence-supported practices will be added here; nothing speculative is published in the meantime.</div>')
            parts.append('<p class="rel-note">When developed, this section will distinguish independent daily practices from clinician-supervised treatments and investigational therapies.</p>')
        elif sid == "supporting-knowledge":
            if k in SUPPORT:
                parts.append(fill(rel, SUPPORT[k]))
            else:
                sup = [o for o in related if o["node_type"] in ("supporting_knowledge", "application")]
                if sup:
                    parts.append('<p>Supporting knowledge and resources maintained in canonical locations (contextual links):</p><ul class="related-list">'
                                 + "".join(f'<li>{klink(rel,o["id"])}</li>' for o in sup) + '</ul>')
            if is03:
                parts.append('<p>Published supporting research article:</p><ul class="related-list">'
                             f'<li><a href="{SHORT}">{E(ART_TITLE)} — short form</a></li><li><a href="{LONG}">{E(ART_TITLE)} — long form</a></li>'
                             f'<li><a href="{LONG}#references">Scientific and historical references</a></li></ul>')
            parts.append('<div class="under-development"><strong>Under development.</strong> Additional scientific and historical references will be added as this section is developed.</div>')
            parts.append(f'<p><a href="{r}applications/">Browse all applications and resources</a> · <a href="{r}research/">Research library</a></p>')
        else:
            parts.append(f'<div class="under-development"><strong>Under development.</strong> {name} content has not yet been populated with reviewed content. No scientific claims are made here.</div>')
        if sid == "supporting-knowledge" and k in ("M.08", "M.09"):
            parts.append(crosslink_block(rel))
        parts.append('</section>')
    parts.append('<section aria-labelledby="related-objectives"><h2 id="related-objectives">Related functional objectives</h2>')
    mods = [o for o in related if o["node_type"] == "capability_module"]
    if mods:
        parts.append('<ul class="related-list">' + "".join(f'<li>{klink(rel,o["id"])}</li>' for o in mods) + '</ul>')
    parts.append(objective_nav(rel, k) + '</section>')
    parts.append(B.DISCLAIMER_NOTE)
    parts.append(B.seq_nav(rel, k))
    html = B.page(rel, n, title, desc, "\n".join(parts), B.trail_for(n), toc=toc, og_type="article")
    if is03:
        html = M1.add_social(html, B.BASE + POSTER).replace('content="M.01 Memory poster by Javed Alam"', 'content="Poster — Reopening the Brain&apos;s Learning Windows"')
    B.write(rel, html)

# ---------------- M.03 research article ----------------
def art_poster(prefix):
    src = prefix + POSTER
    return (f'<figure class="hv-poster"><a href="{src}" target="_blank" rel="noopener" aria-label="Open the poster Reopening the Brain\'s Learning Windows full size in a new tab">'
            f'<img src="{src}" width="{PW}" height="{PH}" alt="{E(POSTER_ALT)}" decoding="async"></a>'
            f'<figcaption>Poster — Reopening the Brain\'s Learning Windows · <a href="{src}" target="_blank" rel="noopener">Tap or click the poster to enlarge it</a></figcaption></figure>')

def art_nav(rel, current):
    """v0.3.2: canonical module sub-navigation (same structure as M.01), see build_m03_canonical."""
    import build_m03_canonical
    return build_m03_canonical.subnav(current)

def references_heading_h2(body):
    """v0.3.1: the approved references source titles itself with <h1>; render that single title as <h2 id="references">.
    Only the heading tag changes; the heading text and all other references markup stay byte-for-byte."""
    assert body.count("<h1>") == 1 and body.count("</h1>") == 1, "unexpected references heading markup"
    return body.replace("<h1>", '<h2 id="references">', 1).replace("</h1>", "</h2>", 1)

def body_of(name):
    t = (SRC/name).read_text(encoding="utf-8")
    styles, body = M1.split_source(t)
    return styles, body

def build_articles():
    prefix = "../../"
    s_styles, s_body = body_of("short.source.html.txt")
    l_styles, l_body = body_of("long.source.html.txt")
    r_styles, r_body = body_of("references.source.html.txt")
    def css_for(styles):
        return "\n".join(M1.scope_css(s) for s in styles)
    # short form
    rel = M03REL + SHORT; n = dict(B.BY["M.03.R1"])
    nav_top = (f'<nav class="m01-pubnav" aria-label="Article navigation"><p class="m01-part">Part A — Knowledge · Short form</p><p>'
               f'<a class="btn-link" href="{LONG}">Read the long-form article →</a> · <a href="{LONG}#references">Scientific and historical references</a> · <a href="./">M.03 — Learning and Adaptability</a></p></nav>')
    content = "\n".join([
        f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css_for(s_styles)}\n</style>',
        art_nav(rel, M03REL+SHORT),
        art_poster(prefix),
        nav_top,
        f'<div class="hv-publication" data-source="short.source.html.txt">{s_body}</div>',
        nav_top.replace('<nav class="m01-pubnav"', '<nav class="m01-pubnav m01-pubnav-bottom"'),
        B.DISCLAIMER_NOTE])
    html = B.page(rel, n, "Reopening the Brain's Learning Windows — Short Form | M.03 Learning and Adaptability | Human Vitality",
                  "Short form of Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience — Indigenous intellectual heritage, neuroplasticity, metaplasticity and research on reopening learning windows. By Javed Alam.",
                  content, ["HV.00","MENTAL","M.03","M.03.R1"], indexable=True, og_type="article")
    B.write(rel, M1.add_social(html, B.BASE + POSTER).replace('content="M.01 Memory poster by Javed Alam"', 'content="Poster — Reopening the Brain&apos;s Learning Windows"'))
    # long form + references
    rel = M03REL + LONG; n = dict(B.BY["M.03.R2"])
    nav_top = (f'<nav class="m01-pubnav" aria-label="Article navigation"><p class="m01-part">Part A — Knowledge · Long form</p><p>'
               f'<a href="{SHORT}">← Back to the short form</a> · <a href="#references">Scientific and historical references</a> · <a href="./">M.03 — Learning and Adaptability</a></p></nav>')
    nav_bottom = (f'<nav class="m01-pubnav m01-pubnav-bottom" aria-label="Article navigation"><p>'
                  f'<a href="{SHORT}">← Back to the short form</a> · <a href="#references">Scientific and historical references</a> · <a href="./">M.03 — Learning and Adaptability</a></p></nav>')
    content = "\n".join([
        f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css_for(l_styles)}\n{css_for(r_styles)}\n</style>',
        art_nav(rel, M03REL+LONG),
        art_poster(prefix),
        nav_top,
        f'<div class="hv-publication" data-source="long.source.html.txt">{l_body}</div>',
        '<section class="article-references" aria-labelledby="references">',
        f'<div class="hv-publication hv-references" data-source="references.source.html.txt" data-heading-normalized="h1-to-h2">{references_heading_h2(r_body)}</div>',
        '</section>',
        nav_bottom,
        B.DISCLAIMER_NOTE])
    html = B.page(rel, n, "Reopening the Brain's Learning Windows — Long Form and References | M.03 Learning and Adaptability | Human Vitality",
                  "Long form of Reopening the Brain's Learning Windows: Indigenous knowledge, critical periods, neuroplasticity and metaplasticity, set and setting, biological mechanisms, stroke rehabilitation and references. By Javed Alam.",
                  content, ["HV.00","MENTAL","M.03","M.03.R2"], indexable=True, og_type="article")
    B.write(rel, M1.add_social(html, B.BASE + POSTER).replace('content="M.01 Memory poster by Javed Alam"', 'content="Poster — Reopening the Brain&apos;s Learning Windows"'))

# ---------------- redirects ----------------
REDIRECTS = [
 ("mental/m-03-cognitive-processing-speed/", "Cognitive Processing Speed", [("mental/", "Mental Performance — ten functional objectives")],
  "The former module M.03 — Cognitive Processing Speed is not one of the ten functional objectives introduced in version 0.3.0."),
 ("mental/m-05-learning-and-neuroplasticity/", "Learning and Neuroplasticity", [("mental/m-03-learning-and-adaptability/", "M.03 — Learning and Adaptability")],
  "The former module M.05 — Learning and Neuroplasticity is now M.03 — Learning and Adaptability."),
 ("mental/m-06-emotional-and-psychological-well-being/", "Emotional and Psychological Well-being",
  [("mental/m-08-mood-and-psychological-well-being/", "M.08 — Mood and Psychological Well-being"), ("mental/m-06-stress-and-emotional-regulation/", "M.06 — Stress and Emotional Regulation")],
  "The former module M.06 — Emotional and Psychological Well-being is now covered by M.08 — Mood and Psychological Well-being and M.06 — Stress and Emotional Regulation."),
 ("mental/m-07-sensory-and-perceptual-performance/", "Sensory and Perceptual Performance", [("mental/m-09-sensory-motor-and-neurological-function/", "M.09 — Sensory, Motor and Neurological Function")],
  "The former module M.07 — Sensory and Perceptual Performance is now part of M.09 — Sensory, Motor and Neurological Function."),
 ("mental/m-08-cognitive-aging-and-neurological-decline/", "Cognitive Aging and Neurological Decline", [("mental/m-10-cognitive-longevity/", "M.10 — Cognitive Longevity")],
  "The former module M.08 — Cognitive Aging and Neurological Decline is now M.10 — Cognitive Longevity."),
]
def build_redirects():
    for rel, old, targets, why in REDIRECTS:
        r = B.depth_root(rel)
        dest = r + targets[0][0]
        canon = B.BASE + targets[0][0]
        links = "".join(f'<li><a href="{r}{t}">{E(l)}</a></li>' for t, l in targets)
        n = dict(B.BY["MENTAL"]); n = dict(n, canonical_url=canon, indexable=False, created_date="2026-12-21", last_updated_date="2026-12-21")
        body = (f'<h1>This page has moved</h1><p>{E(why)}</p><p>You are being redirected. If you are not redirected automatically, use this link:</p><ul>{links}</ul>'
                f'<p><a href="{r}mental/">Mental Performance overview</a></p>')
        html = B.page(rel, n, f"{old} — page moved | Human Vitality", f"The former Mental Performance page {old} has moved.", body, ["HV.00","MENTAL"], indexable=False, article=False)
        html = html.replace('<meta name="robots" content="noindex, follow">', '<meta name="robots" content="noindex, follow">\n<meta http-equiv="refresh" content="0; url=' + dest + '">')
        html = html.replace("</head>", f'<script>location.replace({dest!r});</script>\n</head>')
        B.write(rel, html)

def build_all():
    build_landing()
    for k in MENTAL_IDS[1:]:
        if k in ("M.02", "M.03", "M.04"):
            continue  # canonical module architecture (M.02: build_m02_canonical; M.03: build_m03_canonical; M.04: build_m04_canonical)
        build_section(B.BY[k])
    build_articles()
    import build_m02_canonical; build_m02_canonical.build_all()
    import build_m04_canonical; build_m04_canonical.build_all()
    import build_m03_canonical; build_m03_canonical.build_landing()
    import build_m03_partb; build_m03_partb.build_all()
    build_redirects()
