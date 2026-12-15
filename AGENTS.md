# AGENTS.md — schema for this LLM Wiki

This repository is an **LLM Wiki** (Karpathy's pattern) stored as an **Open Knowledge Format (OKF) v0.3** bundle. This file is the *schema* layer: it tells any agent (Claude Code, Codex, …) how the wiki is organized and how to maintain it. The user and the agent change this file together over time.

## The three layers

| Layer | Location | Who writes it | Rule |
|---|---|---|---|
| Raw sources | `raw/` | The user curates it | Immutable. Read it, never edit it. |
| Wiki | `wiki/` (OKF bundle root) | The agent | The agent owns the content. People read it and review it. |
| Schema | `AGENTS.md` (this file) | The user and the agent | Change it when a convention changes. |

Start every task by reading `wiki/index.md`, then the newest entries in `wiki/log.md`.

## Page conventions (OKF v0.3)

- Each wiki page is a **concept**: a `.md` file whose YAML frontmatter has a `type`. Never name a page `index.md` or `log.md`.
- Use these directories and types:
  - `wiki/sources/`: `type: Source Summary`, one page for each raw source.
  - `wiki/concepts/`: `type: Concept` for ideas, or `type: Comparison` for X-vs-Y pages.
  - `wiki/entities/`: `type: Entity` for people, tools, organizations and products. Create the directory the first time you need it.
  - `wiki/syntheses/`: `type: Synthesis` for filed-back query answers and overviews. Create the directory the first time you need it.
  - `wiki/playbooks/`: `type: Playbook` for the procedures that the agent follows.
- Required frontmatter on every page you write: `type`, `title`, a one-sentence `description`, `tags` written as a YAML list, `generated: { by: "<tool>/<model>", at: "<UTC RFC 3339>" }`, and `sources`, where each entry has an `id`.
- Cite each specific claim with a footnote whose label is a `sources[].id`, for example `[^karpathy-gist]`. Never use numbered footnotes.
- Write links in the body as standard Markdown links relative to the file, for example `../concepts/llm-wiki.md`. Do **not** use `[[wikilinks]]`, because they are not links in OKF. Write path fields in frontmatter with a leading `/`.
- Typed relationships are optional. When a plain link is not enough, add the extension key `x-llmwiki-relations: [{ rel: SUPERSEDED_BY, target: /path.md }]`. Use upper-case verbs such as `DEFINED_BY`, `SUPERSEDED_BY`, `CONTRADICTS` and `SUPPORTS`.
- Lifecycle:
  - Unfinished pages get `status: draft`.
  - Retired pages get `status: deprecated` and `superseded_by`. Never delete a retired page.
  - Set `stale_after` only when a source states a review cycle.

## Trust rules (do not break these)

1. Write only what a source supports. If a fact has no source, leave it out or ask the user.
2. Never add a `verified` entry for content that you generated. Add `verified: { by: "human:<id>", at: … }` only when that person confirms the page and gives their id.
3. A change in meaning updates `generated.at`. This makes earlier verifications no longer current, which is correct.
4. When sources contradict each other, keep both claims. Cite each one, and add a `> **Contradiction:**` callout to the page.

## Workflows

- **Ingest** a new source: follow [wiki/playbooks/ingest.md](wiki/playbooks/ingest.md).
- **Query** the wiki: follow [wiki/playbooks/query.md](wiki/playbooks/query.md). File good answers back as pages.
- **Lint** the wiki: follow [wiki/playbooks/lint.md](wiki/playbooks/lint.md).

## Index and log

- `wiki/index.md` (the root) keeps its `okf_version` frontmatter. Each directory has its own `index.md` with entries of the form `* [Title](path) - description`, and no frontmatter.
- `wiki/log.md` is newest first, under `## YYYY-MM-DD` headings, with no frontmatter. Start each entry with **Ingest**, **Query**, **Lint**, **Creation** or **Update**, so that `grep -E '^\* \*\*(Ingest|Query|Lint)' wiki/log.md` lists recent activity.

## The site (GitHub Pages)

This repository is also a public GitHub Pages site (`.nojekyll`, served from the root of `main`). The home page is `index.html`, and its categories are `campaigns/`, `tools/`, `info` (this wiki) and `links/`.

- **Licensing is mixed.** Open-source code is AGPL-3.0, with the full text in `LICENSES/`. Every published folder needs a `LICENSE.md`. Never choose a content license yourself: ask the owner. A folder without a `LICENSE.md` is all rights reserved.
- **Before you publish anything, check it for private data**, such as personal links, phone numbers, emails, and internal group messages. The whole repository is public.
- For every new page or tool, add a card to `index.html` and a concept in `wiki/catalog/`. Set `type: Web Page`, `Web Tool` or `Link`, and record the category in `x-rt-category` and the license in `x-rt-license`.

## Validate

After each change, run the OKF validator:

```bash
python3 .claude/skills/okf-generate/scripts/validate.py wiki
```
