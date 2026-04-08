# AGENTS.md

## Project Context
This repository is for `Reunion`, a personal daily reflection MVP.

The product helps a single user:
- record a daily retrospective
- auto-parse project tags from text
- review past entries by date or project

This is a local-first MVP. Favor simplicity, clarity, and a working end-to-end product over extensibility.

## Product Goal
Build a polished but minimal web app for daily reflection.

The user experience should feel:
- calm
- focused
- modern
- slightly cinematic
- easy to use on desktop and mobile

The product is not a landing page or growth website. It is a tool.

## MVP Scope
The MVP should include only:

- local single-user usage
- no authentication
- no cloud sync
- no database beyond local files
- frontend for recording daily reflections
- frontend for browsing history
- lightweight filtering by date and project
- backend APIs for create and read flows
- simple rule-based project parsing
- clear empty, loading, success, and error states

## Non-Goals
Do not add these unless explicitly requested:

- auth or user accounts
- multi-user support
- billing
- permissions
- cloud storage
- chat features
- agent workflows
- background jobs
- analytics systems
- admin dashboard complexity
- overengineered abstractions
- marketing homepage sections

## Tech Stack
Prefer this stack unless the repo already establishes a different working implementation:

### Frontend
- React
- Vite
- JavaScript (ES6+)
- TailwindCSS
- Fetch API or Axios

### Backend
- Python 3.10+
- FastAPI
- Pydantic

### AI Integration
- Reserve a clear integration point for OpenAI / DeepSeek compatible SDK usage
- Do not require live model calls for the MVP unless explicitly requested

### Storage
Use local files:
- `data/diary.jsonl`
- `data/projects.json`

Do not introduce SQLite, PostgreSQL, Redis, or external infra for the MVP.

## Data Model Expectations

### `data/diary.jsonl`
Each line is one JSON object. Expected fields may include:
- `date`
- `timestamp`
- `raw_text`
- `projects`
- `events`
- `summary`

Example:
```json
{"date":"2026-04-05","timestamp":1743897600,"raw_text":"今天做了实验...","projects":["论文","锻炼"],"events":[{"project":"论文","detail":"确认 baseline"}],"summary":"充实的一天"}
```

### `data/projects.json`
Used for keyword-based project parsing.

Expected shape:
```json
{
  "version": "1.0",
  "projects": [
    {"id": "research", "name": "论文研究", "keywords": ["论文", "实验", "baseline", "dino"], "color": "#4F46E5"},
    {"id": "fitness", "name": "锻炼健身", "keywords": ["锻炼", "kg", "组", "健身"], "color": "#10B981"},
    {"id": "reading", "name": "阅读学习", "keywords": ["看书", "阅读", "书", "学习"], "color": "#F59E0B"},
    {"id": "career", "name": "求职发展", "keywords": ["简历", "面试", "投递", "实习"], "color": "#EF4444"}
  ]
}
```

## Backend Expectations
Backend work should stay focused on a clean local MVP.

Implement and maintain:

### API
- `POST /api/record`
- `GET /api/entries`

### `POST /api/record`
Accept four reflection inputs:
- what I did
- what went well
- what did not go well
- plan for tomorrow

Backend should:
- combine them into stored content
- parse project tags using local rules
- generate summary and related metadata
- append to `diary.jsonl`

### `GET /api/entries`
Support:
- list entries
- filter by date
- filter by project

### Parsing
Provide a `parse_entry(text)` style function that:
- loads `projects.json`
- matches keywords against configured projects
- returns basic parsed tags and summary
- leaves a clean extension point for future LLM-based parsing

### Errors
- return standard HTTP status codes
- provide concise, readable error messages
- fail safely when files are missing or malformed

## Frontend Expectations
The frontend should prioritize clarity and low-friction journaling.

Implement and maintain:

### Record View
Must include:
- a focused form container
- four writing areas
- submit CTA
- loading feedback
- success feedback
- error feedback

### History View
Must include:
- list of diary cards
- date display
- project tags
- summary or preview text
- card expansion for full content

### Filters
Keep filters simple:
- project filter
- date filter

### States
Handle clearly:
- empty state
- loading state
- error state
- success state

## UI Style Rules
Use a restrained `Linear inspired modern dark` style.

### Visual Tone
The interface should feel:
- dark
- precise
- premium
- calm
- product-focused

Avoid flashy or decorative interaction for its own sake.

### Core Visual Rules
- use near-black backgrounds, never pure black
- use soft gradients and layered shadows for depth
- keep most surfaces monochrome
- use one indigo accent for primary actions and focus
- keep motion subtle and fast

