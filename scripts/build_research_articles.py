#!/usr/bin/env python3
"""Generate the Research Articles & Interactive Data section and the article
"Diabetes Across the World". Called by scripts/build_static_pages.py so rebuilds preserve it.

Data: research/diabetes-across-the-world/data/diabetes-prevalence-2024.json (verified snapshot).
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B

ROOT = B.ROOT
ART_REL = "research/diabetes-across-the-world/"
ART = ROOT / ART_REL
BASE = B.BASE
CHART = "diabetes-prevalence-flags-2024.png"
TOP = "diabetes-prevalence-top15-2024.png"
CHART_URL = BASE + ART_REL + TOP
INTRO = ("Diabetes is a global health challenge, but its prevalence varies considerably across countries. "
         "Absolute patient counts are strongly influenced by population size and therefore provide limited insight into comparative prevalence. "
         "This article presents standardized diabetes prevalence through a comparative country chart and an interactive world map, "
         "allowing readers to explore geographical differences using a consistent data source.")
SELECTED = ["PAK", "EGY", "USA", "TUR", "CHN", "MEX", "THA", "JPN", "BGD", "BRA", "DEU", "IDN", "IND", "IRN", "RUS"]
LABEL = {"USA": "USA", "TUR": "Türkiye", "EGY": "Egypt", "IRN": "Iran", "RUS": "Russia"}

def snapshot():
    return json.loads((ART / "data/diabetes-prevalence-2024.json").read_text(encoding="utf-8"))

def chart_rows(snap):
    by = {c["iso3"]: c for c in snap["countries"]}
    rows = [(LABEL.get(i, by[i]["name"]), by[i]["value"]) for i in SELECTED]
    return sorted(rows, key=lambda r: (-r[1], r[0]))

def node(nid, title, desc, url, parent):
    return {"id": nid, "title": title, "description": desc, "node_type": "research_article", "parent_node": parent,
            "canonical_url": url, "indexable": True, "created_date": "2026-12-25", "last_updated_date": "2026-12-25",
            "keywords": ["diabetes", "prevalence", "IDF Diabetes Atlas", "World Bank"]}

def social(html, title, desc, url, image, alt, w, h):
    html = html.replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">')
    tags = (f'<meta property="og:image" content="{image}">\n'
            f'<meta property="og:image:width" content="{w}">\n'
            f'<meta property="og:image:height" content="{h}">\n'
            f'<meta property="og:image:alt" content="{B.E(alt)}">\n'
            f'<meta property="og:image:type" content="image/png">\n'
            f'<meta name="twitter:image" content="{image}">\n'
            f'<meta name="twitter:image:alt" content="{B.E(alt)}">\n')
    return html.replace('<meta property="og:locale"', tags + '<meta property="og:locale"', 1)

def research_index():
    rel = "research/index.html"
    n = node("RESEARCH", "Research Articles & Interactive Data", "", BASE + "research/", "HV.00")
    title = "Research Articles & Interactive Data | Human Vitality"
    desc = "Research articles and interactive data visualizations from Human Vitality, starting with Diabetes Across the World: age-standardized diabetes prevalence in 2024."
    body = f'''<p class="eyebrow">Research</p>
<h1>Research Articles &amp; Interactive Data</h1>
<p class="lede">Scientific articles that combine verified data, charts and interactive visualizations.</p>
<h2 id="articles">Articles</h2>
<ul class="index-list">
<li><a href="diabetes-across-the-world/"><strong>Diabetes Across the World</strong></a> — Age-standardized diabetes prevalence among adults aged 20–79 in 2024, shown as a country bar chart with national flags and an interactive world map. Published December 25, 2026.</li>
</ul>
<h2 id="laboratories">Interactive Research Laboratories</h2>
<p>Browser-based scientific instruments for studying how light and sound interact with human physiology. They run on ordinary phones, tablets and computers, with no account and no stored personal data. Research and education tools, not medical devices.</p>
<ul class="card-grid lab-grid">
<li class="card lab-card"><a class="lab-shot" href="https://jalam1001.github.io/virtual-light-panel/" rel="noopener"><img src="../media/images/research/virtual-light-panel.png" width="1800" height="1125" loading="lazy" alt="Virtual Light Panel v0.5.2: the Light Panel tab with daylight, blue-enriched, sunrise, evening amber, green and red modes, colour temperature and intensity controls, and a colour preview"></a><h3><a href="https://jalam1001.github.io/virtual-light-panel/" rel="noopener">Virtual Light Panel</a></h3><p>A software-defined optical instrument that turns a phone, tablet, laptop or monitor into a programmable visible-light panel for health-related lighting research, with lighting modes, protocols, calibration and a knowledge base.</p><p><a href="https://github.com/Jalam1001/virtual-light-panel" rel="noopener">Repository</a></p></li>
<li class="card lab-card"><a class="lab-shot" href="https://jalam1001.github.io/virtual-sound-lab/" rel="noopener"><img src="../media/images/research/virtual-sound-lab.png" width="1800" height="1125" loading="lazy" alt="Virtual Sound Laboratory v0.1.0: the Entrainment module with its Diagnostics, Entrainment, Musical Affinity and Therapeutics tabs and a link to experiment E.02, the Acoustic Frequency and Entrainment Laboratory"></a><h3><a href="https://jalam1001.github.io/virtual-sound-lab/" rel="noopener">Virtual Sound Laboratory</a></h3><p>An open web laboratory on sound, human physiology, health and vitality: hearing-range assessment, and an acoustic frequency and entrainment experiment with single tones and sweeps, monaural and binaural beats and isochronic pulsed tones, with musical affinity and therapeutics modules in development.</p><p><a href="https://github.com/Jalam1001/virtual-sound-lab" rel="noopener">Repository</a></p></li>
</ul>
<h2 id="planned">Research Library (planned)</h2>
<p>The Research Library will hold scientific papers, abstracts, plain-language summaries and evidence assessments that support specific claims in the capability modules and supporting knowledge nodes.</p>
<ul>
<li>Each paper or summary receives a permanent identifier (R.001, R.002, …) and a stable URL under <code>research/</code>.</li>
<li>Each summary records citation details, study type, population, outcomes measured, findings, limitations and safety notes.</li>
<li>Evidence is assessed per outcome using the <a href="../navigation/evidence-framework.html">evidence framework</a>.</li>
<li>Modules link to research through <code>is_supported_by_research</code> relationships.</li>
</ul>'''
    html = B.page(rel, n, title, desc, body, ["HV.00", "RESEARCH"], toc=[("articles", "Articles"), ("laboratories", "Interactive Research Laboratories"), ("planned", "Research Library (planned)")])
    html = html.replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">')
    html = html.replace('<meta property="og:locale"', f'<meta property="og:image" content="{CHART_URL}">\n<meta property="og:image:alt" content="Bar chart of the global top 15 countries and territories by age-standardized diabetes prevalence in 2024, with flags and the 11.1% IDF global benchmark">\n<meta name="twitter:image" content="{CHART_URL}">\n<meta property="og:locale"', 1)
    html = html.replace('<span aria-current="page">Research Library</span>', '<span aria-current="page">Research Articles &amp; Interactive Data</span>')
    html = html.replace('"name": "Research Library"', '"name": "Research Articles &amp; Interactive Data"')
    lab_css = '<style>.lab-card{display:flex;flex-direction:column;padding:0;overflow:hidden}.lab-card .lab-shot{display:block;border-bottom:1px solid var(--line)}.lab-card img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;object-position:top}.lab-card h3,.lab-card p{padding:0 1rem}.lab-card h3{margin-top:.8rem}.lab-card p:last-child{margin-bottom:.9rem}</style>\n'
    html = html.replace('</head>', lab_css + '</head>', 1)
    B.write(rel, html)

def png_size(name):
    b = (ART / name).read_bytes()
    return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")

def top_rows(snap):
    avail = sorted([c for c in snap["countries"] if c["value"] is not None], key=lambda c: (-c["value"], c["name"]))
    cutoff = avail[14]["value"]
    rows, rank, prev = [], 0, None
    for i, c in enumerate(avail, 1):
        if c["value"] != prev:
            rank, prev = i, c["value"]
        if c["value"] >= cutoff:
            rows.append((rank, c["name"], c["value"]))
    counts = {}
    for r in rows:
        counts[r[0]] = counts.get(r[0], 0) + 1
    return [(rk, nm, v, counts[rk] > 1) for rk, nm, v in rows]

def article():
    snap = snapshot()
    rows = chart_rows(snap)
    top = top_rows(snap)
    tw, th = png_size(TOP)
    sw, sh = png_size(CHART)
    rel = ART_REL + "index.html"
    url = BASE + ART_REL
    n = node("RESEARCH.DIABETES.2024", "Diabetes Across the World", "", url, "RESEARCH")
    title = "Diabetes Across the World | Human Vitality"
    desc = "Age-standardized diabetes prevalence among adults aged 20–79 in 2024, from the IDF Diabetes Atlas via the World Bank: the global top 15 and 15 selected countries, with the 11.1% IDF global benchmark, and an interactive world map."
    alt_top = ("Bar chart titled Diabetes Across the World: global top 15 countries and territories by age-standardized diabetes prevalence, adults aged 20–79, 2024. "
               + "; ".join(f"{rk}{' (tie)' if tied else ''}. {name} {v:.1f}%" for rk, name, v, tied in top)
               + ". Kiribati and Qatar are tied at 24.6%. Dashed line: global benchmark 11.1% (IDF 2024). Source: World Bank SH.STA.DIAB.ZS and IDF Diabetes Atlas.")
    alt_sel = ("Bar chart titled Diabetes Across the World: age-standardized diabetes prevalence, adults aged 20–79, 2024, for 15 selected major countries. "
               + "; ".join(f"{name} {v:.1f}%" for name, v in rows)
               + ". Dashed line: global benchmark 11.1% (IDF 2024). Source: World Bank SH.STA.DIAB.ZS and IDF Diabetes Atlas.")
    table_top = "".join(f"<tr><td>{rk}{' =' if tied else ''}</td><td>{B.E(name)}</td><td>{v:.1f}%</td></tr>" for rk, name, v, tied in top)
    table = "".join(f"<tr><td>{B.E(name)}</td><td>{v:.1f}%</td></tr>" for name, v in rows)
    c = snap["counts"]
    body = f'''<h1>Diabetes Across the World</h1>
<div class="research-charts">
<figure class="hv-poster research-lead" id="chart-top15"><a href="{TOP}" target="_blank" rel="noopener" aria-label="Open the Global Top 15 chart full size in a new tab"><img src="{TOP}" width="{tw}" height="{th}" alt="{B.E(alt_top)}" decoding="async"></a><figcaption>Global Top 15: age-standardized diabetes prevalence, adults aged 20–79, 2024. Kiribati and Qatar are tied at 24.6% (rank 5). Dashed line: global benchmark 11.1% (IDF 2024). <a href="{TOP}" target="_blank" rel="noopener">Tap or click the chart to enlarge it</a> · <a href="{TOP}" download>Download PNG</a></figcaption></figure>
<figure class="hv-poster research-lead" id="chart-selected"><a href="{CHART}" target="_blank" rel="noopener" aria-label="Open the Selected Major Countries chart full size in a new tab"><img src="{CHART}" width="{sw}" height="{sh}" alt="{B.E(alt_sel)}" decoding="async" loading="lazy"></a><figcaption>Selected Major Countries: the same 15 countries, re-ranked by verified prevalence (not a global top-15 ranking). Dashed line: global benchmark 11.1% (IDF 2024). <a href="{CHART}" target="_blank" rel="noopener">Tap or click the chart to enlarge it</a> · <a href="{CHART}" download>Download PNG</a></figcaption></figure>
</div>
<p class="lede">{INTRO}</p>
<p class="meta-line">By {B.AUTHOR} · Published <time datetime="2026-12-25">December 25, 2026</time> · <a href="../">Research Articles &amp; Interactive Data</a></p>
<section aria-labelledby="interpretation">
<h2 id="interpretation">Interpretation of Findings</h2>
<p>Age-standardized diabetes prevalence among adults aged 20–79 in 2024 differs widely between countries. Pakistan has the highest value in the dataset (31.4%), followed by several Pacific Island economies and countries in the Middle East and North Africa, including Egypt (22.4%). India (10.5%) is slightly below the IDF 2024 global benchmark of 11.1%.</p>
<p>These figures describe observed geographic differences. Possible contributing factors include urbanization, shifts in diet and physical activity, population-level metabolic and genetic factors, and variation in national survey coverage or diagnostic methods; the differences shown here do not by themselves establish causes.</p>
</section>
<section aria-labelledby="map-heading">
<h2 id="map-heading">Interactive world map</h2>
<div class="atlas-embed"><iframe src="diabetes_atlas_v3.html" title="Global Diabetes Atlas 3.0: interactive world map of age-standardized diabetes prevalence, adults aged 20–79, 2024" loading="lazy"></iframe></div>
<p><a href="diabetes_atlas_v3.html" target="_blank" rel="noopener">Open the map on its own page</a> · <a href="data/diabetes-prevalence-2024.json">Download the verified data (JSON)</a></p>
<details class="chart-table"><summary>Global Top 15 values (same data as the map)</summary><div class="table-wrap"><table><thead><tr><th scope="col">Rank</th><th scope="col">Country or territory</th><th scope="col">Prevalence, 2024</th></tr></thead><tbody>{table_top}</tbody></table></div></details>
<details class="chart-table"><summary>Selected Major Countries values (same data as the map)</summary><div class="table-wrap"><table><thead><tr><th scope="col">Country</th><th scope="col">Prevalence, 2024</th></tr></thead><tbody>{table}</tbody></table></div></details>
</section>
<section aria-labelledby="methods">
<h2 id="methods">Data Sources and Methodology</h2>
<dl class="methods">
<dt>Original data provider</dt><dd>International Diabetes Federation (IDF), <a href="https://diabetesatlas.org/">IDF Diabetes Atlas</a>, 11th edition (2025), distributed by the World Bank in the World Development Indicators.</dd>
<dt>Reference year</dt><dd>2024.</dd>
<dt>Population age range</dt><dd>Adults aged 20–79 years.</dd>
<dt>Definition of diabetes prevalence</dt><dd>The percentage of people aged 20–79 years who have type 1 or type 2 diabetes, diagnosed or undiagnosed, as estimated by the IDF Diabetes Atlas.</dd>
<dt>Age-standardization methodology</dt><dd>Values are age-standardized (the IDF calls this the age-adjusted comparative prevalence): each country’s prevalence is adjusted to the age structure of the world standard population, so countries can be compared without differences caused by age structure. They are not percentages of the total population of all ages.</dd>
<dt>Global benchmark</dt><dd>The charts and the map compare countries with the IDF 2024 global benchmark of 11.1% (<a href="https://diabetesatlas.org/data-by-location/global/">IDF global estimates</a>). IDF’s official 2024 global age-standardized benchmark is 11.1% (589 million adults aged 20–79), while the World Bank’s WLD aggregate computes 10.8% using its own country population weights.</dd>
<dt>Missing-data treatment</dt><dd>Countries and economies without a published 2024 value are recorded as missing (<code>null</code>), shown in gray on the map and reported as “No data available”. They are never shown as zero, estimated or ranked. Regional and income-group aggregates are excluded from the country data and rankings. Coverage: {c["countries_and_economies"]} countries and economies, {c["with_value"]} with a 2024 value and {c["missing"]} missing.</dd>
<dt>Date of data retrieval</dt><dd>December 25, 2026 (World Bank dataset last updated {snap["world_bank_last_updated"]}).</dd>
</dl>
<p>Sources: <a href="https://diabetesatlas.org/">IDF Diabetes Atlas</a> · <a href="https://diabetesatlas.org/data-by-location/global/">IDF global estimates</a> · <a href="https://data.worldbank.org/indicator/SH.STA.DIAB.ZS">World Bank indicator SH.STA.DIAB.ZS</a> · <a href="https://api.worldbank.org/v2/country/all/indicator/SH.STA.DIAB.ZS?format=json&amp;date=2024&amp;per_page=400">World Bank API (2024)</a> · <a href="data/diabetes-prevalence-2024.json">Verified JSON snapshot</a>. Both charts and the map use this snapshot, so they show identical values. Map boundaries: Natural Earth (public domain).</p>
</section>'''
    html = B.page(rel, n, title, desc, body, ["HV.00", "RESEARCH"], toc=[("interpretation", "Interpretation of Findings"), ("map-heading", "Interactive world map"), ("methods", "Data Sources and Methodology")], og_type="article")
    import re as _re
    html = _re.sub(r'<nav class="breadcrumbs".*?</nav>', '<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="../../">Home</a></li><li><a href="../">Research Articles &amp; Interactive Data</a></li><li><span aria-current="page">Diabetes Across the World</span></li></ol></nav>', html, count=1, flags=_re.S)
    html = social(html, title, desc, url, CHART_URL, alt_top, tw, th)
    css = '''<style>
.research-charts{display:block}
.research-lead{display:block;margin:1rem 0 1.5rem;text-align:center}
.research-lead img{width:100%;max-width:560px;height:auto;border-radius:10px}
.atlas-embed{width:100%;border:1px solid #d5dbe5;border-radius:12px;overflow:hidden;background:#f1f5f9}
.atlas-embed iframe{display:block;width:100%;height:min(92vh,980px);min-height:640px;border:0}
dl.methods dt{font-weight:700;margin-top:.6rem}
dl.methods dd{margin:.15rem 0 .3rem 0}
.chart-table{margin-top:.75rem}
</style>
'''
    html = html.replace('</head>', css + '</head>', 1)
    B.write(rel, html)

def build_all():
    research_index()
    article()

if __name__ == "__main__":
    build_all()
