---
type: Source Summary
title: "Karpathy — LLM Wiki (gist, 2026-04-04)"
description: Summary of Andrej Karpathy's idea file that describes a persistent, LLM-maintained Markdown wiki as an alternative to query-time RAG.
resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
tags: [llm-wiki, karpathy, source]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
    title: Karpathy, "LLM Wiki" (gist)
    author: "human:karpathy"
---

Andrej Karpathy published "LLM Wiki" as a gist on 2026-04-04. He calls it a pattern for building personal knowledge bases with LLMs. It is an *idea file*: you paste it into an agent such as Claude Code or Codex, and the agent works out the details with you. He says it is intentionally abstract. The directory layout, the conventions and the tooling depend on the domain, and every part is optional.[^karpathy-gist]

# Key takeaways

- **Compile once, keep current.** The LLM integrates each new source into a persistent, interlinked wiki. It does not rediscover the knowledge for every question. See [LLM Wiki](../concepts/llm-wiki.md) and [LLM Wiki vs RAG](../concepts/llm-wiki-vs-rag.md).[^karpathy-gist]
- **Three layers:** raw sources (immutable), the wiki (owned by the LLM), and a schema file such as CLAUDE.md or AGENTS.md. See [Three-layer architecture](../concepts/three-layer-architecture.md).[^karpathy-gist]
- **Three operations:** ingest, query (and file good answers back into the wiki), and lint. See the [playbooks](../playbooks/index.md).[^karpathy-gist]
- **Two special files:** `index.md` is a catalog of the content, and `log.md` is an append-only history. The index alone works at about 100 sources and hundreds of pages, without embedding-based RAG.[^karpathy-gist]
- **Why it works:** maintenance is what kills human wikis. LLMs don't get bored keeping cross-references current, so the cost of upkeep falls to near zero. He links the idea to Vannevar Bush's Memex (1945).[^karpathy-gist]
- **Suggested tools:** Obsidian as the "IDE" (Web Clipper, graph view, Dataview, Marp), qmd for hybrid BM25 and vector search over Markdown, and git for history.[^karpathy-gist]

# Caveats

- Inline images are clumsy. The LLM reads the text first, then looks at the referenced images separately.[^karpathy-gist]
- The gist describes an idea, not an implementation.[^karpathy-gist]

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
