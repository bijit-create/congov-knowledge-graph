# Probe design

A probe is a diagnostic check (V2 §5). It is written in the order claim → evidence → task, and it is valid only if the causes it is meant to separate predict different responses.

## Fields

| Field | Content |
|---|---|
| id | `PR-<skill>-<n>` |
| claim | What a given response would let us assert about the learner. |
| evidence | The observable response that would justify the claim. |
| task | The task, with its form. Written last. |
| separates | The causes whose predictions differ on this task. |
| predictions | For each cause in `separates`, the response that cause predicts. |
| runs_on | platform, audio, speech or human (row 27 open; record it anyway). |

## Kinds of probe, by what they separate

| To separate | Probe form |
|---|---|
| missing item vs held item | the item's entry check: a task that needs that item and nothing else |
| stable rule vs slip | three further tasks of the same type; the rule recurs or it does not |
| conceptual discrimination (rule A vs rule B) | a matched pair of tasks that differ only on the feature that decides between A and B |
| procedure selection vs execution | the same task with the procedure's first step given; the learner continues |
| recording vs computation | the same task answered in another form (spoken, with objects, as a diagram) |
| language access vs the rest | the same task with the words removed, or read aloud |
| interpretation vs computation | the same situation, learner asked to state the operation before computing |

## Completeness test

For a pattern with causes c1 … cn: for every pair (ci, cj) there is at least one probe whose predictions for ci and cj differ. Record any pair that no probe separates as *unseparated*; it is a finding, not a defect to hide.

## Decision rule for PAL (proposed, row 28 open)

Run the repeat probe first. Then run the probe that separates the two causes with the most support. Stop when one cause remains, or when no remaining probe separates the remaining causes. Record the surviving set, not a single winner, when more than one remains.
