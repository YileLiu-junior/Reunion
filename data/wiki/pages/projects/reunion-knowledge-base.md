---
type: project
created: 2026-05-30
tags:
  - reunion
  - knowledge-base
  - project-management
---

# Reunion Knowledge Base

Reunion should evolve from a daily reflection MVP into a local personal operating system for reflection, project continuity, and knowledge accumulation.

## Product Direction

The app should remain local-first and personal. The knowledge base should feel like part of the existing daily workflow, not a separate CMS.

The strongest product loop is:

1. Record daily reflection.
2. Extract project signals and next actions.
3. Add notes or sources when they matter.
4. Let AI maintain wiki pages.
5. Review project history and accumulated knowledge together.

## Initial Scope

- Keep Markdown files as the knowledge storage layer.
- Use `data/wiki/index.md` as the first navigation surface.
- Use `data/wiki/log.md` as the chronological maintenance trail.
- Add source summaries under `data/wiki/pages/sources/`.
- Add concept, workflow, project, question, and synthesis pages only when useful.

## Avoid For Now

- User accounts
- Cloud sync
- Complex CMS permissions
- Vector database
- Multi-user collaboration
- Background jobs
- Analytics

## AI Capability Backlog

- Ingest source: turn a note or source into maintained wiki pages.
- Query wiki: answer from the maintained wiki with citations and optional saved answers.
- Lint wiki: check health, missing links, stale claims, contradictions, and orphan pages.

## Setup Reference

- Root `wiki.md` was used as the setup reference for this project page.
