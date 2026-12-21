#!/usr/bin/env python3
"""One-time metadata update for v0.3.0 (Mental Performance refactoring into ten functional objectives). Idempotent."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://jalam1001.github.io/human-vitality-healthspan/"
D = "2026-12-21"
nodes = json.loads((ROOT/"data/nodes.json").read_text())
rels = json.loads((ROOT/"data/relationships.json").read_text())
if nodes.get("version") == "0.3.0":
    print("already at 0.3.0"); raise SystemExit
N = nodes["nodes"]; BY = {n["id"]: n for n in N}
POSTER = BASE+"media/images/learning/reopening-learning-windows.png"
M03 = BASE+"mental/m-03-learning-and-adaptability/"

# ---- remap v0.1.0/v0.2.x mental identifiers to the v0.3.0 functional objectives ----
REMAP = {"M.03": "M.04", "M.05": "M.03", "M.06": "M.08", "M.07": "M.09", "M.08": "M.10"}
def rm(i): return REMAP.get(i, i)
mental_ids_old = {"M.02","M.03","M.04","M.05","M.06","M.07","M.08"}
for r in rels["relationships"]:
    touches_mental = r["source"] in mental_ids_old or r["target"] in mental_ids_old
    if touches_mental and not (r["source"] == "M.01" or r["target"] == "M.01" and r["source"].startswith("M.01.")):
        # M.01's own relationships are handled separately below
        if r["source"] != "M.01" and r["target"] != "M.01":
            r["source"], r["target"] = rm(r["source"]), rm(r["target"])
            r["note"] = r.get("note","") + " Identifier remapped to the v0.3.0 Mental Performance functional objectives."
for r in rels["relationships"]:
    if {r["source"], r["target"]} & {"M.01"} and (r["source"] in REMAP or r["target"] in REMAP):
        r["source"], r["target"] = rm(r["source"]), rm(r["target"])
        r["note"] = r.get("note","") + " Identifier remapped to the v0.3.0 Mental Performance functional objectives."
for n in N:
    if n["id"].startswith("M.") or n["id"] in ("MENTAL",):
        continue  # mental nodes rewritten below
    n["related_nodes"] = [rm(x) if x in REMAP else x for x in n.get("related_nodes", [])]

MODS = {
 "M.02": dict(title="Attention and Concentration", slug="m-02-attention-and-concentration",
   desc="Improve sustained attention, concentration and resistance to distraction.",
   kw=["attention","concentration","sustained attention","distraction","focus"]),
 "M.03": dict(title="Learning and Adaptability", slug="m-03-learning-and-adaptability",
   desc="Improve learning capacity, skill acquisition, behavioral adaptation and experience-dependent neuroplasticity.",
   kw=["learning","adaptability","skill acquisition","neuroplasticity","metaplasticity","critical periods","Indigenous knowledge","psychedelic research"]),
 "M.04": dict(title="Reasoning and Executive Function", slug="m-04-reasoning-and-executive-function",
   desc="Improve problem-solving, decision-making, planning and cognitive flexibility.",
   kw=["reasoning","executive function","problem solving","decision making","planning","cognitive flexibility"]),
 "M.05": dict(title="Mental Energy and Alertness", slug="m-05-mental-energy-and-alertness",
   desc="Address mental fatigue, brain fog, reduced alertness and impaired cognitive endurance, including relevant research on brain energetics, mitochondrial function and metabolic health.",
   kw=["mental energy","alertness","mental fatigue","brain fog","cognitive endurance","brain energetics"]),
 "M.06": dict(title="Stress and Emotional Regulation", slug="m-06-stress-and-emotional-regulation",
   desc="Improve stress tolerance, relaxation and emotional self-regulation, including breathwork, the relaxation response, meditation and mindfulness.",
   kw=["stress","emotional regulation","relaxation response","breathwork","meditation","mindfulness"]),
 "M.07": dict(title="Sleep and Mental Recovery", slug="m-07-sleep-and-mental-recovery",
   desc="Improve sleep quality, circadian regulation, mental recovery and restorative brain function.",
   kw=["sleep","sleep quality","circadian rhythm","mental recovery","restorative sleep"]),
 "M.08": dict(title="Mood and Psychological Well-being", slug="m-08-mood-and-psychological-well-being",
   desc="Maintain psychological health and investigate evidence-based approaches to depression, anxiety, PTSD, addiction and other psychiatric disorders.",
   kw=["mood","psychological well-being","depression","anxiety","PTSD","addiction","mental health"]),
 "M.09": dict(title="Sensory, Motor and Neurological Function", slug="m-09-sensory-motor-and-neurological-function",
   desc="Maintain sensory and motor capabilities and investigate restoration of impaired neurological function, including stroke rehabilitation.",
   kw=["sensory function","motor function","neurological function","stroke rehabilitation","perception","neurorehabilitation"]),
 "M.10": dict(title="Cognitive Longevity", slug="m-10-cognitive-longevity",
   desc="Maintain cognitive function throughout life and investigate interventions relevant to age-related cognitive decline, Alzheimer's disease and Parkinson's disease.",
   kw=["cognitive longevity","cognitive aging","cognitive decline","Alzheimer's disease","Parkinson's disease","dementia"]),
}
old_by_id = {n["id"]: n for n in N}
new_nodes = []
for n in N:
    if n["id"] in MODS or n["id"] in ("M.09","M.10"):
        continue
    new_nodes.append(n)
# insert new mental modules after M.01 in order
idx = [i for i,n in enumerate(new_nodes) if n["id"]=="M.01"][0]
mods = []
for k, m in MODS.items():
    published_research = k == "M.03"
    node = {
      "id": k, "title": m["title"],
      "description": f"Mental Performance functional objective {k}: {m['title']}. {m['desc']}" + (" Initial research published: Reopening the Brain's Learning Windows (short and long forms, poster and references); the functional section itself is under development." if published_research else " Functional section under development."),
      "node_type": "capability_module", "parent_node": "MENTAL",
      "canonical_url": BASE + "mental/" + m["slug"] + "/",
      "publication_status": "initial_research_published" if published_research else "under_development",
      "indexable": bool(published_research),
      "created_date": "2026-12-18" if k in ("M.02","M.04") or k in ("M.03",) else D,
      "last_updated_date": D,
      "keywords": m["kw"] + ["mental performance"],
      "tags": ["mental", "functional objective"] + (["supporting research"] if published_research else []),
      "related_nodes": [], "relationship_types": ["is_component_of"],
      "research_references": [], "evidence_assessments": [], "associated_media_and_applications": [],
      "sequence": int(k[2:]), "architecture": "mental_functional_section_six_part",
      "objective": m["desc"],
    }
    if k in ("M.05","M.06","M.07","M.08"):
        node["created_date"] = D  # new URLs introduced in v0.3.0
    if k == "M.03":
        node["created_date"] = D
    mods.append(node)
new_nodes[idx+1:idx+1] = mods
N = new_nodes
BY = {n["id"]: n for n in N}

# M.01 related nodes remap (metadata only; M.01 pages are preserved unchanged)
m01 = BY["M.01"]
m01["related_nodes"] = [rm(x) for x in m01["related_nodes"]]

MENT = BY["MENTAL"]
MENT["description"] = "Primary branch: ten action-oriented functional objectives (M.01–M.10) for maintaining, improving and restoring brain function, from memory and attention to cognitive longevity."
MENT["last_updated_date"] = D
MENT["related_nodes"] = ["HV.00"] + [f"M.{i:02d}" for i in range(1,11)]
MENT["keywords"] = ["mental performance","brain function","memory","attention","learning","cognitive longevity"]

# publications of M.03
pubs = [
 {"id":"M.03.R1","title":"Reopening the Brain's Learning Windows — Short form","url":M03+"reopening-learning-windows-short.html","level":"short","poster":POSTER},
 {"id":"M.03.R2","title":"Reopening the Brain's Learning Windows — Long form","url":M03+"reopening-learning-windows.html","level":"long","poster":POSTER},
 {"id":"M.03.R3","title":"Reopening the Brain's Learning Windows — Scientific and historical references","url":M03+"reopening-learning-windows.html#references","level":"references"},
 {"id":"M.03.POSTER","title":"Poster — Reopening the Brain's Learning Windows","url":POSTER,"level":"poster"},
]
BY["M.03"]["publications"] = pubs
BY["M.03"]["og_image"] = POSTER
BY["M.03"]["associated_media_and_applications"] = [{"id":"M.03.POSTER","type":"image","title":"Poster — Reopening the Brain's Learning Windows","status":"published","url":POSTER}]
pubnodes = [
 ("M.03.R1","Reopening the Brain's Learning Windows — Short form",M03+"reopening-learning-windows-short.html","short",
  "Short form of the supporting research article Reopening the Brain's Learning Windows: Ancient Knowledge Meets Modern Neuroscience (M.03 Learning and Adaptability): Indigenous intellectual heritage, neuroplasticity, metaplasticity and reopened learning windows."),
 ("M.03.R2","Reopening the Brain's Learning Windows — Long form",M03+"reopening-learning-windows.html","long",
  "Long form of the supporting research article Reopening the Brain's Learning Windows: Indigenous knowledge and intellectual expropriation, critical periods, neuroplasticity and metaplasticity, set and setting, biological mechanisms, stroke rehabilitation, the octopus experiment, and scientific and historical references."),
]
insert_at = [i for i,n in enumerate(N) if n["id"]=="M.03"][0]+1
for j,(pid,t,u,lvl,ds) in enumerate(pubnodes):
    N.insert(insert_at+j, {"id":pid,"title":t,"description":ds,"node_type":"module_publication","parent_node":"M.03","canonical_url":u,
      "publication_status":"published","indexable":True,"created_date":D,"last_updated_date":D,
      "keywords":["reopening the brain's learning windows","neuroplasticity","metaplasticity","critical periods","Indigenous knowledge","learning windows","psychedelic-assisted therapy research","Gül Dölen","M.03",lvl+" form"],
      "tags":["mental","supporting research article",lvl+" form"],"related_nodes":["M.03","M.08","M.09"],"relationship_types":["is_component_of"],
      "research_references":[],"evidence_assessments":[],"associated_media_and_applications":[],"og_image":POSTER,
      "publication_level":lvl,"author":"Javed Alam"})

# relationships
R = rels["relationships"]
ids = {r["id"] for r in R}
num = max(int(r["id"][2:]) for r in R)
def add(src, tgt, typ="is_associated_with", q="contextual_topic_link", note="Contextual navigation link added in v0.3.0 (Mental Performance refactoring)."):
    global num
    if any(r["source"]==src and r["target"]==tgt and r["type"]==typ for r in R) or any(r["source"]==tgt and r["target"]==src and r["type"]==typ for r in R):
        return
    num += 1
    R.append({"id":f"R.{num}","source":src,"target":tgt,"type":typ,"evidence_qualifier":q,"note":note,"origin":"architecture" if typ=="is_component_of" else "editorial"})
for k in MODS: add(k, "MENTAL", "is_component_of", "structural", "Functional objective of the Mental Performance branch.")
for pid in ("M.03.R1","M.03.R2"): add(pid, "M.03", "is_component_of", "structural", "Supporting research article (representation) of functional objective M.03.")
for a,b in [("K.01","M.05"),("K.05","M.05"),("A.03","M.05"),("K.14","M.06"),("A.04","M.06"),("A.05","M.06"),("K.15","M.07"),
            ("K.15","M.03"),("K.09","M.03"),("K.07","M.03"),("A.02","M.09"),("A.01","M.10"),("M.01","M.10"),
            ("M.03","M.08"),("M.03","M.09"),("M.02","M.04")]:
    typ = "has_practical_resource" if a.startswith("A.") else "is_associated_with"
    add(a,b,typ)
# dedupe component relationships
seen=set(); R2=[]
for r in R:
    key=(r["source"],r["target"],r["type"])
    if key in seen: continue
    seen.add(key); R2.append(r)
rels["relationships"]=R2

# related_nodes for mental modules from relationships
BY = {n["id"]: n for n in N}
for n in N:
    if n["id"] in MODS or n["id"]=="MENTAL":
        rel=[n["parent_node"]] if n.get("parent_node") else []
        for r in R2:
            if r["type"]=="is_component_of" and n["id"]!="MENTAL": 
                if r["target"]==n["id"] and r["source"] not in rel: rel.append(r["source"])
                continue
            o = r["target"] if r["source"]==n["id"] else (r["source"] if r["target"]==n["id"] else None)
            if o and o not in rel: rel.append(o)
        if n["id"]=="MENTAL":
            rel = ["HV.00"]+[f"M.{i:02d}" for i in range(1,11)]
        n["related_nodes"]=[x for x in rel if x]
        n["associated_media_and_applications"] = n.get("associated_media_and_applications") or [r["source"] for r in R2 if r["type"]=="has_practical_resource" and r["target"]==n["id"]]
        n["relationship_types"] = sorted({r["type"] for r in R2 if n["id"] in (r["source"],r["target"])})

nodes["nodes"] = N
nodes["version"] = "0.3.0"
(ROOT/"data/nodes.json").write_text(json.dumps(nodes, indent=2, ensure_ascii=False)+"\n")
(ROOT/"data/relationships.json").write_text(json.dumps(rels, indent=2, ensure_ascii=False)+"\n")
print("metadata updated to 0.3.0;", len(N), "nodes;", len(R2), "relationships")
