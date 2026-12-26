#!/usr/bin/env python3
"""Validate the Human Vitality site: internal links, fragments, metadata, SEO and sitemap consistency.
Zero dependencies. Usage: python3 scripts/validate.py [--base-url URL]  (optionally also checks live URLs)"""
import json, pathlib, sys, re, urllib.parse, urllib.request
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://jalam1001.github.io/human-vitality-healthspan/"
errors, warnings = [], []
REDIRECTS = {
 'mental/m-03-cognitive-processing-speed/index.html': 'mental/',
 'mental/m-05-learning-and-neuroplasticity/index.html': 'mental/m-03-learning-and-adaptability/',
 'mental/m-06-emotional-and-psychological-well-being/index.html': 'mental/m-08-mood-and-psychological-well-being/',
 'mental/m-07-sensory-and-perceptual-performance/index.html': 'mental/m-09-sensory-motor-and-neurological-function/',
 'mental/m-08-cognitive-aging-and-neurological-decline/index.html': 'mental/m-10-cognitive-longevity/',
}

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links=[]; s.ids=set(); s.meta={}; s.title=None; s._intitle=False
        s.h1=0; s.canonical=None; s.lang=None; s.jsonld=[]; s._inld=False; s.imgs_noalt=[]; s.headings=[]
    def handle_starttag(s, tag, attrs):
        a=dict(attrs)
        if 'id' in a: s.ids.add(a['id'])
        if tag=='a' and 'name' in a: s.ids.add(a['name'])
        if tag=='html': s.lang=a.get('lang')
        if tag=='title': s._intitle=True; s.title=''
        if tag=='meta':
            k=a.get('name') or a.get('property')
            if k: s.meta[k]=a.get('content','')
        if tag=='link' and a.get('rel')=='canonical': s.canonical=a.get('href')
        if tag in ('a','link'):
            h=a.get('href')
            if h is not None: s.links.append(h)
        if tag in ('script','img','source','audio','iframe'):
            h=a.get('src')
            if h: s.links.append(h)
        if tag=='img' and not a.get('alt'): s.imgs_noalt.append(a.get('src'))
        if tag=='script' and a.get('type')=='application/ld+json': s._inld=True; s.jsonld.append('')
        if tag in ('h1','h2','h3','h4'): s.headings.append(int(tag[1]))
        if tag=='h1': s.h1+=1
    def handle_endtag(s, tag):
        if tag=='title': s._intitle=False
        if tag=='script': s._inld=False
    def handle_data(s, d):
        if s._intitle: s.title+=d
        if s._inld: s.jsonld[-1]+=d

def rel_of(p):
    r=p.relative_to(ROOT).as_posix()
    return '' if r=='index.html' else (r[:-10] if r.endswith('index.html') else r)

pages=sorted(ROOT.rglob('*.html'))
pages=[p for p in pages if 'templates' not in p.relative_to(ROOT).parts]
parsed={}
for p in pages:
    x=P(); x.feed(p.read_text()); parsed[p]=x

titles={}
internal_checked=0; broken=[]
for p,x in parsed.items():
    rel=rel_of(p); name=p.relative_to(ROOT).as_posix()
    is_template=False
    # links
    for h in x.links:
        if h.startswith(('http://','https://','mailto:','tel:','data:')): continue
        internal_checked+=1
        u=urllib.parse.urlsplit(h)
        path=urllib.parse.unquote(u.path)
        if path.startswith('/'):
            target=ROOT/path.lstrip('/')
            if path.startswith('/human-vitality-healthspan/'): target=ROOT/path[len('/human-vitality-healthspan/'):]
        elif path=='' : target=p
        else: target=(p.parent/path).resolve()
        if target.is_dir(): target=target/'index.html'
        if not target.exists():
            broken.append(f'{name}: {h}'); continue
        if u.fragment and target.suffix=='.html':
            tp=parsed.get(target)
            if tp and u.fragment not in tp.ids: broken.append(f'{name}: {h} (missing fragment)')
    if name=='404.html': continue
    # SEO
    if not x.title: errors.append(f'{name}: missing title')
    else: titles.setdefault(x.title.strip(),[]).append(name)
    if not x.meta.get('description'): errors.append(f'{name}: missing meta description')
    if not x.canonical: errors.append(f'{name}: missing canonical')
    elif name in REDIRECTS:
        if x.canonical != BASE+REDIRECTS[name]: errors.append(f'{name}: redirect canonical {x.canonical} does not point to {BASE+REDIRECTS[name]}')
    elif x.canonical != BASE+rel: errors.append(f'{name}: canonical {x.canonical} != {BASE+rel}')
    for k in ('og:title','og:description','og:url','og:type','twitter:card','twitter:title','author','robots'):
        if not x.meta.get(k): errors.append(f'{name}: missing {k}')
    if x.meta.get('og:url') and x.canonical and x.meta['og:url']!=x.canonical: errors.append(f'{name}: og:url != canonical')
    if name=='mental/m-01-memory/theory.html' and x.h1==2:
        warnings.append(f'{name}: 2 h1 elements — present in the approved source (references section uses <h1>); preserved verbatim')
    elif x.h1!=1: errors.append(f'{name}: {x.h1} h1 elements')
    if x.lang!='en': errors.append(f'{name}: html lang')
    if not x.jsonld: errors.append(f'{name}: missing JSON-LD')
    for j in x.jsonld:
        try:
            d=json.loads(j); types=[g.get('@type') for g in d.get('@graph',[])]
            if 'BreadcrumbList' not in types and rel!='': errors.append(f'{name}: JSON-LD missing BreadcrumbList')
        except Exception as e: errors.append(f'{name}: invalid JSON-LD {e}')
    prev=0
    for h in x.headings:
        if prev and h>prev+1: warnings.append(f'{name}: heading level skip h{prev}->h{h}')
        prev=h
    for s in x.imgs_noalt: errors.append(f'{name}: img missing alt {s}')
    # navigation requirements
    html=p.read_text()
    for needle,label in [('class="skip-link"','skip link'),('aria-label="Breadcrumb"','breadcrumbs'),('class="home-link"','Home control'),('navigation/knowledge-map.html','map link'),('navigation/search.html','search link')]:
        if needle not in html and not (label=='breadcrumbs' and rel==''): errors.append(f'{name}: missing {label}')
    if 'href="' in html:
        home_ok = re.search(r'class="home-link" href="(\.\./)*(\./)?"', html)
        if not home_ok: errors.append(f'{name}: Home control does not point to site root')
for t,ns in titles.items():
    if len(ns)>1: errors.append(f'duplicate title "{t}": {ns}')

