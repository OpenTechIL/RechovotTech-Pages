---
type: Concept
title: Provenance and trust in OKF
description: How OKF's sources, generated/verified, status/superseded_by and stale_after fields let a consumer tell where a page came from, how far to trust it, and whether it is current.
tags: [okf, provenance, trust, lifecycle]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
---

A wiki that an agent maintains changes all the time. A reader therefore needs to know, from the frontmatter alone, what a page was made from and whether anyone checked it since the last rewrite. OKF answers this with optional field families.[^okf-spec]

| Question | Field(s) | Rule |
|---|---|---|
| Where did it come from? | `sources[]` (`id`, `resource`, `author`, `usage_count`, `last_modified`) | Each claim cites a source with a `[^id]` footnote. OKF records the credibility *signals* for a source, not a score.[^okf-spec] |
| Who wrote it? | `generated: { by, at }` | `at` changes only when the meaning changes.[^okf-spec] |
| Who checked it? | `verified: [{ by, at }]` | Only events at or after `generated.at` count.[^okf-spec] |
| How far can I trust it? | derived trust tier | No current event means *unverified*. Current events from non-human actors only mean *machine-confirmed*. A current `human:` event means *human-reviewed*.[^okf-spec] |
| Is it current? | `status`, `superseded_by` | A missing `status` means stable. A value outside draft, stable and deprecated is not current.[^okf-spec] |
| Is it fresh? | `stale_after` | An absolute instant. A value that does not parse counts as stale.[^okf-spec] |

# Why this matters for an LLM Wiki

Karpathy's lint pass looks for stale claims that newer sources have superseded, and for contradictions.[^karpathy-gist] OKF turns those judgments into fields that a machine can read. When the agent rewrites a page after a human review, the trust tier drops from human-reviewed until a person checks the page again, because the person did not read the new text.[^okf-spec] See [LLM Wiki on OKF](llm-wiki-on-okf.md).

[^okf-spec]: Open Knowledge Format v0.3 specification
[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
