---
type: Concept
title: LLM Wiki
description: A pattern in which an LLM incrementally builds and maintains a persistent, interlinked Markdown wiki from curated sources, so knowledge compounds instead of being re-derived per question.
tags: [llm-wiki, pattern, knowledge-management]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
---

An **LLM Wiki** is a knowledge base that the LLM *writes and maintains* and that people *curate and read*. The LLM sits between the user and a collection of raw sources. When a new source arrives, the LLM does more than index it: it updates entity pages, revises summaries, flags contradictions, and strengthens or challenges the overall synthesis. The result is a persistent, compounding artifact.[^karpathy-gist]

Karpathy describes the roles with an analogy: Obsidian is the IDE, the LLM is the programmer, and the wiki is the codebase. The human chooses the sources and asks good questions. The LLM does the bookkeeping that usually makes people give up on their wikis, such as cross-references, summaries and consistency.[^karpathy-gist]

# How it is built

- The structure has three parts: raw sources, the wiki and a schema. See [Three-layer architecture](three-layer-architecture.md).
- Three operations run on it: [ingest](../playbooks/ingest.md), [query](../playbooks/query.md) and [lint](../playbooks/lint.md).[^karpathy-gist]
- `index.md` (a catalog) and `log.md` (a chronological history) let the agent orient itself without embedding infrastructure, at least at moderate scale.[^karpathy-gist]

# Where it fits

Daniel Huang places the LLM Wiki as the *overall system design*. A format such as OKF stores the pages, a reader such as Obsidian displays them, and RAG is one way to retrieve from them.[^daniel-part2] See [Knowledge system layers](knowledge-system-layers.md) and [LLM Wiki vs RAG](llm-wiki-vs-rag.md). This repository stores its wiki in OKF. See [LLM Wiki on OKF](llm-wiki-on-okf.md).

# Use cases named in the source

Use cases named in the gist: personal knowledge (goals, health, journaling), research, a companion wiki while reading a book, team knowledge fed from Slack and meetings, competitive analysis, due diligence, trip planning and course notes.[^karpathy-gist]

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
