#!/usr/bin/env python3
"""Source-of-truth generator for data/nodes.json and data/relationships.json (v0.1.0).
Future agents normally edit the JSON directly; this file documents how v0.1.0 data was seeded."""
import json, pathlib
BASE = "https://jalam1001.github.io/human-vitality-healthspan/"
DATE = "2026-12-18"
ROOT = pathlib.Path(__file__).resolve().parent.parent

MENTAL = [
 ("M.01","Memory","memory",["memory","cognitive health","working memory","long-term memory"]),
 ("M.02","Attention and Concentration","attention-and-concentration",["attention","concentration","focus","cognitive health"]),
 ("M.03","Cognitive Processing Speed","cognitive-processing-speed",["processing speed","reaction time","cognitive health"]),
 ("M.04","Reasoning and Executive Function","reasoning-and-executive-function",["reasoning","executive function","decision making","cognitive health"]),
 ("M.05","Learning and Neuroplasticity","learning-and-neuroplasticity",["learning","neuroplasticity","skill acquisition","cognitive health"]),
 ("M.06","Emotional and Psychological Well-being","emotional-and-psychological-well-being",["emotional well-being","psychological well-being","mental health","stress"]),
 ("M.07","Sensory and Perceptual Performance","sensory-and-perceptual-performance",["sensory performance","perception","vision","hearing"]),
 ("M.08","Cognitive Aging and Neurological Decline","cognitive-aging-and-neurological-decline",["cognitive aging","neurological decline","healthy aging","dementia prevention"]),
]
PHYSICAL = [
 ("P.01","Muscular Strength","muscular-strength",["muscle strength","grip strength","resistance training"]),
 ("P.02","Muscular Power","muscular-power",["muscle power","rate of force development","explosive strength"]),
 ("P.03","Muscle, Bone and Body Composition","muscle-bone-and-body-composition",["muscle mass","bone health","body composition","sarcopenia","osteoporosis"]),
 ("P.04","Endurance and Cardiorespiratory Fitness","endurance-and-cardiorespiratory-fitness",["endurance","cardiorespiratory fitness","VO2 max","aerobic capacity"]),
 ("P.05","Mobility, Flexibility and Joint Function","mobility-flexibility-and-joint-function",["mobility","flexibility","joint function","range of motion"]),
 ("P.06","Balance, Coordination and Reaction","balance-coordination-and-reaction",["balance","coordination","reaction","falls prevention"]),
 ("P.07","Metabolic Performance and Energy Regulation","metabolic-performance-and-energy-regulation",["metabolic health","energy regulation","glucose regulation","metabolic flexibility"]),
 ("P.08","Recovery, Repair and Adaptive Capacity","recovery-repair-and-adaptive-capacity",["recovery","tissue repair","adaptive capacity","resilience"]),
 ("P.09","Physical Aging and Functional Independence","physical-aging-and-functional-independence",["physical aging","functional independence","frailty","healthy aging"]),
]
KNOW = [
 ("K.01","Mitochondrial Biology and Bioenergetics","mitochondrial-biology-and-bioenergetics",["mitochondrial health","bioenergetics","cellular energy","ATP"]),
 ("K.02","Complex Biological Systems","complex-biological-systems",["complex systems","systems biology","dynamic systems","networks"]),
 ("K.03","Interorgan and Intercellular Crosstalk","interorgan-and-intercellular-crosstalk",["interorgan crosstalk","intercellular communication","signaling","cytokines"]),
 ("K.04","Muscle–Bone Crosstalk","muscle-bone-crosstalk",["muscle-bone crosstalk","myokines","osteokines","bone health"]),
 ("K.05","Metabolism and Metabolic Flexibility","metabolism-and-metabolic-flexibility",["metabolism","metabolic flexibility","metabolic health","fuel switching"]),
 ("K.06","Homeostasis and Biological Regulation","homeostasis-and-biological-regulation",["homeostasis","biological regulation","feedback","allostasis"]),
 ("K.07","Hormesis and Adaptive Stress","hormesis-and-adaptive-stress",["hormesis","adaptive stress","stress response"]),
 ("K.08","Nutrition and Fasting","nutrition-and-fasting",["nutrition","fasting","diet","protein"]),
 ("K.09","Exercise and Physical Activity","exercise-and-physical-activity",["exercise","physical activity","training","movement"]),
 ("K.10","Light and Photobiomodulation","light-and-photobiomodulation",["light","photobiomodulation","circadian light","sunlight"]),
 ("K.11","Water and Hydration","water-and-hydration",["water","hydration","fluid balance"]),
 ("K.12","Sound, Music and Mechanical Vibration","sound-music-and-mechanical-vibration",["sound","music","mechanical vibration","whole-body vibration"]),
 ("K.13","Heat and Cold Exposure","heat-and-cold-exposure",["heat exposure","cold exposure","sauna","thermal stress"]),
 ("K.14","Respiration and Environmental Influences","respiration-and-environmental-influences",["respiration","breathing","environment","air quality"]),
 ("K.15","Sleep, Recovery and Regeneration","sleep-recovery-and-regeneration",["sleep","recovery","regeneration","circadian rhythm"]),
 ("K.16","Adaptogens and Traditional Health Practices","adaptogens-and-traditional-health-practices",["adaptogens","traditional health practices","herbal medicine"]),
]
# Structural taxonomy: supporting node -> parent supporting node (None = shared knowledge root)
KPARENT = {"K.01":None,"K.02":None,"K.03":"K.02","K.04":"K.03","K.05":None,"K.06":"K.02","K.07":"K.06",
 "K.08":None,"K.09":None,"K.10":None,"K.11":None,"K.12":None,"K.13":None,"K.14":None,"K.15":None,"K.16":None}

