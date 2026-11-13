# graph-data.json

One file holds the whole graph. The build script turns it into the vault and the page; the check script reads it. A copy is stored at the root of every vault.

```json
{
  "meta": {
    "title": "PAL Maths Grades 6-8 Knowledge Graph",
    "page_title": "Grades 6–8 Maths Knowledge Graph",
    "page_subtitle": "Mathematics, Grades 6–8 · NCERT (2017) outcomes from SLOF",
    "subject": "Mathematics",
    "profile": "maths",
    "grades": [6, 7, 8],
    "source": {"label": "ConveGenius SLOF Learning Outcome Master Sheet", "url": "https://docs.google.com/..."},
    "built_domains": ["RN"],
    "gates": {"Fact or term": "before teaching", "Concept": "before teaching",
              "Procedure": "before attainment", "Principle": "before attainment"}
  },
  "domains": {"RN": "Rational numbers", "NA": "Not assigned"},
  "decisions": {"15": "Facts, terms, concepts before teaching; procedures, principles before attainment."},
  "outcomes": [
    {"id": "LO-M701", "grade": 7, "domain": "RN", "text": "Multiplies /divides two integers",
     "code": "M701", "ncf_goal": ["CG-1"], "ncf_competency": ["C-1.1"], "nas_code": [], "note": ""}
  ],
  "skills": [
    {"id": "SK-RN-19", "outcome": "LO-M701",
     "statement": "Multiplies two integers, at least one of them negative.",
     "action": "multiplies", "content": "two integers, at least one negative",
     "conditions": "one factor from -20 to 20, the other from -12 to 12; written symbols",
     "role": "outcome task",
     "example": "(-14) × 6 = ?   (-9) × (-8) = ?",
     "separation": {"neighbour": "SK-RN-20", "learner": "A learner gives (-9) × (-8) = 72 but (-72) ÷ (-8) = -9."},
     "stopping": "The sign rule and the multiplication of sizes are practised together in every task.",
     "requires": [{"ki": "KI-RN-25", "basis": "mathematical necessity"},
                  {"ki": "KI-RN-60", "basis": "mathematical necessity", "helpful": true}],
     "part_of": [{"skill": "SK-RN-37", "always": false}],
     "review": "pending"}
  ],
  "knowledge_items": [
    {"id": "KI-RN-25", "statement": "The product of two integers with the same sign is positive, ...",
     "kind": "Principle", "rationale": "with", "first_grade": 7,
     "tests": {"sentence": "pass", "subject": "pass", "truth": "pass"}, "note": ""}
  ],
  "ki_requires": [{"from": "KI-RN-74", "to": "KI-RN-25", "basis": "mathematical necessity"}],
  "links": [{"from": "SK-RN-01", "to": "SK-RN-34", "type": "extends", "reason": "From adding integers to adding rational numbers."}],
  "routes": [{"id": "route-rn-v2", "domain": "RN", "source": "V2 §4.2",
              "steps": [{"label": "Compares rational numbers", "skill": "SK-RN-33"}, {"label": "Locates integers", "skill": null}]}],
  "findings": {"RN": "- markdown bullet list for the stage"}
}
```

## Field rules

- `role`: `outcome task` or `step`. A step has at least one `part_of`.
- `basis`: `mathematical necessity`, `instructional route` or `evidence from learners`.
- `kind`: `Fact or term`, `Concept`, `Procedure` or `Principle`.
- `rationale`: `with` or `without`.
- `links[].type`: `is format of`, `contrasts with`, `extends`, `revisits`. (`requires` and `is part of` live on the records; `precedes in sequence` comes from routes.)
- Outcomes in domains not yet built stay in the file; they appear on the canvas at outcome level.
- `nas_code` (optional): the NAS LO code(s) SLOF records for the outcome. It is a mapping to a National Achievement Survey outcome, often from another class, and can repeat across outcomes, so it is never used as the outcome id.

## Error layer (optional)

`errors` holds known wrong answers (error patterns), one or more per skill. The page shows them only when the viewer turns the error layer on; the vault keeps them in `7 Error layer`.

```json
"errors": [
  {"id": "EP-RN-31-01", "skill": "SK-RN-31",
   "wrong_answer": "gives 7.5 ÷ 0.3 = 2.5, the quotient with the divisor's decimal point removed",
   "task_type": "7.5 ÷ 0.3 = ?", "representation": "written symbols",
   "status": "expected", "origin": "authored example", "source": "authored by ConveGenius, 6 Oct 2026", "observed_count": 0,
   "causes": [
     {"type": "missing knowledge item", "points_to": "KI-RN-39", "origin": "requires link", "probe": "Rewrite 7.5 ÷ 0.3 so that the divisor is a whole number.", "status": "possible"},
     {"type": "slip", "points_to": null, "origin": "always listed", "probe": "Repeat the task type.", "status": "possible"}],
   "excluded": [["language access", "the task has no words"]]}
]
```

- `status`: `expected` (authored, not yet seen) or `observed` (seen in learner data; `observed_count` says how often).
- `origin`: `separation test`, `authored example`, `research` (cite the source in `source`) or `learner data`.
- `causes[].type`: one of the framework's explanations plus `missing step skill`: missing knowledge item, missing step skill, language access, mathematical interpretation, conceptual discrimination, procedure selection, procedure execution, recording, misconception, slip.
- `causes[].points_to`: the knowledge item or skill PAL would teach next; `null` for slip.
- `causes[].origin`: how the cause was arrived at (`requires link`, `is part of link (always)`, `contrasts with link`, `kind of required item`, `authored`, `research`).
- `causes[].status`: `possible`, `confirmed` or `ruled out` once probes have run.
- `scripts/derive_errors.py` seeds one pattern per skill from the separation test, with causes read off the graph and probes marked "not yet written".
