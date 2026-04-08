# Reunion MVP Design

**Goal**
Build a local-first daily reflection web app with a React frontend, FastAPI backend, and JSON file storage. The MVP supports writing one daily reflection, parsing project tags from text, and browsing past entries by date or project.

**Scope**
- Single-user local usage only
- No auth, cloud sync, or database server
- `POST /api/record` for writing entries
- `GET /api/entries` for reading filtered history
- Rule-based parser using `data/projects.json`
- Record and history views with dark product UI

**Architecture**
- `frontend/` contains a Vite React app with two main panels: record form and history list.
- `backend/` contains a FastAPI app with schema models, storage service, parser service, and API routes.
- `data/diary.jsonl` stores append-only entry records.
- `data/projects.json` stores keyword-based project definitions.

**Key Backend Decisions**
- Keep the stored entry as a normalized object with `date`, `timestamp`, `raw_text`, `sections`, `projects`, `events`, and `summary`.
- Parse by loading project definitions from disk on request, matching keywords case-insensitively, and emitting one simple event per matched project.
- Reserve an `enrich_with_llm` extension point that currently returns parser output unchanged and reads API settings from environment variables only.
- Return concise JSON errors with standard status codes.

**Key Frontend Decisions**
- Use a single-shell app with a writing-focused record panel above a history panel on mobile, and a two-column layout on larger screens.
- Keep state management local with hooks and a thin API client.
- Show explicit empty, loading, success, and error states for both save and history fetch flows.
- Use restrained dark surfaces, indigo accents, subtle gradients, and compact tag pills.

**Testing**
- Backend: `pytest` for parser and API behavior with temp data files.
- Frontend: `vitest` and React Testing Library for the record flow, list rendering, and filters.

**Known Constraints**
- No git repository is currently initialized, so the spec cannot be committed in the current workspace.
- Python available in this environment is 3.13.12, which is compatible with the proposed FastAPI stack.
