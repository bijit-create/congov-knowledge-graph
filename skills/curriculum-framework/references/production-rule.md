# Production rule for skills (authored by ConveGenius)

Apply to every learning outcome, in this order, without exception.

1. **Read the outcome as written**, including its example clause. The example sets scope: number range, contexts, forms.
2. **List the task types that would show the outcome.** Each becomes one skill with role *outcome task*. If the outcome says "solves problems" or "uses … in situations", the task types are problems or situations; bare calculation is not an outcome task there.
3. **Add a step skill** only when a learner must carry out another performance to do an outcome task, and that performance passes the separation test against the outcome task. Give it role *step* and an is part of link to every skill it serves, each marked always or sometimes.
4. **Leave out teaching representations.** A number line, a shaded figure, blocks or tiles enter a skill only when the outcome states that form.
5. **Leave out performances the outcome does not ask for**, even when the textbook chapter teaches them. List each one in the stage findings.
6. **Run the four grain tests** and record each result.
7. **Mark review pending.** Only a second person changes it to done.

## The record every skill carries

| Field | Rule |
|---|---|
| id | `SK-<domain code>-<two digits>`, for example SK-RN-07. Never reuse an id. |
| outcome | The outcome id it belongs to. |
| statement | One sentence, one principal verb. Starts with the verb in third person ("Adds", "Writes", "Explains"). |
| action | The principal verb. Two directions of one procedure may be joined with "or" ("adds or subtracts"); never join different performances with "and". |
| content | The mathematics acted on. |
| conditions | Number range or form, representation (only if the outcome states it), context, response mode. Never empty. |
| role | `outcome task` or `step`. |
| example | One concrete task that would produce evidence. Use real numbers and real contexts from the outcome. |
| separation | `neighbour`: the closest other skill. `learner`: a specific learner who passes one and fails the other, with the actual wrong answer ("gives 7.5 ÷ 0.3 = 2.5"). Never write "see SK-…". |
| stopping | Why the skill is not split further. |
| requires | Knowledge items, each with basis, and `helpful: true` when not required. |
| part_of | For steps: target skills, each with `always: true/false`. |
| review | `pending` until a second person checks steps 1–6. |

## Knowledge items

For every requirement, write the knowledge item as a complete mathematical statement, run the three tests, classify the kind, set the rationale label and first expected grade. Reuse an existing item when the statement already exists; never write two items with the same meaning. Ids: `KI-<domain code>-<two digits>`.

## What goes in the stage findings

- Performances left out under steps 4 and 5.
- Outcomes whose text is damaged or ambiguous, with the reading used.
- Knowledge items that fail a test.
- Route steps that map to no skill.
- Step cases that are not absorbed, grouped by pattern.
- Anything in the source mapping that looks wrong (for example a curricular goal from the wrong stage).
