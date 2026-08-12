# Project 10 — 🚀 Capstone: Production-Grade Service

**Months 11–12 · days 301–365 · level: everything you built, in one system**

The finale: a service that uses **your own** mini-ORM, **your own** rate limiter, **your own** task queue, **your own** linter, and a real deployment story. Suggested product: **a URL shortener** — small, well-understood, yet exercises every layer. (Pick your own if you prefer — rules below are product-agnostic.)

## Non-negotiable architecture (all 6 layers, all working together)
1. **API** — FastAPI with typed schemas, versioned routes, proper status codes.
2. **DB** — Postgres (or SQLite in dev) **through your own Mini ORM** from month 8. Schema migrations.
3. **Tasks** — your Mini Task Queue: e.g., click-count aggregation, link expiry notifications, cleanup jobs.
4. **Rate limiting** — your month-5 library on `POST /links` (per-user, per-IP), and on the public redirect.
5. **Quality** — your mini-linter in CI, `pytest` suite, `mypy`-clean, ruff-clean.
6. **Ops** — Docker + docker-compose (api, worker, db), health endpoints, structured logs, metrics counter, GitHub Actions CI.

## Core features
- `POST /links {url, alias?, expires_at?}` → short code (base62, collision-safe).
- `GET /{code}` → 302 redirect; counts clicks asynchronously (task queue!).
- `GET /links/{code}/stats` → clicks, last_clicked, referrer breakdown (aggregated by worker).
- `DELETE /links/{code}` with ownership (auth as in month 7).
- Expiry: `expires_at` enforced at redirect time and by a scheduled cleanup task.

## Weekly mapping
- Days 301–310: **Design & repo** — 2-page design doc (schema, API contract, queue jobs, error matrix), repo scaffold, CI green on hello-world.
- Days 311–320: DB via Mini ORM + migrations + API core (create/redirect) with tests.
- Days 321–330: Task queue wiring (click aggregation), rate limiting, auth.
- Days 331–350: Hardening — fault injection, load test (≥200 RPS on redirect with 4 workers), observability (health, /metrics), Docker Compose, README + deploy doc. **Feature-freeze at day 350.**
- Days 351–365: Final review week — code-review rubric, fixes, portfolio writeup, demo video, `git tag v1.0`.

## Acceptance criteria (hard)
- [ ] `docker compose up` brings api+worker+db; smoke script passes end-to-end.
- [ ] Every one of the 5 core features has an integration test using real components (not mocks for queue/db).
- [ ] Click counts are eventually correct under a 2,000-click burst (queue drained; assert final counts).
- [ ] Rate limiter rejects 11th request/second from same IP on `POST /links`.
- [ ] Redirect is fast (< 50ms p95 local) and DB-indexed on code.
- [ ] Linter, type checker, and pytest are green **in CI** (proof: CI badge or workflow file).
- [ ] Health endpoint reports db+queue status; a killed worker doesn't lose tasks (durability).
- [ ] 3-page design doc committed; README explains architecture with a diagram.

## Stretch (`🧪`)
- Custom domain aliases · QR code generation · CSV export of stats · multi-worker scaling with Docker Compose `replicas` · A/B two backend variants · profile and optimize the hot path with `cProfile`.

## Final milestone
On day 365, run `checkpoints/milestone-06.md` — this project **is** your portfolio centerpiece. Add it to your résumé with the 2 metrics that matter: tests passing in CI, and the load-test number you measured.