# Reunion Knowledge Base Index

This is the entry point for the local Reunion knowledge base. The wiki is maintained as Markdown so it can be read in the app, edited by Codex, and opened directly in tools like Obsidian.

## Overview

- [Reunion Knowledge Base](pages/projects/reunion-knowledge-base.md) - product-level page for turning Reunion into a local reflection, project, and knowledge operating system.
- [LLM-Maintained Wiki](pages/concepts/llm-maintained-wiki.md) - core concept extracted from `wiki.md`.

## Workflows

- [Ingest Source](pages/workflows/ingest-source.md) - how a new source should be added and integrated.
- [Query Wiki](pages/workflows/query-wiki.md) - how questions should be answered from the maintained wiki.
- [Lint Wiki](pages/workflows/lint-wiki.md) - how the wiki should be periodically checked for quality.

## Sources

No personal sources have been ingested yet.

When you add a note, place it under `data/wiki/raw/inbox/` and ask Codex to ingest it.

## Open Loops

- Implement backend API support for source ingest.
- Implement backend API support for wiki query.
- Implement backend/API or local command support for wiki lint.
- Add frontend views for wiki reading, source intake, and AI operations.
