# ConGov Knowledge Graph

Builds and checks curriculum knowledge graphs for PAL under the ConveGenius curriculum framework.

## What it does

- **Build a knowledge graph**: give it a list of learning outcomes (for example the SLOF sheet). It works one mathematical domain at a time and writes skills, knowledge items and typed links. Every skill carries its action, content, conditions, an example task and the four grain tests. It stops after each domain so a reviewer can check the work.
- **Check a knowledge graph**: audits an existing graph against the framework and lists what to fix.
- **Author the error layer**: for one skill at a time, writes the wrong answers its tasks produce, the causes each answer supports or rules out, and the probes that separate the causes. Every wrong answer is verified by computation; nothing is marked observed without learner data.
- **Curriculum framework**: the definitions, tests, link types and writing rules the other two follow. It also answers questions such as "is this a skill or a knowledge item?".

## What a run produces

- An Obsidian vault: one note per outcome, skill and knowledge item, with typed links, canvas, routes, step cases and findings. Open the folder as a vault in Obsidian.
- An interactive graph page, published as an artifact.
- `graph-data.json`, the single file the vault and page are built from. Keep it; the next run continues from it.

## Before you start

- The plugin reads the framework decision log from the ConGov project at every run, so decisions made there are applied automatically.
- Reading a Google Sheet needs the Google Drive connector.
- English is not ready yet: a subject profile has to be written first (the plugin can draft it with you).

## Example

`skills/build-knowledge-graph/examples/rational-numbers-example.json` is the Grades 6–8 rational numbers stage built on 6 October 2026: 9 outcomes, 42 skills, 67 knowledge items.

## Install in Claude Code

```
/plugin marketplace add bijit-create/congov-knowledge-graph
/plugin install congov-knowledge-graph@congov
```