# capability template sections
MENTAL_SIX = ['functional-introduction','factors-affecting-performance','assessment','action-plan','progress-evaluation','supporting-knowledge']
PHYSICAL_SEVEN = ['understanding','aging-and-deterioration','assessment-and-measurement','practical-improvement','biological-mechanisms','research-evidence','resources-and-applications']
MENTAL_SECTIONS = ['mental/m-02-attention-and-concentration/index.html','mental/m-03-learning-and-adaptability/index.html','mental/m-04-reasoning-and-executive-function/index.html',
 'mental/m-05-mental-energy-and-alertness/index.html','mental/m-06-stress-and-emotional-regulation/index.html','mental/m-07-sleep-and-mental-recovery/index.html',
 'mental/m-08-mood-and-psychological-well-being/index.html','mental/m-09-sensory-motor-and-neurological-function/index.html','mental/m-10-cognitive-longevity/index.html']
mods=[p for p in pages if re.search(r'physical/p-[^/]+/index\.html$', p.relative_to(ROOT).as_posix())]
for p in mods:
    h=p.read_text()
    for sid in PHYSICAL_SEVEN:
        if f'id="{sid}"' not in h: errors.append(f'{p.relative_to(ROOT)}: missing section {sid}')
    if 'Under development' not in h: errors.append(f'{p.relative_to(ROOT)}: missing Under development marker')
    if 'seq-nav' not in h: errors.append(f'{p.relative_to(ROOT)}: missing prev/next')
for relp in MENTAL_SECTIONS:
    if relp in ('mental/m-02-attention-and-concentration/index.html', 'mental/m-03-learning-and-adaptability/index.html', 'mental/m-04-reasoning-and-executive-function/index.html'): continue  # canonical module architecture, checked below
    p = ROOT/relp
    if not p.exists(): errors.append(f'Mental functional section missing {relp}'); continue
    h=p.read_text()
    for sid in MENTAL_SIX:
        if f'id="{sid}"' not in h: errors.append(f'{relp}: missing six-part section {sid}')
    if 'Under development' not in h: errors.append(f'{relp}: missing Under development marker')
    if 'seq-nav' not in h: errors.append(f'{relp}: missing prev/next')
    if 'mental-objectives-nav' not in h: errors.append(f'{relp}: missing ten-objective navigation')
    if 'noindex' not in parsed[p].meta.get('robots','') and relp != 'mental/m-03-learning-and-adaptability/index.html':
        errors.append(f'{relp}: undeveloped section should be noindex')
for relp, dest in REDIRECTS.items():
    p = ROOT/relp
    if not p.exists(): errors.append(f'redirect missing {relp}'); continue
    h = p.read_text()
    if 'http-equiv="refresh"' not in h: errors.append(f'{relp}: redirect missing meta refresh')
    if 'noindex' not in parsed[p].meta.get('robots',''): errors.append(f'{relp}: redirect should be noindex')
    if not (ROOT/dest).exists(): errors.append(f'{relp}: redirect target missing {dest}')
# Mental landing lists all ten objectives
ml = (ROOT/'mental/index.html').read_text()
for k in range(1, 11):
    if f'<span class="node-id">M.{k:02d}</span>' not in ml: errors.append(f'mental/index.html: missing objective M.{k:02d}')
# cross-links from M.08 and M.09 to the M.03 research article
for relp in ['mental/m-08-mood-and-psychological-well-being/index.html','mental/m-09-sensory-motor-and-neurological-function/index.html']:
    h = (ROOT/relp).read_text()
    for f in ['m-03-learning-and-adaptability/reopening-learning-windows-short.html','m-03-learning-and-adaptability/reopening-learning-windows.html"','reopening-learning-windows.html#references']:
        if f not in h: errors.append(f'{relp}: missing cross-link {f}')
m01=[ROOT/'mental/m-01-memory'/f for f in ['index.html','theory-abstract.html','theory.html','action-abstract.html','action.html']]
for p in m01:
    if not p.exists(): errors.append(f'M.01 page missing {p.name}'); continue
    h=p.read_text()
    if 'noindex' in h: errors.append(f'M.01 {p.name}: noindex')
    if 'og:image' not in h or 'summary_large_image' not in h: errors.append(f'M.01 {p.name}: missing social preview image')
    if 'media/images/memory/' not in h: errors.append(f'M.01 {p.name}: poster missing')
for src,pub in [('theory-abstract','theory-abstract'),('theory','theory'),('action-abstract','action-abstract'),('action','action')]:
    t=(ROOT/f'content/m-01/{src}.source.html.txt').read_text(encoding='utf-8')
    body=t[re.search(r'<body[^>]*>',t).end():t.rfind('</body>')]
    if body not in (ROOT/f'mental/m-01-memory/{pub}.html').read_text(encoding='utf-8'):
        errors.append(f'M.01 {pub}.html: supplied content not preserved verbatim')
m01_index = (ROOT/'mental/m-01-memory/index.html').read_text()
if 'youtube-nocookie.com/embed/h8t27PH4uwI' not in m01_index or 'id="educational-video"' not in m01_index: errors.append('M.01 educational video embed missing')
# M.03 supporting research article
m03 = {f: ROOT/'mental/m-03-learning-and-adaptability'/f for f in ['index.html','reopening-learning-windows-short.html','reopening-learning-windows.html']}
for f,p in m03.items():
    if not p.exists(): errors.append(f'M.03 page missing {f}'); continue
    h=p.read_text()
    if 'noindex' in h: errors.append(f'M.03 {f}: noindex')
    if 'og:image' not in h or 'summary_large_image' not in h: errors.append(f'M.03 {f}: missing social preview image')
    if 'media/images/learning/reopening-learning-windows.png' not in h: errors.append(f'M.03 {f}: poster missing')
def _body(src):
    t=(ROOT/f'content/m-03/{src}.source.html.txt').read_text(encoding='utf-8')
    return t[re.search(r'<body[^>]*>',t).end():t.rfind('</body>')]
short_h = m03['reopening-learning-windows-short.html'].read_text(encoding='utf-8') if m03['reopening-learning-windows-short.html'].exists() else ''
long_h = m03['reopening-learning-windows.html'].read_text(encoding='utf-8') if m03['reopening-learning-windows.html'].exists() else ''
if _body('short') not in short_h: errors.append('M.03 short form: supplied content not preserved verbatim')
if _body('long') not in long_h: errors.append('M.03 long form: supplied content not preserved verbatim')
_rb = _body('references')
_rb_expected = _rb.replace('<h1>', '<h2 id="references">', 1).replace('</h1>', '</h2>', 1)  # v0.3.1 heading normalization
if _rb_expected not in long_h: errors.append('M.03 long form: supplied references not preserved (apart from the approved h1->h2 heading tag change)')
_lf = ROOT/'mental/m-03-learning-and-adaptability/reopening-learning-windows.html'
if _lf.exists():
    _h = _lf.read_text()
    if _h.count('<h1') != 1: errors.append(f'M.03 long form: expected exactly one h1, found {_h.count("<h1")}')
    if '<h2 id="references">' not in _h: errors.append('M.03 long form: references title is not <h2 id="references">')

