#!/usr/bin/env python3
"""Build the Human Vitality static site from data/nodes.json and data/relationships.json.

Zero dependencies (Python 3 standard library only). Regenerates:
  - branch pages, capability module pages, supporting knowledge pages
  - master index, sitemap.xml
Hand-authored pages (index.html, navigation/knowledge-map.html, navigation/search.html,
navigation/evidence-framework.html, research/index.html, applications/index.html) share the
same header/footer via the partial markers written by this script.

Usage:  python3 scripts/build.py
"""
import json, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT/"data/nodes.json").read_text())
RELS = json.loads((ROOT/"data/relationships.json").read_text())
BASE = DATA["base_url"]
SITE = "Human Vitality — Health, Healthy Aging and Human Performance"
AUTHOR = "Javed Alam"
NODES = DATA["nodes"]
BY = {n["id"]: n for n in NODES}
E = html.escape

def path_of(n):
    """Site-relative path ('' for home, 'mental/' ...)"""
    if n.get("external"): return None
    return n["canonical_url"][len(BASE):]

def depth_root(relpath):
    d = relpath.count("/")
    return "../"*d if d else "./"

def link(frm_rel, n):
    if n.get("external"): return n["canonical_url"]
    return depth_root(frm_rel) + path_of(n)

def branch_class(n):
    t = n["node_type"]
    if n["id"] == "MENTAL" or n.get("parent_node") == "MENTAL" or n["id"].startswith("M."): return "branch-mental"
    if n["id"] == "PHYSICAL" or n.get("parent_node") == "PHYSICAL" or n["id"].startswith("P."): return "branch-physical"
    if t in ("supporting_knowledge","supporting_collection"): return "branch-supporting"
    return "branch-neutral"

def branch_of_supporting(n):
    # follow parent chain
    p = n.get("parent_node")
    while p and p not in ("KNOWLEDGE",):
        p = BY[p].get("parent_node")
    return p

# ---------------- shared chrome ----------------
def header(rel, current_id):
    r = depth_root(rel)
    def cur(i): return ' aria-current="page"' if i == current_id else ""
    return f'''<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="site-title" href="{r}">Human Vitality<small>Health, Healthy Aging and Human Performance</small></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav">Menu</button>
    <nav class="primary-nav" id="primary-nav" aria-label="Primary">
      <ul>
        <li><a class="home-link" href="{r}"{cur("HV.00")}>Home</a></li>
        <li><a class="branch-mental-link" href="{r}mental/"{cur("MENTAL") if current_id=="MENTAL" else ""}>Mental Performance</a></li>
        <li><a class="branch-physical-link" href="{r}physical/"{cur("PHYSICAL") if current_id=="PHYSICAL" else ""}>Physical Performance</a></li>
        <li><a class="utility" href="{r}research/"{cur("RESEARCH")}>Research Articles &amp; Interactive Data</a></li>
        <li class="sep" aria-hidden="true"></li>
        <li><a class="utility" href="{r}navigation/"{cur("NAV.INDEX")}>Master Index</a></li>
        <li><a class="utility" href="{r}navigation/knowledge-map.html"{cur("NAV.MAP")}>Knowledge Map</a></li>
        <li><a class="utility" href="{r}navigation/search.html"{cur("NAV.SEARCH")}>Search</a></li>
        <li class="header-search"><form action="{r}navigation/search.html" method="get" role="search"><label class="visually-hidden" for="hq-{abs(hash(rel))%10000}">Search the knowledge space</label><input type="search" id="hq-{abs(hash(rel))%10000}" name="q" placeholder="Search…"> <button type="submit">Go</button></form></li>
      </ul>
    </nav>
  </div>
</header>'''

