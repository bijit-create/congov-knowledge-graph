#!/usr/bin/env python3
"""Seed the error layer of a graph-data.json from what the graph already holds.

Usage: python3 derive_errors.py <graph-data.json>

For every skill, the separation test's wrong answer becomes one error pattern with status
"expected" and origin "separation test". Its possible causes are read off the graph, never invented:
  - missing knowledge item: one per required knowledge item of the skill
  - missing step skill: one per step that is always part of the skill
  - conceptual discrimination: one per contrasts-with link touching the skill or its required items
  - slip: always listed
Probes are marked "not yet written". Existing error records with origin other than "separation test"
are kept unchanged.
"""
import json, re, sys

CAUSE_TYPES = ["missing knowledge item", "missing step skill", "language access", "mathematical interpretation",
               "conceptual discrimination", "procedure selection", "procedure execution", "recording", "misconception", "slip"]


def main(path):
    d = json.load(open(path, encoding="utf-8"))
    SK = {s["id"]: s for s in d["skills"]}
    KI = {k["id"]: k for k in d["knowledge_items"]}
    contrasts = [(l["from"], l["to"], l.get("reason", "")) for l in d.get("links", []) if l["type"] == "contrasts with"]
    keep = [e for e in d.get("errors", []) if e.get("origin") != "separation test"]
    kept_skills = {e["skill"] for e in keep}
    out = list(keep)
    n = 0
    for s in d["skills"]:
        if s["id"] in kept_skills:
            continue
        learner = s["separation"]["learner"]
        m = re.search(r"(?:gives|writes|says|answers|calls|treats|adds|subtracts|divides|multiplies|states|reads|places|puts|solves|computes|finds|classifies)\b.*", learner)
        wrong = m.group(0).rstrip(".") if m else learner
        causes = []
        for r in s["requires"]:
            if r.get("helpful"):
                continue
            causes.append(dict(type="missing knowledge item", points_to=r["ki"], origin="requires link", probe="not yet written", status="possible"))
        for p in s.get("part_of", []):
            pass
        for t in d["skills"]:
            for p in t.get("part_of", []):
                if p["skill"] == s["id"] and p.get("always"):
                    causes.append(dict(type="missing step skill", points_to=t["id"], origin="is part of link (always)", probe="not yet written", status="possible"))
        ids = {s["id"]} | {r["ki"] for r in s["requires"]}
        for a, b, reason in contrasts:
            if a in ids or b in ids:
                other = b if a in ids else a
                causes.append(dict(type="conceptual discrimination", points_to=other, origin="contrasts with link", probe="matched pair on the critical feature (not yet written)", status="possible", note=reason))
        kinds = {KI[r["ki"]]["kind"] for r in s["requires"] if r["ki"] in KI}
        if "Procedure" in kinds:
            causes.append(dict(type="procedure execution", points_to=next(r["ki"] for r in s["requires"] if KI.get(r["ki"], {}).get("kind") == "Procedure"), origin="kind of required item", probe="work the same type step by step (not yet written)", status="possible"))
        causes.append(dict(type="slip", points_to=None, origin="always listed", probe="repeat the task type", status="possible"))
        n += 1
        out.append(dict(id=f"EP-{s['id'][3:]}-01", skill=s["id"], wrong_answer=wrong, task_type=s["example"], representation="written symbols",
                        status="expected", origin="separation test", source="authored by ConveGenius", observed_count=0, causes=causes))
    d["errors"] = out
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{n} error patterns seeded from separation tests; {len(keep)} authored patterns kept; {len(out)} in all.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
