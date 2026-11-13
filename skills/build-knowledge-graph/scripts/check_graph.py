#!/usr/bin/env python3
"""Check a graph-data.json file against the curriculum framework rules.

Usage: python3 check_graph.py <graph-data.json> [--report <report.md>]

Exit code 0 when there are no errors (warnings allowed), 1 otherwise.
"""
import json, re, sys
from collections import Counter

KINDS = {"Fact or term", "Concept", "Procedure", "Principle"}
LINK_TYPES = {"is format of", "contrasts with", "extends", "revisits", "precedes in sequence"}
BASES = {"mathematical necessity", "instructional route", "evidence from learners"}
ROLES = {"outcome task", "step"}
# ConGov writing rules: words used only in their literal sense
BANNED = [r"\bname[sd]?\b", r"\bnaming\b", r"\bsurviv\w*"]


def check(d):
    E, W = [], []
    LO = {o["id"]: o for o in d.get("outcomes", [])}
    SK = {s["id"]: s for s in d.get("skills", [])}
    KI = {k["id"]: k for k in d.get("knowledge_items", [])}
    DOM = d.get("domains", {})
    built = set(d.get("meta", {}).get("built_domains", []))

    for i, c in Counter([o["id"] for o in d["outcomes"]] + list(SK) + list(KI)).items():
        if c > 1: E.append(f"{i}: identifier used {c} times")
    for o in d["outcomes"]:
        if o.get("domain") not in DOM: E.append(f"{o['id']}: domain '{o.get('domain')}' is not in the domain list")
        if o.get("domain") in built and not any(s["outcome"] == o["id"] for s in SK.values()):
            W.append(f"{o['id']}: in a built domain but has no skills")

    for s in SK.values():
        i = s["id"]
        for f in ["outcome", "statement", "action", "content", "conditions", "role", "example", "stopping"]:
            if not str(s.get(f, "")).strip(): E.append(f"{i}: missing field '{f}'")
        if s.get("outcome") not in LO: E.append(f"{i}: outcome '{s.get('outcome')}' does not exist")
        if s.get("role") not in ROLES: E.append(f"{i}: role must be 'outcome task' or 'step'")
        sep = s.get("separation", {})
        if sep.get("neighbour") not in SK: E.append(f"{i}: separation neighbour '{sep.get('neighbour')}' is not a skill")
        if sep.get("neighbour") == i: E.append(f"{i}: separation neighbour is the skill itself")
        if len(str(sep.get("learner", ""))) < 20 or str(sep.get("learner", "")).lower().startswith("see "):
            E.append(f"{i}: separation test has no described learner (write a specific learner and wrong answer, not a cross-reference)")
        if len(str(s.get("conditions", ""))) < 15: W.append(f"{i}: conditions look thin ('{s.get('conditions')}')")
        if " and " in s.get("action", ""): W.append(f"{i}: action joins two verbs with 'and' (statement test)")
        if not s.get("requires"): W.append(f"{i}: requires no knowledge item")
        for r in s.get("requires", []):
            if r["ki"] in SK: E.append(f"{i}: requires a skill ({r['ki']}); a skill-to-skill relation must be 'part_of'")
            elif r["ki"] not in KI: E.append(f"{i}: requires unknown knowledge item {r['ki']}")
            if r.get("basis") not in BASES: E.append(f"{i} -> {r['ki']}: basis must be one of {sorted(BASES)}")
        for p in s.get("part_of", []):
            if p["skill"] not in SK: E.append(f"{i}: part_of unknown skill {p['skill']}")
            if "always" not in p: W.append(f"{i} -> {p['skill']}: part_of does not say always or sometimes")
        if s.get("role") == "step" and not s.get("part_of"): W.append(f"{i}: role is step but it is part of no skill")

    used = set()
    for s in SK.values(): used |= {r["ki"] for r in s.get("requires", [])}
    for r in d.get("ki_requires", []):
        if r["from"] not in KI or r["to"] not in KI: E.append(f"knowledge item link {r['from']} -> {r['to']}: both ends must be knowledge items")
        if r.get("basis") not in BASES: E.append(f"{r['from']} -> {r['to']}: basis must be one of {sorted(BASES)}")
        used.add(r["to"])
    for k in KI.values():
        if k.get("kind") not in KINDS: E.append(f"{k['id']}: kind '{k.get('kind')}' is not one of {sorted(KINDS)}")
        t = k.get("tests", {})
        for x in ["sentence", "subject", "truth"]:
            if t.get(x) not in ("pass", "fail"): E.append(f"{k['id']}: test '{x}' must be pass or fail")
            elif t.get(x) == "fail": W.append(f"{k['id']}: fails the {x} test ({k.get('note', '')[:80]})")
        st = k.get("statement", "")
        if re.match(r"^(the )?(learner|child|student)", st.lower()): E.append(f"{k['id']}: subject test fails, statement is about the learner")
        if len(st.split()) < 4: W.append(f"{k['id']}: statement may be a topic, not a sentence ('{st}')")
        if k["id"] not in used: W.append(f"{k['id']}: not required by anything")

    for l in d.get("links", []):
        if l["type"] not in LINK_TYPES: E.append(f"link {l['from']} -> {l['to']}: type '{l['type']}' is not in the closed list")
        for e in (l["from"], l["to"]):
            if e not in SK and e not in KI and e not in LO: E.append(f"link {l['from']} -> {l['to']}: unknown end {e}")
        if not l.get("reason"): W.append(f"link {l['from']} -> {l['to']}: no reason given")
    for rt in d.get("routes", []):
        for st in rt["steps"]:
            if st.get("skill") and st["skill"] not in SK: E.append(f"route {rt['id']}: unknown skill {st['skill']}")
            if not st.get("skill"): W.append(f"route {rt['id']}: step '{st['label']}' has no skill")

    CAUSES = {"missing knowledge item", "missing step skill", "language access", "mathematical interpretation", "conceptual discrimination",
              "procedure selection", "procedure execution", "recording", "misconception", "slip"}
    for e in d.get("errors", []):
        i = e["id"]
        if e.get("skill") not in SK: E.append(f"{i}: skill '{e.get('skill')}' does not exist")
        if e.get("status") not in ("expected", "observed"): E.append(f"{i}: status must be expected or observed")
        if e.get("status") == "observed" and not e.get("observed_count"): E.append(f"{i}: observed with no observed_count")
        if e.get("origin") not in ("separation test", "authored", "authored example", "research", "learner data"): E.append(f"{i}: origin '{e.get('origin')}' not allowed")
        if e.get("origin") == "research" and not e.get("source"): E.append(f"{i}: research pattern with no citation")
        authored = e.get("origin") in ("authored", "research", "learner data")
        if authored:
            for f in ("task", "wrong_answer", "operation", "verified"):
                if not str(e.get(f, "")).strip(): E.append(f"{i}: authored pattern missing '{f}'")
            if "but " in e.get("wrong_answer", ""): W.append(f"{i}: wrong_answer reads like a separation sentence, not a response")
        names = set()
        for c in e.get("causes", []):
            if c.get("type") not in CAUSES: E.append(f"{i}: cause type '{c.get('type')}' not in the closed list")
            if authored and not str(c.get("evidence", "")).strip(): E.append(f"{i}: cause '{c.get('type')}' has no evidence statement")
            to = c.get("points_to")
            if to is not None and to not in SK and to not in KI: E.append(f"{i}: cause points to unknown '{to}'")
            names.add(f"{c['type']} {to}" if to else c["type"])
        for r in e.get("ruled_out", []):
            if authored and not str(r.get("reason", "")).strip(): E.append(f"{i}: ruled-out cause '{r.get('type')}' has no reason")
        pairs = {(a, b) for a in names for b in names if a < b}
        sep = set()
        for pr in e.get("probes", []):
            pred = pr.get("predictions", {})
            if len(set(pred.values())) < 2: E.append(f"{i} {pr.get('id')}: probe predictions do not differ")
            for f in ("claim", "evidence", "task"):
                if not str(pr.get(f, "")).strip(): E.append(f"{i} {pr.get('id')}: probe missing '{f}'")
            ks = [k for k in pred if k in names]
            for a in ks:
                for b in ks:
                    if a < b and pred[a] != pred[b]: sep.add((a, b))
        if authored:
            left = sorted(pairs - sep)
            declared = {tuple(sorted(x)) for x in e.get("unseparated", [])}
            for pr_ in left:
                if tuple(sorted(pr_)) not in declared: W.append(f"{i}: causes not separated by any probe and not declared: {pr_[0]} / {pr_[1]}")
        if not authored and e.get("probes"): pass
    dup = [t for t, c in Counter(s["statement"].strip().lower() for s in SK.values()).items() if c > 1]
    for t in dup: E.append(f"duplicate skill statement: '{t}'")

    texts = [(s["id"], s[f]) for s in SK.values() for f in ("statement", "stopping")] + \
            [(s["id"], s["separation"].get("learner", "")) for s in SK.values()] + \
            [(l["from"], l.get("reason", "")) for l in d.get("links", [])] + list(d.get("findings", {}).items())
    for i, txt in texts:
        for pat in BANNED:
            for m in re.findall(pat, txt, flags=re.I):
                W.append(f"{i}: style rule, '{m}' used (ConGov writing rules)")
    return E, W


def main():
    args = sys.argv[1:]
    rep = None
    if "--report" in args:
        i = args.index("--report"); rep = args[i + 1]; del args[i:i + 2]
    if len(args) != 1: sys.exit(__doc__)
    d = json.load(open(args[0], encoding="utf-8"))
    E, W = check(d)
    lines = [f"# Framework check — {d.get('meta', {}).get('title', args[0])}", "",
             f"{len(d['outcomes'])} outcomes, {len(d['skills'])} skills, {len(d['knowledge_items'])} knowledge items.",
             f"**{len(E)} errors, {len(W)} warnings.**", "", "## Errors", ""] + [f"- {e}" for e in E or ["None."]] + \
            ["", "## Warnings", ""] + [f"- {w}" for w in W or ["None."]]
    text = "\n".join(lines) + "\n"
    if rep: open(rep, "w", encoding="utf-8").write(text)
    print(text)
    sys.exit(1 if E else 0)


if __name__ == "__main__":
    main()
