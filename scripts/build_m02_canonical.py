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
Part B — Action links the approved poster, short form, long form and references; the educational video (YouTube lpjI2YWsHTA) is embedded; interactive applications are a clearly labelled placeholder.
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

B_SHORT, B_LONG, B_REFS = "action-short.html", "action.html", "m02-action-references.html"
POSTER_B = "media/images/attention/developing-attentional-control.png"
PBW, PBH = 1536, 1024
POSTER_B_LABEL = "Poster — M.02 Attention and Concentration — Part B: Action – Developing Attentional Control"
POSTER_B_ALT = ("Poster — M.02 Attention and Concentration — Part B: Action – Developing Attentional Control. A practical plan for daily life: the goal "
                "(stronger focus, less distraction, deeper learning, more mental energy), physiological preparation, mental preparation, attention training, "
                "progressive challenge, environmental optimization, Idries Shah's complementary perspective, measurement, daily practice and weekly review, and key takeaway.")

VIDEO_CHAPTERS = [
    ("0:00", "Who controls your attention?"), ("0:43", "What is attention, really?"), ("2:01", "How many kinds of attention?"),
    ("3:04", "Inside the brain: networks and chemistry"), ("4:33", "Is a wandering mind the enemy?"), ("5:27", "Why does the body decide?"),
    ("6:38", "The phone test: count your switches"), ("7:40", "Can attention be trained at any age?"), ("9:25", "The Shah turn: attention we seek"),
    ("11:22", "Part B: prepare the instrument"), ("13:58", "The training: select, sustain, switch, observe"),
    ("16:26", "Autonomy, measurement, and the four weeks"),
]

def subnav(current):
    landing = current == "index.html"
    key = current if current in (K_SHORT, K_LONG, K_REFS, B_SHORT, B_LONG, B_REFS) else "index.html"
    pre = "" if landing else "./"
    items = [(pre + "index.html" if landing else "./", "M.02 Attention and Concentration overview", "index.html"),
             (K_SHORT, "Part A · Short form", K_SHORT),
             (K_LONG, "Part A · Long form", K_LONG),
             (K_REFS, "Part A · References", K_REFS),
             (B_SHORT, "Part B · Short form", B_SHORT),
             (B_LONG, "Part B · Long form", B_LONG),
             (B_REFS, "Part B · References", B_REFS),
             (pre + "#educational-video", "Educational video", "video")]
    return C.subnav(MOD, items, key)

def poster():
    return C.poster("../../" + POSTER, PW, PH, POSTER_LABEL, POSTER_ALT)

def poster_b():
    return C.poster("../../" + POSTER_B, PBW, PBH, POSTER_B_LABEL, POSTER_B_ALT)

def social(html, img=POSTER, label=POSTER_LABEL):
    return M1.add_social(html, B.BASE + img).replace('content="M.01 Memory poster by Javed Alam"', f'content="{E(label)}"')

def build_landing():
    n = dict(B.BY["M.02"]); rel = REL; r = B.depth_root(rel)
    card_a = C.part_card("a", "Part A — Knowledge: The Science of Attention and Concentration", poster(), [
        (K_SHORT, "Short Form — The Science of Attention and Concentration", None),
        (K_LONG, "Long Form — The Science of Attention and Concentration", None),
        (K_REFS, "Scientific References", None)])
    card_b = C.part_card("b", "Part B — Action: Developing Attentional Control", poster_b(), [
        (B_SHORT, "Short Form — Developing Attentional Control", None),
        (B_LONG, "Long Form — Developing Attentional Control", None),
        (B_REFS, "Scientific References", None)])
    # Educational video published on YouTube (December 22, 2026). Description paragraphs and chapters are Javed Alam's YouTube text, verbatim;
    # the hashtags are omitted.
    video_intro = "".join([
        '<p>This educational video integrates both branches of M.02 — Attention and Concentration: the scientific understanding of attention and concentration (Part A — Knowledge) and its practical assessment and improvement (Part B — Action).</p>',
        '<div class="video-description">',
        '<p>Attention is a limited resource. Every day something is spending it: a task, a worry, a notification, a face on a screen. If you do not choose where it goes, someone else will happily choose for you.</p>',
        "<p>Part A explains how attention works: its forms, the brain networks and chemistry behind it, mind wandering, sleep, stress and exercise, the real cost of task switching, aging and trainability — and Idries Shah's complementary view of attention as something we seek, give and exchange.</p>",
        '<p>Part B is the practice: a baseline week, physiological and mental preparation, training selective, sustained, executive and open attention in progressive intervals, environment and digital design, an attention diary, honest measurement, and a four-week progression.</p>',
        '<p>English narration with Hindi subtitles.</p>',
        '<p>Educational film, not medical advice. Sudden, progressive or impairing concentration problems deserve professional assessment.</p>',
        '<p>Who is spending your attention right now?</p>',
        '<details class="video-chapters"><summary>Chapters</summary><ol class="related-list">' + "".join(
            f'<li><span class="node-id">{E(t)}</span>{E(c)}</li>' for t, c in VIDEO_CHAPTERS) + '</ol></details>',
        '</div>'])
    video = C.video_published(video_intro, "https://www.youtube-nocookie.com/embed/lpjI2YWsHTA",
                              "Who Controls Your Attention — You, or Your Phone? | M.02 Attention and Concentration (Educational Video)",
                              "https://youtu.be/lpjI2YWsHTA", "Javed Alam (@jalam1001) / Human Vitality")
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
            '<strong>Part B — Action</strong> presents assessment, practical interventions and applications. Each part provides a visual poster, a short form, a long form and scientific references. '
            'You may enter at any level.</p>'
            '<p class="lede">' + E(M.OBJECTIVES["M.02"]) + '</p>')
    body = C.landing(MOD, M.meta_line(n), subnav("index.html"), lede, card_a, card_b, video, apps, related, "Mental Performance · Capability module")
    title = "M.02 Attention and Concentration — Mental Performance | Human Vitality"
    desc = ("M.02 Attention and Concentration, in the canonical Part A — Knowledge / Part B — Action module architecture: "
            "The Science of Attention and Concentration (poster, short form, long form and references) in Part A; Developing Attentional Control (poster, short form, long form and references) in Part B.")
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

