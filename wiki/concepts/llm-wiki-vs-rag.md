---
type: Comparison
title: LLM Wiki vs RAG
description: How a compiled, persistent LLM Wiki differs from query-time retrieval-augmented generation, and why the two are complementary layers.
tags: [llm-wiki, rag, comparison]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
---

| | RAG | LLM Wiki |
|---|---|---|
| When synthesis happens | At query time, from retrieved chunks | At ingest time. The result is stored and then maintained |
| What accumulates | Nothing: knowledge is rediscovered for each question[^karpathy-gist] | Summaries, cross-links and flagged contradictions that build up over time[^karpathy-gist] |
| Unit | A document chunk | A standalone knowledge page with metadata, links and citations[^daniel-part2] |
| Answers | Usually ephemeral | Good answers are filed back as new pages[^karpathy-gist] |
| Infrastructure | An embedding and vector store | Can start with `index.md` alone, at about 100 sources[^karpathy-gist] |

# Complementary, not competing

Huang treats RAG as a retrieval technique that can *consume* the wiki. It is not an alternative to the wiki. A mature setup combines index pages and links, BM25 for exact names and codes, vector search for paraphrase, and graph traversal for definitions and supersession.[^daniel-part2] Karpathy likewise suggests adding a hybrid search tool, qmd, once the wiki outgrows its index.[^karpathy-gist] See [Knowledge system layers](knowledge-system-layers.md).

> **Open question:** the gist's comment thread includes claims that a compiled wiki alone loses specific facts compared with retrieval over the raw sources. These claims were not verified and are not part of this wiki. Ingest a primary benchmark before relying on either side.

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
