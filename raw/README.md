# raw/ — immutable sources

This is layer 1 of the LLM Wiki: the curated source documents. The LLM **reads** these files and **never edits** them. Each one is summarized by a page in [`wiki/sources/`](../wiki/sources/index.md).

This folder is not part of the OKF bundle. The bundle root is `wiki/`.

| File / location | What | License / note |
|---|---|---|
| `okf-spec-v0.3.md` | OKF v0.3 specification, copied unchanged from github.com/open-knowledge-format/open-knowledge-format at commit `dfef2d1` (2026-12-09) | Apache-2.0, © the OKF authors |
| https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f | Andrej Karpathy, "LLM Wiki" idea file (2026-04-04) | Not copied here: cited by URL only |
| https://danielcanfly.com/en/blog/llm-wiki-theory-part-2-architecture/ | Daniel Huang, "LLM Wiki: Theory part 02" (2026-07-19) | Not copied here: cited by URL only |

To add a source: put the file here (or add a row for a URL), then run the [ingest playbook](../wiki/playbooks/ingest.md).
