#!/usr/bin/env python3
"""M.02 Attention and Concentration in the canonical module architecture (M.01 Memory pattern),
rendered through scripts/canonical_module.py from templates/canonical-module-template.html.

Landing page: mental/m-02-attention-and-concentration/
Part A — Knowledge publications, generated from the approved sources stored verbatim in content/m-02/:
  knowledge-short.html            short form  (knowledge-short.source.html.txt)
  knowledge.html                  long form   (knowledge-long.source.html.txt)
  m02-knowledge-references.html   references  (knowledge-references.source.html.txt)
The references are published as their own page: the approved short and long forms link to "m02-knowledge-references.html",
so keeping that filename preserves the supplied links verbatim.
Part B — Action, the educational video and interactive applications are clearly labelled placeholders.
No intellectual content is generated here.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import build_mental as M
import build_m01 as M1
import canonical_module as C

E = B.E
REL = "mental/m-02-attention-and-concentration/"
SRC = B.ROOT/"content/m-02"
K_SHORT, K_LONG, K_REFS = "knowledge-short.html", "knowledge.html", "m02-knowledge-references.html"
POSTER = "media/images/attention/understanding-attention.png"
PW, PH = 1536, 1024
POSTER_LABEL = "Poster — M.02 Attention and Concentration — Part A: Knowledge – The Science and Deeper Understanding"
POSTER_ALT = ("Poster — M.02 Attention and Concentration — Part A: Knowledge – The Science and Deeper Understanding. "
              "Attention networks (parietal, prefrontal, thalamus, anterior cingulate), definition of attention, Idries Shah's complementary perspective, "
              "types of attention, key neurochemistry, influences on attention (sleep, exercise, nutrition, stress, digital use, environment), "
              "aging and neuroplasticity, and key takeaways.")
MOD = {"id": "M.02", "title": "Attention and Concentration", "rel": REL}

def subnav(current):
    landing = current == "index.html"
    key = current if current in (K_SHORT, K_LONG, K_REFS) else "index.html"
    pre = "" if landing else "./"
    items = [(pre + "index.html" if landing else "./", "M.02 Attention and Concentration overview", "index.html"),
             (K_SHORT, "Part A · Short form", K_SHORT),
             (K_LONG, "Part A · Long form", K_LONG),
             (K_REFS, "Part A · References", K_REFS),
             (pre + "#part-b", "Part B · Action (under development)", "part-b"),
             (pre + "#educational-video", "Educational video", "video")]
    return C.subnav(MOD, items, key)

def poster():
    return C.poster("../../" + POSTER, PW, PH, POSTER_LABEL, POSTER_ALT)

def social(html):
    return M1.add_social(html, B.BASE + POSTER).replace('content="M.01 Memory poster by Javed Alam"', f'content="{E(POSTER_LABEL)}"')

def build_landing():
    n = dict(B.BY["M.02"]); rel = REL; r = B.depth_root(rel)
    card_a = C.part_card("a", "Part A — Knowledge: The Science of Attention and Concentration", poster(), [
        (K_SHORT, "Short Form — The Science of Attention and Concentration", None),
        (K_LONG, "Long Form — The Science of Attention and Concentration", None),
        (K_REFS, "Scientific References", None)])
    card_b = C.part_card("b", "Part B — Action: Attention and Concentration in Practice", C.poster_placeholder("Part B — Action"), [
        (None, "Poster — Part B", "Awaiting approved poster."),
        (None, "Short Form — Part B", "Awaiting approved content."),
        (None, "Long Form — Part B", "Awaiting approved content."),
        (None, "Scientific References — Part B", "Awaiting approved references.")])
    card_b = card_b.replace('</h2>', '</h2><p class="under-development"><strong>Under development.</strong> Part B — Action is awaiting approved content. No action plan is published here yet.</p>', 1)
    video = C.video_placeholder('<p>The educational video will integrate both branches of M.02 — Attention and Concentration: '
                                'the scientific understanding of attention and concentration (Part A — Knowledge) and its practical assessment and improvement (Part B — Action).</p>')
    apps = C.apps_placeholder("Attention and concentration applications")
    def rl(i):
        o = B.BY[i]; ext = ' class="ext" rel="noopener"' if o.get("external") else ""
        return f'<li><a href="{B.link(rel,o)}"{ext}><span class="node-id">{i}</span>{E(o["title"])}</a></li>'
    related = ('<section aria-labelledby="related-knowledge"><h2 id="related-knowledge">Related knowledge</h2>'
               '<h3>Supporting knowledge nodes</h3><ul class="related-list">' + "".join(rl(i) for i in ["K.15", "K.14", "K.10"]) + '</ul>'
               '<h3>Related capability modules</h3><ul class="related-list">' + "".join(rl(i) for i in ["M.04"]) + '</ul>'
               '<h3>Related applications</h3><ul class="related-list">' + rl("A.02") + '</ul>'
               f'<p><a href="{r}navigation/knowledge-map.html">See M.02 on the Knowledge Map</a></p></section>')
    lede = ('<p class="lede">M.02 — Attention and Concentration is organized in two complementary parts. '
            '<strong>Part A — Knowledge</strong> presents the scientific understanding of attention and concentration; '
            '<strong>Part B — Action</strong> will present assessment, practical interventions and applications. Each part provides a visual poster, a short form, a long form and scientific references. '
            'You may enter at any level.</p>'
            '<p class="lede">' + E(M.OBJECTIVES["M.02"]) + '</p>')
    body = C.landing(MOD, M.meta_line(n), subnav("index.html"), lede, card_a, card_b, video, apps, related, "Mental Performance · Capability module")
    title = "M.02 Attention and Concentration — Mental Performance | Human Vitality"
    desc = ("M.02 Attention and Concentration, in the canonical Part A — Knowledge / Part B — Action module architecture: "
            "The Science of Attention and Concentration (poster, short form, long form and references) in Part A; Part B awaiting approved content.")
    html = B.page(rel, n, title, desc, body, ["HV.00", "MENTAL", "M.02"], indexable=True, og_type="article")
    B.write(rel, social(html))

def pubnav(kind, bottom=False):
    cls = "m01-pubnav m01-pubnav-bottom" if bottom else "m01-pubnav"
    cur = '<span aria-current="page">{}</span>'
    if kind == "short":
        label = "Part A — Knowledge · Short form"
        links = [cur.format("Short form"), f'<a class="btn-link" href="{K_LONG}">Read the long-form article →</a>',
                 f'<a href="{K_REFS}">Scientific references</a>', '<a href="./">M.02 — Attention and Concentration</a>']
    elif kind == "long":
        label = "Part A — Knowledge · Long form"
        links = [f'<a href="{K_SHORT}">← Back to the short form</a>', cur.format("Long form"), f'<a href="{K_REFS}">Scientific references</a>',
                 '<a href="./">M.02 — Attention and Concentration</a>']
    else:
        label = "Part A — Knowledge · Scientific references"
        links = [f'<a href="{K_SHORT}">Short form</a>', f'<a href="{K_LONG}">Long form</a>', cur.format("Scientific references"),
                 '<a href="./">M.02 — Attention and Concentration</a>']
    head = "" if bottom else f'<p class="m01-part">{label}</p>'
    return f'<nav class="{cls}" aria-label="{label} navigation">{head}<p>' + " · ".join(links) + "</p></nav>"

PAGES = [
    ("short", K_SHORT, "knowledge-short.source.html.txt", "M.02.A1",
     "The Science of Attention and Concentration — Short Form | M.02 Attention and Concentration, Part A — Knowledge | Human Vitality",
     "Short form of The Science of Attention and Concentration (M.02 Attention and Concentration, Part A — Knowledge): attention systems, neural and neurochemical regulation, mind wandering, physiological and digital influences, aging and trainability."),
    ("long", K_LONG, "knowledge-long.source.html.txt", "M.02.A2",
     "The Science of Attention and Concentration — Long Form | M.02 Attention and Concentration, Part A — Knowledge | Human Vitality",
     "Long form of The Science of Attention and Concentration (M.02 Attention and Concentration, Part A — Knowledge): resource allocation, forms of attention, neural architecture, neurochemistry, mind wandering, physiology, digital distraction, lifespan, trainability, measurement, and attention as a psychological need."),
    ("refs", K_REFS, "knowledge-references.source.html.txt", "M.02.A3",
     "Scientific References | M.02 Attention and Concentration, Part A — Knowledge | Human Vitality",
     "Scientific references for The Science of Attention and Concentration (M.02 Attention and Concentration, Part A — Knowledge), including complementary psychological and philosophical sources."),
]

def build_publications():
    for kind, fname, src, nid, title, desc in PAGES:
        rel = REL + fname
        n = dict(B.BY[nid])
        styles, body = M1.split_source((SRC/src).read_text(encoding="utf-8"))
        css = "\n".join(M1.scope_css(s) for s in styles)
        content = "\n".join([
            f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css}\n</style>',
            subnav(fname),
            poster(),
            pubnav(kind),
            f'<div class="hv-publication" data-source="{src}">{body}</div>',
            pubnav(kind, bottom=True),
            B.DISCLAIMER_NOTE])
        html = B.page(rel, n, title, desc, content, ["HV.00", "MENTAL", "M.02", nid], indexable=True, og_type="article")
        B.write(rel, social(html))

def build_all():
    build_landing()
    build_publications()