def footer(rel):
    r = depth_root(rel)
    return f'''<footer class="site-footer">
  <div class="footer-inner">
    <nav aria-label="Footer">
      <ul class="footer-nav">
        <li><a href="{r}">Home</a></li>
        <li><a href="{r}mental/">Mental Performance</a></li>
        <li><a href="{r}physical/">Physical Performance</a></li>
        <li><a href="{r}navigation/">Master Index</a></li>
        <li><a href="{r}navigation/knowledge-map.html">Knowledge Map</a></li>
        <li><a href="{r}navigation/search.html">Search</a></li>
        <li><a href="{r}knowledge/">Supporting Knowledge</a></li>
        <li><a href="{r}research/">Research Library</a></li>
        <li><a href="{r}applications/">Applications</a></li>
        <li><a href="{r}navigation/evidence-framework.html">Evidence Framework</a></li>
      </ul>
    </nav>
    <p class="disclaimer"><strong>Educational disclaimer:</strong> Human Vitality is an educational and research resource. It is not a substitute for individualized medical diagnosis, advice or treatment. Consult a qualified health professional about personal health decisions.</p>
    <p>© 2026 {AUTHOR}. Version 0.3.2 — Module architecture standardization. <a href="https://github.com/Jalam1001/human-vitality-healthspan">Source on GitHub</a></p>
  </div>
</footer>'''

def breadcrumbs(rel, trail):
    """trail: list of node ids from Home to current; last is current."""
    items = []
    for i, nid in enumerate(trail):
        n = BY[nid]
        label = "Home" if nid == "HV.00" else E(n["title"])
        if i == len(trail)-1:
            items.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            items.append(f'<li><a href="{link(rel,n)}">{label}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'

def trail_for(n):
    t = [n["id"]]
    p = n.get("parent_node")
    while p:
        t.append(p); p = BY[p].get("parent_node")
    return list(reversed(t))

def jsonld(rel, n, title, desc, trail, article=True):
    canon = n["canonical_url"]
    graph = []
    if n["id"] == "HV.00":
        graph.append({"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":SITE,
            "alternateName":"The Science and Practice of Human Vitality","description":desc,"inLanguage":"en",
            "author":{"@type":"Person","name":AUTHOR,"url":"https://jalam1001.github.io/bio/"},
            "potentialAction":{"@type":"SearchAction","target":BASE+"navigation/search.html?q={search_term_string}","query-input":"required name=search_term_string"}})
    graph.append({"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":("Home" if nid=="HV.00" else BY[nid]["title"]),"item":BY[nid]["canonical_url"]}
        for i,nid in enumerate(trail)]})
    if article:
        a = {"@type":"Article" if n["node_type"] in ("capability_module","supporting_knowledge","module_publication") else "WebPage",
             "@id":canon+"#webpage","url":canon,"name":title,"headline":n["title"],"description":desc,"inLanguage":"en",
             "author":{"@type":"Person","name":AUTHOR,"url":"https://jalam1001.github.io/bio/"},
             "publisher":{"@type":"Person","name":AUTHOR},
             "datePublished":n["created_date"],"dateModified":n["last_updated_date"],
             "isPartOf":{"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":SITE},
             "keywords":", ".join(n.get("keywords",[]))}
        if n.get("id") and n["node_type"] in ("capability_module","supporting_knowledge","module_publication"):
            a["identifier"] = n["id"]
        graph.append(a)
    return json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False, indent=1)

def page(rel, n, title, desc, body, trail, extra_js=(), indexable=None, article=True, toc=None, og_type="website"):
    r = depth_root(rel)
    indexable = n.get("indexable", False) if indexable is None else indexable
    robots = "index, follow" if indexable else "noindex, follow"
    canon = n["canonical_url"]
    js = "\n".join(f'<script src="{r}assets/js/{j}" defer></script>' for j in ("site.js",)+tuple(extra_js))
    layout_cls = "layout has-toc" if toc else "layout"
    toc_html = ""
    if toc:
        lis = "".join(f'<li><a href="#{sid}">{E(lbl)}</a></li>' for sid,lbl in toc)
        toc_html = f'<aside class="toc" aria-label="On this page"><details open><summary class="toc-title">On this page</summary><nav aria-label="Page sections"><ol>{lis}</ol></nav></details></aside>\n'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="{AUTHOR}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{E(SITE)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="dcterms.created" content="{n["created_date"]}">
