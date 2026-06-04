---
type: workflow
created: 2026-05-30
tags:
  - workflow
  - ingest
  - ai-roadmap
---

# Ingest Source

Ingest source is the workflow for adding a new note, article, transcript, or document into the knowledge base.

## Goal

Turn one raw source into durable wiki knowledge without requiring the user to classify it manually.

## MVP Workflow

1. Accept a source file or pasted note.
2. Preserve the original source in `data/wiki/raw/` or reference its existing repository path.
3. Generate a source summary page under `data/wiki/pages/sources/`.
4. Decide which concept, project, or topic pages should be created or updated.
5. Update `data/wiki/index.md`.
6. Append a dated entry to `data/wiki/log.md`.

## Classification Rule

The user does not need to choose a category. The LLM should classify by content and use the smallest useful set of page types:

- `source-summary`
- `concept`
- `project`
- `workflow`
- `question`
- `synthesis`

## Future API Target

Add an AI-backed backend endpoint:

- `POST /api/wiki/ingest`

Expected input:

- source text or file reference
- optional title
- optional project hint

Expected output:

- created pages
- updated pages
- summary
- warnings

## Setup Reference

- Root `wiki.md` was used as the setup reference for this workflow.
