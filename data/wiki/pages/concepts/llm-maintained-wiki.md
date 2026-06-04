---
type: concept
created: 2026-05-30
tags:
  - knowledge-base
  - llm
  - local-first
---

# LLM-Maintained Wiki

An LLM-maintained wiki is a local Markdown knowledge base where the LLM performs the maintenance work that usually causes personal wikis to decay.

## Definition

The wiki is a persistent layer between raw sources and future answers. It is not just a search index. It contains synthesized pages, entity pages, project pages, summaries, links, contradictions, and open questions that are updated over time.

## Why It Matters

Normal RAG asks the model to rediscover context from raw chunks on every question. A maintained wiki lets the model build on prior synthesis. The cost of bookkeeping drops, while the value of accumulated knowledge rises.

## Responsibilities

The human should:

- choose sources worth keeping
- ask questions
- correct direction when needed
- use the wiki for thinking and review

The LLM should:

- summarize sources
- create and update pages
- maintain links
- update the index
- append log entries
- detect contradictions and stale claims
- suggest missing pages or sources

## Reunion Fit

For Reunion, the wiki should connect three streams:

- daily reflections
- active projects
- imported source notes

The first implementation should remain file-based. Markdown pages are enough until the app has a clear need for search indexing or richer storage.

## Setup Reference

- Root `wiki.md` was used as the setup reference for this skeleton.
