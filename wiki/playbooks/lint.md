---
type: Playbook
title: "Lint: health-check the wiki"
description: A periodic pass that finds contradictions, stale or superseded claims, orphans, missing pages and OKF conformance errors.
tags: [llm-wiki, workflow, lint, maintenance]
generated: { by: "claude-code/claude-opus-5-5", at: "2026-12-15T12:21:27Z" }
sources:
  - id: karpathy-gist
    resource: /sources/karpathy-llm-wiki-gist.md
    title: Karpathy, "LLM Wiki" (gist)
  - id: okf-spec
    resource: /sources/okf-spec-v0-3.md
    title: Open Knowledge Format v0.3 specification
---

# Trigger

The user asks for a lint or health check, or it has been a while since the last **Lint** entry in `wiki/log.md`.

# Steps

1. **Conformance.** Run `python3 .claude/skills/okf-generate/scripts/validate.py wiki`. Fix every error. Fix each warning, or explain why it stays.[^okf-spec]
2. **Freshness.** List the pages whose `stale_after` has passed, and re-check them against their sources. Stale means "check again", not "false".[^okf-spec]
3. **Superseded claims.** Find claims that a newer source has overtaken.[^karpathy-gist] Deprecate those pages with `superseded_by`.[^okf-spec]
4. **Contradictions.** Find claims that conflict across pages, and mark each one with a cited callout.[^karpathy-gist]
5. **Orphans and gaps.** Find pages that nothing links to, concepts that are mentioned but have no page of their own, and missing cross-references.[^karpathy-gist]
6. **Trust drift.** List the pages whose last human verification is older than `generated.at`, and ask the owner to review them again.[^okf-spec]
7. **Data gaps.** Suggest new sources or web searches that would fill the gaps, and new questions to explore.[^karpathy-gist]
8. Add `* **Lint**: <summary of findings and fixes>` to `wiki/log.md`.

[^karpathy-gist]: Karpathy, "LLM Wiki" (gist)
[^okf-spec]: Open Knowledge Format v0.3 specification
