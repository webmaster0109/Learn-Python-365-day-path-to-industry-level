# Milestone 3 — "A Working Distributed Task Queue"

**When: end of month 6 (program day 180)** · Pre-condition: rate limiter done, concurrency fundamentals internalized.

## Exit criteria
- [ ] `miniq worker --concurrency 4` runs the in-memory suite: 100 tasks, correct total, no dupes.
- [ ] Retries with exponential backoff proven; dead-lettering proven; priority respected.
- [ ] File broker survives a worker restart without losing pending tasks.
- [ ] Graceful shutdown on SIGINT drains in-flight tasks.
- [ ] `pytest` green (~10+ tests incl. concurrency races); ruff clean; typed.
- [ ] **you can explain** — on paper, in 10 lines or less — the lifecycle of one task from `send()` to acked work.

## Timed task (90 minutes)
Build a **mini job scheduler**: producers schedule jobs at absolute times; a single-threaded worker sleeps-until due and runs them. Requirements: `schedule(func_handle, at)` where queued-at time can be in the past (run immediately); a `status` listing pending/running/done; **no busy-waiting** (use a `heapq` priority queue + sleep-until-next, not a 100ms poll loop for nothing); 3 tests (edge: two jobs same microsecond; job due in the past; status transitions).

## Self-assessment rubric
| Skill | 1 | 3 | 5 | Score |
|---|---|---|---|---|
| Concurrency model | threading everywhere "because" | choice justified (GIL, I/O vs CPU) | abstraction allowing threads *and* processes + async |
| Sync correctness | races in practice | locks around shared state | immutable data + actor-style design; race-test exists |
| Async (asyncio) | watched a talk | could write aiohttp fetch + gather | can rewrite the worker loop async without docs |
| Reliability | retries "somehow" | retry+backoff+jitter+dead-letter | idempotency + at-least-once semantics documented |
| Performance | fine for demos | aware of GIL/IO-bound tradeoffs | measured; pool choice justified by benchmark |

## What to do if you scored low
- <3 on **locks/races**: rebuild the thread-safety test 5 times adding/removing the lock each time until you *feel* the difference.
- <3 on **asyncio**: do the "drag a file's bytes out of a socket" primitive with aiohttp vs requests, measure both.
- <3 on **reliability strata**: implement exactly-once *for your idempotent tasks* (dedupe by task-id in DB) and document the tradeoff.

## Retrospective
What did building this change about how you read libraries you use in real life? Which concurrency tool shocked you most (locks, asyncio, processes)?