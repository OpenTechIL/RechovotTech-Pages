# Concepts

## LLM Wiki

* [LLM Wiki](llm-wiki.md) - A pattern in which an LLM incrementally builds and maintains a persistent, interlinked Markdown wiki from curated sources, so knowledge compounds instead of being re-derived per question.
* [Three-layer architecture of an LLM Wiki](three-layer-architecture.md) - The raw-sources, wiki, and schema layers of an LLM Wiki, and who owns and may change each one.
* [LLM Wiki vs RAG](llm-wiki-vs-rag.md) - How a compiled, persistent LLM Wiki differs from query-time retrieval-augmented generation, and why the two are complementary layers.
* [Knowledge system layers](knowledge-system-layers.md) - Daniel Huang's layered view of an LLM-Wiki-based knowledge system, from raw sources through compilation, OKF representation, search and graph, to a harnessed agent and its interfaces.
* [Agent harness](agent-harness.md) - The control layer that governs how an agent searches, cites, writes to and releases an LLM Wiki.

## Open Knowledge Format

* [Open Knowledge Format (OKF)](open-knowledge-format.md) - An open, minimal format for knowledge — a directory of Markdown files with YAML frontmatter — that agents and people can write, exchange and consume.
* [Provenance and trust in OKF](okf-provenance-and-trust.md) - How OKF's sources, generated/verified, status/superseded_by and stale_after fields let a consumer tell where a page came from, how far to trust it, and whether it is current.

## This repository

* [LLM Wiki on OKF](llm-wiki-on-okf.md) - How this repository maps Karpathy's LLM Wiki pattern onto an OKF v0.3 bundle, and the conventions chosen where the two differ. (draft)
