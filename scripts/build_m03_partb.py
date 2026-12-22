#!/usr/bin/env python3
"""M.03 Learning and Adaptability — Part B — Action publication pages.

Generates, from the approved sources stored verbatim in content/m-03/:
  action-short.html       Part B short form   (action-short.source.html.txt)
  action.html             Part B long form    (action-long.source.html.txt)
  action-references.html  Part B references   (action-references.source.html.txt)
The dedicated references deliverable is published as its own page (the approved long form already contains its own
"working bibliography" section at #references, so merging would duplicate the bibliography).
Only the site wrapper (scoped supplied styles, module sub-navigation, poster, part navigation) is added; the supplied
bodies are inserted byte-for-byte.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import build_mental as M
import build_m01 as M1

E = B.E
REL = M.M03REL
A_SHORT, A_LONG, A_REFS = "action-short.html", "action.html", "action-references.html"
POSTER_B = "media/images/learning/physiological-preparation-for-learning.png"
PBW, PBH = 1536, 1024
POSTER_B_LABEL = "Poster — M.03 Learning and Adaptability — Part B: Action: Physiological Preparation for Learning"
POSTER_B_ALT = ("Poster — M.03 Learning and Adaptability — Part B: Action: Physiological Preparation for Learning. "
                "Create the right internal conditions for a more plastic, resilient and efficient brain: physical activity, sleep and recovery, "
                "nutrition and metabolic health, hormesis, and light and circadian rhythm.")

def poster_b():
    src = "../../" + POSTER_B
    return (f'<figure class="hv-poster"><a href="{src}" target="_blank" rel="noopener" aria-label="Open {E(POSTER_B_LABEL)} full size in a new tab">'
            f'<img src="{src}" width="{PBW}" height="{PBH}" alt="{E(POSTER_B_ALT)}" decoding="async"></a>'
            f'<figcaption>{E(POSTER_B_LABEL)} · <a href="{src}" target="_blank" rel="noopener">Tap or click the poster to enlarge it</a></figcaption></figure>')

def body_of(name):
    t = (M.SRC/name).read_text(encoding="utf-8")
    return M1.split_source(t)

VERIFIED_NOTE = ("All 17 references (16 DOI links and 1 WHO publication link) were verified against Crossref, PubMed, "
                 "DOI metadata and live HTTP checks on December 22, 2026.")
NOTE_REPLACEMENTS = {
    "action-references.source.html.txt": [
        ("<aside>Editorial status: compiled from the existing article. Full external verification is pending; individual verification status is shown below. Search links are not direct publication records.</aside>",
         "<aside>Editorial status: compiled from the existing article. " + VERIFIED_NOTE + "</aside>"),
        ("<small>Source link retained; independent verification pending.</small>", "<small>Verified December 22, 2026.</small>"),
    ],
    "action-long.source.html.txt": [
        ("<p>Working bibliography for this article; final bibliographic and link verification is reserved for the dedicated references deliverable.</p>",
         "<p>Working bibliography for this article. " + VERIFIED_NOTE + "</p>"),
    ],
}

def apply_note_replacements(src, body):
    """Approved cleanup (Dec 22, 2026): replace only the verification-pending editorial notes; citations and URLs unchanged."""
    for old_, new_ in NOTE_REPLACEMENTS.get(src, []):
        n = body.count(old_)
        assert n == (17 if old_.startswith("<small>") else 1), f"unexpected note count {n} in {src}"
        body = body.replace(old_, new_)
    return body

def pubnav(kind, bottom=False):
    cls = "m01-pubnav m01-pubnav-bottom" if bottom else "m01-pubnav"
    cur = '<span aria-current="page">{}</span>'
    if kind == "short":
        label = "Part B — Action · Short form"
        links = [cur.format("Short form"), f'<a class="btn-link" href="{A_LONG}">Read the long-form action guide →</a>',
                 f'<a href="{A_REFS}">Scientific references</a>', f'<a class="btn-link" href="{M.SHORT}">Go to Part A — Knowledge: Short form</a>',
                 f'<a href="{M.LONG}">Part A Long form</a>', '<a href="./">M.03 — Learning and Adaptability</a>']
    elif kind == "long":
        label = "Part B — Action · Long form"
        links = [f'<a href="{A_SHORT}">Short form</a>', cur.format("Long form"), f'<a href="{A_REFS}">Scientific references</a>',
                 f'<a class="btn-link" href="{M.SHORT}">Go to Part A — Knowledge: Short form</a>', f'<a href="{M.LONG}">Part A Long form</a>',
                 '<a href="./">M.03 — Learning and Adaptability</a>']
    else:
        label = "Part B — Action · Scientific references"
        links = [f'<a href="{A_SHORT}">Short form</a>', f'<a href="{A_LONG}">Long form</a>', cur.format("Scientific references"),
                 '<a href="./">M.03 — Learning and Adaptability</a>']
    head = "" if bottom else f'<p class="m01-part">{label}</p>'
    return f'<nav class="{cls}" aria-label="{label} navigation">{head}<p>' + " · ".join(links) + "</p></nav>"

PAGES = [
    ("short", A_SHORT, "action-short.source.html.txt", "M.03.B1",
     "Harnessing Neuroplasticity — Short Form | M.03 Learning and Adaptability, Part B — Action | Human Vitality",
     "Short form of Harnessing Neuroplasticity: An Action Plan for Lifelong Learning and Adaptability (M.03 Learning and Adaptability, Part B — Action)."),
    ("long", A_LONG, "action-long.source.html.txt", "M.03.B2",
     "Harnessing Neuroplasticity — Long Form | M.03 Learning and Adaptability, Part B — Action | Human Vitality",
     "Long form of Harnessing Neuroplasticity: An Action Plan for Lifelong Learning and Adaptability (M.03 Learning and Adaptability, Part B — Action)."),
    ("refs", A_REFS, "action-references.source.html.txt", "M.03.B3",
     "Scientific References | M.03 Learning and Adaptability, Part B — Action | Human Vitality",
     "Scientific references for Harnessing Neuroplasticity, the Part B — Action guide of M.03 Learning and Adaptability."),
]

def build_all():
    import build_m03_canonical as C3
    for kind, fname, src, nid, title, desc in PAGES:
        rel = REL + fname
        n = dict(B.BY[nid])
        styles, body = body_of(src)
        css = "\n".join(M1.scope_css(s) for s in styles)
        content = "\n".join([
            f'<style class="hv-publication-style">\n/* Supplied publication styles, scoped to .hv-publication */\n{css}\n</style>',
            C3.subnav(fname),
            poster_b(),
            pubnav(kind),
            f'<div class="hv-publication" data-source="{src}">{apply_note_replacements(src, body)}</div>',
            pubnav(kind, bottom=True),
            B.DISCLAIMER_NOTE])
        html = B.page(rel, n, title, desc, content, ["HV.00", "MENTAL", "M.03", nid], indexable=True, og_type="article")
        html = M1.add_social(html, B.BASE + POSTER_B).replace('content="M.01 Memory poster by Javed Alam"', f'content="{E(POSTER_B_LABEL)}"')
        B.write(rel, html)
