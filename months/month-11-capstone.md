# Month 11 — Capstone: Production-Grade Service (Days 301–330)

> Theme: **Everything you built, in one system.** Your mini-ORM, rate limiter, task queue, and linter finally meet FastAPI, Docker, and a real deployment story.

**Program days:** 301–330 · **Project:** 🚀 Capstone service · **Checkpoint:** month-end self-check (Final Milestone is day 365)

## 🎯 Goals
- Design before building: 2-page design doc, ADRs, DDL + index plan, committed early.
- Persist through **your own Mini ORM** with migrations, then build the API core (create / redirect / stats / delete).
- Wire the month-6 task queue (click events, rollups), the month-5 rate limiter, and JWT auth.
- Harden: integration tests with real components, load test ≥200 RPS, docker-compose, health + metrics + structured logs.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 301–306 | Design docs, scaffold, ADRs, DDL |
| 2 | 307–312 | DB via your Mini ORM + migrations |
| 3 | 313–318 | FastAPI core: create, redirect, stats, delete |
| 4 | 319–324 | Task queue, rate limiting, JWT auth |
| 5 | 325–330 | Hardening: e2e, load test, Docker, check |

## 📦 Project — 🚀 Capstone service
`projects/10-capstone/spec.md`. Suggested product: a **URL shortener** — create, redirect + expiry, stats, delete — built from the six layers you already own (Mini ORM, Mini Task Queue, rate limiter, linter, FastAPI, CI). Weeks 1–4 deliver the MVP by day 320; week 5 hardens it so month 12 can feature-freeze at day 350 and take it to Milestone 6 on day 365.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Design & scaffold (Days 301–306)

### Day 301 — Capstone kickoff: pick your product
- 🔎 Learn: `projects/10-capstone/spec.md` — the 6 non-negotiable layers, 5 core features, acceptance criteria. Decide your product (URL shortener) today.
- ✍️ Code: 30-min sketch — map each owned layer (ORM, queue, limiter, linter) to a capstone acceptance criterion.
- 🛠 Build: new repo `capstone/` with a first commit logging the product choice + why URL shortener fits.
- 🔁 Review: which acceptance criterion will be *hardest* on your own stack — and what's the mitigation?
- 🧪 Extra: sketch the data flow diagram for all 5 core features (env ascii or draw.io).

### Day 302 — The 2-page design doc
- 🔎 Learn: what a design doc forces: schema, API contract, queue jobs, error matrix — before code.
- ✍️ Code: `docs/design.md`: `links`+`clicks` schema tables, endpoint contract (method/path/status/body), job list (click-count, expiry cleanup), error matrix (error → status → response body).
- 🛠 Build: commit the design doc; read it aloud and fix the 3 vaguest rows.
- 🔁 Review: why does the redirect return 302 (not 301) while analytics are still being tuned?
- 🧪 Extra: add a 4th table (`users` or `owners`) and its rows to the same design.

### Day 303 — Repo scaffold: src-layout, pyproject, CI green on hello world
- 🔎 Learn: your month-4/src-layout conventions, `uv sync`, and the discipline of a green hello-world in CI.
- ✍️ Code: scaffold `src/capstone/` with `__init__.py` + a `main.py` hello-world; `pyproject.toml` (uv); pytest sanity test; mypy + ruff config.
- 🛠 Build: GitHub Actions turns green on that sanity test; enable branch protection on `main`.
- 🔁 Review: what does a *green hello world* in CI buy you before the hard weeks begin?
- 🧪 Extra: add `.gitignore`, `LICENSE`, issue + PR templates.

### Day 304 — Architecture decision log (ADR)
- 🔎 Learn: the ADR pattern — context, decision, consequences — and why it outlives the chat log.
- ✍️ Code: write 3 ADRs: (1) SQLite in dev / Postgres in prod via Mini ORM; (2) sync FastAPI service + separate worker process; (3) base62 short codes with collision retry.
- 🛠 Build: `docs/adr/0001-….md` … 0003, linked from the README.
- 🔁 Review: what does an ADR save a future team from re-litigating?
- 🧪 Extra: a 4th ADR committing to the month-5 rate limiter as the only limiter in the stack.

