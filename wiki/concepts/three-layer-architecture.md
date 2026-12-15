---
type: Concept
title: Three-layer architecture of an LLM Wiki
description: The raw-sources, wiki, and schema layers of an LLM Wiki, and who owns and may change each one.
tags: [llm-wiki, architecture]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
---

Karpathy splits an [LLM Wiki](llm-wiki.md) into three layers. The split makes ownership clear.[^karpathy-gist]

| Layer | What it holds | Owner | Mutability |
|---|---|---|---|
| **Raw sources** | Curated articles, papers, images and data files: the source of truth | The user curates it | Immutable. The LLM reads but never modifies. |
| **The wiki** | LLM-generated Markdown: source summaries, entity and concept pages, comparisons, an overview, a synthesis | The LLM | The LLM rewrites it continuously. The user reads it. |
| **The schema** | A configuration document such as `CLAUDE.md` or `AGENTS.md` that defines the structure, the conventions and the ingest, query and lint workflows | The user and the LLM together | Changes slowly. Karpathy calls it the key configuration file. |

[^karpathy-gist]

# In this repository

`raw/` is the raw-sources layer, `wiki/` (this OKF bundle) is the wiki, and the root `AGENTS.md` is the schema. See [LLM Wiki on OKF](llm-wiki-on-okf.md).

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
