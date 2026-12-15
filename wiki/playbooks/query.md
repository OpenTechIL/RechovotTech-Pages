---
type: Playbook
title: "Query: answer a question from the wiki"
description: Steps the agent follows to answer a question from the wiki with citations, and to file good answers back as pages.
tags: [llm-wiki, workflow, query]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
---

# Trigger

The user asks a question that the wiki may cover.

# Steps

1. Read `wiki/index.md`, then the directory indexes, to find candidate pages.[^karpathy-gist] As the wiki grows, add full-text or hybrid search, such as qmd.[^karpathy-gist]
2. Open the main page, then follow its links for missing context, such as definitions and superseding pages.[^daniel-part2]
3. For each page you use, report its `status`, whether it is past `stale_after`, and its trust tier, computed from current `verified` events only.[^okf-spec] Prefer the replacement that `superseded_by` points to.[^okf-spec]
4. Check important claims against the cited source page or raw file. Do not trust the summary alone.[^daniel-part2]
5. Answer with citations to wiki pages. The format can be prose, a comparison table, slides or a chart.[^karpathy-gist]
6. If the answer is reusable, save it as `wiki/syntheses/<slug>.md` with `type: Synthesis`, so that the exploration builds up in the wiki.[^karpathy-gist] Then update the index.
7. Add `* **Query**: <question> → <page filed or "not filed">` to `wiki/log.md`.

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
[^okf-spec]: Open Knowledge Format v0.3 specification