### Design Tokens
#### Colors
- `background-base`: `#050506`
- `background-elevated`: `#0A0A0C`
- `surface`: `rgba(255,255,255,0.05)`
- `surface-hover`: `rgba(255,255,255,0.08)`
- `foreground`: `#EDEDEF`
- `foreground-muted`: `#8A8F98`
- `foreground-subtle`: `rgba(255,255,255,0.60)`
- `accent`: `#5E6AD2`
- `accent-bright`: `#6872D9`
- `accent-glow`: `rgba(94,106,210,0.30)`
- `border-default`: `rgba(255,255,255,0.06)`
- `border-hover`: `rgba(255,255,255,0.10)`

#### Typography
- Font stack: `"Inter", "Geist Sans", system-ui, sans-serif`
- page title: `text-4xl` to `text-6xl`
- section title: `text-2xl` to `text-3xl`
- card title: `text-lg` to `text-xl`
- body: `text-sm` to `text-base`
- metadata: `text-xs`

#### Radius
- panels: `rounded-2xl`
- cards: `rounded-2xl`
- buttons: `rounded-lg`
- inputs: `rounded-lg`
- tags: `rounded-full`

#### Shadows
Prefer layered shadows such as:
- default card:
  `shadow-[0_0_0_1px_rgba(255,255,255,0.06),0_8px_30px_rgba(0,0,0,0.35),0_0_40px_rgba(0,0,0,0.18)]`
- hover card:
  `shadow-[0_0_0_1px_rgba(255,255,255,0.10),0_12px_40px_rgba(0,0,0,0.45),0_0_60px_rgba(94,106,210,0.08)]`
- primary button:
  `shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_4px_12px_rgba(94,106,210,0.28),inset_0_1px_0_0_rgba(255,255,255,0.16)]`

### Component Rules
#### Buttons
- primary button uses accent background and white text
- secondary button uses low-contrast surface styling
- ghost button stays transparent until hover

#### Inputs and Textareas
- dark elevated backgrounds
- soft borders
- visible focus states
- comfortable padding
- muted but readable placeholders
- textareas should feel spacious and writing-friendly

#### Cards
- soft dark panels
- clear hierarchy for date, tags, summary, and body
- subtle hover lift only

#### Tags and Metadata
- compact pills
- restrained styling
- do not overuse accent color

### Layout
- use a simple app shell
- keep content centered and readable
- avoid overly wide text columns
- preserve generous spacing around major sections
- mobile should be first-class, not an afterthought

### Motion
Allowed:
- `200ms` to `300ms` transitions
- subtle fade-up
- subtle hover lift
- slight active scale down

Do not add:
- parallax
- scroll-linked hero effects
- mouse-tracking spotlight effects
- heavy animated blob systems
- bouncy animations

### Accessibility
- maintain strong contrast
- always show focus states
- support keyboard interaction
- respect `prefers-reduced-motion`
- do not rely on color alone for meaning

## Working Style For Codex
When working in this repo:

- inspect existing files and patterns before making changes
- prefer direct implementation over long speculative planning
- keep changes scoped to the MVP
- match existing naming and structure where reasonable
- do not add unnecessary abstractions
- do not introduce new frameworks without a clear need
- avoid rewriting working code unless it blocks the task
- prioritize a working end-to-end vertical slice early
- keep frontend and backend integrated as you build
- when adding files, keep them small and purpose-specific
- when editing, prefer the smallest coherent change that moves the product forward

## Verification Rules
Before claiming work is complete:

- run relevant verification commands
- confirm the app or changed parts actually work
- verify API paths, file storage behavior, and UI states
- mention any unverified area explicitly
- do not claim success based only on code inspection

## Constraints
- keep code simple and readable
- use environment variables for secrets
- never hardcode API keys
- preserve mobile and desktop usability
- keep comments brief and useful
- do not include teaching-style narration in code or docs unless requested
- do not expand scope to future architecture unless required for current work

## Definition of Done
A task is complete only when applicable items below are true:

- requested functionality is implemented
- changes stay within MVP scope
- frontend and backend behavior match
- error handling exists for the touched flow
- UI follows the project style direction
- responsive behavior is acceptable
- verification has been run and checked
- any remaining gaps are stated clearly

## Decision Rule
If the repository already contains a working pattern that differs slightly from this file, prefer the existing pattern unless it would materially harm:
- MVP delivery
- maintainability
- correctness
- UI consistency

This file defines the default direction, not permission for unnecessary rewrites.
