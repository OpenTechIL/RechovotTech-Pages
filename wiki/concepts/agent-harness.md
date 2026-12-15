---
type: Concept
title: Agent harness
description: The control layer that governs how an agent searches, cites, writes to and releases an LLM Wiki.
tags: [llm-wiki, governance, agents]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
---

In Huang's architecture, the **harness** is the control layer above search and retrieval. It covers four areas:[^daniel-part2]

1. **Search and context rules**: what to search and how much context to load.
2. **Source and citation requirements**: which claims must trace to evidence.
3. **Write and review boundaries**: whether the agent may change the wiki, which changes need human review, and what goes into a published release.
4. **Evaluation and release controls**: retrieval quality, source coverage, failure cases and the identity of each published version.

Huang's example: before the agent repeats "retention rose 20%", the harness can make it check whether the rise is relative or in percentage points, which periods are compared, seasonality, the source, whether the page is still valid, and whether a newer version exists.[^daniel-part2]

# In this repository

Karpathy's *schema* file plays the same role in practice: a `CLAUDE.md` or `AGENTS.md` that fixes conventions and workflows.[^karpathy-gist] Here the root `AGENTS.md` is the harness. It holds the trust rules (no self-verification, cite every claim, keep contradictions) and points to the [playbooks](../playbooks/index.md).

[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
