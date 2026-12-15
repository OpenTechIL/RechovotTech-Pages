---
type: Concept
title: LLM Wiki on OKF
description: How this repository maps Karpathy's LLM Wiki pattern onto an OKF v0.3 bundle, and the conventions chosen where the two differ.
tags: [llm-wiki, okf, design-decision]
status: draft
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
---

This page records the design of this repository. It synthesizes the three sources. It is a **draft** until the repository owner reviews it.

# Mapping

| LLM Wiki element | OKF v0.3 mechanism in this repository |
|---|---|
| Raw sources (immutable)[^karpathy-gist] | `raw/`, outside the bundle. Each source has a `Source Summary` concept in `wiki/sources/`, and other pages cite it through `sources[].resource`. |
| Wiki pages[^karpathy-gist] | OKF concepts. Each one is a `.md` file with a `type`.[^okf-spec] |
| Schema (CLAUDE.md or AGENTS.md)[^karpathy-gist] | Root `AGENTS.md`, with `CLAUDE.md` importing it. OKF allows non-concept `.md` files such as `AGENTS.md`.[^okf-spec] |
| `index.md` catalog[^karpathy-gist] | OKF `index.md` in each directory. The root one carries `okf_version`.[^okf-spec] |
| `log.md` history[^karpathy-gist] | OKF `log.md`, which has no frontmatter.[^okf-spec] |
| Citations to sources | `sources` entries plus `[^id]` footnotes.[^okf-spec] |
| Lint: stale and superseded claims[^karpathy-gist] | `stale_after`, `status: deprecated` and `superseded_by`.[^okf-spec] |
| Typed edges such as DEFINED_BY and SUPERSEDED_BY[^daniel-part2] | Extension key `x-llmwiki-relations`, because OKF defers typed relationships to extension keys.[^okf-spec] |

# Conflicts and how they were resolved

- **Wikilinks.** Obsidian supports `[[wikilinks]]`, but they are not links in OKF.[^okf-spec] Huang also recommends standard links for portability.[^daniel-part2] This repository uses only standard Markdown links, which Obsidian also renders.
- **Log headings.** Karpathy suggests the heading `## [date] ingest | Title`.[^karpathy-gist] OKF requires date headings of the form `## YYYY-MM-DD`.[^okf-spec] This repository uses OKF's date headings, and each entry begins with a bold operation word (**Ingest**, **Query**, **Lint**) so that it can still be grepped.
- **Self-verification.** An agent that writes a page does not mark it verified. Trust rises only through a person's verification, recorded as `human:<id>`.[^okf-spec]

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^okf-spec]: Open Knowledge Format v0.3 specification
[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
