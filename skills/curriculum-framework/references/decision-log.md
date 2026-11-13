# Reading the framework decision log

The decision log lives in the ConGov project as `claude/math-framework-decision-log.md`. Read it at the start of every run with the Projects tool (`project_read`). If it cannot be read, ask the user for it and do not guess.

For each row, use the Decision and Status columns. A row with status `decided` is applied. A row with status `open` is applied as the framework document writes it, and every record it touches is tagged `open: row N`.

## Rows that change the build

| Row | What it changes | As of 6 Oct 2026 |
|---|---|---|
| 2 | Source of outcomes | Decided: NCERT (2017) outcomes from SLOF |
| 9 | Kind field on knowledge items | Decided: kept; it sets the gate |
| 12 | Link types | Decided: seven |
| 13 | Whether is part of asserts requirement | Open: record always / sometimes on every is part of |
| 14 | Skill needs skill | Open: every is part of is a reported case |
| 15 | Meaning of required | Decided: facts, terms, concepts before teaching; procedures, principles before attainment; every knowledge item needs an entry check |
| 17 | Route records knowledge items | Open: routes list skills only |
| 18 | Knowledge item to knowledge item dependency | Open: allowed as written |
| 32 | Grouping of outcomes | Decided: mathematical domain field |

When a row's decision differs from this table, follow the log and tell the user what changed since this plugin was written. Copy the applied decisions into `decisions` in the data file so the vault's Start here note lists them.

Gate mapping lives in `meta.gates` in the data file; change it there if row 15 changes.
