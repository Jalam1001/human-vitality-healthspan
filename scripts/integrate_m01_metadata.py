#!/usr/bin/env python3
"""One-time metadata update for v0.2.0 (M.01 Memory publication architecture). Idempotent."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://jalam1001.github.io/human-vitality-healthspan/"
D = "2026-12-18"
nodes = json.loads((ROOT/"data/nodes.json").read_text())
rels = json.loads((ROOT/"data/relationships.json").read_text())
nodes["version"] = "0.2.0"
N = nodes["nodes"]; BY = {n["id"]: n for n in N}
P1 = BASE+"media/images/memory/understanding-memory.png"
P2 = BASE+"media/images/memory/improving-memory.png"
M = BASE+"mental/m-01-memory/"
pubs = [
 ("M.01.A1","Understanding Memory — Abstract","theory-abstract.html","A","abstract",P1,
  "Part A — Knowledge. Concise abstract of Understanding Memory: memory as interconnected encoding, storage, consolidation and retrieval processes, its biological foundations and its role in human vitality."),
 ("M.01.A2","Understanding Memory — Detailed Theory","theory.html","A","detailed",P1,
  "Part A — Knowledge. Detailed theory of memory: forms of memory, neuroanatomy, neuroplasticity, mitochondria and biological energy, the body as a living complex dynamic system, sleep, aging, forgetting, evidence and references."),
 ("M.01.B1","Assessing, Preserving and Improving Memory — Abstract","action-abstract.html","B","abstract",P2,
  "Part B — Action. Concise abstract of the practical guide to assessing, preserving and improving memory through assessment, biological and cognitive interventions and progress monitoring."),
 ("M.01.B2","Assessing, Preserving and Improving Memory — Detailed Action Guide","action.html","B","detailed",P2,
  "Part B — Action. Detailed action guide: memory assessment, personal baseline, memory performance calculator, biological and cognitive interventions, memory applications, progress tracking and the practical action checklist."),
]
m = BY["M.01"]
m.update({
 "description": "Mental Performance capability module M.01: Memory. Published with the Part A — Knowledge / Part B — Action architecture: two posters, four HTML publications (abstract and detailed article per part) and a forthcoming educational video.",
 "publication_status": "published", "indexable": True, "last_updated_date": D,
 "architecture": "part_a_knowledge__part_b_action",
 "publications": [
   {"id": pid, "title": t, "url": M+f, "part": part, "level": lvl, "poster": p}
   for pid,t,f,part,lvl,p,_ in pubs] + [
   {"id": "M.01.POSTER.A", "title": "Poster 1 — Understanding Memory", "url": P1, "part": "A", "level": "poster"},
   {"id": "M.01.POSTER.B", "title": "Poster 2 — Preserving and Improving Memory", "url": P2, "part": "B", "level": "poster"},
   {"id": "M.01.VIDEO", "title": "Educational video — Integrating knowledge and action", "url": None, "part": "A+B", "level": "video", "status": "forthcoming", "host": "YouTube"}],
})
for k in ["memory abstract","understanding memory","improving memory","memory action guide"]:
    if k not in m["keywords"]: m["keywords"].append(k)
# contextual links requested by the PRD (editorial navigation links, no scientific claim)
extra = ["K.02","K.03","K.08","M.08"]
existing = {(r["source"], r["target"]) for r in rels["relationships"]} | {(r["target"], r["source"]) for r in rels["relationships"]}
num = max(int(r["id"].split(".")[1]) for r in rels["relationships"])
for x in extra:
    if (x,"M.01") not in existing:
        num += 1
        rels["relationships"].append({"id": f"R.{num:03d}", "source": x, "target": "M.01", "type": "is_associated_with",
            "evidence_qualifier": "contextual_topic_link", "note": "Contextual navigation link added in v0.2.0 (M.01 integration).", "origin": "editorial"})
    if x not in m["related_nodes"]: m["related_nodes"].append(x)
    o = BY[x]
    if "M.01" not in o["related_nodes"]: o["related_nodes"].append("M.01")
for pid,t,f,part,lvl,p,desc in pubs:
    node = {"id": pid, "title": t, "description": desc, "node_type": "module_publication", "parent_node": "M.01",
      "canonical_url": M+f, "publication_status": "published", "indexable": True, "created_date": D, "last_updated_date": D,
      "keywords": ["memory", "M.01", "Part A Knowledge" if part=="A" else "Part B Action", lvl], "tags": ["mental", "memory publication", f"part {part}"],
      "related_nodes": ["M.01"], "relationship_types": ["is_component_of"], "research_references": [], "evidence_assessments": [],
      "associated_media_and_applications": ["A.01"], "og_image": p, "part": part, "publication_level": lvl, "author": "Javed Alam"}
    if pid in BY:
        BY[pid].update(node)
    else:
        N.append(node); BY[pid] = node
    if (pid,"M.01") not in existing:
        num += 1
        rels["relationships"].append({"id": f"R.{num:03d}", "source": pid, "target": "M.01", "type": "is_component_of",
            "evidence_qualifier": "structural", "note": "Publication (representation) of capability module M.01.", "origin": "architecture"})
(ROOT/"data/nodes.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2)+"\n")
(ROOT/"data/relationships.json").write_text(json.dumps(rels, ensure_ascii=False, indent=2)+"\n")
print(len(N), "nodes;", len(rels["relationships"]), "relationships")