# v0.3.2: canonical module architecture (extracted from M.01 Memory) applied to M.03 Learning and Adaptability
for _t in ['templates/canonical-module-template.html']:
    if not (ROOT/_t).exists(): errors.append(f'canonical module template missing {_t}')
for _s in ['scripts/canonical_module.py','scripts/build_m03_canonical.py']:
    if not (ROOT/_s).exists(): errors.append(f'canonical module builder missing {_s}')
_m3 = ROOT/'mental/m-03-learning-and-adaptability/index.html'
if _m3.exists():
    _h = _m3.read_text(encoding='utf-8')
    for _need in ['<div class="layout">', 'class="m01-nav"', '<div class="m01-parts">', 'class="m01-part-card part-a"', 'class="m01-part-card part-b"',
                  'id="part-a"', 'id="part-b"', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"', 'href="reopening-learning-windows-short.html"',
                  'href="reopening-learning-windows.html"', 'href="reopening-learning-windows.html#references"', 'Part A — Knowledge', 'Part B — Action',
                  'physiological-preparation-for-learning.png', 'data-slot="interactive-applications"', 'data-video-status="forthcoming"']:
        if _need not in _h: errors.append(f'M.03 landing: canonical module element missing {_need}')
    if 'class="toc"' in _h: errors.append('M.03 landing: table of contents present (M.01 canonical landing has none)')
    _order = [_h.find(x) for x in ['class="m01-nav"', '<div class="m01-parts">', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"']]
    if _order != sorted(_order): errors.append(f'M.03 landing: section order differs from M.01 canonical order {_order}')
# M.03 Part B — Action integration: landing page, Part A pages and Part B pages carry the Part B sub-navigation; Part B sources verbatim
_PARTB = ['action-short.html', 'action.html', 'action-references.html']
for _f in ['index.html', 'reopening-learning-windows-short.html', 'reopening-learning-windows.html'] + _PARTB:
    _p = ROOT/'mental/m-03-learning-and-adaptability'/_f
    if not _p.exists(): errors.append(f'M.03 Part B page missing {_f}'); continue
    _h = _p.read_text(encoding='utf-8')
    _m = re.search(r'<nav class="m01-nav" aria-label="M.03 Learning and Adaptability publications">(.*?)</nav>', _h, re.S)
    if not _m: errors.append(f'M.03 {_f}: canonical module sub-navigation missing'); continue
    for _lab in ['M.03 Learning and Adaptability overview', 'Part A · Short form', 'Part A · Long form', 'Part A · References',
                 'Part B · Short form', 'Part B · Long form', 'Part B · References', 'Educational video']:
        if _lab not in _m.group(1): errors.append(f'M.03 {_f}: sub-navigation missing "{_lab}"')
    if 'under development' in _m.group(1): errors.append(f'M.03 {_f}: sub-navigation still marks Part B under development')
    if f'href="{_f}" aria-current="page"' not in _m.group(1): errors.append(f'M.03 {_f}: sub-navigation current page not marked')
    if _f == 'index.html':
        _pb = _h[_h.find('class="m01-part-card part-b"'):_h.find('id="educational-video"')]
        if 'Under development' in _pb or 'placeholder' in _pb: errors.append('M.03 landing: Part B card still contains a placeholder')
        for _need in ['href="action-short.html"', 'href="action.html"', 'href="action-references.html"']:
            if _need not in _pb: errors.append(f'M.03 landing: Part B card missing {_need}')
for _src, _pub in [('action-short', 'action-short.html'), ('action-long', 'action.html'), ('action-references', 'action-references.html')]:
    _sp = ROOT/f'content/m-03/{_src}.source.html.txt'; _pp = ROOT/'mental/m-03-learning-and-adaptability'/_pub
    if not _sp.exists() or not _pp.exists(): errors.append(f'M.03 Part B {_pub}: source or page missing'); continue
    _t = _sp.read_text(encoding='utf-8'); _b = _t[re.search(r'<body[^>]*>', _t).end():_t.rfind('</body>')]
    _h = _pp.read_text(encoding='utf-8')
    import build_m03_partb as _PB
    _b = _PB.apply_note_replacements(f'{_src}.source.html.txt', _b)  # approved editorial-note cleanup
    if _b not in _h: errors.append(f'M.03 Part B {_pub}: supplied content not preserved verbatim (apart from the approved editorial-note cleanup)')
    for _bad in ['verification is pending', 'verification pending', 'Search links are not direct publication records', 'reserved for the dedicated references deliverable']:
        if _bad in _h: errors.append(f'M.03 Part B {_pub}: verification-pending editorial note still present: {_bad}')
    if _h.count('<h1') != 1: errors.append(f'M.03 Part B {_pub}: expected exactly one h1, found {_h.count("<h1")}')
    if 'noindex' in _h: errors.append(f'M.03 Part B {_pub}: noindex')
    if 'physiological-preparation-for-learning.png' not in _h or 'og:image' not in _h: errors.append(f'M.03 Part B {_pub}: Part B poster or og:image missing')
_pbp = list((ROOT/'media/images/learning').glob('physiological-preparation-for-learning.*'))
if len(_pbp) != 1: errors.append(f'M.03 Part B poster should be stored once, found {len(_pbp)}')


# M.02 Attention and Concentration — Part A — Knowledge integration (canonical module architecture)
_M2 = ROOT/'mental/m-02-attention-and-concentration'
_m2 = _M2/'index.html'
if not _m2.exists(): errors.append('M.02 landing missing')
else:
    _h = _m2.read_text(encoding='utf-8')
    for _need in ['<div class="layout">', 'class="m01-nav"', '<div class="m01-parts">', 'class="m01-part-card part-a"', 'class="m01-part-card part-b"',
                  'id="part-a"', 'id="part-b"', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"', 'href="knowledge-short.html"',
                  'href="knowledge.html"', 'href="m02-knowledge-references.html"', 'Part A — Knowledge', 'Part B — Action',
                  'media/images/attention/understanding-attention.png', 'media/images/attention/developing-attentional-control.png', 'data-slot="interactive-applications"',
                  'data-video-status="published"', 'youtube-nocookie.com/embed/lpjI2YWsHTA', 'Part A, Part B &amp; educational video published']:
        if _need not in _h: errors.append(f'M.02 landing: canonical module element missing {_need}')
    if 'noindex' in _h: errors.append('M.02 landing: published module should not be noindex')
    if 'class="toc"' in _h: errors.append('M.02 landing: table of contents present (canonical landing has none)')
    _order = [_h.find(x) for x in ['class="m01-nav"', '<div class="m01-parts">', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"']]
    if _order != sorted(_order): errors.append(f'M.02 landing: section order differs from canonical order {_order}')
for _f in ['index.html', 'knowledge-short.html', 'knowledge.html', 'm02-knowledge-references.html', 'action-short.html', 'action.html', 'm02-action-references.html']:
    _p = _M2/_f
    if not _p.exists(): errors.append(f'M.02 page missing {_f}'); continue
    _h = _p.read_text(encoding='utf-8')
    _m = re.search(r'<nav class="m01-nav" aria-label="M\.02 Attention and Concentration publications">(.*?)</nav>', _h, re.S)
    if not _m: errors.append(f'M.02 {_f}: canonical module sub-navigation missing'); continue
    for _lab in ['M.02 Attention and Concentration overview', 'Part A · Short form', 'Part A · Long form', 'Part A · References', 'Part B · Short form', 'Part B · Long form', 'Part B · References', 'Educational video']:
        if _lab not in _m.group(1): errors.append(f'M.02 {_f}: sub-navigation missing "{_lab}"')
    if f'href="{_f}" aria-current="page"' not in _m.group(1): errors.append(f'M.02 {_f}: sub-navigation current page not marked')
    if _h.count('<h1') != 1: errors.append(f'M.02 {_f}: expected exactly one h1, found {_h.count("<h1")}')
for _src, _pub in [('knowledge-short', 'knowledge-short.html'), ('knowledge-long', 'knowledge.html'), ('knowledge-references', 'm02-knowledge-references.html')]:
    _sp = ROOT/f'content/m-02/{_src}.source.html.txt'; _pp = _M2/_pub
    if not _sp.exists() or not _pp.exists(): errors.append(f'M.02 Part A {_pub}: source or page missing'); continue
    _t = _sp.read_text(encoding='utf-8'); _b = _t[re.search(r'<body[^>]*>', _t).end():_t.rfind('</body>')]
    _h = _pp.read_text(encoding='utf-8')
    if _b not in _h: errors.append(f'M.02 Part A {_pub}: supplied content not preserved verbatim')
    if 'noindex' in _h: errors.append(f'M.02 Part A {_pub}: noindex')
    if 'media/images/attention/understanding-attention.png' not in _h or 'og:image' not in _h: errors.append(f'M.02 Part A {_pub}: poster or og:image missing')
_m2p = list((ROOT/'media/images/attention').glob('understanding-attention.*'))
if len(_m2p) != 1: errors.append(f'M.02 Part A poster should be stored once, found {len(_m2p)}')


# M.02 Part B — Action integration: Part B card live; Part B sources verbatim
if _m2.exists():
    _h = _m2.read_text(encoding='utf-8')
    _pb = _h[_h.find('class="m01-part-card part-b"'):_h.find('id="educational-video"')]
    if 'Under development' in _pb or 'placeholder' in _pb: errors.append('M.02 landing: Part B card still contains a placeholder')
    for _need in ['href="action-short.html"', 'href="action.html"', 'href="m02-action-references.html"', 'developing-attentional-control.png']:
        if _need not in _pb: errors.append(f'M.02 landing: Part B card missing {_need}')
for _src, _pub in [('action-short', 'action-short.html'), ('action-long', 'action.html'), ('action-references', 'm02-action-references.html')]:
    _sp = ROOT/f'content/m-02/{_src}.source.html.txt'; _pp = _M2/_pub
    if not _sp.exists() or not _pp.exists(): errors.append(f'M.02 Part B {_pub}: source or page missing'); continue
    _t = _sp.read_text(encoding='utf-8'); _b = _t[re.search(r'<body[^>]*>', _t).end():_t.rfind('</body>')]
    _h = _pp.read_text(encoding='utf-8')
    if _b not in _h: errors.append(f'M.02 Part B {_pub}: supplied content not preserved verbatim')
    if 'noindex' in _h: errors.append(f'M.02 Part B {_pub}: noindex')
    if 'media/images/attention/developing-attentional-control.png' not in _h or 'og:image' not in _h: errors.append(f'M.02 Part B {_pub}: Part B poster or og:image missing')
_m2pb = list((ROOT/'media/images/attention').glob('developing-attentional-control.*'))
if len(_m2pb) != 1: errors.append(f'M.02 Part B poster should be stored once, found {len(_m2pb)}')


# M.02 educational video: published embed, direct link, verbatim description, apps placeholder unchanged
if _m2.exists():
    _h = _m2.read_text(encoding='utf-8')
    _v = _h[_h.find('<section class="m01-video"'):]
    _v = _v[:_v.find('</section>')]
    for _need in ['<iframe src="https://www.youtube-nocookie.com/embed/lpjI2YWsHTA"', 'allowfullscreen', 'loading="lazy"', 'referrerpolicy="strict-origin-when-cross-origin"',
                  'href="https://youtu.be/lpjI2YWsHTA"', 'Javed Alam (@jalam1001) / Human Vitality', 'English narration with Hindi subtitles.',
                  'Educational film, not medical advice. Sudden, progressive or impairing concentration problems deserve professional assessment.',
                  'Who is spending your attention right now?', '<details class="video-chapters">']:
        if _need not in _v: errors.append(f'M.02 educational video: missing {_need}')
    if 'autoplay' in _v: errors.append('M.02 educational video: autoplay present')
    if 'Under development' in _v: errors.append('M.02 educational video: placeholder still present')
# M.04 Reasoning and Executive Function — Part A — Knowledge integration (canonical module architecture)
_M4 = ROOT/'mental/m-04-reasoning-and-executive-function'
_m4 = _M4/'index.html'
if not _m4.exists(): errors.append('M.04 landing missing')
else:
    _h = _m4.read_text(encoding='utf-8')
    for _need in ['<div class="layout">', 'class="m01-nav"', '<div class="m01-parts">', 'class="m01-part-card part-a"', 'class="m01-part-card part-b"',
                  'id="part-a"', 'id="part-b"', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"', 'href="knowledge-short.html"',
                  'href="knowledge.html"', 'href="knowledge-references.html"', 'Part A — Knowledge', 'Part B — Action',
                  'media/images/reasoning/reasoning-and-executive-function.png', 'media/images/reasoning/think-reason-decide-act.png', 'data-slot="interactive-applications"',
                  'data-video-status="published"', 'youtube-nocookie.com/embed/GejfJkw8VnM', 'Part A, Part B &amp; educational video published']:
        if _need not in _h: errors.append(f'M.04 landing: canonical module element missing {_need}')
    if 'noindex' in _h: errors.append('M.04 landing: published module should not be noindex')
    if 'class="toc"' in _h: errors.append('M.04 landing: table of contents present (canonical landing has none)')
    _order = [_h.find(x) for x in ['class="m01-nav"', '<div class="m01-parts">', 'id="educational-video"', 'id="apps"', 'id="related-knowledge"']]
    if _order != sorted(_order): errors.append(f'M.04 landing: section order differs from canonical order {_order}')
for _f in ['index.html', 'knowledge-short.html', 'knowledge.html', 'knowledge-references.html', 'action-short.html', 'action.html', 'action-references.html']:
    _p = _M4/_f
    if not _p.exists(): errors.append(f'M.04 page missing {_f}'); continue
    _h = _p.read_text(encoding='utf-8')
    _m = re.search(r'<nav class="m01-nav" aria-label="M\.04 Reasoning and Executive Function publications">(.*?)</nav>', _h, re.S)
    if not _m: errors.append(f'M.04 {_f}: canonical module sub-navigation missing'); continue
    for _lab in ['M.04 Reasoning and Executive Function overview', 'Part A · Short form', 'Part A · Long form', 'Part A · References', 'Part B · Short form', 'Part B · Long form', 'Part B · References', 'Educational video']:
        if _lab not in _m.group(1): errors.append(f'M.04 {_f}: sub-navigation missing "{_lab}"')
    if f'href="{_f}" aria-current="page"' not in _m.group(1): errors.append(f'M.04 {_f}: sub-navigation current page not marked')
    if _h.count('<h1') != 1: errors.append(f'M.04 {_f}: expected exactly one h1, found {_h.count("<h1")}')
for _src, _pub in [('knowledge-short', 'knowledge-short.html'), ('knowledge-long', 'knowledge.html'), ('knowledge-references', 'knowledge-references.html')]:
    _sp = ROOT/f'content/m-04/{_src}.source.html.txt'; _pp = _M4/_pub
    if not _sp.exists() or not _pp.exists(): errors.append(f'M.04 Part A {_pub}: source or page missing'); continue
    _t = _sp.read_text(encoding='utf-8'); _b = _t[re.search(r'<body[^>]*>', _t).end():_t.rfind('</body>')]
    _h = _pp.read_text(encoding='utf-8')
    if _b not in _h: errors.append(f'M.04 Part A {_pub}: supplied content not preserved verbatim')
    if 'noindex' in _h: errors.append(f'M.04 Part A {_pub}: noindex')
    if 'media/images/reasoning/reasoning-and-executive-function.png' not in _h or 'og:image' not in _h: errors.append(f'M.04 Part A {_pub}: poster or og:image missing')
_m4p = list((ROOT/'media/images/reasoning').glob('reasoning-and-executive-function.*'))
if len(_m4p) != 1: errors.append(f'M.04 Part A poster should be stored once, found {len(_m4p)}')

# M.04 educational video: published embed, direct link, verbatim description, apps placeholder unchanged
if _m4.exists():
    _h = _m4.read_text(encoding='utf-8')
    if _h.count('id="educational-video"') != 1: errors.append('M.04 landing: expected exactly one #educational-video section')
    _v = _h[_h.find('<section class="m01-video"'):]
    _v = _v[:_v.find('</section>')]
    for _need in ['<iframe src="https://www.youtube-nocookie.com/embed/GejfJkw8VnM"', 'allowfullscreen', 'loading="lazy"', 'referrerpolicy="strict-origin-when-cross-origin"',
                  'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"',
                  'href="https://youtu.be/GejfJkw8VnM"', 'Javed Alam (@jalam1001) / Human Vitality', 'English narration with Hindi subtitles.',
                  'Educational film, not medical advice.', 'What evidence would change your mind?', '<details class="video-chapters">']:
        if _need not in _v: errors.append(f'M.04 educational video: missing {_need}')
    if 'autoplay' in _v: errors.append('M.04 educational video: autoplay present')
    if 'Under development' in _v: errors.append('M.04 educational video: placeholder still present')
    if 'data-slot="interactive-applications"' not in _h: errors.append('M.04 landing: interactive applications placeholder missing')
# v0.3.1: no outdated v0.1.0 Mental labels/URLs outside redirect pages; footer version consistent
OLD_URLS = ['m-03-cognitive-processing-speed', 'm-05-learning-and-neuroplasticity', 'm-06-emotional-and-psychological-well-being',
            'm-07-sensory-and-perceptual-performance', 'm-08-cognitive-aging-and-neurological-decline']
OLD_LABELS = ['Cognitive Processing Speed', 'Learning and Neuroplasticity', 'Emotional and Psychological Well-being',
              'Sensory and Perceptual Performance', 'Cognitive Aging and Neurological Decline']
for p_ in pages:
    nm = p_.relative_to(ROOT).as_posix()
    if nm in REDIRECTS: continue
    h_ = p_.read_text()
    for o in OLD_URLS + OLD_LABELS:
        if o in h_: errors.append(f'{nm}: outdated Mental Performance reference "{o}"')
t_ = (ROOT/'data/nodes.json').read_text()
for o in OLD_URLS + OLD_LABELS:
    if o in t_: errors.append(f'data/nodes.json: outdated Mental Performance reference "{o}"')
for p_ in pages:
    if 'Version 0.3.2' not in p_.read_text(): errors.append(f'{p_.relative_to(ROOT)}: footer does not show Version 0.3.2')
if 'id="references"' not in long_h: errors.append('M.03 long form: missing #references anchor')
if 'reopening-learning-windows.html#references' not in short_h: errors.append('M.03 short form: missing direct references link')
if 'href="reopening-learning-windows.html"' not in short_h: errors.append('M.03 short form: missing long-form link')
if 'href="reopening-learning-windows-short.html"' not in long_h: errors.append('M.03 long form: missing short-form link')
posters = list((ROOT/'media/images/learning').glob('reopening-learning-windows.*'))
if len(posters) != 1: errors.append(f'M.03 poster should be stored once, found {len(posters)}')
kn=[p for p in pages if re.search(r'knowledge/k-', p.relative_to(ROOT).as_posix())]
if len(kn)!=16: errors.append(f'expected 16 supporting nodes, found {len(kn)}')
if len(mods)!=9: errors.append(f'expected 9 physical capability module pages, found {len(mods)}')
# metadata checks
data=json.loads((ROOT/'data/nodes.json').read_text()); rels=json.loads((ROOT/'data/relationships.json').read_text())
req=["id","title","description","node_type","parent_node","canonical_url","publication_status","created_date","last_updated_date","keywords","tags","related_nodes","relationship_types","research_references","evidence_assessments","associated_media_and_applications"]
ids=set()
for n in data['nodes']:
    for k in req:
        if k not in n: errors.append(f'node {n.get("id")}: missing metadata {k}')
    if n['id'] in ids: errors.append(f'duplicate id {n["id"]}')
    ids.add(n['id'])
    if not n.get('external'):
        path=n['canonical_url'][len(BASE):]
        f=ROOT/path/('index.html' if path.endswith('/') or path=='' else '')
        if path and not path.endswith('/'): f=ROOT/path
        if not f.exists(): errors.append(f'node {n["id"]}: canonical file missing {f}')
for r in rels['relationships']:
    if r['source'] not in ids or r['target'] not in ids: errors.append(f'relationship {r["id"]}: unknown node')
    if r['type'] not in rels['relationship_types']: errors.append(f'relationship {r["id"]}: unknown type {r["type"]}')
    if r.get('evidence_qualifier') not in rels['evidence_qualifiers']: errors.append(f'relationship {r["id"]}: missing/unknown evidence_qualifier')

# sitemap consistency
sm=(ROOT/'sitemap.xml').read_text()
locs=set(re.findall(r'<loc>(.*?)</loc>', sm))
indexable=set()
for p,x in parsed.items():
    if p.name=='404.html': continue
    if 'noindex' not in x.meta.get('robots',''): indexable.add(x.canonical)
if locs!=indexable:
    errors.append(f'sitemap mismatch: in sitemap not indexable {sorted(locs-indexable)}; indexable not in sitemap {sorted(indexable-locs)}')
for n in data['nodes']:
    if not n.get('external') and bool(n.get('indexable')) != (n['canonical_url'] in locs):
        errors.append(f'node {n["id"]}: indexable flag disagrees with sitemap')
rb=(ROOT/'robots.txt').read_text()
if BASE+'sitemap.xml' not in rb: errors.append('robots.txt does not reference sitemap')

# master index lists every node
mi=(ROOT/'navigation/index.html').read_text()
for n in data['nodes']:
    if n['canonical_url'].replace(BASE,'') not in mi and n['canonical_url'] not in mi and n['id']!='NAV.INDEX':
        errors.append(f'master index missing {n["id"]}')

if broken: errors += [f'broken link: {b}' for b in broken]
print(f'Pages checked: {len(pages)}; internal links/resources checked: {internal_checked}; broken: {len(broken)}')
print(f'Physical capability modules: {len(mods)}; Mental functional sections (M.02-M.10): {len(MENTAL_SECTIONS)}; supporting knowledge nodes: {len(kn)}; metadata nodes: {len(data["nodes"])}; relationships: {len(rels["relationships"])}')
print(f'Sitemap URLs ({len(locs)}): ' + ', '.join(sorted(u.replace(BASE,"/") for u in locs)))

# ---- Research Articles & Interactive Data: Diabetes Across the World ----
_rd = ROOT/'research/diabetes-across-the-world'
_art = _rd/'index.html'
_snap_p = _rd/'data/diabetes-prevalence-2024.json'
_chart = _rd/'diabetes-prevalence-flags-2024.png'
_atlas = _rd/'diabetes_atlas_v3.html'
for _p in (_art, _snap_p, _chart, _atlas, ROOT/'research/index.html'):
    if not _p.exists(): errors.append(f'research: missing {_p.relative_to(ROOT)}')
if _art.exists() and _snap_p.exists():
    _h = _art.read_text(encoding='utf-8')
    if not re.search(r'<h1>Diabetes Across the World</h1>\s*<div class="research-charts">\s*<figure class="hv-poster research-lead" id="chart-top15">\s*<a [^>]*>\s*<img [^>]*diabetes-prevalence-top15-2024\.png', _h):
        errors.append('research article: Global Top 15 lead chart is not immediately below <h1>Diabetes Across the World</h1>')
    _intro = ("Diabetes is a global health challenge, but its prevalence varies considerably across countries. "
              "Absolute patient counts are strongly influenced by population size and therefore provide limited insight into comparative prevalence. "
              "This article presents standardized diabetes prevalence through a comparative country chart and an interactive world map, "
              "allowing readers to explore geographical differences using a consistent data source.")
    if _intro not in _h: errors.append('research article: PRD introduction text missing or altered')
    if 'diabetes_atlas_v3.html' not in _h or '<iframe' not in _h: errors.append('research article: atlas iframe missing')
    for _need in ['og:image', 'og:image:width', 'og:image:height', 'og:image:alt', 'twitter:card" content="summary_large_image', 'twitter:image', 'December 25, 2026', 'https://diabetesatlas.org/', 'https://data.worldbank.org/indicator/SH.STA.DIAB.ZS', 'https://api.worldbank.org/v2/country/all/indicator/SH.STA.DIAB.ZS']:
        if _need not in _h: errors.append(f'research article: missing {_need}')
    if 'noindex' in _h: errors.append('research article: noindex')
    _snap = json.loads(_snap_p.read_text(encoding='utf-8'))
    _by = {c['iso3']: c for c in _snap['countries']}
    if any(c['value'] == 0 for c in _snap['countries']): errors.append('snapshot: zero value present')
    if any(a in _by for a in _snap.get('aggregates_excluded', [])): errors.append('snapshot: aggregate included among countries')
    _sel = ["PAK","EGY","USA","TUR","CHN","MEX","THA","JPN","BGD","BRA","DEU","IDN","IND","IRN","RUS"]
    _labels = {"USA":"USA","TUR":"Türkiye","EGY":"Egypt","IRN":"Iran","RUS":"Russia"}
    for _iso in _sel:
        _c = _by.get(_iso)
        if not _c or _c['value'] is None:
            errors.append(f'chart country {_iso} missing from snapshot'); continue
        _lab = _labels.get(_iso, _c['name'])
        if f'<td>{_lab}</td><td>{_c["value"]:.1f}%</td>' not in _h:
            errors.append(f'research article: chart table value for {_lab} does not match snapshot {_c["value"]}')
    if _atlas.exists():
        _a = _atlas.read_text(encoding='utf-8')
        if 'data/diabetes-prevalence-2024.json' not in _a: errors.append('atlas: does not load local snapshot')
        if "fetch('https://api.worldbank.org" in _a: errors.append('atlas: still fetches live API')
    _rej = ['13.74','11.34','11.16','10.98','10.43','10.38','8.88','8.70','8.00','7.84','7.67','7.21','6.19','5.96','5.23']
    for _p in (_art, _atlas, ROOT/'research/index.html', _snap_p):
        if _p.exists():
            _t = _p.read_text(encoding='utf-8')
            for _r in _rej:
                if re.search(r'(?<![\d.])' + re.escape(_r) + r'\s*%', _t):
                    errors.append(f'{_p.relative_to(ROOT)}: rejected video-derived value {_r}%')
    for _p in sorted(ROOT.rglob('*.html')):
        if 'templates' in _p.parts or _p.name == 'diabetes_atlas_v3.html': continue
        if '>Research</a></li>' not in _p.read_text(encoding='utf-8') or 'href=' not in _p.read_text(encoding='utf-8'):
            errors.append(f'{_p.relative_to(ROOT)}: main navigation lacks Research')
        elif _p.read_text(encoding='utf-8').count('>Research</a></li>') != 1:
            errors.append(f'{_p.relative_to(ROOT)}: duplicate Research link in navigation')
    if BASE + 'research/diabetes-across-the-world/' not in (ROOT/'sitemap.xml').read_text():
        errors.append('sitemap: research article missing')
    if _chart.exists():
        _b = _chart.read_bytes()
        _w = int.from_bytes(_b[16:20], 'big'); _hh = int.from_bytes(_b[20:24], 'big')
        if _w < 1080 or _hh < 1920: errors.append(f'chart: resolution too low {_w}x{_hh}')


    # ---- Upgrade: two stacked charts, 11.1% benchmark, interpretation ----
    _top_png = _rd/'diabetes-prevalence-top15-2024.png'
    if not _top_png.exists(): errors.append('research: missing diabetes-prevalence-top15-2024.png')
    _man_p = _rd/'data/chart-manifest.json'
    if not _man_p.exists():
        errors.append('research: missing data/chart-manifest.json')
    else:
        _man = json.loads(_man_p.read_text(encoding='utf-8'))
        _avail = sorted([c for c in _snap['countries'] if c['value'] is not None], key=lambda c: (-c['value'], c['name']))
        _cut = _avail[14]['value']
        _exp, _rk, _pv = [], 0, None
        for _i, _c in enumerate(_avail, 1):
            if _c['value'] != _pv: _rk, _pv = _i, _c['value']
            if _c['value'] >= _cut: _exp.append((_rk, _c['iso3'], _c['value']))
        _got = [(r['rank'], r['iso3'], r['value']) for r in _man['top15']['rows']]
        if _got != _exp: errors.append(f'top 15 chart manifest does not match snapshot calculation: {_got} vs {_exp}')
        _ties = [r for r in _man['top15']['rows'] if r['tied']]
        if sorted(r['iso3'] for r in _ties) != ['KIR', 'QAT'] or any(r['rank'] != 5 for r in _ties):
            errors.append('top 15 tie handling: expected Kiribati and Qatar tied at rank 5')
        _sel_rows = sorted([(_labels.get(i, _by[i]['name']), _by[i]['value']) for i in _sel])
        _man_sel = sorted((r['name'], r['value']) for r in _man['selected15']['rows'])
        if _man_sel != _sel_rows: errors.append('selected chart manifest does not match snapshot')
        if _man.get('benchmark', {}).get('value') != 11.1: errors.append('chart manifest: benchmark is not 11.1')
        for _key, _png in (('top15', _top_png), ('selected15', _chart)):
            if _png.exists():
                _b = _png.read_bytes()
                if (int.from_bytes(_b[16:20], 'big'), int.from_bytes(_b[20:24], 'big')) != (_man[_key]['width'], _man[_key]['height']):
                    errors.append(f'{_png.name}: dimensions differ from chart manifest')
    for _rk, _iso3, _v in [(r['rank'], r['iso3'], r['value']) for r in (json.loads(_man_p.read_text(encoding='utf-8'))['top15']['rows'] if _man_p.exists() else [])]:
        pass
    _i1, _i2 = _h.find('id="chart-top15"'), _h.find('id="chart-selected"')
    if not (0 < _i1 < _i2 < _h.find('<p class="lede">')): errors.append('research article: charts are not stacked in order before the introduction')
    if 'class="research-charts"' not in _h or '.research-charts{display:block}' not in _h or '.research-lead{display:block' not in _h:
        errors.append('research article: vertical stacking CSS missing')
    if re.search(r'\.research-(charts|lead)[^{]*\{[^}]*(grid|flex)', _h): errors.append('research article: chart container uses grid/flex')
    for _png in ('diabetes-prevalence-top15-2024.png', 'diabetes-prevalence-flags-2024.png'):
        if f'<a href="{_png}" download>Download PNG</a>' not in _h: errors.append(f'research article: Download PNG link missing for {_png}')
    if 'og:image" content="' + BASE + 'research/diabetes-across-the-world/diabetes-prevalence-top15-2024.png"' not in _h:
        errors.append('research article: og:image is not the Global Top 15 lead chart')
    if 'twitter:image" content="' + BASE + 'research/diabetes-across-the-world/diabetes-prevalence-top15-2024.png"' not in _h:
        errors.append('research article: twitter:image is not the Global Top 15 lead chart')
    for _m in re.finditer(r'<img [^>]*src="(diabetes-prevalence-[^"]+\.png)"[^>]*alt="([^"]*)"', _h):
        if '11.1%' not in _m.group(2): errors.append(f'research article: alt text of {_m.group(1)} lacks the 11.1% benchmark')
    _ii, _im = _h.find('id="interpretation"'), _h.find('id="map-heading"')
    if not (0 < _h.find('<p class="lede">') < _ii < _im): errors.append('research article: Interpretation of Findings missing or not between introduction and map')
    for _need in ['Pakistan has the highest value in the dataset (31.4%)', 'Egypt (22.4%)', 'India (10.5%)', 'global benchmark of 11.1%']:
        if _need not in _h: errors.append(f'interpretation: missing {_need}')
    if 'https://diabetesatlas.org/data-by-location/global/' not in _h: errors.append('methodology: IDF global estimates link missing')
    if 'utm_' in _h: errors.append('research article: utm parameter in a link')
    if 'WLD aggregate computes 10.8%' not in _h: errors.append('methodology: WLD 10.8% transparency note missing')
    if '11.1%' not in _h: errors.append('research article: 11.1% benchmark missing')
    if _atlas.exists():
        _a2 = _atlas.read_text(encoding='utf-8')
        for _need in ['BENCHMARK=11.1', 'above global benchmark (11.1%)', 'below global benchmark (11.1%)']:
            if _need not in _a2: errors.append(f'atlas: missing {_need}')


# ---- Research section: three projects, homepage entry, card images ----
import struct as _struct
_reg_p = ROOT/'data/research_projects.json'
if not _reg_p.exists():
    errors.append('research: missing data/research_projects.json')
else:
    _reg = json.loads(_reg_p.read_text(encoding='utf-8'))['projects']
    _expect = [
        ('Diabetes Across the World', 'Global diabetes prevalence, geographical distribution, statistical analysis and interactive data visualizations.', 'diabetes-across-the-world/', False, 'assets/diabetes-across-the-world-card.png'),
        ('Virtual Light Panel', 'Scientific knowledge and interactive experimental tools investigating the relationship between light, human physiology and health.', 'https://jalam1001.github.io/virtual-light-panel/', True, 'assets/virtual-light-panel-card.png'),
        ('Virtual Sound Laboratory', 'Scientific knowledge and interactive experiments investigating human hearing, neural entrainment, musical affinity and the therapeutic potential of acoustic stimulation.', 'https://jalam1001.github.io/virtual-sound-lab/', True, 'assets/virtual-sound-lab-card.png'),
    ]
    if len(_reg) < 3: errors.append('research registry: fewer than 3 projects')
    for _i, (_title, _desc, _href, _ext, _img) in enumerate(_expect):
        if _i >= len(_reg): break
        _pr = _reg[_i]
        if _pr.get('title') != _title: errors.append(f'research registry: project {_i+1} title')
        if _pr.get('description') != _desc: errors.append(f'research registry: {_title} description')
        if _pr.get('href') != _href: errors.append(f'research registry: {_title} link')
        if bool(_pr.get('external')) != _ext: errors.append(f'research registry: {_title} external flag')
        if _pr.get('image') != _img: errors.append(f'research registry: {_title} image')
    _ri = (ROOT/'research/index.html').read_text(encoding='utf-8')
    if 'noindex' in _ri: errors.append('research index: noindex')
    if BASE + 'research/' not in (ROOT/'sitemap.xml').read_text(): errors.append('sitemap: research index missing')
    for _title, _desc, _href, _ext, _img in _expect:
        if _title not in _ri: errors.append(f'research index: missing {_title}')
        if _desc not in _ri: errors.append(f'research index: missing description for {_title}')
        if f'href="{_href}"' not in _ri: errors.append(f'research index: missing link {_href}')
        if f'src="{_img}"' not in _ri: errors.append(f'research index: missing image {_img}')
        _ip = ROOT/'research'/ _img
        if not _ip.exists():
            errors.append(f'research: missing {_img}')
        else:
            _b = _ip.read_bytes()
            _w = int.from_bytes(_b[16:20], 'big'); _h = int.from_bytes(_b[20:24], 'big')
            if (_w, _h) != (1200, 675): errors.append(f'{_img}: expected 1200x675, got {_w}x{_h}')
        if _ext:
            if f'href="{_href}" target="_blank" rel="noopener noreferrer"' not in _ri:
                errors.append(f'research index: {_title} external link missing target=_blank rel=noopener noreferrer')
    if _ri.count('loading="lazy"') < 3: errors.append('research index: project images should use loading=lazy')
    if 'Interactive Research Laboratories' in _ri: errors.append('research index: duplicate laboratories section remains')
    _home = (ROOT/'index.html').read_text(encoding='utf-8')
    if 'class="entry research" href="research/"' not in _home: errors.append('homepage: Research major area missing')
    if 'class="entry mental" href="mental/"' not in _home or 'class="entry physical" href="physical/"' not in _home:
        errors.append('homepage: Mental or Physical entry missing')
    for _p in sorted(ROOT.rglob('*.html')):
        if 'templates' in _p.parts or _p.name == 'diabetes_atlas_v3.html': continue
        _nav = _p.read_text(encoding='utf-8')
        _m = re.search(r'<nav class="primary-nav".*?</nav>', _nav, re.S)
        if not _m or '>Research</a>' not in _m.group(0):
            errors.append(f'{_p.relative_to(ROOT)}: primary navigation lacks Research')
        elif _m.group(0).count('>Research</a>') != 1:
            errors.append(f'{_p.relative_to(ROOT)}: duplicate Research in primary navigation')

for w in warnings: print('WARN', w)
for e in errors: print('ERROR', e)
print('RESULT:', 'PASS' if not errors else f'FAIL ({len(errors)} errors)')
sys.exit(1 if errors else 0)

# M.04 Part B — Action integration: Part B card live; Part B sources verbatim
if _m4.exists():
    _h = _m4.read_text(encoding='utf-8')
    _pb = _h[_h.find('class="m01-part-card part-b"'):_h.find('id="educational-video"')]
    if 'Under development' in _pb or 'placeholder' in _pb: errors.append('M.04 landing: Part B card still contains a placeholder')
    for _need in ['href="action-short.html"', 'href="action.html"', 'href="action-references.html"', 'think-reason-decide-act.png']:
        if _need not in _pb: errors.append(f'M.04 landing: Part B card missing {_need}')
    for _need in ['data-slot="interactive-applications"', 'data-video-status="forthcoming"']:
        if _need not in _h: errors.append(f'M.04 landing: video/apps placeholder missing {_need}')
for _src, _pub in [('action-short', 'action-short.html'), ('action-long', 'action.html'), ('action-references', 'action-references.html')]:
    _sp = ROOT/f'content/m-04/{_src}.source.html.txt'; _pp = _M4/_pub
    if not _sp.exists() or not _pp.exists(): errors.append(f'M.04 Part B {_pub}: source or page missing'); continue
    _t = _sp.read_text(encoding='utf-8')
    _m = re.search(r'<body[^>]*>', _t)
    _b = _t[_m.end():_t.rfind('</body>')] if _m else _t[_t.rindex('</style>') + len('</style>'):_t.rfind('</html>')]
    _h = _pp.read_text(encoding='utf-8')
    if _b not in _h: errors.append(f'M.04 Part B {_pub}: supplied content not preserved verbatim')
    if 'noindex' in _h: errors.append(f'M.04 Part B {_pub}: noindex')
    if 'media/images/reasoning/think-reason-decide-act.png' not in _h or 'og:image' not in _h: errors.append(f'M.04 Part B {_pub}: Part B poster or og:image missing')
_m4pb = list((ROOT/'media/images/reasoning').glob('think-reason-decide-act.*'))
if len(_m4pb) != 1: errors.append(f'M.04 Part B poster should be stored once, found {len(_m4pb)}')
