#!/usr/bin/env python3
"""M.04 Reasoning and Executive Function in the canonical module architecture (M.01 Memory pattern),
rendered through scripts/canonical_module.py from templates/canonical-module-template.html.

Landing page: mental/m-04-reasoning-and-executive-function/
Part A — Knowledge publications, generated from the approved sources stored verbatim in content/m-04/:
  knowledge-short.html        short form  (knowledge-short.source.html.txt)
  knowledge.html              long form   (knowledge-long.source.html.txt)
  knowledge-references.html   references  (knowledge-references.source.html.txt)
The supplied sources contain no internal cross-links between the three documents, so no supplied link depends on a filename.
Part B — Action publications "Developing the Ability to Think, Reason and Decide", from the approved sources stored verbatim in content/m-04/:
  action-short.html           short form  (action-short.source.html.txt)
  action.html                 long form   (action-long.source.html.txt)
  action-references.html      references  (action-references.source.html.txt)
The supplied Part B sources contain no internal cross-links, so no supplied link depends on a filename.
The educational video (YouTube GejfJkw8VnM) is embedded; interactive applications are a clearly labelled placeholder.
No intellectual content is generated here.
"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import build_mental as M
import build_m01 as M1
import canonical_module as C

E = B.E
REL = "mental/m-04-reasoning-and-executive-function/"
SRC = B.ROOT/"content/m-04"
K_SHORT, K_LONG, K_REFS = "knowledge-short.html", "knowledge.html", "knowledge-references.html"
POSTER = "media/images/reasoning/reasoning-and-executive-function.png"
PW, PH = 1199, 1312
POSTER_LABEL = "Poster — Reasoning and Executive Function — How We Think, Decide and Solve Problems"
POSTER_ALT = ("Poster — Reasoning and Executive Function — How We Think, Decide and Solve Problems. "
              "Kahneman (fast and slow thinking), Tversky (prospect theory) and Ariely (predictable irrationality); a brain balancing loss and gain; "
              "intuition (fast) and analysis (slow) as two paths; sleep, exercise, nutrition, stress control and mindful awareness; "
              "the brain's control system, two modes of thinking, human decision-making, a dynamic, trainable brain, and AI as a cognitive partner; "
              "think clearly, question assumptions, recognize biases, make better decisions.")
B_SHORT, B_LONG, B_REFS = "action-short.html", "action.html", "action-references.html"
POSTER_B = "media/images/reasoning/think-reason-decide-act.png"
PBW, PBH = 1536, 1024
POSTER_B_LABEL = "Poster — Think · Reason · Decide · Act — A Practical Guide to Sharper Thinking and Better Decisions"
POSTER_B_ALT = ("Poster — Think · Reason · Decide · Act — A Practical Guide to Sharper Thinking and Better Decisions (M.04 Reasoning and Executive Function, Part B — Action). "
                "Reasoning (logical, analytical and creative thinking), problem-solving, plan and execute, intuition (experience, meditation and breathwork, calibrated with feedback), "
                "thinking at the right pace, avoiding biases, evaluating risk, metacognition, using AI wisely, and the goal: better understanding, wiser decisions and greater independence in a complex world.")
PART_B_NAME = "Developing the Ability to Think, Reason and Decide"
MOD = {"id": "M.04", "title": "Reasoning and Executive Function", "rel": REL}
PART_A_NAME = "The Neuroscience and Psychology of Human Reasoning"

VIDEO_CHAPTERS = [
    ("0:00", "Why smart people make foolish decisions"), ("1:09", "Inside the brain: a network, not a throne"), ("3:00", "Four ways to reason, two speeds of thought"),
    ("4:46", "Shortcuts that bend judgment"), ("6:12", "Losses hurt more than gains please"), ("7:57", "Emotion, sleep, and the body underneath"),
    ("9:51", "Aging, plasticity, and watching your own mind"), ("11:27", "Part B: think, reason, decide, act"), ("13:07", "Intuition calibrated, biases countered"),
    ("14:56", "Risk, numbers, and the decision journal"), ("16:23", "AI as a cognitive prosthesis"), ("17:59", "Daily practice and clearer thinking"),
]

def subnav(current):
    landing = current == "index.html"
    key = current if current in (K_SHORT, K_LONG, K_REFS, B_SHORT, B_LONG, B_REFS) else "index.html"
    pre = "" if landing else "./"
    items = [(pre + "index.html" if landing else "./", "M.04 Reasoning and Executive Function overview", "index.html"),
             (K_SHORT, "Part A · Short form", K_SHORT),
             (K_LONG, "Part A · Long form", K_LONG),
             (K_REFS, "Part A · References", K_REFS),
             (B_SHORT, "Part B · Short form", B_SHORT),
             (B_LONG, "Part B · Long form", B_LONG),
             (B_REFS, "Part B · References", B_REFS),
             (pre + "#educational-video", "Educational video", "video")]
    return C.subnav(MOD, items, key)

def poster_b():
    return C.poster("../../" + POSTER_B, PBW, PBH, POSTER_B_LABEL, POSTER_B_ALT)

def poster():
    return C.poster("../../" + POSTER, PW, PH, POSTER_LABEL, POSTER_ALT)

def social(html, img=POSTER, label=POSTER_LABEL):
    return M1.add_social(html, B.BASE + img).replace('content="M.01 Memory poster by Javed Alam"', f'content="{E(label)}"')

def build_landing():
    n = dict(B.BY["M.04"]); rel = REL; r = B.depth_root(rel)
    card_a = C.part_card("a", "Part A — Knowledge: " + PART_A_NAME, poster(), [
        (K_SHORT, "Short Form — " + PART_A_NAME, None),
        (K_LONG, "Long Form — " + PART_A_NAME, None),
        (K_REFS, "Scientific References", None)])
    card_b = C.part_card("b", "Part B — Action: " + PART_B_NAME, poster_b(), [
        (B_SHORT, "Short Form — " + PART_B_NAME, None),
        (B_LONG, "Long Form — " + PART_B_NAME, None),
        (B_REFS, "Scientific References", None)])
    # Educational video published on YouTube (December 23, 2026). Description paragraphs and chapters are Javed Alam's YouTube text, verbatim;
    # the hashtags are omitted.
    video_intro = "".join([
        '<p>This educational video integrates both branches of M.04 — Reasoning and Executive Function: the scientific understanding of reasoning and executive function (Part A — Knowledge) and its practical assessment and improvement (Part B — Action).</p>',
        '<div class="video-description">',
        "<p>A bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. If you answered ten cents, this film is for you. Smart brains answer wrongly, fast, and with confidence — and now we know a great deal about why.</p>",
        "<p>Part A explains how reasoning works: the prefrontal network, working memory, inhibitory control and cognitive flexibility, four forms of reasoning, Kahneman and Tversky on fast and slow thinking, cognitive biases, Prospect Theory and loss aversion, emotion, sleep and the body underneath, aging, neuroplasticity and metacognition — with the scientific cautions kept honest, including where popular claims have not replicated.</p>",
        "<p>Part B is the practice: logical, analytical and creative reasoning in everyday life, systematic problem-solving and planning, calibrating intuition, countering biases, evaluating risk, keeping a decision journal, and using AI as a cognitive prosthesis without surrendering your judgment.</p>",
        "<p>English narration with Hindi subtitles.</p>",
        "<p>Educational film, not medical advice.</p>",
        "<p>What evidence would change your mind?</p>",
        '<details class="video-chapters"><summary>Chapters</summary><ol class="related-list">' + "".join(
            f'<li><span class="node-id">{E(t)}</span>{E(c)}</li>' for t, c in VIDEO_CHAPTERS) + '</ol></details>',
        '</div>'])
    video = C.video_published(video_intro, "https://www.youtube-nocookie.com/embed/GejfJkw8VnM",
                              "Why Smart People Make Foolish Decisions | M.04 Reasoning and Executive Function (Educational Video)",
                              "https://youtu.be/GejfJkw8VnM", "Javed Alam (@jalam1001) / Human Vitality")
    apps = C.apps_placeholder("Reasoning and executive function applications")
    def rl(i):
        o = B.BY[i]; ext = ' class="ext" rel="noopener"' if o.get("external") else ""
        return f'<li><a href="{B.link(rel,o)}"{ext}><span class="node-id">{i}</span>{E(o["title"])}</a></li>'
    related = ('<section aria-labelledby="related-knowledge"><h2 id="related-knowledge">Related knowledge</h2>'
               '<h3>Supporting knowledge nodes</h3><ul class="related-list">' + "".join(rl(i) for i in ["K.15", "K.09", "K.01", "K.06"]) + '</ul>'
               '<h3>Related capability modules</h3><ul class="related-list">' + "".join(rl(i) for i in ["M.02"]) + '</ul>'
               f'<p><a href="{r}navigation/knowledge-map.html">See M.04 on the Knowledge Map</a></p></section>')
    lede = ('<p class="lede">M.04 — Reasoning and Executive Function is organized in two complementary parts. '
            '<strong>Part A — Knowledge</strong> presents the scientific understanding of reasoning and executive function; '
            '<strong>Part B — Action</strong> presents assessment, practical interventions and applications. Each part provides a visual poster, a short form, a long form and scientific references. '
            'You may enter at any level.</p>'
            '<p class="lede">' + E(M.OBJECTIVES["M.04"]) + '</p>')
    body = C.landing(MOD, M.meta_line(n), subnav("index.html"), lede, card_a, card_b, video, apps, related, "Mental Performance · Capability module")
    title = "M.04 Reasoning and Executive Function — Mental Performance | Human Vitality"
    desc = ("M.04 Reasoning and Executive Function, in the canonical Part A — Knowledge / Part B — Action module architecture: "
            + PART_A_NAME + " (poster, short form, long form and references) in Part A; " + PART_B_NAME + " (poster, short form, long form and references) in Part B.")
    html = B.page(rel, n, title, desc, body, ["HV.00", "MENTAL", "M.04"], indexable=True, og_type="article")
    B.write(rel, social(html))

def pubnav(kind, bottom=False):
    cls = "m01-pubnav m01-pubnav-bottom" if bottom else "m01-pubnav"
    cur = '<span aria-current="page">{}</span>'
    if kind == "short":
        label = "Part A — Knowledge · Short form"
        links = [cur.format("Short form"), f'<a class="btn-link" href="{K_LONG}">Read the long-form article →</a>',
                 f'<a href="{K_REFS}">Scientific references</a>', '<a href="./">M.04 — Reasoning and Executive Function</a>']
    elif kind == "long":
        label = "Part A — Knowledge · Long form"
        links = [f'<a href="{K_SHORT}">← Back to the short form</a>', cur.format("Long form"), f'<a href="{K_REFS}">Scientific references</a>',
                 '<a href="./">M.04 — Reasoning and Executive Function</a>']
    else:
        label = "Part A — Knowledge · Scientific references"
        links = [f'<a href="{K_SHORT}">Short form</a>', f'<a href="{K_LONG}">Long form</a>', cur.format("Scientific references"),
                 '<a href="./">M.04 — Reasoning and Executive Function</a>']
    head = "" if bottom else f'<p class="m01-part">{label}</p>'
    return f'<nav class="{cls}" aria-label="{label} navigation">{head}<p>' + " · ".join(links) + "</p></nav>"

PAGES = [
    ("short", K_SHORT, "knowledge-short.source.html.txt", "M.04.A1",
     "Reasoning and Executive Function — Short Form | M.04 Reasoning and Executive Function, Part A — Knowledge | Human Vitality",
     "Short form of M.04 Reasoning and Executive Function, Part A — Knowledge: understanding how we think and make decisions — executive function, System 1 and System 2, prospect theory, physiological and emotional influences, aging, neuroplasticity, metacognition and AI as cognitive augmentation."),
    ("long", K_LONG, "knowledge-long.source.html.txt", "M.04.A2",
     "Reasoning and Executive Function — Long Form | M.04 Reasoning and Executive Function, Part A — Knowledge | Human Vitality",
     "Long form of M.04 Reasoning and Executive Function, Part A — Knowledge: " + PART_A_NAME + " — neural architecture, components of executive function, forms of reasoning, fast and slow thinking, heuristics and biases, prospect theory, Ariely, emotion, physiology, aging, neuroplasticity, metacognition and AI."),
    ("refs", K_REFS, "knowledge-references.source.html.txt", "M.04.A3",
     "Scientific References | M.04 Reasoning and Executive Function, Part A — Knowledge | Human Vitality",
     "Scientific references for M.04 Reasoning and Executive Function, Part A — Knowledge, including foundational books and supplementary reading."),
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
        html = B.page(rel, n, title, desc, content, ["HV.00", "MENTAL", "M.04", nid], indexable=True, og_type="article")
        B.write(rel, social(html))

def pubnav_b(kind, bottom=False):
    cls = "m01-pubnav m01-pubnav-bottom" if bottom else "m01-pubnav"
    cur = '<span aria-current="page">{}</span>'
    cross = [f'<a class="btn-link" href="{K_SHORT}">Go to Part A — Knowledge: Short form</a>', f'<a href="{K_LONG}">Part A Long form</a>']
    if kind == "short":
        label = "Part B — Action · Short form"
        links = [cur.format("Short form"), f'<a class="btn-link" href="{B_LONG}">Read the long-form action guide →</a>', f'<a href="{B_REFS}">Scientific references</a>'] + cross + ['<a href="./">M.04 — Reasoning and Executive Function</a>']
    elif kind == "long":
        label = "Part B — Action · Long form"
        links = [f'<a href="{B_SHORT}">Short form</a>', cur.format("Long form"), f'<a href="{B_REFS}">Scientific references</a>'] + cross + ['<a href="./">M.04 — Reasoning and Executive Function</a>']
    else:
        label = "Part B — Action · Scientific references"
        links = [f'<a href="{B_SHORT}">Short form</a>', f'<a href="{B_LONG}">Long form</a>', cur.format("Scientific references"), '<a href="./">M.04 — Reasoning and Executive Function</a>']
    head = "" if bottom else f'<p class="m01-part">{label}</p>'
    return f'<nav class="{cls}" aria-label="{label} navigation">{head}<p>' + " · ".join(links) + "</p></nav>"

PAGES_B = [
    ("short", B_SHORT, "action-short.source.html.txt", "M.04.B1",
     "Developing the Ability to Think, Reason and Decide — Short Form | M.04 Reasoning and Executive Function, Part B — Action | Human Vitality",
     "Short form of M.04 Reasoning and Executive Function, Part B — Action: developing logical, analytical and creative reasoning, intuition, Kahneman and Tversky as a practical framework, metacognition, AI as a cognitive prosthesis, and evaluating progress."),
    ("long", B_LONG, "action-long.source.html.txt", "M.04.B2",
     "Developing the Ability to Think, Reason and Decide — Long Form | M.04 Reasoning and Executive Function, Part B — Action | Human Vitality",
     "Long form of M.04 Reasoning and Executive Function, Part B — Action: reasoning in everyday life, logical, analytical and creative reasoning, systematic problem-solving, planning, intuition, cognitive biases, risk, metacognition, AI as a cognitive prosthesis, daily practice and measuring progress."),
    ("refs", B_REFS, "action-references.source.html.txt", "M.04.B3",
     "Scientific References | M.04 Reasoning and Executive Function, Part B — Action | Human Vitality",
     "Scientific references for M.04 Reasoning and Executive Function, Part B — Action: reasoning, problem-solving, intuition, meditation, breathwork, decision-making, metacognition and AI-assisted cognitive development."),
]

def split_part_b_source(text):
    """Like M1.split_source, but also accepts the approved Part B long form, which has no <head>/<body> tags:
    its content (including its interactive expected-value script) follows </style> directly and ends before </html>."""
    if re.search(r"<body[^>]*>", text):
        return M1.split_source(text)
    styles = re.findall(r"<style[^>]*>([\s\S]*?)</style>", text)
    body = text[text.rindex("</style>") + len("</style>"): text.rfind("</html>")]
    return styles, body

def build_part_b():
    for kind, fname, src, nid, title, desc in PAGES_B:
        rel = REL + fname
        n = dict(B.BY[nid])
        styles, body = split_part_b_source((SRC/src).read_text(encoding="utf-8"))
        css = "\n".join(M1.scope_css(s) for s in styles)
        content = "\n".join([
            f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css}\n</style>',
            subnav(fname),
            poster_b(),
            pubnav_b(kind),
            f'<div class="hv-publication" data-source="{src}">{body}</div>',
            pubnav_b(kind, bottom=True),
            B.DISCLAIMER_NOTE])
        html = B.page(rel, n, title, desc, content, ["HV.00", "MENTAL", "M.04", nid], indexable=True, og_type="article")
        B.write(rel, social(html, POSTER_B, POSTER_B_LABEL))

def build_all():
    build_landing()
    build_publications()
    build_part_b()
