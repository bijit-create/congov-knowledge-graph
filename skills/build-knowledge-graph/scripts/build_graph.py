#!/usr/bin/env python3
"""Build an Obsidian vault and an interactive graph page from a graph-data.json file.

Usage: python3 build_graph.py <graph-data.json> <output-folder> [--page <page.html>]

The output folder becomes the vault. A copy of graph-data.json is stored in it so the
vault can be checked or rebuilt later.
"""
import json, os, re, shutil, sys
from collections import defaultdict

DEFAULT_GATES = {"Fact or term": "before teaching", "Concept": "before teaching",
                 "Procedure": "before attainment", "Principle": "before attainment"}
TYPES = ["requires", "is part of", "is format of", "contrasts with", "extends", "revisits", "precedes in sequence"]


def main(src, out, page=None):
    d = json.load(open(src, encoding="utf-8"))
    meta = d["meta"]
    gates = meta.get("gates", DEFAULT_GATES)
    DOM = d["domains"]
    LO = {o["id"]: o for o in d["outcomes"]}
    SK = {s["id"]: s for s in d["skills"]}
    KI = {k["id"]: k for k in d["knowledge_items"]}

    if os.path.exists(out):
        shutil.rmtree(out)
    F = dict(start="0 Start here", canvas="1 Canvas", dom="1 Canvas/Domains", lo="2 Learning outcomes",
             sk="3 Skills", ki="4 Knowledge items", route="5 Routes", test="6 Stress test", err="7 Error layer")
    for f in F.values():
        os.makedirs(os.path.join(out, f), exist_ok=True)
    shutil.copy(src, os.path.join(out, "graph-data.json"))

    ASCII = {"—": "-", "–": "-", "’": "'", "‘": "'", "“": "", "”": "", "×": "x", "÷": "div", "₹": "Rs ", "°": " deg", "½": " 1/2", "²": "2", "³": "3"}
    def short(t, n=60):
        for a, b in ASCII.items():
            t = t.replace(a, b)
        t = t.encode("ascii", "ignore").decode()  # file titles stay plain ASCII so Windows tools read them correctly
        t = re.sub(r"\s+", " ", t)
        t = re.sub(r'[\\/:*?"<>|\[\]#^]', "", t).strip().rstrip(".")
        return t if len(t) <= n else t[:n].rsplit(" ", 1)[0]
    SUBJ = {i: f"{i} {short(o['text'], 55)}" for i, o in LO.items()}
    SUBJ.update({i: f"{i} {short(s['statement'])}" for i, s in SK.items()})
    SUBJ.update({i: f"{i} {short(k['statement'])}" for i, k in KI.items()})
    L = lambda i, a=None: f"[[{SUBJ[i]}|{a}]]" if a else f"[[{SUBJ[i]}]]"
    Lt = lambda i, a: f"[[{SUBJ[i]}\\|{a}]]"
    kindname = lambda i: "Skill" if i in SK else "Knowledge item" if i in KI else "Outcome"
    sk_dom = lambda s: LO[s["outcome"]]["domain"]
    grade = lambda i: LO[i]["grade"] if i in LO else LO[SK[i]["outcome"]]["grade"] if i in SK else KI[i]["first_grade"]

    def strength(ki, helpful):
        return "helpful" if helpful else f"required {gates[KI[ki]['kind']]}"

    out_l, in_l = defaultdict(list), defaultdict(list)
    def add(a, b, ty, basis="", st="", reason=""):
        out_l[a].append((ty, b, basis, st, reason)); in_l[b].append((ty, a, basis, st, reason))
    REQ = []
    for s in d["skills"]:
        for r in s["requires"]:
            st = strength(r["ki"], r.get("helpful")); REQ.append((s["id"], r["ki"], st)); add(s["id"], r["ki"], "requires", r["basis"], st)
    for r in d.get("ki_requires", []):
        st = strength(r["to"], r.get("helpful")); REQ.append((r["from"], r["to"], st)); add(r["from"], r["to"], "requires", r["basis"], st)
    PARTOF = []
    for s in d["skills"]:
        for p in s.get("part_of", []):
            PARTOF.append((s["id"], p["skill"], p.get("always", False)))
            add(s["id"], p["skill"], "is part of", "authored", "always" if p.get("always") else "sometimes",
                "Carried out in every task of the target skill." if p.get("always") else "Carried out in some tasks of the target skill.")
    for l in d.get("links", []):
        add(l["from"], l["to"], l["type"], "authored", "", l.get("reason", ""))
    ROUTE_LINKS = []
    for rt in d.get("routes", []):
        mapped = [st["skill"] for st in rt["steps"] if st.get("skill")]
        for a, b in zip(mapped, mapped[1:]):
            add(a, b, "precedes in sequence", rt.get("source", "route"), "", "Order on the route."); ROUTE_LINKS.append((a, b))

    yl = lambda items: "\n".join(f'  - "{x}"' for x in items)
    def fm_links(i):
        lines = []
        for lab, want in [("requires_before_teaching", "required before teaching"), ("requires_before_attainment", "required before attainment"), ("requires_helpful", "helpful")]:
            ts = [L(t) for ty, t, b, st, r in out_l[i] if ty == "requires" and st == want]
            if ts: lines.append(f"{lab}:\n{yl(ts)}")
        for lab, want in [("always_part_of", "always"), ("sometimes_part_of", "sometimes")]:
            ts = [L(t) for ty, t, b, st, r in out_l[i] if ty == "is part of" and st == want]
            if ts: lines.append(f"{lab}:\n{yl(ts)}")
        for ty in TYPES[2:]:
            ts = [L(t) for tt, t, *_ in out_l[i] if tt == ty]
            if ts: lines.append(f"{ty.replace(' ', '_')}:\n{yl(ts)}")
        return "\n".join(lines)
    def table(rows, head):
        if not rows: return "None recorded.\n"
        s = f"| Type | {head} | Basis | Strength | Reason |\n|---|---|---|---|---|\n"
        for ty, t, b, st, r in sorted(rows, key=lambda x: (TYPES.index(x[0]), x[1])):
            s += f"| {ty} | {kindname(t)} {L(t)} | {b or '—'} | {st or '—'} | {r or '—'} |\n"
        return s
    def write(folder, title, text):
        with open(os.path.join(out, F[folder], title + ".md"), "w", encoding="utf-8") as fh: fh.write(text)
    tag = lambda s: s.lower().replace(" ", "-")
    built = set(meta.get("built_domains", []))

    # domains
    by_dom = defaultdict(list)
    for o in d["outcomes"]: by_dom[o["domain"]].append(o)
    for code, nm in DOM.items():
        body = f"---\ntype: domain\ntags: [domain]\n---\n# {nm}\n\n{'Skills built.' if code in built else 'Outcome level only; skills not yet built.'}\n\n"
        for g in meta["grades"]:
            body += f"## Grade {g}\n\n" + ("\n".join(f"- {L(o['id'])}" for o in by_dom[code] if o["grade"] == g) or "- none") + "\n\n"
        write("dom", nm, body)

    # outcomes
    sk_by_lo = defaultdict(list)
    for s in d["skills"]: sk_by_lo[s["outcome"]].append(s["id"])
    for o in d["outcomes"]:
        fm = (f"---\ntype: learning-outcome\nid: {o['id']}\nsource_code: {o.get('code') or 'none'}\ngrade: {o['grade']}\n"
              f"domain: \"[[{DOM[o['domain']]}]]\"\nncf_curricular_goal: [{', '.join(o.get('ncf_goal', []))}]\n"
              f"ncf_competency: [{', '.join(o.get('ncf_competency', []))}]\nnas_code: [{', '.join(o.get('nas_code', []))}]\nsource: \"{meta['source']['label']}\"\n"
              f"source_url: {meta['source'].get('url', '')}\ntags: [learning-outcome, grade-{o['grade']}, {tag(DOM[o['domain']])}]\n---\n")
        body = f"# {o['id']}\n\n> {o['text']}\n\nSourced statement, quoted as written. Grade {o['grade']}. Domain: [[{DOM[o['domain']]}]].\n\n"
        if o.get("nas_code"): body += f"NAS code as SLOF records it: {', '.join(o['nas_code'])}. This is a mapping to a National Achievement Survey outcome, not an identifier of this outcome.\n\n"
        if o.get("note"): body += f"**Note.** {o['note']}\n\n"
        body += "## Skills\n\n"
        body += ("| Skill | Role |\n|---|---|\n" + "".join(f"| {Lt(k, k)} {SK[k]['statement']} | {SK[k]['role']} |\n" for k in sk_by_lo[o["id"]]) + "\n") if sk_by_lo[o["id"]] else "Not yet built.\n"
        write("lo", SUBJ[o["id"]], fm + body)

    # error layer
    ERR = d.get("errors", [])
    err_by_skill = defaultdict(list)
    for e in ERR: err_by_skill[e["skill"]].append(e)
    for e in ERR: SUBJ[e["id"]] = f"{e['id']} {short((e['task'] + ' gives ' + e['wrong_answer']) if e.get('task') else e['wrong_answer'], 50)}"
    def target(c):
        t = c.get("points_to")
        return L(t) if t in SUBJ else (t or "—")
    for e in ERR:
        authored = e.get("origin") in ("authored", "research", "learner data")
        fm = (f"---\ntype: error-pattern\nid: {e['id']}\nskill: \"{L(e['skill'])}\"\nstatus: {e['status']}\norigin: {e['origin']}\n"
              f"observed_count: {e.get('observed_count', 0)}\nrepresentation: {e.get('representation', '')}\ntags: [error-pattern, {e['status']}, {'authored' if authored else 'seeded'}]\n---\n")
        body = f"# {e['id']}\n\nSkill: {L(e['skill'])}. Task type: {e['task_type']}. Form: {e.get('representation', '')}.\n\n"
        if authored:
            body += (f"| | |\n|---|---|\n| Task | {e['task']} |\n| Wrong answer | **{e['wrong_answer']}** |\n| Operation that produces it | {e['operation']} |\n| Verification | {e['verified']} |\n"
                     f"| Status | {e['status']}; observed in learner data {e.get('observed_count', 0)} times |\n| Origin, source | {e['origin']}; {e.get('source', '')} |\n\n")
        else:
            body += (f"> The learner {e['wrong_answer']}.\n\nStatus: {e['status']}. Origin: {e['origin']} (seeded, not yet authored under the error-layer procedure). Source: {e.get('source', '')}.\n\n")
        body += "## Causes supported by the response\n\n| Cause | Points to | Evidence in the response |\n|---|---|---|\n"
        for c in e["causes"]:
            body += f"| {c['type']} | {target(c)} | {c.get('evidence') or c.get('origin', '')} |\n"
        if e.get("ruled_out") or e.get("excluded"):
            body += "\n## Ruled out\n\n| Cause | Reason |\n|---|---|\n"
            for r in e.get("ruled_out", []): body += f"| {r['type']} | {r['reason']} |\n"
            for a, b in e.get("excluded", []): body += f"| {a} | {b} |\n"
        if e.get("probes"):
            body += "\n## Probes\n\n"
            for pr in e["probes"]:
                body += (f"### {pr['id']}\n\n| | |\n|---|---|\n| Claim | {pr['claim']} |\n| Evidence | {pr['evidence']} |\n| Task | {pr['task']} |\n| Runs on | {pr.get('runs_on', '')} |\n\n"
                         "| Cause | Predicted response |\n|---|---|\n" + "".join(f"| {k} | {v} |\n" for k, v in pr.get("predictions", {}).items()) + "\n")
        if e.get("unseparated"):
            body += "## Not separated by any probe\n\n" + "".join(f"- {a} / {b}\n" for a, b in e["unseparated"]) + "\n"
        write("err", SUBJ[e["id"]], fm + body)
    idx = ("---\ntype: index\ntags: [error-layer]\n---\n# Error layer\n\nOne note per known wrong answer (error pattern), hung under the skill whose task produced it. "
           "Every pattern and every cause says where it came from and whether it has been observed. Nothing here is trusted until it is observed in learner data.\n\n"
           "To hide this layer in Obsidian's graph view, add `-path:\"7 Error layer\"` to the graph filter.\n\n"
           f"| Status | Count |\n|---|---|\n| expected, from the separation test | {sum(e['origin'] == 'separation test' for e in ERR)} |\n"
           f"| expected, authored under the error-layer procedure | {sum(e['origin'] == 'authored' for e in ERR)} |\n| expected, from published research | {sum(e['origin'] == 'research' for e in ERR)} |\n"
           f"| observed in learner data | {sum(e['status'] == 'observed' for e in ERR)} |\n\n## How a wrong answer flows\n\n"
           "1. A learner gives a wrong answer on a skill's attainment check.\n2. It is matched to an error pattern under that skill, or recorded as a new one.\n"
           "3. The pattern's possible causes are listed; each points at a knowledge item, a step skill, or a contrast pair in the graph.\n"
           "4. Probes run until one cause is left.\n5. The surviving cause decides what PAL teaches next, following the link it points to.\n\n## Patterns\n\n")
    for e in ERR: idx += f"- {L(e['id'])} on {L(e['skill'], e['skill'])}\n"
    write("err", "Error layer", idx)

    # skills
    for s in d["skills"]:
        k, g = s["id"], grade(s["id"])
        two = " or " in s["action"]
        stmt = ("Pass under V2 (one performance in two directions using one procedure); fails the V1 wording test (row 6)." if two else "Pass: one principal verb.")
        fm = (f"---\ntype: skill\nid: {k}\noutcome: \"{L(s['outcome'])}\"\ngrade: {g}\ndomain: \"[[{DOM[sk_dom(s)]}]]\"\n"
              f"role: {s['role']}\nreview: {s.get('review', 'pending')}\nauthored_by: ConveGenius\n{fm_links(k)}\n"
              f"tags: [skill, grade-{g}, {tag(DOM[sk_dom(s)])}]\n---\n")
        steps = ", ".join(f"{L(p['skill'])} ({'always' if p.get('always') else 'sometimes'})" for p in s.get("part_of", []))
        body = (f"# {k}\n\n> {s['statement']}\n\nAuthored by ConveGenius. Belongs to {L(s['outcome'])}.\n\n"
                f"| Field | Content |\n|---|---|\n| Action | {s['action']} |\n| Content | {s['content']} |\n| Conditions | {s['conditions']} |\n"
                f"| Role | {s['role']}{'; carried out inside ' + steps if steps else ''} |\n| Example task | {s['example']} |\n\n"
                f"## Grain tests (V2 §3.2)\n\n| Test | Result |\n|---|---|\n| Statement | {stmt} |\n"
                f"| Task | Pass: the example task produces evidence of this skill. |\n"
                f"| Separation | Pass against {L(s['separation']['neighbour'])}. {s['separation']['learner']} |\n"
                f"| Stopping rule | {s['stopping']} |\n| Second-person review | {s.get('review', 'pending').capitalize()} |\n\n"
                f"## Links\n\n{table(out_l[k], 'To')}\n## Linked from\n\n{table(in_l[k], 'From')}")
        if err_by_skill[k]:
            body += "\n## Known wrong answers (error layer)\n\n| Pattern | Wrong answer | Status | Possible causes |\n|---|---|---|---|\n"
            for e in err_by_skill[k]:
                body += f"| {L(e['id'], e['id'])} | {e['wrong_answer']} | {e['status']} ({e['origin']}) | {len(e['causes'])} |\n"
        write("sk", SUBJ[k], fm + body)

    # knowledge items
    for kk in d["knowledge_items"]:
        k = kk["id"]; fail = kk["tests"].get("sentence") == "fail" or kk["tests"].get("subject") == "fail" or kk["tests"].get("truth") == "fail"
        users = sorted({f for ty, f, *_ in in_l[k] if ty == "requires" and f in SK})
        fm = (f"---\ntype: knowledge-item\nid: {k}\nkind: {kk['kind']}\ngate: required {gates[kk['kind']]}\nrationale: {kk['rationale']} rationale\n"
              f"first_expected_grade: {kk['first_grade']}\ntests:\n  sentence: {kk['tests']['sentence']}\n  subject: {kk['tests']['subject']}\n  truth: {kk['tests']['truth']}\n"
              f"entry_check: not yet written\nauthored_by: ConveGenius\n{fm_links(k)}\ntags: [knowledge-item, {tag(kk['kind'])}{', fails-test' if fail else ''}]\n---\n")
        body = (f"# {k}\n\n> {kk['statement']}\n\nKind: {kk['kind']}. Where required, it is required **{gates[kk['kind']]}**. "
                f"{kk['rationale'].capitalize()} rationale. First expected in Grade {kk['first_grade']}.\n\n")
        if kk.get("note"): body += f"**Note.** {kk['note']}\n\n"
        if users: body += f"Required by skills in grade(s): {', '.join(map(str, sorted({grade(u) for u in users})))}.\n\n"
        body += f"## Links\n\n{table(out_l[k], 'To')}\n## Linked from\n\n{table(in_l[k], 'From')}"
        write("ki", SUBJ[k], fm + body)

    # step cases (row 13 / 14)
    req = defaultdict(set)
    for a, b, st in REQ:
        if st != "helpful": req[a].add(b)
    def clos(i, seen=None):
        seen = set() if seen is None else seen
        for t in req[i]:
            if t not in seen: seen.add(t); clos(t, seen)
        return seen
    CASES = []
    for a, b, alw in PARTOF:
        miss = sorted(clos(a) - clos(b))
        CASES.append((a, b, alw, "absorbed" if not miss else "not absorbed", miss))
    rc = ("---\ntype: stress-test\ntags: [stress-test]\n---\n# Step skills (rows 13 and 14)\n\n"
          "Each row is a skill carried out inside another. **Always** means every task of the target needs the step; **sometimes** means only some do. "
          "**Absorbed** means the target's own knowledge items already reach everything the step needs.\n\n"
          "| Step | Target | Always or sometimes | Result | Reached only through the step |\n|---|---|---|---|---|\n")
    for a, b, alw, res, miss in CASES:
        rc += f"| {Lt(a, a)} | {Lt(b, b)} | {'always' if alw else 'sometimes'} | {res} | {', '.join(Lt(m, m) for m in miss) or '—'} |\n"
    na = sum(c[3] == "absorbed" for c in CASES); nal = sum(c[2] for c in CASES)
    rc += f"\n{na} of {len(CASES)} absorbed. {nal} are always part of their target: these are the cases that act as a requirement.\n"
    write("test", "Step skills", rc)

    # routes
    for rt in d.get("routes", []):
        s = f"---\ntype: route\ntags: [route]\n---\n# Route — {DOM.get(rt.get('domain'), rt['id'])} ({rt.get('source', '')})\n\n| Step | Wording | Skill |\n|---|---|---|\n"
        for n, st in enumerate(rt["steps"], 1):
            s += f"| {n} | {st['label']} | {L(st['skill']) if st.get('skill') else 'no skill: no outcome asks for this'} |\n"
        write("route", f"Route - {rt['id']}", s)

    # canvas
    cv = "---\ntype: canvas\ntags: [canvas]\n---\n# Canvas\n\nRows are domains, columns are grades. Each outcome appears once. Skill counts in brackets.\n\n| Domain | " + " | ".join(f"Grade {g}" for g in meta["grades"]) + " |\n|---|" + "---|" * len(meta["grades"]) + "\n"
    for code, nm in DOM.items():
        cv += f"| [[{nm}]] | " + " | ".join("<br>".join(f"{Lt(o['id'], o['id'])} ({len(sk_by_lo[o['id']])})" for o in by_dom[code] if o["grade"] == g) or "—" for g in meta["grades"]) + " |\n"
    cv += f"\nOutcomes: {len(d['outcomes'])}; placed: {sum(len(v) for v in by_dom.values())}.\n"
    write("canvas", "Canvas", cv)

    # start here and findings
    st = (f"---\ntype: index\ntags: [index]\n---\n# {meta['title']}\n\nSource: {meta['source']['label']}. Everything below the outcomes is authored by ConveGenius.\n\n"
          f"| | Count |\n|---|---|\n| Outcomes | {len(d['outcomes'])} |\n| Domains with skills | {len(built)} of {len(DOM)} |\n"
          f"| Skills | {len(SK)} ({sum(s['role'] != 'step' for s in d['skills'])} outcome tasks, {sum(s['role'] == 'step' for s in d['skills'])} steps) |\n"
          f"| Knowledge items | {len(KI)} |\n| Requires links | {len(REQ)} |\n| Step links | {len(PARTOF)} ({nal} always) |\n\n"
          "Start with [[Canvas]], then a domain, then an outcome. [[Findings]] lists what building showed. Review of every skill is pending until marked.\n")
    if d.get("decisions"):
        st += "\n## Decisions applied (from the decision log)\n\n| Row | Applied as |\n|---|---|\n" + "".join(f"| {r} | {t} |\n" for r, t in d["decisions"].items())
    write("start", "Start here", st)
    fd = "---\ntype: findings\ntags: [findings]\n---\n# Findings\n\n" + "".join(f"## {DOM.get(c, c)}\n\n{t}\n\n" for c, t in d.get("findings", {}).items())
    write("start", "Findings", fd)

    os.makedirs(os.path.join(out, ".obsidian"), exist_ok=True)
    rgb = lambda h: int(h.lstrip("#"), 16)
    json.dump({"showTags": False, "hideUnresolved": True, "showArrow": True, "colorGroups": [
        {"query": f'path:"{F["lo"]}"', "color": {"a": 1, "rgb": rgb("#E8833A")}},
        {"query": f'path:"{F["sk"]}"', "color": {"a": 1, "rgb": rgb("#3A7BD5")}},
        {"query": f'path:"{F["ki"]}"', "color": {"a": 1, "rgb": rgb("#3BA55C")}},
        {"query": f'path:"{F["dom"]}"', "color": {"a": 1, "rgb": rgb("#8E5BD5")}}]},
        open(os.path.join(out, ".obsidian", "graph.json"), "w"), indent=2)

    # page
    if page:
        nodes, edges = [], []
        for o in d["outcomes"]:
            if o["domain"] in built: nodes.append(dict(id=o["id"], t="LO", g=o["grade"], s=o["text"], code=o.get("code") or "none", cg=o.get("ncf_goal", []), nas=o.get("nas_code", [])))
        for s in d["skills"]:
            nodes.append(dict(id=s["id"], t="SK", g=grade(s["id"]), s=s["statement"], action=s["action"], content=s["content"], cond=s["conditions"],
                              ex=s["example"], sep=s["separation"]["neighbour"], sepl=s["separation"]["learner"], stop=s["stopping"], role=s["role"]))
            edges.append(dict(a=s["id"], b=s["outcome"], ty="belongs to"))
        lowest = min(meta["grades"]) - 1
        for kk in d["knowledge_items"]:
            nodes.append(dict(id=kk["id"], t="KI", g=max(kk["first_grade"], lowest), fg=kk["first_grade"], s=kk["statement"], kind=kk["kind"],
                              rat=kk["rationale"], fail=kk["tests"]["sentence"] == "fail"))
        for a, b, st_ in REQ: edges.append(dict(a=a, b=b, ty=st_))
        for a, b, alw in PARTOF: edges.append(dict(a=a, b=b, ty="is part of", r="always" if alw else "sometimes"))
        for l in d.get("links", []): edges.append(dict(a=l["from"], b=l["to"], ty=l["type"], r=l.get("reason", "")))
        for a, b in ROUTE_LINKS: edges.append(dict(a=a, b=b, ty="precedes in sequence", r="route"))
        errs = [dict(id=e["id"], skill=e["skill"], wrong=e["wrong_answer"], task=e.get("task") or e["task_type"], ttype=e["task_type"], op=e.get("operation", ""), ver=e.get("verified", ""),
                     rep=e.get("representation", ""), status=e["status"], origin=e["origin"], source=e.get("source", ""), n=e.get("observed_count", 0),
                     ruled=[(r["type"], r["reason"]) for r in e.get("ruled_out", [])] + [list(x) for x in e.get("excluded", [])],
                     causes=[dict(type=c["type"], to=c.get("points_to"), ev=c.get("evidence") or c.get("origin", ""), status=c["status"]) for c in e["causes"]],
                     probes=e.get("probes", []), unsep=e.get("unseparated", [])) for e in ERR]
        gd = dict(nodes=nodes, edges=edges, errors=errs, cases={f"{a}>{b}": res for a, b, alw, res, m in CASES}, grades=meta["grades"],
                  title=meta.get("page_title", meta["title"]))
        tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_template.html"), encoding="utf-8").read()
        sub = meta.get("page_subtitle", f"{meta['subject']}, Grades {meta['grades'][0]}–{meta['grades'][-1]} · outcomes from {meta['source']['label']}; skills and knowledge items authored by ConveGenius")
        html = tpl.replace("__TITLE__", gd["title"]).replace("__SUBTITLE__", sub).replace("__DATA__", json.dumps(gd, ensure_ascii=False))
        open(page, "w", encoding="utf-8").write(html)
    print(f"Built {out}: {len(d['outcomes'])} outcomes, {len(SK)} skills, {len(KI)} knowledge items, {len(REQ)} requires links, "
          f"{len(PARTOF)} step links ({na} absorbed, {nal} always), {len(ERR)} error patterns." + (f" Page: {page}" if page else ""))


if __name__ == "__main__":
    args = sys.argv[1:]
    page = None
    if "--page" in args:
        i = args.index("--page"); page = args[i + 1]; del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    main(args[0], args[1], page)