# Existing, live applications by Javed Alam reused (linked, not recreated).
APPS = [
 ("A.01","Memory in Old Age","https://jalam1001.github.io/memory-in-old-age/","https://github.com/Jalam1001/memory-in-old-age",
  "Existing interactive site on memory in old age: causes of decline, testing methods, ways to improve, interactive self-tests and memory games with sound.",
  ["M.01","M.08"],"interactive application"),
 ("A.02","Visual Perception Lab","https://jalam1001.github.io/visual-perception-lab/","https://github.com/Jalam1001/visual-perception-lab",
  "Existing interactive website, PWA and Android app about how humans see: illusions, attention, colour and light, and the visual brain.",
  ["M.07","M.02"],"interactive application"),
 ("A.03","The Energy of Life: Bioenergetics, Health, and Healing","https://jalam1001.github.io/the-energy-of-life/","https://github.com/Jalam1001/the-energy-of-life",
  "Existing living monograph by Javed Alam on bioenergetics, health and healing.",
  ["K.01"],"long-form article / monograph"),
 ("A.04","BreathWork","https://jalam1001.github.io/breathwork/","https://github.com/Jalam1001/breathwork",
  "Existing guided breathing-meditation website (PWA) and Android app.",
  ["K.14","M.06"],"interactive application"),
 ("A.05","BreathWork (Hindi)","https://jalam1001.github.io/breathwork-hindi/","https://github.com/Jalam1001/breathwork-hindi",
  "Existing Hindi-language edition of the BreathWork guided breathing-meditation web app.",
  ["K.14"],"interactive application"),
]
# Contextual topic associations: module -> supporting nodes (editorial navigation links only)
CTX = {
 "M.01":["K.15","K.05","K.01","K.09"],
 "M.02":["K.15","K.14","K.10"],
 "M.03":["K.15","K.09","K.01"],
 "M.04":["K.15","K.06","K.09"],
 "M.05":["K.09","K.15","K.07"],
 "M.06":["K.15","K.14","K.09","K.10","K.12","K.16"],
 "M.07":["K.10","K.12","K.01"],
 "M.08":["K.01","K.05","K.09","K.15","K.02"],
 "P.01":["K.09","K.04","K.08"],
 "P.02":["K.09","K.04","K.01"],
 "P.03":["K.04","K.08","K.09","K.03"],
 "P.04":["K.01","K.09","K.05","K.14"],
 "P.05":["K.09","K.04","K.12"],
 "P.06":["K.09","K.14"],
 "P.07":["K.05","K.01","K.08","K.06","K.11","K.15"],
 "P.08":["K.15","K.07","K.06","K.13","K.01","K.11"],
 "P.09":["K.09","K.04","K.08","K.02","K.03"],
}
# Cross-branch associations between capability modules (structural/editorial)
CROSS = [("M.08","P.09"),("P.03","P.01"),("P.02","P.01"),("P.08","P.04"),("M.05","M.01"),("M.03","M.02"),("P.06","P.05")]

def node(**kw):
    base = dict(id=None,title=None,description=None,node_type=None,parent_node=None,canonical_url=None,
        publication_status=None,indexable=False,created_date=DATE,last_updated_date=DATE,keywords=[],tags=[],
        related_nodes=[],relationship_types=[],research_references=[],evidence_assessments=[],
        associated_media_and_applications=[])
    base.update(kw); return base

nodes = []
nodes.append(node(id="HV.00",title="Human Vitality — Health, Healthy Aging and Human Performance",
  description="Entry point of the Human Vitality knowledge system.",node_type="root",parent_node=None,
  canonical_url=BASE,publication_status="published",indexable=True,
  keywords=["human vitality","healthy aging","healthspan","mental performance","physical performance"],tags=["home"]))
