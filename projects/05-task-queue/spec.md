# Project 5 — 🧵 Mini Task Queue (a little Celery)

**Month 6 · days 151–180 · level: advanced · async workers, brokers, retries**

Goal: build the **skeleton of Celery** — you will finally understand what a task queue *is*.

## Learning goals
- Producer/consumer pattern across threads/processes.
- **Broker abstraction**: a `Queue` backend (with two implementations: in-memory `collections.deque` + file-persistence) supporting `enqueue/dequeue/ack`.
- Worker lifecycle: register tasks by name, poll, execute, handle `SystemExit`, graceful shutdown.
- Reliability: **retries with exponential backoff**, dead-letter handling, `max_retries`.
- Task scheduling: `apply_async(delay=…)` ⊃ `enqueue_at` timestamps.
- Serialization of any args via JSON (with a `CustomEncoder` for datetimes); process-safe files.

## Spec — the surface
```python
# tasks.py
from miniq import task

@task
def send_email(addrs, subject):
    ...

from miniq import MiniQ
q = MiniQ(broker="memory")       # or broker="file://db/tasks.json"
q.send(send_email, ["a@b.c"], "hi")                      # fire-and-forget
q.send_at(send_email, dt.now() + 10s, "a@b.c")           # delayed
```

CLI: `miniq worker --broker memory --concurrency 4` runs N worker processes; `miniq status` shows pending/in-flight/done counts.
- Tasks that `raise TaskError` are retried: 1s, 2s, 4s, … up to `max_retries`, then moved to a `deadletter` queue.
- `--concurrency 4`: a work pool configurable both as threads and as *processes* (audit data race: process pool safer for CPU work; you decide and justify).

## Weekly mapping (from `months/month-06`)
- Days 151–162: in-memory broker + single worker loop; `@task` registry.
- Days 163–170: retries/backoff + dead-letter; scheduled tasks.
- Days 171–177: concurrency (thread pool then process pool), graceful shutdown, `status`.
- Days 178–180: file broker durability, tests, code-review rubric, then Milestone 3.

## Acceptance criteria
- [ ] `@task` callable can be invoked directly *or* enqueued — both same result.
- [ ] `send_at` runs ≈15s later in a test using a short delay and an event.
- [ ] A permanently-failing task lands in the dead-letter after `max_retries` with the right count.
- [ ] `worker --concurrency 4` completes 100 tasks with correct total and no duplicates (assert exactly-once per idempotent task).
- [ ] Graceful shutdown: SIGINT drains in-flight, stops cleanly, no half-written files.
- [ ] File broker survives a worker restart (pick up pending tasks).
- [ ] Batch test proves ordering/priority: `priority` field respected (higher first) unless scheduled.
- [ ] Diagnostic logging to `miniq.log` with per-task timings.

## Stretch (`🧪`)
- `asyncio` worker (same backend API) · priority via heap in the broker · fan-out group/chain primitives · `redis` adapter · result-store with status/pickled return values.

## Reference test skeleton (`tests/test_miniq.py`)
```python
import time
from miniq import MiniQ, task

@task
def add(a, b): return a + b

def test_task_calls_directly():
    assert add(2, 3) == 5

def test_enqueue_runs_in_worker(tmp_path):
    q = MiniQ(broker="memory")
    q.register(add)
    results = []
    def helper(a, b): results.append(a + b); return a + b
    job = lambda: add(1, 2)  # swap implementation to thread pool & return check
    # run a single worker in-process via q._drain_once() (no daemon needed in tests)
    q.send(add, 1, 2)
    q._drain_once()
    assert results == [3]

def test_retry_backoff_counts(tmp_path):
    attempts = []
    @task(max_retries=2, backoff_base=0.01)
    def flaky():
        attempts.append(1)
        raise RuntimeError("nope")
    q = MiniQ(broker="memory")
    q.register(flaky)
    q.send(flaky)
    q.run_for(0.2)                       # ~couple of backoff rounds
    assert len(attempts) >= 3            # initial + 2 retries

def test_deadletter_after_max_retries(tmp_path):
    @task(max_retries=1, backoff_base=0.001)
    def always_fails(): raise ValueError("bad")
    q = MiniQ(broker="memory")
    q.register(always_fails)
    q.send(always_fails)
    q.run_for(0.2)
    assert len(q.deadletter) == 1

def test_priority_respected(tmp_path):
    q = MiniQ(broker="memory")
    seen = []
    @task
    def t(x): seen.append(x)
    q.register(t)
    q.send(t, "low", priority=0)
    q.send(t, "high", priority=10)
    q._drain_once()
    assert seen == ["high", "low"]

def test_file_broker_durability(tmp_path):
    path = tmp_path / "tasks.json"
    q1 = MiniQ(broker=f"file://{path}", file_path=str(path))
    q1.register(add)
    q1.send(add, 4, 5)
    assert q1.pending == 1
    q2 = MiniQ(broker=f"file://{path}", file_path=str(path))  # simulating restart
    assert q2.pending == 1
    q2._drain_once()
    assert q2.pending == 0
```
*Adjust names; the behaviors (registry, drain, retries, priority, durability) are the contract.*