# Phase 2 — Professional Systems (Months 4–6 · Days 091–180)

> Goal: do Python the way professionals do — tooling, testing rigor, algorithm thinking, and real concurrent systems.

| Month | Days | Focus | Build |
|---|---|---|---|
| **4** | 091–120 | git/GitHub, venvs & uv, packaging, pytest mastery, typing, ruff, CI | 📦 "textutils" packaged lib + CI |
| **5** | 121–150 | Big-O, algorithms, LRU/token-bucket thinking, building reusable libs | 🚦 Rate Limiter library (from scratch) |
| **6** | 151–180 | Networking/HTTP, threads, GIL, multiprocessing, asyncio, message brokers | 🧵 Mini Task Queue (Celery-style) |

### By the end of Phase 2 you can
- Set up a project the professional way (pyproject, deps, typing, linting, CI).
- Run a full pytest suite with fixtures, parametrize, and mocks.
- Explain Big-O, design a thread-safe algorithm, and justify a concurrency choice (threads vs processes vs async) for a given workload.
- Build an async worker that pulls tasks, retries on failure, and backoff properly.

### Milestones
- `checkpoints/milestone-03.md` (end of month 6) — "A working distributed task queue."

### Project specs
- `projects/04-rate-limiter/spec.md` (month 5) — a library, not a script.
- `projects/05-task-queue/spec.md` (month 6) — your own mini-Celery.

### Phase-2 resources
Books: *Grokking Algorithms*, *Python Concurrency with asyncio*, *Expert Python Programming*. Docs: git-scm, pytest, uv, ruff. See `roadmap/resources.md`.

---

## Month 4 — Professional Foundations (Days 091–120)
Themes: 1) git & GitHub collaboration, 2) environments & packaging, 3) pytest mastery, 4) typing, linting & CI, 5) review + polish.
**Project**: `textutils` — a small, well-tested, CI-built utility library.
Full daily plan: `months/month-04-professional-foundations.md`.

## Month 5 — Algorithms & Reusable Libraries (Days 121–150)
Themes: 1) Big-O & evaluation, 2) arrays/sort/search/hash, 3) caching, sliding window & token bucket, 4) library design & packaging, 5) review + Milestone 3 project work.
**Project**: Rate Limiter library from scratch — fixed window, sliding log, token bucket, thread-safe.
Full daily plan: `months/month-05-algorithms-and-rate-limiting.md`.

## Month 6 — Concurrency & the Task Queue (Days 151–180)
Themes: 1) HTTP & sockets under the hood, 2) threads & the GIL, 3) multiprocessing & serialization, 4) asyncio deep dive, 5) broker abstraction & Milestone 3.
**Project**: Mini Task Queue — worker CLI, retries, backoff, priority, schedule.
Full daily plan: `months/month-06-concurrency-and-task-queue.md`.