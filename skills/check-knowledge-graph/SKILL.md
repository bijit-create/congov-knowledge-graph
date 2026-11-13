---
name: check-knowledge-graph
description: Audits a curriculum knowledge graph against the ConveGenius curriculum framework — skills without conditions, skills that do not trace to their outcome, teaching representations inside skills, failed grain tests, a skill that requires a skill, wrong gates, knowledge items that fail the sentence or subject test, broken links and ConGov writing rules. Use when someone asks "are we adhering to the definition of skills", "check this knowledge graph", "audit the vault", "review these skills against the framework", or before a second-person review.
---

# Check a knowledge graph

Load the `curriculum-framework` skill first.

## Step 1 — Find the data

Use `graph-data.json` at the root of the vault (in the user's connected folder or the ConGov project). If the graph exists only as notes or a spreadsheet, rebuild the data file from it first, following `build-knowledge-graph/references/data-format.md`, and say so.

## Step 2 — Run the rule checks

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/build-knowledge-graph/scripts/check_graph.py" graph-data.json --report check-report.md
```

The script checks structure: missing fields, unknown ids, a skill that requires a skill, wrong basis or kind values, link types outside the closed list, separation tests with no described learner, thin conditions, duplicate statements, unused knowledge items, route steps without skills and the ConGov word rules.

## Step 3 — Judgment checks the script cannot do

Read every skill and knowledge item in scope and check:

1. **Traces to its outcome.** The outcome, read as written, asks for this performance. Flag skills that came from a textbook chapter or an earlier source.
2. **Outcome coverage.** At least one outcome-task skill is a task type that shows the outcome itself (for "solves problems", a problem; for "uses … in situations", a situation).
3. **No teaching representation** unless the outcome states it.
4. **Conditions are real conditions** (range, form, context, response mode), not restatements.
5. **One performance.** Joined verbs are two directions of one procedure; anything else is split. A trailing clause like "writing the answer in lowest terms" hides a second skill.
6. **Separation learner is believable** and differs from the neighbour in one respect.
7. **Knowledge items are mathematics**, not learner performances or topics; the kind is right; the rationale label fits the grade.
8. **Always or sometimes** on each is part of matches the example tasks of the target skill.
9. **Writing rules** in `curriculum-framework/references/writing-rules.md`.

## Step 4 — Report

Give the user, in plain words:

- a one-line verdict,
- errors from the script with counts,
- judgment findings grouped by the check they fail, each with the skill or item id and one sentence,
- what to fix first.

Offer to fix the findings. When fixing, edit `graph-data.json`, re-run the script, and rebuild the vault and page with `build_graph.py`.
