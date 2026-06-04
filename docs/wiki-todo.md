# Reunion Wiki TODO

This tracks the knowledge base work requested on 2026-05-30.

## Now

- [x] Create local Markdown wiki structure.
- [x] Use `wiki.md` as the setup reference.
- [ ] Ingest the first personal note after the user adds it.
- [x] Create index and log files.
- [x] Add workflow pages for `ingest source`, `query wiki`, and `lint wiki`.

## AI Workflow Targets

- [ ] Add AI `ingest source` flow.
  - Accept a note or file reference.
  - Preserve or reference the raw source.
  - Create a source summary page.
  - Update relevant concept, project, workflow, question, or synthesis pages.
  - Update `data/wiki/index.md`.
  - Append to `data/wiki/log.md`.

- [ ] Add AI `query wiki` flow.
  - Search `data/wiki/index.md` and relevant pages.
  - Answer with citations to wiki pages.
  - Save durable answers back into the wiki when useful.

- [ ] Add AI `lint wiki` flow.
  - Detect orphan pages.
  - Detect missing index entries.
  - Detect pages without source links.
  - Suggest missing concept pages.
  - Flag likely contradictions or stale claims.

## Product Integration Targets

- [ ] Add backend wiki file helpers.
- [ ] Add `GET /api/wiki/pages` for listing pages.
- [ ] Add `GET /api/wiki/page` for reading a page.
- [ ] Add `POST /api/wiki/ingest`.
- [ ] Add `POST /api/wiki/query`.
- [ ] Add `POST /api/wiki/lint`.
- [ ] Add frontend wiki reading view.
- [ ] Add frontend source intake view.
- [ ] Add frontend AI operation status states.
