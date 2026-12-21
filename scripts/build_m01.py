#!/usr/bin/env python3
"""Generate the five M.01 Memory pages (landing + 4 publications) from the approved source files
stored verbatim in content/m-01/. Called by build.py so rebuilds never clobber M.01.

Only technical integration is applied: the site shell, breadcrumbs, an M.01 cross-navigation bar,
the posters, cross-links and scoped copies of the supplied <style> rules. The supplied body
markup (intellectual content, diagrams, references, scripts) is embedded byte-for-byte.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B

SRC = B.ROOT/"content/m-01"
REL = "mental/m-01-memory/"
E = B.E
POSTERS = {
 "A": ("understanding-memory.png", 1230, 1278, "Poster 1 — Understanding Memory: visual abstract of Part A, Knowledge."),
 "B": ("improving-memory.png", 1217, 1292, "Poster 2 — Preserving and Improving Memory: visual abstract of Part B, Action."),
}
PUBS = [  # file, node id, part, source
 ("theory-abstract.html","M.01.A1","A","theory-abstract.source.html.txt"),
 ("theory.html","M.01.A2","A","theory.source.html.txt"),
 ("action-abstract.html","M.01.B1","B","action-abstract.source.html.txt"),
 ("action.html","M.01.B2","B","action.source.html.txt"),
]
TITLES = {
 "index.html": "M.01 Memory — Mental Performance | Human Vitality",
 "theory-abstract.html": "Understanding Memory — Abstract | M.01 Memory | Human Vitality",
 "theory.html": "Understanding Memory — Detailed Theory | M.01 Memory | Human Vitality",
 "action-abstract.html": "Assessing, Preserving and Improving Memory — Abstract | M.01 Memory | Human Vitality",
 "action.html": "Assessing, Preserving and Improving Memory — Detailed Action Guide | M.01 Memory | Human Vitality",
}
DESCS = {
 "index.html": "M.01 Memory: Part A — Knowledge (Understanding Memory) and Part B — Action (Assessing, Preserving and Improving Memory), each with a poster, an abstract and a detailed article. By Javed Alam.",
 "theory-abstract.html": "Abstract of Understanding Memory (M.01 Memory, Part A — Knowledge): memory processes, biological foundations and memory across the healthspan. By Javed Alam.",
 "theory.html": "Detailed theory of Understanding Memory (M.01 Memory, Part A — Knowledge): forms of memory, neuroanatomy, neuroplasticity, bioenergetics, sleep, aging and scientific references. By Javed Alam.",
 "action-abstract.html": "Abstract of Assessing, Preserving and Improving Memory (M.01 Memory, Part B — Action): assessment, biological and cognitive interventions and progress monitoring. By Javed Alam.",
 "action.html": "Detailed action guide for Assessing, Preserving and Improving Memory (M.01 Memory, Part B — Action): assessment, baseline, memory performance calculator, interventions, applications and action checklist. By Javed Alam.",
}

def split_source(text):
    styles = re.findall(r"<style[^>]*>([\s\S]*?)</style>", text[:text.find("</head>")+7])
    m = re.search(r"<body[^>]*>", text)
    body = text[m.end(): text.rfind("</body>")]
    return styles, body

def _split_top(css):
    rules, depth, start, head = [], 0, 0, None
    for i, ch in enumerate(css):
        if ch == "{":
            if depth == 0: head = css[start:i].strip()
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                rules.append((head, css[css.index("{", start)+1:i])); start = i+1
    return rules

def scope_css(css, scope=".hv-publication"):
    out = []
    for head, body in _split_top(css):
        if head.startswith("@"):
            out.append(f"{head}{{{scope_css(body, scope)}}}")
        else:
            sels = []
            for s in head.split(","):
                s = s.strip()
                sels.append(scope if s in ("body", "html", ":root") else f"{scope} {s}")
            out.append(",".join(sels) + "{" + body.strip() + "}")
    return "\n".join(out)

def poster_html(part, prefix="../../"):
    fn, w, h, alt = POSTERS[part]
    src = f"{prefix}media/images/memory/{fn}"
    label = "Poster 1 — Understanding Memory" if part == "A" else "Poster 2 — Preserving and Improving Memory"
    return (f'<figure class="hv-poster"><a href="{src}" target="_blank" rel="noopener" aria-label="Open {E(label)} full size in a new tab">'
            f'<img src="{src}" width="{w}" height="{h}" alt="{E(alt)}" decoding="async"></a>'
            f'<figcaption>{E(label)} · <a href="{src}" target="_blank" rel="noopener">Tap or click the poster to enlarge it</a></figcaption></figure>')

def crossnav(current):
    items = [("index.html","M.01 Memory overview"),("theory-abstract.html","Part A · Abstract"),("theory.html","Part A · Detailed Theory"),
             ("action-abstract.html","Part B · Abstract"),("action.html","Part B · Detailed Action Guide"),
             ("#educational-video" if current=="index.html" else "./#educational-video","Educational video")]
    lis = "".join(f'<li><a href="{f}"{" aria-current=\"page\"" if f==current else ""}>{E(l)}</a></li>' for f,l in items)
    return f'<nav class="m01-nav" aria-label="M.01 Memory publications"><ul>{lis}</ul></nav>'

def add_social(html, img):
    html = html.replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">')
    html = html.replace('<meta name="twitter:title"', f'<meta property="og:image" content="{img}">\n<meta property="og:image:alt" content="M.01 Memory poster by Javed Alam">\n<meta name="twitter:image" content="{img}">\n<meta name="twitter:title"', 1)
    return html

def build_publication(fname, nid, part, srcname):
    rel = REL + fname
    n = dict(B.BY[nid]); n["last_updated_date"] = B.BY["M.01"]["last_updated_date"]
    text = (SRC/srcname).read_text(encoding="utf-8")
    styles, body = split_source(text)
    css = "\n".join(scope_css(s) for s in styles)
    trail = ["HV.00","MENTAL","M.01",nid]
    other = "B" if part == "A" else "A"
    if part == "A":
        detail, abstract = "theory.html", "theory-abstract.html"
        cross = '<a class="btn-link" href="action-abstract.html">Go to Part B — Action: Abstract</a> · <a href="action.html">Detailed Action Guide</a>'
    else:
        detail, abstract = "action.html", "action-abstract.html"
        cross = '<a class="btn-link" href="theory-abstract.html">Go to Part A — Knowledge: Abstract</a> · <a href="theory.html">Detailed Theory</a>'
    partname = "Part A — Knowledge" if part == "A" else "Part B — Action"
    links = [f'<a href="{abstract}">Abstract</a>' if fname != abstract else '<span aria-current="page">Abstract</span>',
             f'<a class="btn-link" href="{detail}">Read the detailed {"theory" if part=="A" else "action guide"} →</a>' if fname != detail else '<span aria-current="page">Detailed article</span>',
             cross, '<a href="./">M.01 Memory overview</a>']
    pubnav = f'<nav class="m01-pubnav" aria-label="{E(partname)} navigation"><p class="m01-part">{E(partname)}</p><p>' + " · ".join(links) + "</p></nav>"
    content = "\n".join([
        f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css}\n</style>',
        crossnav(fname),
        poster_html(part),
        pubnav,
        f'<div class="hv-publication" data-source="{E(srcname)}">{body}</div>',
        pubnav.replace('<nav class="m01-pubnav"', '<nav class="m01-pubnav m01-pubnav-bottom"'),
        B.DISCLAIMER_NOTE,
    ])
    html = B.page(rel, n, TITLES[fname], DESCS[fname], content, trail, indexable=True, og_type="article")
    html = add_social(html, n["og_image"])
    B.write(rel, html)

def build_landing():
    rel = REL
    n = B.BY["M.01"]
    r = B.depth_root(rel)
    def rl(i):
        o = B.BY[i]; return f'<li><a href="{B.link(rel,o)}"><span class="node-id">{i}</span>{E(o["title"])}</a></li>'
    supporting = ["K.01","K.02","K.03","K.05","K.08","K.09","K.15"]
    modules = None  # v0.3.0: keep the originally published related-module links (their old URLs now redirect)
    parts = [
      '<p class="eyebrow">Mental Performance · Capability module</p>',
      '<h1><span class="node-id">M.01</span>Memory</h1>',
      B.meta_line(n),
      crossnav("index.html"),
      '<p class="lede">M.01 — Memory is organized in two complementary parts. <strong>Part A — Knowledge</strong> presents the scientific understanding of memory; '
      '<strong>Part B — Action</strong> presents assessment, practical interventions and applications. Each part offers three levels of depth: a visual poster, a concise abstract and a detailed article. '
      'You may enter at any level.</p>',
      '<div class="m01-parts">',
      '<section class="m01-part-card part-a" aria-labelledby="part-a"><h2 id="part-a">Part A — Knowledge: Understanding Memory</h2>'
      + poster_html("A") +
      '<ul class="m01-links"><li><a class="btn-link" href="theory-abstract.html">Abstract — Understanding Memory</a></li>'
      '<li><a class="btn-link" href="theory.html">Detailed Theory — Understanding Memory</a></li></ul></section>',
      '<section class="m01-part-card part-b" aria-labelledby="part-b"><h2 id="part-b">Part B — Action: Assessing, Preserving and Improving Memory</h2>'
      + poster_html("B") +
      '<ul class="m01-links"><li><a class="btn-link" href="action-abstract.html">Abstract — Assessing, Preserving and Improving Memory</a></li>'
      '<li><a class="btn-link" href="action.html">Detailed Action Guide — Assessing, Preserving and Improving Memory</a></li></ul></section>',
      '</div>',
      '<section class="m01-video" id="educational-video" aria-labelledby="video"><h2 id="video">Educational Video — Integrating Knowledge and Action</h2>'
      '<p>This educational video integrates both branches of M.01 — Memory: the scientific understanding of memory (Part A — Knowledge) and its practical assessment, preservation and improvement (Part B — Action).</p>'
      '<div class="video-embed" data-video-status="published">'
      '<iframe src="https://www.youtube-nocookie.com/embed/h8t27PH4uwI" title="Human Memory — Understanding, Preserving and Improving Memory (Educational Video)" '
      'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen loading="lazy"></iframe></div>'
      '<p class="video-meta"><a class="ext" href="https://youtu.be/h8t27PH4uwI" target="_blank" rel="noopener noreferrer">Watch on YouTube (opens in a new tab)</a> · Audiovisual production: MuseBot.</p></section>',
      '<section aria-labelledby="apps"><h2 id="apps">Memory applications</h2><ul class="related-list">'
      '<li><a class="ext" rel="noopener" href="https://jalam1001.github.io/memory-in-old-age/"><span class="node-id">A.01</span>Memory in Old Age</a> — existing interactive memory website by Javed Alam (independent project).</li></ul></section>',
      '<section aria-labelledby="related-knowledge"><h2 id="related-knowledge">Related knowledge</h2>'
      '<h3>Supporting knowledge nodes</h3><ul class="related-list">' + "".join(rl(i) for i in supporting) + '</ul>'
      '<h3>Related capability modules</h3><ul class="related-list"><li><a href="../m-05-learning-and-neuroplasticity/"><span class="node-id">M.05</span>Learning and Neuroplasticity</a></li><li><a href="../m-08-cognitive-aging-and-neurological-decline/"><span class="node-id">M.08</span>Cognitive Aging and Neurological Decline</a></li></ul>'
      f'<p><a href="{r}navigation/knowledge-map.html">See M.01 on the Knowledge Map</a></p></section>',
      B.DISCLAIMER_NOTE,
      B.seq_nav(rel, "M.01"),
    ]
    html = B.page(rel, n, TITLES["index.html"], DESCS["index.html"], "\n".join(parts), ["HV.00","MENTAL","M.01"], indexable=True, og_type="article")
    html = add_social(html, B.BASE + "media/images/memory/understanding-memory.png")
    B.write(rel, html)

def build_all():
    build_landing()
    for fname, nid, part, src in PUBS:
        build_publication(fname, nid, part, src)

if __name__ == "__main__":
    build_all()
