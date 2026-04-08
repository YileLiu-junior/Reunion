# Reunion MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable local-first Reunion MVP with a FastAPI backend, Vite React frontend, JSON file storage, and end-to-end journaling/history flows.

**Architecture:** The backend exposes small entry-focused APIs backed by file services and a rule-based parser. The frontend uses a compact app shell with local state, fetches from the backend through a thin client, and presents record/history flows in one consistent dark interface.

**Tech Stack:** FastAPI, Pydantic, pytest, React, Vite, TailwindCSS, Vitest, React Testing Library

---

### Task 1: Repository Skeleton And Defaults

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/pytest.ini`
- Create: `data/projects.json`
- Create: `data/diary.jsonl`

- [ ] Step 1: Add backend/test dependencies and pytest config
- [ ] Step 2: Add default project keyword data
- [ ] Step 3: Add empty JSONL store file

### Task 2: Backend Parser And Storage

**Files:**
- Create: `backend/tests/test_parser.py`
- Create: `backend/tests/test_api.py`
- Create: `backend/app/core/config.py`
- Create: `backend/app/models/schemas.py`
- Create: `backend/app/services/parser.py`
- Create: `backend/app/services/storage.py`
- Create: `backend/app/api/routes.py`
- Create: `backend/app/main.py`

- [ ] Step 1: Write failing tests for parser and API flows
- [ ] Step 2: Run pytest and confirm failures
- [ ] Step 3: Implement parser, storage, schemas, and routes
- [ ] Step 4: Run pytest until green

### Task 3: Frontend UI And Client

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.js`
- Create: `frontend/tailwind.config.js`
- Create: `frontend/postcss.config.js`
- Create: `frontend/index.html`
- Create: `frontend/src/main.jsx`
- Create: `frontend/src/App.jsx`
- Create: `frontend/src/lib/api.js`
- Create: `frontend/src/components/RecordForm.jsx`
- Create: `frontend/src/components/HistoryPanel.jsx`
- Create: `frontend/src/components/EntryCard.jsx`
- Create: `frontend/src/styles/index.css`
- Create: `frontend/src/App.test.jsx`

- [ ] Step 1: Write failing UI tests for save flow and history filtering
- [ ] Step 2: Run frontend tests and confirm failures
- [ ] Step 3: Implement the Vite React app, styles, and API client
- [ ] Step 4: Run frontend tests and build successfully

### Task 4: Documentation And Verification

**Files:**
- Create: `README.md`

- [ ] Step 1: Document setup, run, and data storage behavior
- [ ] Step 2: Verify backend tests, frontend tests, and frontend build
- [ ] Step 3: State any remaining gaps explicitly
