---
type: Source Summary
title: Open Knowledge Format v0.3 specification
description: Summary of the OKF v0.3 spec, a minimal Markdown-plus-YAML format for knowledge bundles with first-class provenance, trust, freshness, lifecycle and attestation.
resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
tags: [okf, spec, source]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: okf-spec
    resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
    title: Open Knowledge Format v0.3 specification
    last_modified: "2026-12-09T15:58:40Z"
---

The OKF spec defines a *knowledge bundle*: a directory of Markdown files with YAML frontmatter. It has no schema registry, no central authority and no required tools. A local copy is kept, unchanged, at `raw/okf-spec-v0.3.md` in this repository.[^okf-spec]

# Key takeaways

- A **concept** is a `.md` file whose frontmatter has a non-empty `type`. `type` is the only required key. `index.md` and `log.md` are reserved at every level.[^okf-spec]
- **Provenance:** `sources` entries can carry the credibility signals `author`, `usage_count` and `last_modified`. Claims are cited per claim with `[^id]` footnotes, keyed by id, not by position.[^okf-spec]
- **Trust:** `generated` and `verified` are separate fields. A consumer computes the trust tier (unverified, machine-confirmed or human-reviewed) only from *current* verifications. A verification is current when it is not older than `generated.at`.[^okf-spec]
- **Lifecycle and freshness:** `status` can be draft, stable or deprecated, and `superseded_by` names a replacement. `stale_after` is an absolute instant, and stale means "check again", not "false".[^okf-spec]
- **Links** are standard Markdown links, and each one is an untyped directed edge. `[[wikilinks]]` are not links in OKF. Typed relationships are deferred to extension keys (`x-…`).[^okf-spec]
- **Attested Computation** is a sanctioned computation that an agent may parameterize but never rewrite. A deterministic attester checks each run.[^okf-spec]

See [Open Knowledge Format](../concepts/open-knowledge-format.md) and [Provenance and trust in OKF](../concepts/okf-provenance-and-trust.md).

[^okf-spec]: Open Knowledge Format v0.3 specification