<meta name="dcterms.modified" content="{n["last_updated_date"]}">
<meta name="theme-color" content="#24324a">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/css/style.css">
<script type="application/ld+json">
{jsonld(rel, n, title, desc, trail, article)}
</script>
{js}
</head>
<body class="{branch_class(n)}" data-root="{r}" data-base="{BASE}" data-node-id="{n["id"]}">
{header(rel, n["id"] if n["id"] in ("HV.00","MENTAL","PHYSICAL","NAV.INDEX","NAV.MAP","NAV.SEARCH","RESEARCH") else "")}
{breadcrumbs(rel, trail) if n["id"]!="HV.00" else ""}
<main id="main" tabindex="-1">
<div class="{layout_cls}">
{toc_html}<article class="content">
{body}
</article>
</div>
</main>
{footer(rel)}
</body>
</html>
'''

# ---------------- helpers ----------------
def badge(n):
    if n["publication_status"] == "under_development":
        return '<span class="badge badge-dev">Under development</span>'
    if n["publication_status"] == "initial_research_published":
        return '<span class="badge badge-live">Initial research published</span>'
    return '<span class="badge badge-live">Published</span>'

def fmt_date(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def meta_line(n):
    return (f'<p class="meta-line">By {AUTHOR} · Created <time datetime="{n["created_date"]}">{fmt_date(n["created_date"])}</time> · '
            f'Last updated <time datetime="{n["last_updated_date"]}">{fmt_date(n["last_updated_date"])}</time> · {badge(n)}</p>')

def card(rel, n, cls):
    dev = ' <span class="badge badge-dev">Under development</span>' if n["publication_status"]=="under_development" else ""
    return (f'<li class="card {cls}"><h3><a class="stretched" href="{link(rel,n)}"><span class="node-id">{n["id"]}</span>{E(n["title"])}</a></h3>'
            f'<p>{dev}</p></li>')

def related(n):
    """Return list of (other_node, rel) pairs for contextual links."""
    out = []
    for r in RELS["relationships"]:
        if r["type"] == "is_component_of": continue
        if r["source"] == n["id"]: other = r["target"]
        elif r["target"] == n["id"]: other = r["source"]
        else: continue
        out.append((BY[other], r))
    return out

def related_block(rel, n, heading="Related knowledge"):
    rel_pairs = related(n)
    groups = {"capability_module":[], "supporting_knowledge":[], "application":[]}
    for o,r in rel_pairs:
        groups.setdefault(o["node_type"], []).append(o)
    parts = []
    labels = [("capability_module","Capability modules"),("supporting_knowledge","Supporting knowledge nodes"),("application","Existing applications and resources")]
    for key,lbl in labels:
        items = groups.get(key) or []
        if not items: continue
        lis = []
        for o in items:
            ext = ' class="ext" rel="noopener"' if o.get("external") else ""
            lis.append(f'<li><a href="{link(rel,o)}"{ext}><span class="node-id">{o["id"]}</span>{E(o["title"])}</a></li>')
        parts.append(f'<h3>{lbl}</h3><ul class="related-list">{"".join(lis)}</ul>')
    if not parts:
        parts.append('<p class="under-development"><strong>Under development.</strong> Contextual links will be added as content is written.</p>')
    note = ('<p class="rel-note">Related links are contextual navigation between topics. In version 0.1.0 they do not assert a scientific or causal relationship; '
            'each relationship will be qualified by outcome-specific evidence as content is developed (see the '
            f'<a href="{depth_root(rel)}navigation/evidence-framework.html">evidence framework</a>).</p>')
    return f'<h2 id="related-knowledge">{heading}</h2>\n' + "\n".join(parts) + "\n" + note

# sequential reading order
SEQ = ["HV.00","MENTAL"] + [n["id"] for n in NODES if n["node_type"]=="capability_module" and n["parent_node"]=="MENTAL"] + \
      ["PHYSICAL"] + [n["id"] for n in NODES if n["node_type"]=="capability_module" and n["parent_node"]=="PHYSICAL"] + \
      ["KNOWLEDGE"] + [n["id"] for n in NODES if n["node_type"]=="supporting_knowledge"]

def seq_nav(rel, nid):
    if nid not in SEQ: return ""
    i = SEQ.index(nid)
    prev = BY[SEQ[i-1]] if i > 0 else None
    nxt = BY[SEQ[i+1]] if i < len(SEQ)-1 else BY["NAV.INDEX"]
    def a(n, cls, label, arrow):
        name = "Home" if n["id"]=="HV.00" else E(n["title"])
        idtag = f'<span class="node-id">{n["id"]}</span>' if n["id"] not in ("HV.00","NAV.INDEX") else ""
        relattr = ' rel="prev"' if cls=="prev" else ' rel="next"'
        txt = f'<span class="label">{arrow}</span>{idtag}{name}' if cls=="prev" else f'<span class="label">{arrow}</span>{idtag}{name}'
        return f'<a class="{cls}" href="{link(rel,n)}"{relattr}>{txt}</a>'
    p = a(prev,"prev","Previous","← Previous") if prev else '<span class="empty"></span>'
    x = a(nxt,"next","Next","Next →")
    return f'<nav class="seq-nav" aria-label="Sequential reading">{p}{x}</nav>'

DISCLAIMER_NOTE = '<p class="disclaimer">Educational resource only; not a substitute for individualized medical diagnosis or treatment.</p>'

SECTIONS = [
 ("understanding","1. Understanding the capability","Definition, importance and functional characteristics."),
 ("aging-and-deterioration","2. Aging and deterioration","Age-related changes, problems and contributing factors."),
 ("assessment-and-measurement","3. Assessment and measurement","Objective measurements, tests and functional baselines."),
 ("practical-improvement","4. Practical improvement","Actionable interventions and strategies, with safety considerations and contraindications."),
 ("biological-mechanisms","5. Biological mechanisms","Supporting physiological and biological explanations."),
 ("research-evidence","6. Research evidence","Scientific studies, evidence strength, uncertainties, limitations and safety."),
 ("resources-and-applications","7. Resources and applications","Research papers, articles, illustrations, videos, calculators, interactive applications and external resources."),
]
KSECTIONS = [
 ("overview","1. Overview","Definition and scope of this supporting topic."),
 ("biological-basis","2. Biological basis and systems context","Mechanisms and how this topic fits within the body as a complex dynamic system."),
 ("relevance-to-performance","3. Relevance to mental and physical performance","Which capabilities this topic relates to, and how."),
 ("practical-considerations","4. Practical considerations and safety","Practical considerations, safety and contraindications."),
 ("research-evidence","5. Research evidence","Scientific studies, evidence strength, uncertainties and limitations."),
 ("resources-and-applications","6. Resources and applications","Papers, articles, media, applications and external resources."),
]

def under_dev(scope):
    return (f'<div class="under-development"><strong>Under development.</strong> {scope} '
            'This section has not yet been populated with reviewed content. No scientific claims are made here.</div>')

written = []
CUSTOM_MODULES = {"M.01"} | {f"M.{i:02d}" for i in range(2, 11)}  # M.01: build_m01.py; M.02-M.10: build_mental.py (v0.3.0)
def write(rel, content):
    p = ROOT/rel
    if rel.endswith("/"): p = p/"index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)
    written.append(rel)

# ---------------- capability modules ----------------
def build_module(n):
    rel = path_of(n)
    r = depth_root(rel)
    mental = n["parent_node"] == "MENTAL"
    branch = BY[n["parent_node"]]
    title = f'{n["id"]} {n["title"]} — {"Mental" if mental else "Physical"} Performance | Human Vitality'
    desc = f'{n["title"]}: capability module {n["id"]} in the Human Vitality {"mental" if mental else "physical"} performance branch. Seven-section framework; content under development.'
    toc = [(sid,lbl) for sid,lbl,_ in SECTIONS] + [("related-knowledge","Related knowledge")]
    parts = [f'<p class="eyebrow">{E(branch["title"])} · Capability module</p>',
             f'<h1><span class="node-id">{n["id"]}</span>{E(n["title"])}</h1>',
             meta_line(n),
             f'<p class="lede">This is the permanent home of capability module <strong>{n["id"]} — {E(n["title"])}</strong>. '
             'It follows the standard seven-section capability template. Reviewed content will be added section by section.</p>',
             '<div class="notice"><strong>Evidence note:</strong> As content is added, claims will be classified by evidence tier '
             '(established, moderate, preliminary, mechanistic hypothesis, traditional practice, or unsupported/contradicted), assessed for specific outcomes, '
             'and distinguished as laboratory findings, biomarker changes or demonstrated improvements in human functional performance. '
             f'<a href="{r}navigation/evidence-framework.html">Read the evidence framework</a>.</div>']
    apps = [BY[a] for a in n.get("associated_media_and_applications",[]) if isinstance(a, str)]
    for sid,lbl,scope in SECTIONS:
        parts.append(f'<section aria-labelledby="{sid}"><h2 id="{sid}">{lbl}</h2>')
        parts.append(f'<p class="rel-note">Scope: {scope}</p>')
        if sid == "biological-mechanisms":
            sup = [o for o,rr in related(n) if o["node_type"]=="supporting_knowledge"]
            parts.append(under_dev("Biological explanations for this capability are"))
            if sup:
                lis = "".join(f'<li><a href="{link(rel,o)}"><span class="node-id">{o["id"]}</span>{E(o["title"])}</a></li>' for o in sup)
                parts.append(f'<p>Supporting knowledge maintained in canonical locations (contextual links):</p><ul class="related-list">{lis}</ul>')
        elif sid == "resources-and-applications":
            if apps:
                lis = "".join(f'<li><a class="ext" rel="noopener" href="{a["canonical_url"]}"><span class="node-id">{a["id"]}</span>{E(a["title"])}</a> — {E(a["description"])}</li>' for a in apps)
                parts.append('<p>Existing resources by the project owner, linked and reused:</p><ul>'+lis+'</ul>')
                parts.append('<div class="under-development"><strong>Under development.</strong> Additional papers, articles, media and applications will be added.</div>')
            else:
                parts.append(under_dev("Resources and applications for this capability are"))
            parts.append(f'<p><a href="{r}applications/">Browse all applications and resources</a> · <a href="{r}research/">Research library</a></p>')
        else:
            parts.append(under_dev(f"{lbl.split('. ',1)[1]} content"))
        parts.append('</section>')
    parts.append(related_block(rel, n))
    parts.append(DISCLAIMER_NOTE)
    parts.append(seq_nav(rel, n["id"]))
    write(rel, page(rel, n, title, desc, "\n".join(parts), trail_for(n), toc=toc, og_type="article"))

# ---------------- supporting knowledge ----------------
def build_knowledge(n):
    rel = path_of(n); r = depth_root(rel)
    title = f'{n["id"]} {n["title"]} — Supporting Knowledge | Human Vitality'
    desc = f'{n["title"]}: shared supporting knowledge node {n["id"]} in Human Vitality, linked from relevant mental and physical performance modules. Content under development.'
    toc = [(sid,lbl) for sid,lbl,_ in KSECTIONS] + [("related-knowledge","Related modules and knowledge")]
    parent = BY[n["parent_node"]]
    parts = ['<p class="eyebrow">Shared Supporting Knowledge · Knowledge node</p>',
             f'<h1><span class="node-id">{n["id"]}</span>{E(n["title"])}</h1>',
             meta_line(n),
             f'<p class="lede">This is the single canonical location for <strong>{E(n["title"])}</strong>. Performance modules link here rather than duplicating this topic.</p>']
    if parent["node_type"] == "supporting_knowledge":
        parts.append(f'<p class="meta-line">Grouped under <a href="{link(rel,parent)}"><span class="node-id">{parent["id"]}</span>{E(parent["title"])}</a> (structural grouping).</p>')
    children = [c for c in NODES if c.get("parent_node")==n["id"] and c["node_type"]=="supporting_knowledge"]
    if children:
        parts.append('<p class="meta-line">Includes: ' + ", ".join(f'<a href="{link(rel,c)}"><span class="node-id">{c["id"]}</span>{E(c["title"])}</a>' for c in children) + '</p>')
    parts.append('<div class="notice"><strong>Evidence note:</strong> Relationships between this topic and performance outcomes will be qualified by outcome-specific evidence. '
             f'<a href="{r}navigation/evidence-framework.html">Read the evidence framework</a>.</div>')
    apps = [BY[a] for a in n.get("associated_media_and_applications",[]) if isinstance(a, str)]
    for sid,lbl,scope in KSECTIONS:
        parts.append(f'<section aria-labelledby="{sid}"><h2 id="{sid}">{lbl}</h2><p class="rel-note">Scope: {scope}</p>')
        if sid == "relevance-to-performance":
            mods = [o for o,rr in related(n) if o["node_type"]=="capability_module"]
            parts.append(under_dev("Analysis of relevance to specific capabilities is"))
            if mods:
                lis = "".join(f'<li><a href="{link(rel,o)}"><span class="node-id">{o["id"]}</span>{E(o["title"])}</a></li>' for o in mods)
                parts.append('<p>Capability modules contextually linked to this topic:</p><ul class="related-list">'+lis+'</ul>')
        elif sid == "resources-and-applications" and apps:
            lis = "".join(f'<li><a class="ext" rel="noopener" href="{a["canonical_url"]}"><span class="node-id">{a["id"]}</span>{E(a["title"])}</a> — {E(a["description"])}</li>' for a in apps)
            parts.append('<p>Existing resources by the project owner, linked and reused:</p><ul>'+lis+'</ul>')
            parts.append('<div class="under-development"><strong>Under development.</strong> Additional papers, articles, media and applications will be added.</div>')
        else:
            parts.append(under_dev(f"{lbl.split('. ',1)[1]} content"))
        parts.append('</section>')
    parts.append(related_block(rel, n, "Related modules and knowledge"))
    parts.append(DISCLAIMER_NOTE)
    parts.append(seq_nav(rel, n["id"]))
    write(rel, page(rel, n, title, desc, "\n".join(parts), trail_for(n), toc=toc, og_type="article"))

# ---------------- branch pages ----------------
def build_branch(nid):
    n = BY[nid]; rel = path_of(n); r = depth_root(rel)
    mental = nid == "MENTAL"
    mods = [m for m in NODES if m["node_type"]=="capability_module" and m["parent_node"]==nid]
    other = BY["PHYSICAL" if mental else "MENTAL"]
    if mental:
        title = "Mental Performance — Memory, Attention, Cognition and Cognitive Aging | Human Vitality"
        desc = "Mental Performance branch of Human Vitality: eight capability modules from memory and attention to learning, emotional well-being and cognitive aging."
        intro = ("<p class=\"lede\">Mental performance covers the cognitive, emotional, sensory and perceptual capabilities that allow us to learn, decide, remember, "
                 "communicate and engage with life. This branch organizes those capabilities into modules so that each can be understood, assessed, preserved and improved.</p>"
                 "<p>Each module uses the same seven-section structure: understanding the capability; aging and deterioration; assessment and measurement; practical improvement; "
                 "biological mechanisms; research evidence; and resources and applications. Modules link to shared supporting knowledge nodes, which are maintained once in a canonical location.</p>")
    else:
        title = "Physical Performance — Strength, Power, Endurance, Mobility and Independence | Human Vitality"
        desc = "Physical Performance branch of Human Vitality: nine capability modules covering strength, power, body composition, endurance, mobility, balance, metabolism, recovery and functional independence."
        intro = ("<p class=\"lede\">Physical performance covers the muscular, skeletal, cardiorespiratory, metabolic and neuromotor capabilities that allow us to move, work, "
                 "adapt and remain functionally independent. This branch organizes those capabilities into modules so that each can be understood, assessed, preserved and improved.</p>"
                 "<p>Each module uses the same seven-section structure: understanding the capability; aging and deterioration; assessment and measurement; practical improvement; "
                 "biological mechanisms; research evidence; and resources and applications. Modules link to shared supporting knowledge nodes, which are maintained once in a canonical location.</p>")
    cls = "mental" if mental else "physical"
    toc = [("modules","Capability modules"),("how-organized","How this branch is organized"),("supporting","Supporting knowledge")]
    parts = ['<p class="eyebrow">Primary subject branch</p>', f'<h1>{E(n["title"])}</h1>', meta_line(n), intro,
             f'<section aria-labelledby="modules"><h2 id="modules">Capability modules</h2><ul class="card-grid">{"".join(card(rel,m,cls) for m in mods)}</ul>'
             '<p class="rel-note">All modules in version 0.1.0 are structural scaffolds marked <em>Under development</em>.</p></section>',
             '<section aria-labelledby="how-organized"><h2 id="how-organized">How this branch is organized</h2>'
             '<p>Organize around human objectives, explain through biology, recommend through scientific evidence and evaluate through measurable performance. '
             'Modules are reached from this page, from the <a href="'+r+'navigation/">Master Index</a>, the <a href="'+r+'navigation/knowledge-map.html">Knowledge Map</a>, '
             'search, or the Previous/Next controls for sequential reading.</p>'
             f'<p>See also the complementary branch: <a href="{link(rel,other)}">{E(other["title"])}</a>.</p></section>',
             '<section aria-labelledby="supporting"><h2 id="supporting">Supporting knowledge</h2>'
             f'<p>Biological, environmental and practice topics that support these capabilities are maintained in the <a href="{r}knowledge/">Shared Supporting Knowledge</a> collection and linked contextually from each module.</p></section>',
             seq_nav(rel, nid)]
    write(rel, page(rel, n, title, desc, "\n".join(parts), trail_for(n), toc=toc))

def build_knowledge_index():
    n = BY["KNOWLEDGE"]; rel = path_of(n); r = depth_root(rel)
    ks = [k for k in NODES if k["node_type"]=="supporting_knowledge"]
    title = "Shared Supporting Knowledge — Biology, Environment and Health Practices | Human Vitality"
    desc = "Supporting knowledge infrastructure of Human Vitality: 16 canonical nodes from mitochondrial biology and complex systems to sleep, nutrition, light and traditional practices."
    parts = ['<p class="eyebrow">Supporting infrastructure</p>', '<h1>Shared Supporting Knowledge</h1>', meta_line(n),
      '<p class="lede">Supporting knowledge nodes hold biological foundations, environmental influences and health practices that are relevant to many mental and physical capabilities. '
      'Each topic is maintained in one canonical location and linked from every relevant performance module, avoiding duplication. This collection supports the two primary branches; it is not itself a primary subject branch.</p>',
      '<h2 id="nodes">Knowledge nodes</h2><ul class="card-grid three">' + "".join(card(rel,k,"supporting") for k in ks) + '</ul>',
      '<h2 id="principles">Principles</h2><ul><li>One canonical page per supporting topic.</li><li>Contextual links from relevant capability modules, and backlinks from each node to those modules.</li>'
      '<li>Relationships qualified by outcome-specific evidence as content is developed.</li><li>New nodes can be added without changing existing identifiers or URLs.</li></ul>',
      seq_nav(rel, "KNOWLEDGE")]
    write(rel, page(rel, n, title, desc, "\n".join(parts), trail_for(n), toc=[("nodes","Knowledge nodes"),("principles","Principles")]))

# ---------------- master index ----------------
def with_publications(mods):
    out = []
    for m in mods:
        out.append(m)
        out += [p for p in NODES if p["node_type"]=="module_publication" and p.get("parent_node")==m["id"]]
    return out

def build_master_index():
    n = BY["NAV.INDEX"]; rel = path_of(n); r = depth_root(rel)
    title = "Master Index — All Knowledge Nodes | Human Vitality"
    desc = "Complete master index of the Human Vitality knowledge system: both primary branches, all 19 capability modules, 16 supporting knowledge nodes, research, applications and navigation pages."
    def li(x):
        dev = ' <span class="badge badge-dev">Under development</span>' if x["publication_status"]=="under_development" else ""
        ext = ' class="ext" rel="noopener"' if x.get("external") else ""
        return f'<li><a href="{link(rel,x)}"{ext}><span class="node-id">{x["id"]}</span>{E(x["title"])}</a>{dev}</li>'
    groups = [
      ("entry","Entry", [BY["HV.00"]]),
      ("mental","Mental Performance (primary branch)", [BY["MENTAL"]]+with_publications([x for x in NODES if x["node_type"]=="capability_module" and x["parent_node"]=="MENTAL"])),
      ("physical","Physical Performance (primary branch)", [BY["PHYSICAL"]]+with_publications([x for x in NODES if x["node_type"]=="capability_module" and x["parent_node"]=="PHYSICAL"])),
      ("supporting","Shared Supporting Knowledge", [BY["KNOWLEDGE"]]+[x for x in NODES if x["node_type"]=="supporting_knowledge"]),
      ("research","Research and Applications", [BY["RESEARCH"],BY["APPLICATIONS"]]+[x for x in NODES if x["node_type"]=="application"]),
      ("navigation","Navigation and reference", [BY["NAV.MAP"],BY["NAV.SEARCH"],BY["NAV.EVIDENCE"]]),
    ]
    parts = ['<p class="eyebrow">Navigation</p>','<h1>Master Index</h1>', meta_line(n),
             '<p class="lede">Direct access to every published and scaffolded node in the knowledge system. Nodes marked <em>Under development</em> are structural scaffolds awaiting reviewed content.</p>']
    for gid,label,items in groups:
        parts.append(f'<section class="index-group" aria-labelledby="idx-{gid}"><h2 id="idx-{gid}">{label}</h2><ul class="index-list">{"".join(li(x) for x in items)}</ul></section>')
    write(rel, page(rel, n, title, desc, "\n".join(parts), ["HV.00","NAV.INDEX"], toc=[(f"idx-{g}",l) for g,l,_ in groups]))

# ---------------- sitemap ----------------
def build_sitemap():
    urls = [n for n in NODES if n.get("indexable") and not n.get("external")]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for n in urls:
        lines.append(f'  <url><loc>{n["canonical_url"]}</loc><lastmod>{n["last_updated_date"]}</lastmod></url>')
    lines.append('  <url><loc>' + BASE + 'research/diabetes-across-the-world/</loc><lastmod>2026-12-25</lastmod></url>')
    lines.append('</urlset>')
    (ROOT/"sitemap.xml").write_text("\n".join(lines)+"\n")

# Pages that must stay byte-identical across rebuilds: the Physical Performance branch (not restructured in v0.3.0)
# and the published M.01 Memory chapter (preserved intact).
PRESERVED_PAGES = [f"mental/m-01-memory/{f}" for f in ("index.html","theory-abstract.html","theory.html","action-abstract.html","action.html")]

def _git_head(path):
    import subprocess
    try:
        return subprocess.run(["git","show",f"HEAD:{path}"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
    except Exception:
        return None

def preserve_header_ids():
    """The header search label id uses hash(), which is salted per process; keep the committed id so rebuilds are deterministic."""
    import re
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("templates/"): continue
        old = _git_head(rel)
        if not old: continue
        m_old = re.search(r'for="(hq-\d+)"', old); m_new = re.search(r'for="(hq-\d+)"', p.read_text())
        if m_old and m_new and m_old.group(1) != m_new.group(1):
            p.write_text(p.read_text().replace(m_new.group(1), m_old.group(1)))

def restore_preserved_pages():
    import subprocess
    files = subprocess.run(["git","ls-files","physical/"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    files += PRESERVED_PAGES
    for f in files:
        old = _git_head(f)
        if old is not None and (ROOT/f).read_text(encoding="utf-8") != old:
            (ROOT/f).write_text(old, encoding="utf-8")

def main():
    build_branch("PHYSICAL"); build_knowledge_index()  # MENTAL landing is generated by build_mental.py (v0.3.0)
    for n in NODES:
        if n["node_type"]=="capability_module":
            if n["id"] in CUSTOM_MODULES: continue  # published modules generated from content/ sources
            build_module(n)
        elif n["node_type"]=="supporting_knowledge": build_knowledge(n)
    import build_m01; build_m01.build_all()
    import build_mental; build_mental.build_all()
    preserve_header_ids()
    build_master_index(); build_sitemap()
    print(f"built {len(written)} pages + sitemap.xml")

if __name__ == "__main__":
    main()
