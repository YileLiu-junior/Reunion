---
type: workflow
created: 2026-05-30
tags:
  - workflow
  - lint
  - ai-roadmap
---

# Lint Wiki

Lint wiki is the workflow for checking whether the knowledge base is staying healthy as it grows.

## Goal

Find maintenance problems early: stale claims, contradictions, orphan pages, missing links, duplicate concepts, and weak index coverage.

## MVP Checks

- Every maintained page appears in `data/wiki/index.md`.
- Every source summary links to at least one concept, workflow, project, or synthesis page.
- Important concepts mentioned repeatedly have their own pages.
- Pages contain source references when making durable claims.
- `data/wiki/log.md` has entries for ingest, query, and lint operations that modify the wiki.

## Future API Target

Add an AI-backed backend endpoint or local command:

- `POST /api/wiki/lint`

Expected output:

- orphan pages
- stale or contradictory claims
- missing index entries
- missing source links
- suggested page creations
- suggested source follow-ups

## Setup Reference

- Root `wiki.md` was used as the setup reference for this workflow.