nodes.append(node(id="MENTAL",title="Mental Performance",
  description="Primary branch: mental capabilities that support cognition, emotion, perception and cognitive health across the lifespan.",
  node_type="primary_branch",parent_node="HV.00",canonical_url=BASE+"mental/",publication_status="published",indexable=True,
  keywords=["mental performance","cognitive health","memory"],tags=["mental"]))
nodes.append(node(id="PHYSICAL",title="Physical Performance",
  description="Primary branch: physical capabilities that support strength, endurance, mobility, metabolism, recovery and functional independence.",
  node_type="primary_branch",parent_node="HV.00",canonical_url=BASE+"physical/",publication_status="published",indexable=True,
  keywords=["physical performance","muscle strength","functional independence"],tags=["physical"]))
nodes.append(node(id="KNOWLEDGE",title="Shared Supporting Knowledge",
  description="Supporting infrastructure: canonical biological, environmental and practice topics linked from the performance modules wherever relevant.",
  node_type="supporting_collection",parent_node="HV.00",canonical_url=BASE+"knowledge/",publication_status="published",indexable=True,
  keywords=["mitochondrial health","metabolic health","systems biology"],tags=["supporting"]))
for i,(k,t,s,kw) in enumerate(MENTAL):
    nodes.append(node(id=k,title=t,description=f"Mental Performance capability module {k}: {t}. Scaffolded with the standard seven-section template; content under development.",
      node_type="capability_module",parent_node="MENTAL",canonical_url=f"{BASE}mental/{k.lower().replace('.','-')}-{s}/",
      publication_status="under_development",keywords=kw,tags=["mental","capability module"],sequence=i+1))
for i,(k,t,s,kw) in enumerate(PHYSICAL):
    nodes.append(node(id=k,title=t,description=f"Physical Performance capability module {k}: {t}. Scaffolded with the standard seven-section template; content under development.",
      node_type="capability_module",parent_node="PHYSICAL",canonical_url=f"{BASE}physical/{k.lower().replace('.','-')}-{s}/",
      publication_status="under_development",keywords=kw,tags=["physical","capability module"],sequence=i+1))
for i,(k,t,s,kw) in enumerate(KNOW):
    nodes.append(node(id=k,title=t,description=f"Shared supporting knowledge node {k}: {t}. Canonical location for this topic; content under development.",
      node_type="supporting_knowledge",parent_node=KPARENT[k] or "KNOWLEDGE",canonical_url=f"{BASE}knowledge/{k.lower().replace('.','-')}-{s}/",
      publication_status="under_development",keywords=kw,tags=["supporting","knowledge node"],sequence=i+1))
nodes.append(node(id="RESEARCH",title="Research Library",description="Infrastructure for scientific papers, abstracts, summaries and evidence assessments.",
  node_type="research_collection",parent_node="HV.00",canonical_url=BASE+"research/",publication_status="under_development",
  keywords=["research evidence","scientific papers"],tags=["research"]))
nodes.append(node(id="APPLICATIONS",title="Applications and Resources",description="Infrastructure for existing and future interactive applications, calculators, media and external resources.",
  node_type="application_collection",parent_node="HV.00",canonical_url=BASE+"applications/",publication_status="under_development",
  keywords=["health calculators","memory games","interactive applications"],tags=["applications"]))
for k,t,u,repo,d,rel,kind in APPS:
    nodes.append(node(id=k,title=t,description=d,node_type="application",parent_node="APPLICATIONS",canonical_url=u,
      external=True,repository_url=repo,resource_kind=kind,publication_status="published_external",
      keywords=[],tags=["applications","existing application"],related_nodes=rel))
NAV = [("NAV.INDEX","Master Index",BASE+"navigation/","Complete index of every knowledge node in the system.","published",True),
 ("NAV.MAP","Interactive Knowledge Map",BASE+"navigation/knowledge-map.html","Interactive visualization of the knowledge network generated from metadata.","published",True),
 ("NAV.SEARCH","Search",BASE+"navigation/search.html","Client-side search across all knowledge nodes.","published",True),
 ("NAV.EVIDENCE","Evidence Framework",BASE+"navigation/evidence-framework.html","Evidence tiers, outcome-specific assessment and safety principles.","published",True)]
for k,t,u,d,st,ix in NAV:
    nodes.append(node(id=k,title=t,description=d,node_type="navigation",parent_node="HV.00",canonical_url=u,
      publication_status=st,indexable=ix,tags=["navigation"]))

byid = {n["id"]:n for n in nodes}
rels = []
def rel(s,t,ty,q,note,origin):
    rels.append(dict(id=f"R.{len(rels)+1:03d}",source=s,target=t,type=ty,evidence_qualifier=q,note=note,origin=origin))

