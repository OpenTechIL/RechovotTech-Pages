---
type: Concept
title: Knowledge system layers
description: Daniel Huang's layered view of an LLM-Wiki-based knowledge system, from raw sources through compilation, OKF representation, search and graph, to a harnessed agent and its interfaces.
tags: [llm-wiki, okf, architecture, rag]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
---

Huang describes a knowledge system as a stack of responsibilities. Each layer is a separate component. None of them alone is "the LLM Wiki".[^daniel-part2]

1. **Raw sources**: PDFs, websites, documents and databases.
2. **Knowledge compilation**: parsing, reconciling concepts, summarizing, and adding citations and relationships.
3. **Knowledge representation**: Markdown, metadata and links, in the [Open Knowledge Format](open-knowledge-format.md).
4. **Search and indexing**: full-text and BM25 search, a vector index, and a graph.
5. **Agent harness**: the rules for how to search, check, cite and answer. See [Agent harness](agent-harness.md).
6. **Interfaces**: Obsidian, a Sigma.js graph, an API, chat.

[^daniel-part2]

# Common misconceptions (per the source)

- Obsidian is not the whole LLM Wiki.
- Sigma.js is not a search engine.
- Graph View does not validate knowledge.
- OKF is not an agent framework.
- A vector database is not a complete knowledge engine.

[^daniel-part2]

# Query path

user question → BM25 and vector search in parallel → open the main knowledge page → follow graph relationships for missing context → check important claims against the source → assemble the answer.[^daniel-part2] The [query playbook](../playbooks/query.md) follows this path.

[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
