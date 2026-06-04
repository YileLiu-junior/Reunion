---
type: workflow
created: 2026-05-30
tags:
  - workflow
  - query
  - ai-roadmap
---

# Query Wiki

Query wiki is the workflow for answering questions from the maintained Markdown knowledge base.

## Goal

Answer from accumulated wiki knowledge first, then fall back to raw sources only when the wiki is insufficient.

## MVP Workflow

1. Read `data/wiki/index.md`.
2. Search relevant pages under `data/wiki/pages/`.
3. Synthesize an answer with page citations.
4. Call out uncertainty or missing source coverage.
5. If the answer is durable, save it as a new `question` or `synthesis` page.
6. Append the query to `data/wiki/log.md` when it changes the wiki.

## Future API Target

Add an AI-backed backend endpoint:

- `POST /api/wiki/query`

Expected input:

- question
- optional project filter
- optional save-answer flag

Expected output:

- answer
- cited pages
- suggested follow-up pages
- optional saved page path

## Setup Reference

- Root `wiki.md` was used as the setup reference for this workflow.
