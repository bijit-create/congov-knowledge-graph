---
name: curriculum-framework
description: Reference for the ConveGenius curriculum framework used to organise knowledge for PAL — learning outcomes, skills, knowledge items, the seven link types, the four skill grain tests, the three knowledge item tests, kinds and the before-teaching / before-attainment gates. Use when building or reviewing a curriculum knowledge graph, or when someone asks "is this a skill or a knowledge item", "which link type should this be", "does this skill pass the grain tests", "what does required before teaching mean", or "how do we write a skill".
---

# ConveGenius curriculum framework

Apply these definitions exactly. Take every term from the framework documents; never coin new object types or link types. When a framework decision is still open, say so and tag the record instead of choosing silently.

## Objects

| Tier | Object | Definition |
|---|---|---|
| Above the source boundary | Learning outcome | A grade- or band-specific statement of what a learner is expected to do. Quoted from the source (NCERT 2017 outcomes as recorded in SLOF), never rewritten. |
| Curriculum | Skill | Something a learner can do, written so that a task can show whether the learner can do it. One sentence, one principal verb: action, content, conditions. |
| Curriculum | Knowledge item | Something the learner knows: a complete mathematical statement that is true or false independent of any learner. |
| Evidence | Check, error pattern, candidate explanation | Not built by this plugin yet. Every knowledge item still needs an entry check (row 15). |
| Separate structure | Route | An ordered list of skills. States teaching order only. |

Everything below the outcome is authored by ConveGenius and must say so.

## The tests

- **Skill grain (V2 §3.2):** statement (one principal performance), task (a recognisable task type exists), separation (a learner can be described who passes this and fails a neighbouring skill), stopping rule (further splitting gives parts that cannot be practised or evidenced apart).
- **Knowledge item (three tests, all must pass):** sentence (a complete statement, not a topic or material), subject (the mathematics is the subject, not the learner), truth (true or false on its own).
- **Kind of knowledge item:** fact or term, concept, procedure, principle, decided by the two questions in `references/object-model.md`.

## Links

Seven types, closed list: requires, is part of, is format of, contrasts with, extends, revisits, precedes in sequence. Read `references/link-types.md` before writing any link. Two rules matter most:

1. **requires** always points at a knowledge item. A skill never requires a skill.
2. When one skill is carried out inside another, record **is part of** and state whether it is **always** part of the target (every task) or **sometimes** (some tasks).

## Gates (row 15, decided 6 Oct 2026)

A required fact, term or concept is required **before teaching** (taught directly first). A required procedure or principle is required **before attainment** (taught alongside; the skill is recorded as attained only once the item is held). Helpful items gate nothing.

## Reference files

- `references/object-model.md` — full definitions, kind questions, rationale label, worked examples.
- `references/link-types.md` — each link type, what it asserts, what it does not, examples, basis and strength.
- `references/production-rule.md` — how skills are derived from an outcome, and the record every skill carries.
- `references/maths-profile.md` — maths domains, number ranges, typical conditions, maths examples.
- `references/adding-a-subject-profile.md` — how to add English or another subject as a profile.
- `references/decision-log.md` — how to read the framework decision log and which rows change the build.
- `references/writing-rules.md` — ConGov writing rules for every authored sentence.
