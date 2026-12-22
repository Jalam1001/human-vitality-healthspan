#!/usr/bin/env python3
"""M.03 Learning and Adaptability landing page in the canonical module architecture (v0.3.2),
rendered through scripts/canonical_module.py from templates/canonical-module-template.html.

Part A — Knowledge links the existing approved poster, short form, long form and references (existing URLs unchanged).
Part B — Action links the approved poster, short form, long form and references; the educational video and interactive applications are clearly labelled placeholders.
No intellectual content is generated here.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import build_mental as M
import canonical_module as C

E = B.E
REL = M.M03REL
SHORT, LONG = M.SHORT, M.LONG
MOD = {"id": "M.03", "title": "Learning and Adaptability", "rel": REL}

A_SHORT, A_LONG, A_REFS = "action-short.html", "action.html", "action-references.html"

def subnav(current):
    """current: 'index.html', SHORT, LONG, A_SHORT, A_LONG, A_REFS, or a path ending in one of them."""
    landing = current == "index.html"
    key = "index.html"
    for f in (SHORT, LONG, A_SHORT, A_LONG, A_REFS):
        if current == f or current.endswith("/" + f): key = f
    if key in (SHORT, LONG):
        # Part A publication pages keep their v0.3.2 sub-navigation unchanged (Part A is not modified).
        pre = "./"
        items = [(pre, "M.03 Learning and Adaptability overview", "index.html"),
                 (SHORT, "Part A · Short form", SHORT),
                 (LONG, "Part A · Long form", LONG),
                 (LONG + "#references", "Part A · References", "references"),
                 (pre + "#part-b", "Part B · Action (under development)", "part-b"),
                 (pre + "#educational-video", "Educational video", "video")]
        return C.subnav(MOD, items, key)
    pre = "" if landing else "./"
    items = [(pre + "index.html" if landing else "./", "M.03 Learning and Adaptability overview", "index.html"),
             (SHORT, "Part A · Short form", SHORT),
             (LONG, "Part A · Long form", LONG),
             (LONG + "#references", "Part A · References", "references"),
             (A_SHORT, "Part B · Short form", A_SHORT),
             (A_LONG, "Part B · Long form", A_LONG),
             (A_REFS, "Part B · References", A_REFS),
             (pre + "#educational-video", "Educational video", "video")]
    return C.subnav(MOD, items, key)

def build_landing():
    n = B.BY["M.03"]; rel = REL; r = B.depth_root(rel)
    poster = C.poster("../../" + M.POSTER, M.PW, M.PH, "Poster — Reopening the Brain's Learning Windows", M.POSTER_ALT)
    card_a = C.part_card("a", "Part A — Knowledge: Reopening the Brain's Learning Windows", poster, [
        (SHORT, "Short Form — Reopening the Brain's Learning Windows", None),
        (LONG, "Long Form — Reopening the Brain's Learning Windows", None),
        (LONG + "#references", "Scientific and Historical References", None)])
    import build_m03_partb as PB
    poster_b = C.poster("../../" + PB.POSTER_B, PB.PBW, PB.PBH, PB.POSTER_B_LABEL, PB.POSTER_B_ALT)
    card_b = C.part_card("b", "Part B — Action: Harnessing Neuroplasticity", poster_b, [
        (A_SHORT, "Short Form — Harnessing Neuroplasticity", None),
        (A_LONG, "Long Form — Harnessing Neuroplasticity", None),
        (A_REFS, "Scientific References", None)])
    video = C.video_placeholder('<p>The educational video will integrate both branches of M.03 — Learning and Adaptability: '
                                'the scientific understanding of learning and adaptability (Part A — Knowledge) and its practical assessment and improvement (Part B — Action).</p>')
    apps = C.apps_placeholder("Learning and adaptability applications")
    def rl(i):
        o = B.BY[i]; return f'<li><a href="{B.link(rel,o)}"><span class="node-id">{i}</span>{E(o["title"])}</a></li>'
    related = ('<section aria-labelledby="related-knowledge"><h2 id="related-knowledge">Related knowledge</h2>'
               '<h3>Supporting knowledge nodes</h3><ul class="related-list">' + "".join(rl(i) for i in ["K.09", "K.15", "K.07"]) + '</ul>'
               '<h3>Related capability modules</h3><ul class="related-list">' + "".join(rl(i) for i in ["M.01", "M.08", "M.09"]) + '</ul>'
               f'<p><a href="{r}navigation/knowledge-map.html">See M.03 on the Knowledge Map</a></p></section>'
               '')
    lede = ('<p class="lede">M.03 — Learning and Adaptability is organized in two complementary parts, '
            '<strong>Part A — Knowledge</strong> presents the scientific understanding of learning and adaptability; '
            '<strong>Part B — Action</strong> presents assessment, practical interventions and applications. Each part provides a visual poster, a short form, a long form and scientific references. '
            'You may enter at any level.</p>'
            '<p class="lede">' + E(M.OBJECTIVES["M.03"]) + '</p>')
    meta = M.meta_line(n)
    body = C.landing(MOD, meta, subnav("index.html"), lede, card_a, card_b, video, apps, related, "Mental Performance · Capability module")
    title = "M.03 Learning and Adaptability — Mental Performance | Human Vitality"
    desc = ("M.03 Learning and Adaptability, in the canonical Part A — Knowledge / Part B — Action module architecture: the supporting research article "
            "Reopening the Brain's Learning Windows (poster, short form, long form and references) in Part A; Harnessing Neuroplasticity (poster, short form, long form and references) in Part B.")
    html = B.page(rel, n, title, desc, body, ["HV.00", "MENTAL", "M.03"], indexable=True, og_type="article")
    html = M.M1.add_social(html, B.BASE + M.POSTER).replace('content="M.01 Memory poster by Javed Alam"', 'content="Poster — Reopening the Brain&apos;s Learning Windows"')
    B.write(rel, html)
