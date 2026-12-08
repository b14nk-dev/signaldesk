# SignalDesk

## Project

SignalDesk is a local-first AI incident intelligence platform for small engineering teams.

It receives application and infrastructure events, groups related failures into incidents, displays live incident state, and lets an engineer ask questions grounded in the team's incident history and runbooks.

The project is intentionally designed as a professional portfolio project rather than a toy chatbot. It demonstrates reliable event processing, system design, observability, retrieval-augmented generation, and a usable product surface.

## Why this project

- Builds directly on existing React/Next.js, Node.js, PostgreSQL, and MongoDB experience.
- Adds new industry-level skills: Python/FastAPI, asynchronous workers, Redis Streams, Docker, OpenTelemetry, Prometheus/Grafana, pgvector, and RAG architecture.
- Can run completely on a local machine with Docker Compose and a local Ollama model.
- Produces demonstrable milestones that can be posted before the full project is finished.
- Gives recruiters a concrete system-design story: ingestion, durable processing, idempotency, retries, search, AI grounding, and operational visibility.

## Target architecture

- Web app: Angular, TypeScript, standalone components, Signals, RxJS, Tailwind
- API: Python, FastAPI, Pydantic, SQLAlchemy, Alembic, uv
- Worker: Python async worker consuming Redis Streams
- Database: PostgreSQL with pgvector
- Cache and event transport: Redis
- Local AI: Ollama with a small chat model and embedding model
- Observability: OpenTelemetry, Prometheus, Grafana
- Local infrastructure: Docker Compose
- Testing: Pytest, Testcontainers where useful, Playwright for critical UI flows
- CI: GitHub Actions for linting, tests, migrations, and container validation

## Core product capabilities

1. Project and environment setup.
2. Event ingestion API with schema validation and idempotency.
3. Incident grouping and lifecycle management.
4. Live incident dashboard with filtering and timeline updates.
5. Redis Stream worker with retries and dead-letter handling.
6. Runbook and incident-history ingestion.
7. Semantic search using embeddings and pgvector.
8. Grounded incident assistant with citations to retrieved evidence.
9. Metrics, traces, structured logs, and a local Grafana dashboard.
10. CI pipeline and reproducible local setup.

## Vertical-slice roadmap

### Slice 0 — Foundation

- [ ] Create repository structure and development conventions.
- [ ] Define local services in Docker Compose.
- [ ] Add health checks and a minimal Angular shell.
- [ ] Establish environment configuration and database migration workflow.

### Slice 1 — First useful product: submit and view an incident

- [ ] Create incident data model and migration.
- [ ] Build API endpoint to create an incident.
- [ ] Build Angular dashboard page that lists and opens an incident.
- [ ] Add validation, error states, and one end-to-end test.

Posting opportunity: announce the first working vertical slice and explain why the project starts with a complete user flow instead of disconnected infrastructure.

### Slice 2 — Event ingestion and incident timeline

- [ ] Define a versioned event contract.
- [ ] Accept application events through an ingestion endpoint.
- [ ] Store events and render them in an incident timeline.
- [ ] Add idempotency for duplicate event delivery.

Posting opportunity: explain idempotency and the difference between accepting an event and safely processing it.

### Slice 3 — Redis Streams processing

- [ ] Publish accepted events to a Redis Stream.
- [ ] Implement a worker consumer group.
- [ ] Add acknowledgement, retry, backoff, and dead-letter behavior.
- [ ] Show processing status in the UI.

Posting opportunity: demonstrate a failure, retry, and recovery locally with a short architecture diagram and terminal recording.

### Slice 4 — Incident correlation

- [ ] Define deterministic grouping rules first.
- [ ] Correlate related events by service, environment, time window, and fingerprint.
- [ ] Add incident state transitions and audit history.
- [ ] Add tests for duplicate, late, and out-of-order events.

Posting opportunity: explain why deterministic correlation comes before AI-based correlation.

### Slice 5 — Runbooks and retrieval

- [ ] Add runbook and resolved-incident document models.
- [ ] Implement document chunking and metadata storage.
- [ ] Generate embeddings locally.
- [ ] Store and query vectors with pgvector.
- [ ] Display retrieved evidence for a search query.

Posting opportunity: publish a practical RAG explanation showing chunking, metadata, retrieval, and why citations matter.

### Slice 6 — Grounded incident assistant

- [ ] Build a retrieval pipeline scoped to the selected project and incident.
- [ ] Generate answers with local Ollama.
- [ ] Include evidence references in every answer.
- [ ] Handle insufficient context without inventing an answer.
- [ ] Add conversation and prompt-evaluation fixtures.

Posting opportunity: compare an ungrounded answer with a cited answer and explain the failure mode.

### Slice 7 — Production-minded operations

- [ ] Add structured logs and correlation IDs.
- [ ] Instrument API, worker, database, and Redis operations with OpenTelemetry.
- [ ] Export metrics and create a Grafana dashboard.
- [ ] Add rate limiting and request-size limits.
- [ ] Add graceful shutdown and worker health reporting.

Posting opportunity: show a request trace crossing the API, Redis, worker, and database.

### Slice 8 — Delivery and portfolio polish

- [ ] Add CI checks for formatting, linting, tests, migrations, and container builds.
- [ ] Add seeded demo data and one-command local startup.
- [ ] Record a short product demonstration.
- [ ] Publish architecture, tradeoffs, and performance findings.
- [ ] Prepare a concise portfolio case study and resume bullets.

## Git habits

- Use one branch per vertical slice or focused task.
- Make small commits that describe behavior, not file changes.
- Commit after each verified vertical increment.
- Tag meaningful milestones: `slice-1`, `slice-3-redis-worker`, `slice-6-rag-assistant`, and `v1.0.0`.
- Before starting a new task: inspect status, update the branch, and confirm the previous slice is locally green.
- Do not commit secrets, local model files, database volumes, or generated build artifacts.

## Progress log

- [x] Read project brief and identify career goals.
- [x] Select SignalDesk as the project.
- [x] Create this implementation plan.
- [x] Complete repository initialization task.
- [x] Switch frontend from Next.js to Angular.
- [x] Set up Angular client with Bun and verify a production build.
- [x] Set up FastAPI backend with uv and verify the application imports with its health route.
- [x] Commit the Angular and FastAPI foundation.
- [x] Add PostgreSQL and Redis services with Docker Compose and persistent PostgreSQL storage.
- [ ] Complete Slice 0.

## Mentorship mode

Every task is taught before it is assigned. The mentor explains the required concepts, architecture, terminology, and decision constraints without supplying the implementation or copy-paste solution. The learner then implements the task, reports results or errors, and receives review plus the next lesson.

## Current task

Task 2: Create the Slice 0 application foundation.

Create the initial project structure for the web app and API, but do not implement incident features yet. Set up a minimal Angular frontend using standalone components and a minimal Python/FastAPI backend with health endpoints. Add Docker Compose services for PostgreSQL, Redis, and the API dependencies. Keep the services startable locally and use environment variables for configuration.

Completion condition: the frontend, API, PostgreSQL, and Redis can start locally; the frontend loads; the API health endpoint responds; and the changes are committed in one focused Git commit.
