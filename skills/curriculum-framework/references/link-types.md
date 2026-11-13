# Link types (closed list of seven)

Every link has a type from this list and a reason (one sentence). No other type may be used.

| Type | Asserts | Does not assert | Example |
|---|---|---|---|
| requires | The first cannot be performed or held as intended without the second. The only type that asserts requirement. | — | "Multiplies two rational numbers" requires "The product or quotient of two rational numbers with the same sign is positive…" |
| is part of | The first skill is carried out inside the second. Record **always** (every task of the second) or **sometimes** (some tasks). | On its own, that the first is required (row 13 open). | "Writes a reciprocal" is always part of "Divides by a fraction". "Divides two rational numbers" is sometimes part of "Solves a problem involving rational numbers". |
| is format of | The two express the same mathematics in different forms. | That they are two pieces of learning. | Writing 7/100 as 0.07, and writing 3 m 7 cm as 3.07 m. |
| contrasts with | The two are deliberately taught side by side so learners can tell them apart. | A sequence or a dependency. | (-3) × (-4) is positive; (-3) + (-4) is negative. |
| extends | The second covers the same learning at a wider scope, range or complexity. | That the second is new learning. | "Adds two integers" extends to "Adds two rational numbers". |
| revisits | A later point deliberately returns to the same learning without widening it. | That the return is new learning to be counted again. | — |
| precedes in sequence | A stated route teaches the first before the second. Produced only from a route. | That the first is required for the second. | Route steps. |

## requires

- From a skill or a knowledge item, **to a knowledge item only**. A skill never requires a skill; use is part of.
- Record only direct requirements. Do not copy a knowledge item's own requirements onto the skill.
- Basis, one of: **mathematical necessity** (needed on any valid method), **instructional route** (the chosen method uses it), **evidence from learners** (learners without it fail the skill in a way nothing else explains).
- Strength: **required** or **helpful**. Authoring test: can a learner who does not hold this item still perform the skill reliably? If yes, it is not required.
- Gate of a required link comes from the target's kind (row 15): fact, term, concept → before teaching; procedure, principle → before attainment.

## Step cases (rows 13 and 14)

Every is part of link is a place where one skill needs another. The build script reports, for each, whether it is **absorbed** (everything the step requires is already reached through the target's own knowledge items) or **not absorbed** (only the step skill carries it). Report these counts at every checkpoint: they are the evidence for rows 13 and 14.

## Skill to outcome

A skill belongs to one outcome. This is recorded as the skill's `outcome` field, not as a link: none of the seven types states membership.
