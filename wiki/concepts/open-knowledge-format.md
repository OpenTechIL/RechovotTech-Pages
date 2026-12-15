---
type: Concept
title: Open Knowledge Format (OKF)
description: An open, minimal format for knowledge — a directory of Markdown files with YAML frontmatter — that agents and people can write, exchange and consume.
tags: [okf, format]
resource: https://github.com/open-knowledge-format/open-knowledge-format
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
  - id: daniel-part2
    resource: /sources/llm-wiki-theory-part-2.md
    title: 'Huang, "LLM Wiki: Theory part 02 — architecture"'
---

OKF stores knowledge as a **bundle**: a directory tree of Markdown *concepts*. Each concept is one file with YAML frontmatter and a free-form body. The format aims to be readable without tools, parseable without SDKs, diffable in git and portable. "If you can `cat` a file, you can read OKF."[^okf-spec]

# Core rules

- `type` is the only required key. There is no registry of types, so consumers must accept unknown types.[^okf-spec]
- The optional keys `title`, `description`, `resource` and `tags` hold the descriptive metadata.[^okf-spec]
- `index.md` lists the contents of a directory for progressive disclosure. The root `index.md` declares `okf_version`. `log.md` holds dated history, newest first, with no frontmatter.[^okf-spec]
- Links are standard Markdown links, and each one is an untyped directed edge. Path fields that start with `/` resolve from the bundle root.[^okf-spec]
- Provenance, trust, freshness, lifecycle and attestation are first-class. See [Provenance and trust in OKF](okf-provenance-and-trust.md).[^okf-spec]

# What OKF is not

OKF does not prescribe a model, a vector database, a search engine, an agent framework or a graph UI. A bundle that conforms to OKF has not, for that reason alone, had its content checked.[^daniel-part2] OKF also leaves out a fixed taxonomy, storage and query infrastructure, and the replacement of domain schemas such as OpenAPI.[^okf-spec]

# Version note

Huang's article describes **v0.1 Draft**. This wiki follows **v0.3**, which replaces the `timestamp` field and the `# Citations` list with `generated` and `sources` plus footnotes, and adds `superseded_by` and bundle metadata.[^okf-spec]

[^okf-spec]: Open Knowledge Format v0.3 specification
[^daniel-part2]: Huang, "LLM Wiki: Theory part 02 — architecture"
