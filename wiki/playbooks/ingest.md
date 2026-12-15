---
type: Playbook
title: "Ingest: add a new source to the wiki"
description: Steps the agent follows when the user adds a source to raw/ and asks to process it.
tags: [llm-wiki, workflow, ingest]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
---

# Trigger

The user adds a file to `raw/`, or adds a URL to `raw/README.md`, and asks the agent to ingest it. Karpathy prefers one source at a time, with the user involved, but batch ingest is possible.[^karpathy-gist]

# Steps

1. Read `wiki/index.md` and the newest entries in `wiki/log.md`.
2. Read the source in full. For images, read the text first, then look at the referenced images separately.[^karpathy-gist]
3. Discuss the key takeaways with the user before writing.[^karpathy-gist]
4. Write `wiki/sources/<slug>.md` with `type: Source Summary`. Set `resource` to the canonical URL or file of the source. Add one `sources` entry with a stable `id`. Add `author` and `last_modified` only when you know them.[^okf-spec]
5. Update every concept and entity page that the source touches. A single source can touch 10 to 15 pages.[^karpathy-gist] For each page:
   - add the new source to `sources`, and cite new claims with `[^id]`;
   - update `generated.at` if the meaning changed. This makes earlier verifications no longer current.[^okf-spec]
   - if the new source contradicts the page, keep both claims, cite each one, and add a `> **Contradiction:**` callout;
   - if the new source makes a page obsolete, set `status: deprecated` and `superseded_by` on that page. Do not delete it.[^okf-spec]
6. Create pages for important new concepts and entities, and link them from the pages that mention them.
7. Add entries to each `index.md` that changed. Copy each `description`.[^okf-spec]
8. Add `* **Ingest**: <title> → pages touched` under today's `## YYYY-MM-DD` heading in `wiki/log.md`.
9. Run the validator: `python3 .claude/skills/okf-generate/scripts/validate.py wiki`.

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^okf-spec]: Open Knowledge Format v0.3 specification
