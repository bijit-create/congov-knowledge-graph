---
name: author-error-layer
description: Authors the error layer of a curriculum knowledge graph one skill at a time — error patterns (a stated task type, a stated form, a wrong answer and the working behind it), the causes each pattern supports or rules out, and diagnostic probes that separate the causes — under the ConveGenius curriculum framework. Use when someone says "write the error patterns for this skill", "author the errors", "what wrong answers does this skill produce", "write the probes", "add the misconception library to the graph", or asks why a learner answer is wrong.
---

# Author the error layer

Load `curriculum-framework` first. Work on one skill per pass. Stop at the checkpoint after each skill.

## Definitions used here

- **Error pattern**: a wrong response on a stated task type in a stated form, with the operation that produced it. It records behaviour only. It has no cause.
- **Cause**: one of the closed list in `references/cause-definitions.md`. A cause is a hypothesis about the learner. It carries evidence from the response that supports it, and it is listed only when that evidence exists.
- **Probe**: a diagnostic check written against a set of causes. It is valid only if at least two causes predict different responses to it.
- **Status**: `expected` (authored or taken from research; not yet seen in learner data) or `observed` (seen in PAL data, with a count). Only learner data changes a status to observed.

## Procedure, per skill

1. **Read the skill record**: statement, conditions, example task, required knowledge items with their kinds, always-steps, contrasts-with links.
2. **Enumerate task types** from the conditions. Each distinct combination of number form, operation and representation that the conditions allow is one task type.
3. **For each task type, derive wrong responses** from the operations a learner can perform instead of the correct one:
   - omit a step of the required procedure;
   - apply a step of a neighbouring procedure (the skill's contrasts-with links and extends links list the neighbours);
   - apply a rule from whole numbers to decimals or fractions (over-generalisation);
   - misread a term or symbol the task uses.
   Write each as: task, wrong response, operation that produces it. Verify by computation that the operation produces that response.
4. **Attach causes.** For each cause type, state the evidence in the response that supports it, or list the cause under *ruled out* with the reason. A cause with no evidence statement is not recorded. Each cause points to the knowledge item, step skill or contrast pair that PAL would act on.
5. **Write probes.** Each probe states claim, evidence, task, and the predicted response under each cause it separates. Every pattern has a repeat probe (three further tasks of the type) to separate a stable procedure from a slip. A pattern is complete when every pair of its causes is separated by at least one probe.
6. **Add research entries.** For each entry in the misconception library that applies to this skill: map it to a task type, record its citation as `source`, origin `research`, status `expected`. Do not merge it with an authored pattern; keep both and cross-reference.
7. **Run the checker** (`build-knowledge-graph/scripts/check_graph.py`); fix errors.
8. **Checkpoint**: report the patterns, causes ruled out and why, probes and the pairs they separate, and what remains unseparated.

## Rules

- A wrong response is verified by computation before it is recorded.
- Task and response in one pattern refer to the same task.
- No cause without an evidence statement. No probe without differing predictions.
- Origin is one of: `separation test`, `authored`, `research`, `learner data`. Source is the citation or "authored by ConveGenius, <date>".
- Status is `expected` until learner data exists. Observed counts are never estimated.
- Probabilities are not authored. Where a prior is needed for simulation, it is marked as a simulation parameter, not as a property of the pattern.

## Files

- `references/cause-definitions.md` — operational definition, supporting evidence and ruling-out criteria for each cause type.
- `references/probe-design.md` — how to write a probe and the completeness test.
- `references/pattern-record.md` — the fields of an error pattern record.
