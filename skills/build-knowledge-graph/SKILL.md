---
name: build-knowledge-graph
description: Builds a curriculum knowledge graph for PAL from a list of learning outcomes — skills, knowledge items and typed links under the ConveGenius curriculum framework — stage by stage with review checkpoints, and produces an Obsidian vault and an interactive graph page. Use when someone says "build a knowledge graph", "make the skill graph for Grade 7 maths", "break these outcomes into skills and knowledge items", "continue the knowledge graph with the next domain", or shares a SLOF sheet or outcome list and asks for skills.
---

# Build a knowledge graph

Load the `curriculum-framework` skill first and follow its definitions, production rule and writing rules throughout. Work in stages: one mathematical domain per stage, with a checkpoint after each stage. Never run the next stage before the user confirms the checkpoint.

## Step 1 — Read the decisions

Read `claude/math-framework-decision-log.md` from the ConGov project with the Projects tool. Apply decided rows; tag records touched by open rows. Follow `curriculum-framework/references/decision-log.md`. Tell the user in one line which rows have changed since 6 Oct 2026, if any.

## Step 2 — Take in the outcomes

Ask for the source if it was not given: a SLOF Google Sheet link, a document, or pasted text.

- **Google Sheet**: download it as .xlsx with the Google Drive connector, read the grade tabs with openpyxl, forward-fill merged cells, keep rows of the requested subject, and deduplicate outcomes that appear once per competency (merge their curricular goals and competencies).
- **Document or pasted text**: extract each outcome statement and any code.

Quote every outcome exactly. Note damaged text (lost symbols, typos) in the outcome's `note`. Assign each outcome one domain from the profile (`maths-profile.md`); use "NA" when none fits. Show the user a short table of domains with outcome counts and the proposed stage order, and confirm before authoring.

## Step 3 — Author one stage

For every outcome in the stage's domain, apply the production rule:

1. List the task types that show the outcome; write one outcome-task skill each.
2. Add step skills only where needed, with is part of links marked always or sometimes.
3. Fill the full record for every skill (`curriculum-framework/references/production-rule.md`).
4. Write the knowledge items each skill requires; run the three tests; classify the kind; reuse existing items.
5. Add requires links (basis, helpful where true), knowledge item to knowledge item links, and other typed links with a reason.
6. Map any route given by the framework document; record unmapped steps.
7. Write the stage findings.

Add the records to the data file (`references/data-format.md`). Keep ids stable across stages. Add the domain code to `meta.built_domains`.

## Step 4 — Check

Run:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-knowledge-graph/scripts/check_graph.py" graph-data.json --report check-report.md
```

Fix every error. Fix warnings where the fix is clear; otherwise list them in the stage findings. Re-run until there are no errors. Then do the judgment checks in `check-knowledge-graph/SKILL.md` for the new records.

## Step 4b — Error layer (only when asked)

When the user wants the error layer, run `scripts/derive_errors.py graph-data.json`. It seeds one error pattern per skill from the separation test and reads the possible causes off the graph (required knowledge items, always-steps, contrast pairs); it invents nothing and marks every probe "not yet written". Hand-written patterns (origin `authored example` or `research`, with a cited source) are kept. Never set a pattern to `observed` without learner data. The page shows the layer behind a toggle; the vault keeps it in `7 Error layer`. Format in `references/data-format.md`.

## Step 5 — Build and deliver

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-knowledge-graph/scripts/build_graph.py" graph-data.json "<vault folder>" --page graph-page.html
```

- Write the vault into the user's connected folder when there is one (move any earlier vault into a `_to_delete` subfolder first; never delete). Otherwise zip it and send it.
- Publish `graph-page.html` with the Artifact tool. Keep the same file path across stages so the link stays the same.
- Save `graph-data.json` and a short progress note (stage, counts, open questions) to the ConGov project so the next session can continue.

## Step 6 — Checkpoint

Tell the user, in plain words:

- what the stage produced (outcomes, skills split into outcome tasks and steps, knowledge items),
- the step cases: how many are absorbed, and how many are always part of their target,
- performances left out because no outcome asks for them,
- every judgment call the user should check,
- the next stage.

Ask whether to continue. Stop there.

## Resuming

Read `graph-data.json` from the vault or the project, then continue from the first domain not listed in `meta.built_domains`.

## Rules that never bend

- A skill never requires a skill.
- Outcomes are never rewritten or invented.
- Every authored object says it is authored by ConveGenius; review stays pending until a second person marks it.
- A separation learner is always a specific learner with a specific wrong answer.

## Files

- `scripts/build_graph.py` — data file to vault and page.
- `scripts/check_graph.py` — framework checks on the data file.
- `scripts/page_template.html` — the graph page.
- `references/data-format.md` — the data file format.
- `examples/rational-numbers-example.json` — a finished stage (Grades 6–8 rational numbers, 42 skills) to copy the style from.