for b in ["MENTAL","PHYSICAL"]:
    rel(b,"HV.00","is_component_of","structural","Primary subject branch of the knowledge system.","architecture")
rel("KNOWLEDGE","HV.00","is_component_of","structural","Supporting infrastructure (not a primary subject branch).","architecture")
for n in nodes:
    if n["node_type"]=="capability_module":
        rel(n["id"],n["parent_node"],"is_component_of","structural","Capability module of its primary branch.","architecture")
for n in nodes:
    if n["node_type"]=="supporting_knowledge":
        if n["parent_node"]=="KNOWLEDGE":
            rel(n["id"],"KNOWLEDGE","is_component_of","structural","Member of the shared supporting knowledge collection.","architecture")
        else:
            rel(n["id"],n["parent_node"],"is_component_of","structural","Structural taxonomy grouping within supporting knowledge; not a scientific claim.","architecture")
for m,ks in CTX.items():
    for k in ks:
        rel(k,m,"is_associated_with","contextual_topic_link","Contextual navigation link between a supporting topic and a capability module. No scientific relationship or causal claim is asserted in v0.1.0; evidence must be assessed when content is written.","editorial_context")
for a,b in CROSS:
    rel(a,b,"is_associated_with","contextual_topic_link","Contextual navigation link between capability modules. No scientific relationship is asserted in v0.1.0.","editorial_context")
for k,t,u,repo,d,rl,kind in APPS:
    for r in rl:
        rel(k,r,"has_practical_resource","existing_resource_link","Existing application or resource by the project owner, linked for exploration.","existing_application")
rel("RESEARCH","HV.00","is_component_of","structural","Research infrastructure.","architecture")
rel("APPLICATIONS","HV.00","is_component_of","structural","Applications infrastructure.","architecture")

# derive related_nodes / relationship_types / associated apps
for r in rels:
    for a,b in [(r["source"],r["target"]),(r["target"],r["source"])]:
        n = byid[a]
        if b not in n["related_nodes"] and b!=a: n["related_nodes"].append(b)
        if r["type"] not in n["relationship_types"]: n["relationship_types"].append(r["type"])
for k,t,u,repo,d,rl,kind in APPS:
    for r in rl:
        byid[r]["associated_media_and_applications"].append(k)
# sort related nodes for stability, parents first is fine as is
for n in nodes:
    if n["node_type"] in ("capability_module","supporting_knowledge"):
        n["evidence_assessments"] = []  # none yet; outcome-specific assessments added with content

types = {
 "is_component_of":"Structural membership in a branch, collection or grouping.",
 "supports":"The source contributes to maintaining or improving the target (requires evidence).",
 "influences":"The source affects the target (direction and strength require evidence).",
 "is_measured_by":"The target is an assessment or measurement of the source.",
 "is_associated_with":"A link or observed association; does not imply causation.",
 "is_addressed_by":"The target is an intervention or strategy that addresses the source.",
 "is_supported_by_research":"The target is a research reference supporting a specific claim.",
 "has_practical_resource":"The target/source is a practical resource, tool or application.",
}
quals = {
 "structural":"Architectural relationship only; not a scientific claim.",
 "contextual_topic_link":"Editorial navigation link between related topics; no scientific claim asserted.",
 "existing_resource_link":"Link to an existing resource; not an evidence assessment.",
 "established":"Supported by strong, consistent human evidence for the specified outcome.",
 "moderate":"Supported by moderate human evidence for the specified outcome.",
 "preliminary":"Preliminary or limited evidence; must not be presented as causal or established.",
 "mechanistic_hypothesis":"Mechanistic or laboratory rationale without demonstrated human functional outcomes.",
 "traditional_practice":"Traditional or historical practice without established scientific validation.",
 "unsupported_or_contradicted":"Unsupported or contradicted by available evidence.",
}
out = {"schema_version":"1.0","project":"human-vitality-healthspan","version":"0.1.0","base_url":BASE,
 "generated_note":"Source of truth for pages, navigation, master index, search, knowledge map and sitemap.","nodes":nodes}
(ROOT/"data").mkdir(exist_ok=True)
(ROOT/"data/nodes.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
(ROOT/"data/relationships.json").write_text(json.dumps({"schema_version":"1.0","relationship_types":types,
  "evidence_qualifiers":quals,"direction_note":"source --type--> target, e.g. M.01 is_component_of MENTAL. has_practical_resource is stored as application --has_practical_resource--> node.",
  "relationships":rels},ensure_ascii=False,indent=2)+"\n")
print(len(nodes),"nodes",len(rels),"relationships")
