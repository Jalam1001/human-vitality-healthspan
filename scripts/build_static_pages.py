#!/usr/bin/env python3
"""Write the hand-authored (editorial) pages using the shared chrome from build.py.
Re-run after changing header/footer so these pages stay consistent: python3 scripts/build_static_pages.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
BY, E, BASE = B.BY, B.E, B.BASE

def mods(parent): return [m for m in B.NODES if m["node_type"]=="capability_module" and m["parent_node"]==parent]

def home():
    n = BY["HV.00"]; rel = ""
    title = "Human Vitality — Health, Healthy Aging and Human Performance"
    desc = "An open, evidence-oriented knowledge system on human vitality, healthy aging and healthspan, organized around mental performance and physical performance."
    mlist = ", ".join(m["title"].lower() for m in mods("MENTAL"))
    plist = ", ".join(m["title"].lower() for m in mods("PHYSICAL"))
    body = f'''<h1>The Science and Practice of Human Vitality</h1>
<p class="lede">An open, evidence-oriented and continuously expanding knowledge system focused on mental performance, physical performance, healthy aging, vitality and healthspan.</p>
<p class="meta-line">By {B.AUTHOR} · Created <time datetime="{n["created_date"]}">{B.fmt_date(n["created_date"])}</time> · Last updated <time datetime="{n["last_updated_date"]}">{B.fmt_date(n["last_updated_date"])}</time></p>

<section aria-labelledby="explore">
<h2 id="explore">Explore the three major areas</h2>
<div class="entry-points three-areas">
  <a class="entry mental" href="mental/"><span class="eyebrow" style="color:#e3e4f7">Primary branch 1</span><h3>Mental Performance</h3><p>Ten functional objectives: memory, attention, learning, reasoning, mental energy, stress regulation, sleep, mood, neurological function and cognitive longevity.</p><span class="cta">Enter Mental Performance →</span></a>
  <a class="entry physical" href="physical/"><span class="eyebrow" style="color:#dcf1ec">Primary branch 2</span><h3>Physical Performance</h3><p>Strength, power, muscle and bone, endurance, mobility, balance, metabolism, recovery and functional independence.</p><span class="cta">Enter Physical Performance →</span></a>
  <a class="entry research" href="research/"><span class="eyebrow" style="color:#f6efe4">Major area 3</span><h3>Research</h3><p>Research articles, interactive data and experimental laboratories, including Diabetes Across the World, the Virtual Light Panel and the Virtual Sound Laboratory.</p><span class="cta">Enter Research →</span></a>
</div>
<nav aria-label="Navigation tools"><p class="eyebrow">Navigation tools</p>
<ul class="utilities"><li><a href="navigation/">Master Index</a></li><li><a href="navigation/knowledge-map.html">Knowledge Map</a></li><li><a href="navigation/search.html">Search</a></li></ul></nav>
</section>

<section aria-labelledby="who-definition">
<h2 id="who-definition">The World Health Organization definition of health</h2>
<p>The Constitution of the World Health Organization states: <q>Health is a state of complete physical, mental and social well-being and not merely the absence of disease or infirmity.</q> (<a href="https://www.who.int/about/governance/constitution" rel="noopener">WHO Constitution</a>). This definition places well-being, not merely the absence of illness, at the centre of health, and it names both physical and mental well-being.</p>
</section>

<section aria-labelledby="functional-definition">
<h2 id="functional-definition">Our functional definition of health</h2>
<p>For this project, health is also understood functionally: the sustained capacity of a person to think clearly, learn, regulate emotions, move, exert strength and endurance, adapt to physical and mental demands, and live independently. A functional view asks not only whether disease is present, but how well a person can perform the mental and physical activities that make up daily life.</p>
</section>

<section aria-labelledby="complex-system">
<h2 id="complex-system">The human body as a living complex dynamic system</h2>
<p>The human body is regarded here as a living complex dynamic system whose components continuously communicate, interact, regulate, adapt and respond to environmental influences. Cells, tissues, organs and physiological systems exchange signals; behaviour and environment feed back into biology. Understanding performance therefore requires attention to interactions, not only to isolated parts.</p>
</section>

<section aria-labelledby="mental-physical">
<h2 id="mental-physical">Mental and physical performance</h2>
<p>Human capability is expressed through two complementary domains. <a href="mental/">Mental performance</a> includes {E(mlist)}. <a href="physical/">Physical performance</a> includes {E(plist)}. The two domains influence one another and are supported by shared biology.</p>
</section>

<section aria-labelledby="aging">
<h2 id="aging">Aging, lifespan and healthspan</h2>
<p>Lifespan is the length of life. Healthspan is the period of life spent in good health and functional capability. Healthy aging aims to narrow the gap between the two, so that more years are lived with preserved mental and physical performance, independence and quality of life.</p>
</section>

<section aria-labelledby="vitality">
<h2 id="vitality">Vitality, resilience and adaptive capacity</h2>
<p>Vitality describes the energy and capacity to engage fully in life. Resilience is the ability to withstand and recover from challenges, and adaptive capacity is the ability to adjust to changing demands. Together they describe how well a living system maintains and restores its function over time.</p>
</section>

<section aria-labelledby="measuring">
<h2 id="measuring">Measuring, preserving and improving human performance</h2>
<p>The governing philosophy of this project is: <em>organize around human objectives, explain through biology, recommend through scientific evidence and evaluate through measurable performance.</em> Each capability can be assessed with objective measurements and functional baselines, interpreted through biological mechanisms, addressed through practical strategies supported by evidence, and tracked over time.</p>
</section>

<section aria-labelledby="navigating">
<h2 id="navigating">How to navigate the knowledge space</h2>
<ul>
<li>Start with one of the two primary branches above, then open a capability module. Every module follows the same seven sections.</li>
<li>Use the <strong>Home</strong> link in the header of every page to return here, and the breadcrumbs to see where you are.</li>
<li>Use <strong>Previous</strong> and <strong>Next</strong> at the bottom of pages for guided sequential reading.</li>
<li>Follow contextual links within modules to shared supporting knowledge, and back again.</li>
<li>Use the <a href="navigation/">Master Index</a> to reach any node directly, the <a href="navigation/knowledge-map.html">Knowledge Map</a> to see how nodes connect, or <a href="navigation/search.html">Search</a> to find a topic.</li>
<li>Pages marked <span class="badge badge-dev">Under development</span> are structural scaffolds; reviewed content will be added progressively.</li>
</ul>
</section>

<aside class="secondary-infra" aria-labelledby="supporting-infra">
<h2 id="supporting-infra">Supporting infrastructure</h2>
<p>These collections support the two primary branches and are not separate subject branches:</p>
<ul>
<li><a href="knowledge/">Shared Supporting Knowledge</a> — biological, environmental and practice topics maintained in one canonical location each.</li>
<li><a href="research/">Research Library</a> — scientific papers, summaries and evidence assessments.</li>
<li><a href="applications/">Applications and Resources</a> — existing interactive applications, calculators and media.</li>
<li><a href="navigation/evidence-framework.html">Evidence Framework</a> — how evidence is classified and qualified.</li>
</ul>
</aside>
<aside class="secondary-infra" aria-labelledby="related-projects">
<h2 id="related-projects">Related projects</h2>
<p>Interactive laboratories by the project owner, linked and reused rather than recreated:</p>
<ul>
<li><a class="ext" rel="noopener" href="https://jalam1001.github.io/virtual-light-panel/">Virtual Light Panel</a> — a software-defined optical instrument and programmable light panel for research.</li>
<li><a class="ext" rel="noopener" href="https://jalam1001.github.io/virtual-sound-lab/">Virtual Sound Laboratory</a> — an open, browser-based scientific laboratory on sound, human physiology, health and vitality.</li>
<li><a class="ext" rel="noopener" href="https://jalam1001.github.io/pocket-sound-lab/">Pocket Sound Lab</a> — an offline scientific sound analysis and research laboratory for the phone or browser.</li>
</ul>
</aside>
<p class="disclaimer">Educational resource only; not a substitute for individualized medical diagnosis or treatment.</p>'''
    toc = [("explore","Explore the three major areas"),("who-definition","WHO definition of health"),("functional-definition","Our functional definition of health"),
           ("complex-system","The body as a complex dynamic system"),("mental-physical","Mental and physical performance"),("aging","Aging, lifespan and healthspan"),
           ("vitality","Vitality, resilience and adaptive capacity"),("measuring","Measuring, preserving and improving performance"),("navigating","How to navigate")]
    B.write("index.html", B.page(rel, n, title, desc, body, ["HV.00"], toc=toc))

def search():
    n = BY["NAV.SEARCH"]; rel = B.path_of(n)
    title = "Search the Knowledge Space | Human Vitality"
    desc = "Search Human Vitality for mental and physical performance modules, supporting knowledge nodes, applications and navigation pages."
    body = '''<p class="eyebrow">Navigation</p>
<h1>Search</h1>
<p class="lede">Find capability modules, supporting knowledge nodes, applications and pages by title, identifier (for example M.01 or K.15) or keyword.</p>
<form class="search-form" id="search-form" role="search" action="search.html" method="get">
<label for="q"><span class="visually-hidden">Search terms</span></label>
<input type="search" id="q" name="q" placeholder="e.g. memory, mitochondria, P.04" autocomplete="off">
<button type="submit">Search</button>
</form>
<fieldset class="filters"><legend>Include</legend>
<label><input type="checkbox" name="type" value="modules" checked> Capability modules</label>
<label><input type="checkbox" name="type" value="supporting" checked> Supporting knowledge</label>
<label><input type="checkbox" name="type" value="pages" checked> Branches and pages</label>
<label><input type="checkbox" name="type" value="applications" checked> Applications</label>
</fieldset>
<p id="search-status" role="status" aria-live="polite">Loading search index…</p>
<ul id="search-results"></ul>
<noscript><p class="notice">Search needs JavaScript. Without it, please use the <a href="./">Master Index</a>, which lists every node.</p></noscript>'''
    B.write(rel, B.page(rel, n, title, desc, body, ["HV.00","NAV.SEARCH"], extra_js=("search.js",)))

def kmap():
    n = BY["NAV.MAP"]; rel = B.path_of(n)
    title = "Interactive Knowledge Map | Human Vitality"
    desc = "Interactive map of the Human Vitality knowledge network: two primary branches, 17 capability modules and 16 shared supporting knowledge nodes, generated from structured metadata."
    def li(x):
        dev = ' <span class="badge badge-dev">Under development</span>' if x["publication_status"]=="under_development" else ""
        ext = ' class="ext" rel="noopener"' if x.get("external") else ""
        return f'<li><a href="{B.link(rel,x)}"{ext}><span class="node-id">{x["id"]}</span>{E(x["title"])}</a>{dev}</li>'
    ks = [k for k in B.NODES if k["node_type"]=="supporting_knowledge"]
    apps = [a for a in B.NODES if a["node_type"]=="application"]
    body = f'''<p class="eyebrow">Navigation</p>
<h1>Interactive Knowledge Map</h1>
<p class="lede">A visual overview of the knowledge network, generated directly from <a href="../data/nodes.json">nodes.json</a> and <a href="../data/relationships.json">relationships.json</a>. New nodes added to the metadata appear automatically.</p>
<div class="map-toolbar" role="toolbar" aria-label="Map controls">
<button type="button" id="map-zoom-in" aria-label="Zoom in">+ Zoom in</button>
<button type="button" id="map-zoom-out" aria-label="Zoom out">− Zoom out</button>
<button type="button" id="map-reset">Reset view</button>
<label for="map-filter-select">Show:</label>
<select id="map-filter-select"><option value="all">All branches</option><option value="mental">Mental Performance + supporting</option><option value="physical">Physical Performance + supporting</option><option value="supporting">Supporting knowledge only</option></select>
<label><input type="checkbox" data-filter="apps" id="map-show-apps"> Existing applications</label>
</div>
<div class="map-wrap"><svg id="map-svg" role="group" aria-labelledby="map-svg-title" aria-describedby="map-instructions"></svg></div>
<p class="map-hint" id="map-instructions">Click or tap a node to see details; double-click or double-tap to open its page. Drag to pan, scroll or pinch to zoom. Keyboard: Tab to a node and press Enter to select, Enter again to open; when the map area is focused, arrow keys pan, +/− zoom and 0 resets.</p>
<ul class="legend" aria-label="Legend">
<li><span class="sw" style="background:#24324a"></span>Root / branch</li>
<li><span class="sw" style="background:#343a8f"></span>Mental Performance modules</li>
<li><span class="sw" style="background:#0b6357"></span>Physical Performance modules</li>
<li><span class="sw" style="background:#8a6230"></span>Supporting knowledge</li>
<li>Solid lines: structural membership · Dashed lines: contextual topic links (no scientific claim) · Dotted: existing applications</li>
</ul>
<p id="map-status" class="visually-hidden" role="status" aria-live="polite"></p>
<div class="map-detail" id="map-detail" aria-live="polite"><p>Select a node on the map to see its details and a link to its page. Double-click or double-tap a node to open its page directly.</p></div>
<noscript><p class="notice">The interactive map needs JavaScript. The text index below lists every node.</p></noscript>

<section aria-labelledby="text-index">
<h2 id="text-index">Text index (accessible alternative)</h2>
<h3><a href="../mental/">Mental Performance</a></h3><ul class="index-list">{"".join(li(m) for m in mods("MENTAL"))}</ul>
<h3><a href="../physical/">Physical Performance</a></h3><ul class="index-list">{"".join(li(m) for m in mods("PHYSICAL"))}</ul>
<h3><a href="../knowledge/">Shared Supporting Knowledge</a></h3><ul class="index-list">{"".join(li(k) for k in ks)}</ul>
<h3><a href="../applications/">Existing applications</a></h3><ul class="index-list">{"".join(li(a) for a in apps)}</ul>
</section>'''
    B.write(rel, B.page(rel, n, title, desc, body, ["HV.00","NAV.MAP"], extra_js=("knowledge-map.js",),
        toc=[("text-index","Text index (accessible alternative)")]).replace('<body class="branch-neutral"', '<body class="branch-neutral wide-main"', 1))

def evidence():
    n = BY["NAV.EVIDENCE"]; rel = B.path_of(n)
    title = "Evidence Framework and Scientific Integrity | Human Vitality"
    desc = "How Human Vitality classifies evidence: evidence tiers, outcome-specific assessment, laboratory versus human functional outcomes, safety and the educational disclaimer."
    rows = [
     ("Established","Supported by strong, consistent evidence in humans for the specified outcome."),
     ("Moderate","Supported by reasonable but limited or somewhat inconsistent human evidence for the specified outcome."),
     ("Preliminary","Early, small or indirect studies; findings are provisional and must not be presented as established."),
     ("Mechanistic hypothesis","A proposed biological mechanism, often from laboratory or animal research, without demonstrated human outcomes."),
     ("Traditional practice","A traditional or historical practice, described as such, without established scientific validation."),
     ("Unsupported or contradicted","Claims lacking support or contradicted by the available evidence."),
    ]
    body = f'''<p class="eyebrow">Reference</p>
<h1>Evidence Framework and Scientific Integrity</h1>
{B.meta_line(n)}
<p class="lede">Human Vitality aims to be evidence-oriented. This page defines how evidence will be described as content is added, so readers can distinguish well-supported findings from preliminary ideas and traditional practices.</p>
<h2 id="tiers">Evidence tiers</h2>
<div class="table-wrap"><table><caption>Evidence classifications used on this site</caption><thead><tr><th scope="col">Tier</th><th scope="col">Meaning</th></tr></thead><tbody>
{"".join(f"<tr><th scope='row'>{a}</th><td>{b}</td></tr>" for a,b in rows)}
</tbody></table></div>
<h2 id="outcome-specific">Outcome-specific assessment</h2>
<p>Evidence is evaluated for specific outcomes rather than by assigning a single blanket rating to an intervention. The same practice may have different levels of evidence for different outcomes, populations or durations.</p>
<h2 id="types-of-findings">Types of findings</h2>
<p>Laboratory findings, changes in biomarkers and demonstrated improvements in human functional performance are distinguished from one another. A change measured in cells or in a blood marker is not the same as an improvement in memory, strength, balance or independence.</p>
<h2 id="relationships">Qualifying relationships</h2>
<p>Links between topics in the knowledge network carry a relationship type and an evidence qualifier (see <a href="../data/relationships.json">relationships.json</a>). An association is never presented as an established causal relationship. In version 0.1.0, links between modules and supporting topics are contextual navigation links only and make no scientific claim.</p>
<h2 id="safety">Safety</h2>
<p>When practical health interventions are published, appropriate safety considerations and contraindications will be included.</p>
<h2 id="language">Responsible language</h2>
<p>The site avoids exaggerated medical claims, misleading descriptions and keyword stuffing.</p>
<h2 id="disclaimer">Educational disclaimer</h2>
<p>This website is an educational and research resource, not a substitute for individualized medical diagnosis or treatment.</p>'''
    B.write(rel, B.page(rel, n, title, desc, body, ["HV.00","NAV.EVIDENCE"],
        toc=[("tiers","Evidence tiers"),("outcome-specific","Outcome-specific assessment"),("types-of-findings","Types of findings"),("relationships","Qualifying relationships"),("safety","Safety"),("language","Responsible language"),("disclaimer","Educational disclaimer")]))

def research():
    import build_research_articles
    return build_research_articles.build_all()

def research_library_legacy():
    n = BY["RESEARCH"]; rel = B.path_of(n)
    title = "Research Library | Human Vitality"
    desc = "Research infrastructure of Human Vitality: scientific papers, abstracts, summaries and outcome-specific evidence assessments. Under development."
    body = f'''<p class="eyebrow">Supporting infrastructure</p>
<h1>Research Library</h1>
{B.meta_line(n)}
<p class="lede">The Research Library will hold scientific papers, abstracts, plain-language summaries and evidence assessments that support specific claims in the capability modules and supporting knowledge nodes.</p>
{B.under_dev("The research collection is")}
<h2 id="planned">Planned structure</h2>
<ul>
<li>Each paper or summary receives a permanent identifier (R.001, R.002, …) and a stable URL under <code>research/</code>.</li>
<li>Each summary records citation details, study type, population, outcomes measured, findings, limitations and safety notes.</li>
<li>Evidence is assessed per outcome using the <a href="../navigation/evidence-framework.html">evidence framework</a>.</li>
<li>Modules link to research through <code>is_supported_by_research</code> relationships.</li>
</ul>
<p>See <a href="https://github.com/Jalam1001/human-vitality-healthspan/blob/main/templates/research-paper-summary.html">the research paper summary template</a>.</p>'''
    B.write(rel, B.page(rel, n, title, desc, body, ["HV.00","RESEARCH"], toc=[("planned","Planned structure")]))

def applications():
    n = BY["APPLICATIONS"]; rel = B.path_of(n)
    apps = [a for a in B.NODES if a["node_type"]=="application"]
    title = "Applications and Resources | Human Vitality"
    desc = "Existing interactive applications and resources by Javed Alam linked from Human Vitality, including memory tests and games, visual perception, bioenergetics and guided breathing."
    items = []
    for a in apps:
        rel_to = ", ".join(f'<a href="{B.link(rel,BY[x])}"><span class="node-id">{x}</span>{E(BY[x]["title"])}</a>' for x in a["related_nodes"])
        items.append(f'<li class="card"><h3><a class="ext" rel="noopener" href="{a["canonical_url"]}"><span class="node-id">{a["id"]}</span>{E(a["title"])}</a></h3><p>{E(a["description"])}</p><p>Type: {E(a.get("resource_kind",""))} · <a href="{a["repository_url"]}" rel="noopener">Repository</a></p>{f"<p>Relevant to: {rel_to}</p>" if rel_to else ""}</li>')
    body = f'''<p class="eyebrow">Supporting infrastructure</p>
<h1>Applications and Resources</h1>
{B.meta_line(n)}
<p class="lede">Interactive applications, calculators, memory games, cognitive assessments, media and external resources that support exploration of the knowledge space. Existing applications are linked and reused rather than recreated.</p>
<h2 id="existing">Existing applications by the project owner</h2>
<ul class="card-grid">{"".join(items)}</ul>
<h2 id="planned">Planned additions</h2>
<div class="under-development"><strong>Under development.</strong> Health calculators, cognitive assessments, audio explanations, videos and downloadable documents will be added and linked from the relevant modules.</div>
<p>Supported resource types: scientific papers and PDFs, abstracts and summaries, long-form articles, images and diagrams, audio explanations, YouTube videos, interactive HTML applications, health calculators, memory games and cognitive assessments, and external websites and repositories. Templates are in the <a href="https://github.com/Jalam1001/human-vitality-healthspan/tree/main/templates">templates folder</a>.</p>'''
    B.write(rel, B.page(rel, n, title, desc, body, ["HV.00","APPLICATIONS"], toc=[("existing","Existing applications"),("planned","Planned additions")]))

def notfound():
    n = dict(BY["HV.00"]); n = dict(n, canonical_url=BASE+"404.html", indexable=False, id="HV.00")
    body = '''<h1>Page not found</h1>
<p>The page you requested does not exist or has moved. Permanent identifiers and URLs are preserved where possible; if a page was restructured, a redirect should be in place.</p>
<ul class="utilities"><li><a href="./">Home</a></li><li><a href="mental/">Mental Performance</a></li><li><a href="physical/">Physical Performance</a></li><li><a href="navigation/">Master Index</a></li><li><a href="navigation/search.html">Search</a></li></ul>'''
    html = B.page("", n, "Page not found | Human Vitality", "The requested page was not found.", body, ["HV.00"], indexable=False, article=False)
    (B.ROOT/"404.html").write_text(html)

if __name__ == "__main__":
    home(); search(); kmap(); evidence(); research(); applications(); notfound()
    print("static pages written")
