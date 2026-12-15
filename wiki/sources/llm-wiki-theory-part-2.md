---
type: Source Summary
title: "Huang — LLM Wiki: Theory part 02 (architecture, 2026-07-19)"
description: Summary of Daniel Huang's article that places OKF, Obsidian, the LLM Wiki, RAG and an agent harness as separate layers of one knowledge system.
resource: https://danielcanfly.com/en/blog/llm-wiki-theory-part-2-architecture/
tags: [llm-wiki, okf, architecture, source]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: daniel-part2
    resource: https://danielcanfly.com/en/blog/llm-wiki-theory-part-2-architecture/
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
    author: "human:danielcanfly"
  - id: okf-spec
    resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
    title: Open Knowledge Format v0.3 specification
---

Daniel Huang's article (2026-07-19, part 2 of the series "LLM Wiki: Theory") argues that OKF, Obsidian, the LLM Wiki and RAG are **different layers, not competing products**. In his framing, OKF is the format, Obsidian is the human reader and editor, the LLM Wiki is the overall design of a linked-knowledge system, and RAG is one retrieval technique that can use the result.[^daniel-part2]

# Key takeaways

- The basic unit is a standalone Markdown **knowledge page** that carries four things at once: body knowledge, YAML metadata, links and citations.[^daniel-part2]
- **Pipeline:** Sources → knowledge compilation → OKF concepts → metadata, links and citations → search indexes and graph → harnessed agent → grounded answer. See [Knowledge system layers](../concepts/knowledge-system-layers.md).[^daniel-part2]
- **Retrieval mix:** index pages and links work for small knowledge bases, BM25 for exact names and codes, vectors for paraphrases, and graph traversal for definitions, supersession and multi-hop questions.[^daniel-part2]
- **Typed relationships** such as `DEFINED_BY`, `SUPERSEDED_BY` and `CONTRADICTS` sit on top of portable Markdown links.[^daniel-part2]
- **The harness** governs how the agent searches, cites, writes and releases. See [Agent harness](../concepts/agent-harness.md).[^daniel-part2]
- **The graph shows relationships; it is not a source of trust.** A wiki page must never be a dead end that can't be checked against evidence.[^daniel-part2]

# Caveats

- The article is written against **OKF v0.1 Draft**, under the Google Cloud name and repository. Its examples use `status: approved` and a body `# Citations` list. Under [OKF v0.3](okf-spec-v0-3.md), `approved` is not a defined status, so a consumer treats the page as not current. Citations have moved to `sources` and footnotes.[^daniel-part2][^okf-spec]
- The article says "seven layers", but its diagram shows six stages. It does not describe an ingest workflow or a lint workflow.[^daniel-part2]

[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
[^okf-spec]: Open Knowledge Format v0.3 specification