def pubnav_b(kind, bottom=False):
    cls = "m01-pubnav m01-pubnav-bottom" if bottom else "m01-pubnav"
    cur = '<span aria-current="page">{}</span>'
    cross = [f'<a class="btn-link" href="{K_SHORT}">Go to Part A — Knowledge: Short form</a>', f'<a href="{K_LONG}">Part A Long form</a>']
    if kind == "short":
        label = "Part B — Action · Short form"
        links = [cur.format("Short form"), f'<a class="btn-link" href="{B_LONG}">Read the long-form action guide →</a>', f'<a href="{B_REFS}">Scientific references</a>'] + cross + ['<a href="./">M.02 — Attention and Concentration</a>']
    elif kind == "long":
        label = "Part B — Action · Long form"
        links = [f'<a href="{B_SHORT}">Short form</a>', cur.format("Long form"), f'<a href="{B_REFS}">Scientific references</a>'] + cross + ['<a href="./">M.02 — Attention and Concentration</a>']
    else:
        label = "Part B — Action · Scientific references"
        links = [f'<a href="{B_SHORT}">Short form</a>', f'<a href="{B_LONG}">Long form</a>', cur.format("Scientific references"), '<a href="./">M.02 — Attention and Concentration</a>']
    head = "" if bottom else f'<p class="m01-part">{label}</p>'
    return f'<nav class="{cls}" aria-label="{label} navigation">{head}<p>' + " · ".join(links) + "</p></nav>"

PAGES_B = [
    ("short", B_SHORT, "action-short.source.html.txt", "M.02.B1",
     "Developing Attentional Control — Short Form | M.02 Attention and Concentration, Part B — Action | Human Vitality",
     "Short form of Developing Attentional Control (M.02 Attention and Concentration, Part B — Action): preparing the brain and mind, training attention, gradual challenge, environment, psychological autonomy, measuring progress and daily habit."),
    ("long", B_LONG, "action-long.source.html.txt", "M.02.B2",
     "Developing Attentional Control — Long Form | M.02 Attention and Concentration, Part B — Action | Human Vitality",
     "Long form of Developing Attentional Control (M.02 Attention and Concentration, Part B — Action): physiological and mental preparation, training the forms of attention, progressive challenge and transfer, environmental and digital optimization, psychological autonomy, assessment and daily practice."),
    ("refs", B_REFS, "action-references.source.html.txt", "M.02.B3",
     "Scientific References | M.02 Attention and Concentration, Part B — Action | Human Vitality",
     "Scientific references for Developing Attentional Control (M.02 Attention and Concentration, Part B — Action), including complementary psychological and philosophical sources."),
]

def build_part_b():
    for kind, fname, src, nid, title, desc in PAGES_B:
        rel = REL + fname
        n = dict(B.BY[nid])
        styles, body = M1.split_source((SRC/src).read_text(encoding="utf-8"))
        css = "\n".join(M1.scope_css(s) for s in styles)
        content = "\n".join([
            f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css}\n</style>',
            subnav(fname),
            poster_b(),
            pubnav_b(kind),
            f'<div class="hv-publication" data-source="{src}">{body}</div>',
            pubnav_b(kind, bottom=True),
            B.DISCLAIMER_NOTE])
        html = B.page(rel, n, title, desc, content, ["HV.00", "MENTAL", "M.02", nid], indexable=True, og_type="article")
        B.write(rel, social(html, POSTER_B, POSTER_B_LABEL))

def build_all():
    build_landing()
    build_publications()
    build_part_b()