### Day 305 — DDL + index plan
- 🔎 Learn: the SQL every endpoint needs; primary/unique keys, FKs, indexes; `EXPLAIN QUERY PLAN` to sanity-check.
- ✍️ Code: full `schema.sql` for `links` + `clicks` + (optionally) `owners`: unique(idx on `code`, FK `link_id`, composite index on `(link_id, created_at)`.
- 🛠 Build: a `db.py` that creates the schema through Mini ORM and applies the `schema_migrations` table (month-8 pattern).
- 🔁 Review: which column gets indexed *because of the redirect hot path* — and why not every column?
- 🧪 Extra: run your 4 endpoints' query shapes through `EXPLAIN QUERY PLAN` and note any seq-scans.

### Day 306 — Week 1 micro-check
- 🔎 Learn: skim your design doc + ADRs for gaps you can now see.
- ✍️ Code: timed quiz (8): 302 vs 301, DDL/index, ADR rationale, CI minimum.
- 🛠 Build: repo scaffolded, CI green, design doc + 3 ADRs + `schema.sql` committed.
- 🔁 Review: grade; <6 → redo days 301–305; re-run your 4 query plans.
- 🧪 Extra: one-paragraph "postmortem of my design doc" — what's already changed?

---

## Week 2 — DB via your Mini ORM (Days 307–312)

### Day 307 — Models for the capstone schema
- 🔎 Learn: your month-8 Mini ORM pattern (Table/Column/query builder) mapped onto real DDL.
- ✍️ Code: `Link` (url, code, alias, expires_at, owner_id, created_at) and `Click` (link_id, ip, referrer, created_at) models.
- 🛠 Build: the query builder powers exactly what endpoints need: `by_code`, `by_owner`, `expired`, range inserts.
- 🔁 Review: compare models ↔ day-305 DDL — where did the two drift already?
- 🧪 Extra: exercise the ORM's `unique=true` on `code` and catch a real constraint violation.

### Day 308 — Migrations: `schema_migrations`, up/down
- 🔎 Learn: migration lifecycle (month-8 built); up/down, idempotence, an applied-versions table.
- ✍️ Code: migration `001_create_links` with up/down + the runner that tracks applied versions.
- 🛠 Build: apply → `down` → `up` again in a test; assert the table state is identical after the cycle.
- 🔁 Review: why write a `down` migration at all — when do you actually run it?
- 🧪 Extra: a migration that backfills data (derived `code` for seeded rows) with a working rollback.

### Day 309 — base62 short-code codec + collision handling
- 🔎 Learn: base62 as a bijection on non-negative ints; why random retry beats predictable counters; code-length tradeoffs.
- ✍️ Code: `codec.encode(n)`/`decode(s)` with round-trip property tests and fixed reference vectors (0, 61, 62, 3844).
- 🛠 Build: on collision (unique violation), regenerate with a retry counter baked into the value.
- 🔁 Review: what breaks if two IDs encode to the *same* code — and how does your retry make it impossible?
- 🧪 Extra: fuzz 1M (int → str → int) round-trips under 10 seconds.

### Day 310 — Seed data + dev fixtures
- 🔎 Learn: month-4 fixture scoping; deterministic seeds for a stable dev loop.
- ✍️ Code: `scripts/seed.py` — 50 links with owners and a spread of clicks; a `fresh_db` + `sample_link` fixture pair in `conftest.py`.
- 🛠 Build: session-scoped DB, per-test start/rollback; your dev DB seeds in one command.
- 🔁 Review: what does a *fixed random seed* buy your local experiment reproducibility?
- 🧪 Extra: `--seed N` flag re-shadowed in tests so two runs give the same fixture click counts.

### Day 311 — DB-layer unit tests
- 🔎 Learn: testing a DB layer without mocks: in-memory sqlite + assertions on returned dataclasses.
- ✍️ Code: 8 tests: create, `by_code`, expired-scan, delete cascade, constraint violation, `by_owner`.
- 🛠 Build: the `db` module ≥90% covered (`--cov`), committed.
- 🔁 Review: name one bug in-memory sqlite will *not* catch that Postgres in prod would.
- 🧪 Extra: `hypothesis` in-memory round-trip: any Link dict you can store you can load.

### Day 312 — Week 2 micro-check
- 🔎 Learn: skim your migration + model code like a reviewer.
- ✍️ Code: timed quiz (8): migrate up/down, base62, unique constraints, fixture scope.
- 🛠 Build: migrations apply-downgrade test green; codec round-trips; seeds deterministic; db tests ≥90% cov.
- 🔁 Review: grade; <6 → redo days 307–310 and rebuild the codec blind.
- 🧪 Extra: migration `002 (add indexes)` — write it and time the diff in `EXPLAIN QUERY PLAN`.

---

## Week 3 — API core (Days 313–318)

### Day 313 — FastAPI scaffold: routes, schemas, error handlers
- 🔎 Learn: app-factory pattern, routers, pydantic schemas, exception handlers (month-7 recap).
- ✍️ Code: `app.py` building an app with `/api/v1/` prefix + a `GET /healthz`; validate body schemas; a global JSON error handler.
- 🛠 Build: the app runs with `/docs` (Swagger) on; a TestClient health test is green.
- 🔁 Review: why version URLs from day one instead of retrofitting `/v2` later?
- 🧪 Extra: add structured `operationId`s to the schema — good Swagger hygiene.

### Day 314 — `POST /links`: alias validation, expiry
- 🔎 Learn: URL parsing (scheme + hostname), alias constraints (charset/length), `expires_at` must be in the future.
- ✍️ Code: endpoint `POST /links`: validate URL/alias/expiry; 201 + short code; 400 invalid; 409 alias taken; 422 schema.
- 🛠 Build: integration test for the whole create path — request → DB row → response body; align with the day-302 error matrix.
- 🔁 Review: which error-matrix rows from the design doc did *not* survive into code — and do you need them?
- 🧪 Extra: URL normalization (default `https`, strip fragment) — implement and test one rule.

### Day 315 — `GET /{code}`: 302 redirect + expiry enforcement
- 🔎 Learn: 302 vs 301 semantics; redirect responses; enqueue-from-hot-path (don't block the redirect).
- ✍️ Code: resolve code → 302 `RedirectResponse`; expired → 410 (or 404); missing → 404; each hit enqueues a click job.
- 🛠 Build: tests: 302 with the right `Location`; expired link rejected; an enqueued click exists after the request.
- 🔁 Review: why 302 *while you still care about click analytics* (vs a permanent 301 the browser caches)?
- 🧪 Extra: trailing-slash normalization and a test for `/{code}/` and `/{code}` both resolving.

### Day 316 — `DELETE /links/{code}` + ownership
- 🔎 Learn: ownership via the month-7 auth model; 204/403/404 semantics; information-leak avoidance.
- ✍️ Code: delete requires the owner: 204 on success, 403 for foreign code, 404 missing; document the semantics.
- 🛠 Build: ownership tests — owner deletes, non-owner gets 403, missing gets 404.
- 🔁 Review: when *should* a smart API return 403 vs 404 — and when is 404 the information-safe choice?
- 🧪 Extra: that `DELETE` bumps `links.updated_at`; test it flips.

### Day 317 — `GET /links/{code}/stats`
- 🔎 Learn: aggregation in SQL (not Python loops) at this scale; GROUP BY + referrer histogram.
- ✍️ Code: `/stats` returns total clicks, last_clicked, top-5 referrers, and a small day series — all from one query.
- 🛠 Build: feed a known click set, assert exact aggregates come back.
- 🔁 Review: why aggregate in the DB here rather than pulling 10k rows and counting in Python?
- 🧪 Extra: stats read from the *rollup* table (day 321) when it exists — views on data, single code path.

### Day 318 — Week 3 micro-check
- 🔎 Learn: skim the FastAPI docs sections you lean on most.
- ✍️ Code: timed quiz (8): status codes, redirects, ownership, aggregation.
- 🛠 Build: all 4 endpoints implemented with integration tests; error matrix from the design doc traced to code.
- 🔁 Review: grade; <6 → redo days 313–316; add one missing-status test.
- 🧪 Extra: a swagger-exercised smoke script that walks create → redirect → stats → delete.

---

## Week 4 — Task queue, rate limiting & JWT auth (Days 319–324)

### Day 319 — Wire your month-6 Mini Task Queue for click tracking
- 🔎 Learn: your `miniq` API recap — `@task`, broker, worker, drain; why async click-counting belongs on a queue.
- ✍️ Code: `tasks.py` with `record_click(link_id, ip, referrer)`; the redirect path enqueues it (fire-and-forget).
- 🛠 Build: a local worker consumer; verify the file broker picks tasks up after a worker restart.
- 🔁 Review: why a queue for analytics instead of a synchronous `INSERT` on the redirect hot path?
- 🧪 Extra: validate the job payload (schema check) *before* enqueueing garbage.

### Day 320 — Enqueue click job + worker lifecycle
- 🔎 Learn: worker lifecycle — poll, execute, graceful shutdown, idempotency.
- ✍️ Code: a real worker process (`miniq worker`) consuming the click queue; a burst of hits drains to the DB.
- 🛠 Build: test: enqueue N clicks → drain → exactly N rows; assert no duplicates (idempotent key on `(link_id, created_at)`-ish).
- 🔁 Review: what makes `record_click` idempotent — what key stops a double-delivery from double-counting?
- 🧪 Extra: `enqueue_at(delay=60)` a cleanup reminder job and watch it fire.

### Day 321 — Hourly/daily rollup aggregation job
- 🔎 Learn: scheduled rollups, batch UPSERT, the read-model pattern (detail vs aggregate tables).
- ✍️ Code: task `rollup_hour` — per-link aggregations from `clicks` into `click_rollup` (upsert); a `cleanup` job for expired links.
- 🛠 Build: schedule the rollup; test that aggregated numbers exactly match the raw clicks they came from.
- 🔁 Review: why keep both the detail and the rollup table — what does the analytics read path now hit?
- 🧪 Extra: run rollup twice and assert idempotence (second run changes nothing).

### Day 322 — Your month-5 rate limiter on `POST /links` and the redirect
- 🔎 Learn: your limiter's API recap; per-IP vs per-owner budgets; how 429 resurfaces in an API.
- ✍️ Code: per-IP limiter on `POST /links` (e.g. 10/min) and on the redirect (e.g. 30/sec); 429 with `Retry-After`.
- 🛠 Build: test: the 11th POST in a window from one IP → 429; headers set; the burst resets on window rollover.
- 🔁 Review: what changes about system design when a limiter is in front — what *doesn't* reach the DB?
- 🧪 Extra: second limiter keyed by owner id, layered under the IP limit.

### Day 323 — JWT auth integration
- 🔎 Learn: month-7 auth recap — issue a token, verify claims in a FastAPI dependency, stateless logout reality.
- ✍️ Code: `POST /auth/token` issues a JWT; `current_user` dependency; `DELETE`/ownership uses it (day 316).
- 🛠 Build: auth tests: tampered token → 401; expired → 401; foreign-user delete → 403.
- 🔁 Review: where does expiration belong in a JWT, and what does "logout" mean when auth is stateless?
- 🧪 Extra: a refresh-token flow documented as an ADR addendum (no code needed tonight).

### Day 324 — Week 4 micro-check
- 🔎 Learn: skim the queue + limiter + auth code you wrote like a stranger.
- ✍️ Code: timed quiz (8): queue idempotency, rollups, limiter budgets, JWT claims.
- 🛠 Build: full stack earns at least: queue drains correctly, limiter issues 429, auth gates ownership.
- 🔁 Review: grade; <6 → redo days 319–323; re-run the 429 and tampered-token tests.
- 🧪 Extra: a load-burst e2e: 2,000 clicks → drain → assert final counts converge.

---

## Week 5 — Hardening (Days 325–330)

### Day 325 — End-to-end integration tests (real components, no mocks)
- 🔎 Learn: what "real components" means for a test — real DB, real broker, real limiter clock; month-9 confidence.
- ✍️ Code: one full journey test: create → redirect (click recorded) → drain worker → stats reflect; no mocks on queue or DB.
- 🛠 Build: `tests/e2e/` with a local non-Docker stack; a restart mid-journey proves durability.
- 🔁 Review: what regression slips through if your *only* tests are unit tests with mocks?
- 🧪 Extra: repeat the 2,000-click burst from day 324 as a permanent e2e.

### Day 326 — Load test (200+ RPS on redirect) + index tuning
- 🔎 Learn: load-test tooling (`locust` or `ab`/`hey`), p95 latency, profiling the hot path; spec criterion "≥200 RPS, 4 workers".
- ✍️ Code: a load script hammering `GET /{code}`; measure RPS + p95; `EXPLAIN QUERY PLAN` the hot query.
- 🛠 Build: tuning pass — confirm/re-add the index on `code`, re-measure, and write the numbers into the design doc.
- 🔁 Review: what read amplification exists on the redirect path — could a cache help, and why not tonight?
- 🧪 Extra: `cProfile` a 5k-request run; fix the *one* hottest function.

### Day 327 — docker-compose: api / worker / db
- 🔎 Learn: Docker fundamentals from month-9; compose services, named volumes, healthchecks, env separation.
- ✍️ Code: a single image, two commands (`api` and `worker`); `postgres` service; named volume; healthcheck on api.
- 🛠 Build: `docker compose up` brings the full stack — your spec's smoke script passes against it.
- 🔁 Review: why one image with two compose commands beats two bespoke images for an internal app?
- 🧪 Extra: a `compose.prod.yaml` with `replicas: 2` on the worker.

### Day 328 — Health endpoints + metrics + structured logs
- 🔎 Learn: health vs readiness; counters/timers for `/metrics`; JSON structured logging with request-ids.
- ✍️ Code: `/healthz` reports db+queue; `/metrics` exposes request counts + durations as plain text; uvicorn logging switches to JSON.
- 🛠 Build: kill the worker → health flips red → restart → queue drains with zero lost tasks (durability from the spec).
- 🔁 Review: what does *readiness* tell an orchestrator that plain health does not?
- 🧪 Extra: add a `request_id` middleware and thread it into every structured log line.

### Day 329 — Code-review rubric + README + final design doc
- 🔎 Learn: run `checkpoints/code-review-rubric.md` on the capstone — every row.
- ✍️ Code: fix anything under 4/5; fill the top-3 gaps you find.
- 🛠 Build: README with an architecture diagram (mermaid/ascii), quickstart, env table, deploy doc; refresh `docs/design.md` against reality.
- 🔁 Review: which rubric row, if it failed in production, would cost the most — is it now covered by a test?
- 🧪 Extra: a `demo.md` — the 60-second canned demo of all 5 core features.

### Day 330 — Month checkpoint
- 🔎 Learn: re-read month-11 goals + capstone acceptance criteria; check each one.
- ✍️ Code: full matrix: `pytest -q && mypy --strict && ruff check . && ruff format --check && minilint run src/`.
- 🛠 Build: `git tag capstone-alpha`; CI green; codify the day-350 feature-freeze date in the README.
- 🔁 Review: self-score each of the six layers (1–5); write the month-11 retrospective; pick 2 improvement targets for month 12.
- 🧪 Extra: preview the month-12 file — read days 331–336's code-review practice.

## ✅ Month 11 checkpoint
- [ ] 2-page design doc + 3 ADRs + DDL + migrations committed before code.
- [ ] All 5 core features have integration tests using real DB + real worker (no mocks for queue/db).
- [ ] Task queue drains click events correctly; rollups idempotent; expired links cleaned.
- [ ] Rate limiter provably returns 429 (11th request in window); JWT auth gates ownership.
- [ ] `docker compose up` runs api+worker+db and the smoke script passes end-to-end.
- [ ] Health endpoint reports db+queue; worker-kill survives tasks; pytest+mypy+ruff+minilint green in CI.

## 📚 This month's resources
- FastAPI: https://fastapi.tiangolo.com/ · pytest: https://docs.pytest.org/
- sqlite3 module: https://docs.python.org/3/library/sqlite3.html · SQLite: https://sqlite.org/
- Mini ORM (month 8) / Mini Task Queue (month 6) / rate limiter (month 5) — your own repos first.
- Docker Compose: https://docs.docker.com/compose/ · GitHub Actions: https://docs.github.com/en/actions
- *Architecture Patterns with Python* (Percival & Gregory) — from `roadmap/resources.md`.
- Locust for load testing: https://locust.io/