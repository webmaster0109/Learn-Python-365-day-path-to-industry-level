# Month 6 — Concurrency & the Task Queue (Days 151–180)

> Theme: **Understand the machine.** Sockets, threads, processes, asyncio — then bind it all together by building the skeleton of Celery: a real, working task queue.

**Program days:** 151–180 · **Project:** 🧵 Mini Task Queue · **Checkpoint:** `checkpoints/milestone-03.md` (day 180)

## 🎯 Goals
- See networking from the wire up: sockets, TCP handshake, HTTP request/response anatomy.
- Threads vs processes vs asyncio — *chosen* per workload, with the GIL reasoning to back it up.
- Locks, races, deadlocks and the producer/consumer pattern made instinctive.
- A working task queue: broker, worker, retries with backoff, dead-letter, priority, graceful shutdown.
- Milestone 3: the "10-lines-or-less" task lifecycle and a 90-minute timed job-scheduler build.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 151–156 | Networking under the hood |
| 2 | 157–162 | Threads & the GIL |
| 3 | 163–168 | Processes & serialization |
| 4 | 169–174 | asyncio deep dive |
| 5 | 175–180 | Mini Task Queue build + **Milestone 3** |

## 📦 Project — 🧵 Mini Task Queue
`projects/05-task-queue/spec.md` — "a little Celery". Weeks 1–3 give you the raw materials (sockets → threads → processes → async); week 4 you read the spec and start the broker; week 5 ships it. The spec's test skeleton is the contract: `@task` registry, `MiniQ(broker=...)`, `_drain_once()`, retry/backoff, dead-letter, priority, file-broker durability. Acceptance criteria run the full ladder — exactly-once counts, SIGINT drain, file broker surviving restarts — and day 180 is **Milestone 3** (`checkpoints/milestone-03.md`): a 90-minute timed job scheduler, exit-criteria checklist, and the self-assessment rubric.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`. Before this month starts, watch Beazley & Jones' "Python Concurrency" overview (resources.md) — it sets the map.

---

## Week 1 — Networking under the hood (Days 151–156)

### Day 151 — HTTP request/response anatomy + curl
- 🔎 Learn: request line, headers, body; status codes; `curl -v` output decoded; docs: https://curl.se/docs/manpage.html
- ✍️ Code: 1) `curl -v https://httpbin.org/get` — identify every line of the request and response. 2) `curl -X POST -d '{"x":1}' -H "Content-Type: application/json"`. 3) `curl -i` and `curl -s -o /dev/null -w '%{http_code}'` tricks.
- 🛠 Build: start the `miniq/` repo; `uv init`, pyproject from your month-4 template; first commit.
- 🔁 Review: what exactly is in a request *head* vs *body*, and where does the path live?
- 🧪 Extra: `curl -v` on a redirect and on a 404 — compare the full dialogue.

### Day 152 — `urllib`/`http.client`, sockets & the TCP handshake
- 🔎 Learn: TCP three-way handshake (SYN/SYN-ACK/ACK); ports; what a socket actually is; docs: https://docs.python.org/3/library/socket.html and https://docs.python.org/3/library/http.client.html
- ✍️ Code: 1) `urllib.request.urlopen` + read a page. 2) raw socket: `socket.create_connection(("httpbin.org", 80))` and send a GET by hand. 3) print `socket.getaddrinfo("python.org", 443)` — see IP + port + family.
- 🛠 Build: `scratch/` folder; commit all socket experiments there.
- 🔁 Review: draw the handshake timeline; what does "stateful connection" mean for HTTP/1.1?
- 🧪 Extra: `netstat`/`ss` while you hold a socket open — spot the LISTEN and ESTABLISHED entries.

### Day 153 — Echo socket server from scratch
- 🔎 Learn: `bind/listen/accept/recv/send/close`, the accept loop, why `socket.SOCK_STREAM`; blocking recv semantics.
- ✍️ Code: 1) echo server: accept → recv → send back → close. 2) client that connects and round-trips "hello". 3) handle multiple clients sequentially; observe the blocking.
- 🛠 Build: note in `DESIGN.md`: "a broker is a server; a worker is a client" — the analogy to keep for week 5.
- 🔁 Review: why does the second client stall while the first is connected — and what does that teach about workers?
- 🧪 Extra: timeouts (`settimeout`) + `ConnectionResetError` handling so the server never dies on a rude client.

### Day 154 — HTTP client/server with `http.client`
- 🔎 Learn: `http.client` request/response objects, reading `status`, headers, body; a minimal hand-rolled HTTP server on a raw socket.
- ✍️ Code: 1) GET + POST with `http.client.HTTPConnection`. 2) parse a response: status, `getheaders()`, body bytes. 3) mini HTTP server on a socket that answers `200 OK` with a fixed body.
- 🛠 Build: `scratch/net_notes.md`: HTTP semantics in your own words — the task queue's `status` CLI will reuse this reading.
- 🔁 Review: how do you know where the headers end and the body begins (what two separators)?
- 🧪 Extra: handle a `Content-Length` body in your mini server and echo it back as JSON.

### Day 155 — DNS, IP, ports & TLS concepts
- 🔎 Learn: A records, resolvers, `dig`/`getaddrinfo`; IPv4/IPv6; ephemeral vs well-known ports; what TLS wraps (the handshake + encryption); docs: https://docs.python.org/3/library/ssl.html
- ✍️ Code: 1) `getaddrinfo` for 3 hosts — compare IPs. 2) `ssl.create_default_context().wrap_socket` on your day-152 raw socket. 3) verify a certificate chain with `certifi`/openssl CLI.
- 🛠 Build: DESIGN.md section "no networking in miniq v1" — the queue works in-process and over files; note where sockets *would* plug in.
- 🔁 Review: which DNS record type maps a name to an IPv4 address, and who does your machine ask first?
- 🧪 Extra: resolve a domain with Python's `dns` library? no — with plain `socket.getaddrinfo` and explain each returned tuple.

### Day 156 — Week 1 micro-check
- 🔎 Learn: skim your scratch net notes and socket code.
- ✍️ Code: quiz (8): HTTP anatomy, handshake, sockets, ports, TLS.
- 🛠 Build: `miniq/` repo green baseline: empty package imports, pytest runs, ruff clean.
- 🔁 Review: grade; <6 correct → redo days 151–153; re-run the echo server until the accept loop is reflexive.
- 🧪 Extra: write a tiny HTTP *client* from a raw socket (no http.client) — status line + headers + body.

---

## Week 2 — Threads & the GIL (Days 157–162)

### Day 157 — Threads: start/join/daemon + why the GIL exists
- 🔎 Learn: `threading.Thread`, `start`/`join`, daemon threads, and the GIL: one thread runs bytecode at a time, which makes CPython memory-safe cheaply; docs: https://docs.python.org/3/library/threading.html
- ✍️ Code: 1) spawn 5 threads printing with `threading.current_thread().name`. 2) join and collect results into a list (observe ordering). 3) daemon thread that outlives `main` — see it killed at exit.
- 🛠 Build: DESIGN.md: "threads for I/O-bound workers; the GIL caps CPU-bound speedup".
- 🔁 Review: if the GIL allows only one Python thread at a time, what *does* threading still buy us?
- 🧪 Extra: `sys.setswitchinterval(0.0001)` + two counters — observe how interleaving changes.

### Day 158 — Lock/RLock, race conditions & deadlock
- 🔎 Learn: race conditions (read-modify-write interleaving), `Lock`, `with lock:` blocks, `RLock` re-entry, and deadlock patterns (two locks, wrong order).
- ✍️ Code: 1) broken counter: 10 threads × 10⁵ `n += 1` — show it's not 10⁶. 2) fix with a lock — it is. 3) construct a two-lock deadlock, then fix by consistent ordering.
- 🛠 Build: DESIGN.md: "broker state guarded by one lock — never two, or deadlock". Write the rule down.
- 🔁 Review: trace one interleaving where `n += 1` loses an increment — why is it 3 steps, not 1?
- 🧪 Extra: `threading.local()` — per-thread state, and why the limiter (month 5) never used it.

### Day 159 — `queue.Queue` producer/consumer
- 🔎 Learn: the producer/consumer pattern; `queue.Queue` (thread-safe), `put`/`get`, `task_done`/`join`, `block=`/`timeout=`; docs: https://docs.python.org/3/library/queue.html
- ✍️ Code: 1) 2 producers × 3 consumers with one Queue — verify totals. 2) poison-pill shutdown (send a sentinel `None`). 3) `q.join()` vs busy-wait on `q.empty()` — why one is wrong.
- 🛠 Build: this *is* the miniq pattern — sketch `Broker.enqueue/dequeue/ack` around a `queue.Queue` in DESIGN.md.
- 🔁 Review: name the two things a Queue gives you that a shared list + lock does not (blocking + coordination).
- 🧪 Extra: bounded Queue with `maxsize=2` — watch producers block; note backpressure.

### Day 160 — `ThreadPoolExecutor` + `concurrent.futures`
- 🔎 Learn: `concurrent.futures.ThreadPoolExecutor`, `submit`, `map`, `as_completed`, futures `.result()`; docs: https://docs.python.org/3/library/concurrent.futures.html
- ✍️ Code: 1) submit 20 sleeps, collect results in completion order. 2) `executor.map` vs list comprehension — timing. 3) a worker function with exceptions — `future.result()` raising it to you.
- 🛠 Build: prototype `miniq/worker.py` with a ThreadPoolExecutor that "executes" dummy tasks; measure throughput.
- 🔁 Review: `submit` vs `map`: when does each fit, and what does `as_completed` change?
- 🧪 Extra: `executor.shutdown(wait=False, cancel_futures=True)` — what gets cancelled, what doesn't.

### Day 161 — I/O-bound measurement: threads beat serial
- 🔎 Learn: why network/sleep waits are the case threads win: the GIL is released during blocking I/O.
- ✍️ Code: 1) fetch 20 URLs serially vs ThreadPoolExecutor(8) — time both, record the ratio. 2) same with `time.sleep(0.1)` × 50. 3) the same workload CPU-bound (sum 10⁷) — watch threads *lose*.
- 🛠 Build: `benchmarks/thread_vs_serial.py` committed with results table — week 6's decision data.
- 🔁 Review: what does the GIL release during — and what does that say about your worker's real work?
- 🧪 Extra: measure GIL contention: two threads on pure Python math vs a C-extended op (e.g., `sum()`).

### Day 162 — Week 2 micro-check
- 🔎 Learn: skim your scratch threading code; re-read the `queue` docs.
- ✍️ Code: quiz (8): threads, GIL, locks, deadlock, producer/consumer, futures.
- 🛠 Build: prototype worker poll-loop skeleton committed; ruff clean.
- 🔁 Review: grade; <6 correct → redo days 158–159; rebuild the broken counter 5× until the race is visible in your head.
- 🧪 Extra: write a race test that *reliably* fails on the un-locked broker (spam many consumers) — you'll need this in week 5.

---

## Week 3 — Processes & serialization (Days 163–168)

### Day 163 — `multiprocessing`: Process/Pool & the GIL bypass
- 🔎 Learn: processes vs threads (own memory, own GIL), `Process`, `Pool`, `if __name__ == "__main__"` guard, fork/spawn; docs: https://docs.python.org/3/library/multiprocessing.html
- ✍️ Code: 1) 4 Processes increment their own counters — no lock needed. 2) `Pool.map` on a CPU-bound fn: 1 vs 4 procs, time it. 3) shared `multiprocessing.Value` with and without a lock.
- 🛠 Build: DESIGN.md: "process pool for CPU-bound tasks; thread pool for I/O — miniq supports both".
- 🔁 Review: what memory does a child process *not* share, and what does that break vs threads?
- 🧪 Extra: `fork` vs `spawn` on your OS — `multiprocessing.get_start_method()` and when it matters.

### Day 164 — IPC: Queue, shared memory & Manager
- 🔎 Learn: inter-process communication: `multiprocessing.Queue`, `Value`/`Array`, `Manager` (proxy objects); what must be picklable.
- ✍️ Code: 1) parent→child via `mp.Queue`. 2) `mp.Pool` with worker returning a dict (see it pickled across). 3) `Manager().list()` shared across processes — then kill the manager and observe.
- 🛠 Build: prototype `FileBroker` reading/writing a JSON file from 2 processes — find the race (this motivates locking/atomic-write in week 5).
- 🔁 Review: what exactly travels over an IPC boundary — and what does "must be picklable" forbid?
- 🧪 Extra: `Array('i', ...)` with and without a lock; count lost updates.

### Day 165 — Serialization: JSON vs pickle vs msgpack
- 🔎 Learn: JSON (text, portable), pickle (binary, Python-only, unsafe to unpack untrusted data), msgpack (binary, compact, typed); and the concept of protocol buffers (schema + generated code); docs: https://docs.python.org/3/library/pickle.html and https://docs.python.org/3/library/json.html
- ✍️ Code: 1) serialize the same dict (incl. `datetime`) in all three — compare bytes + speed. 2) a custom `JSONEncoder` for `datetime`. 3) show pickle can round-trip a lambda (and why that's a security warning).
- 🛠 Build: DESIGN.md: "miniq payloads are JSON with a CustomEncoder — file broker must be process-safe".
- 🔁 Review: why does a *broker file* rule out pickle for cross-version safety — and what's the security rule?
- 🧪 Extra: `msgpack` round-trip of a nested structure; note where msgs are smaller than JSON.

### Day 166 — `ProcessPoolExecutor` + CPU-bound benchmark
- 🔎 Learn: `ProcessPoolExecutor`, chunking in `map` (`chunksize`), when the pickling overhead eats the gains; docs: https://docs.python.org/3/library/concurrent.futures.html
- ✍️ Code: 1) CPU-bound task (e.g., sum of primes) at 1/2/4/8 processes — record speedups. 2) same task via threads — show the GIL wall. 3) tiny tasks with big payloads — show where processes *lose*.
- 🛠 Build: `benchmarks/thread_vs_process.py` — the table that will justify miniq's `--concurrency` default.
- 🔁 Review: at what payload/task-size ratio does the process pool stop being worth it — and how would you measure it?
- 🧪 Extra: `chunksize` sweep on 10⁶ tiny tasks; plot the knee.

### Day 167 — The concurrency decision matrix
- 🔎 Learn: threads (I/O-bound, shared memory) vs processes (CPU-bound, isolation) vs asyncio (I/O-bound, single-thread, many connections) — the decision rules.
- ✍️ Code: build your decision matrix as a markdown table with a decision tree: workload → tool. Add your measured numbers as evidence in each row.
- 🛠 Build: DESIGN.md: apply the matrix to miniq: which pool for task `send_email` vs `render_pdf`? Justify.
- 🔁 Review: given "a worker that mostly sleeps waiting on HTTP", pick a model and defend it against the other two.
- 🧪 Extra: read the last 20 minutes of the Beazley & Jones "Python Concurrency" talk — notes into the matrix.

### Day 168 — Week 3 micro-check
- 🔎 Learn: skim your IPC and serialization scratch code.
- ✍️ Code: quiz (8): processes, IPC, picklability, serialization formats, pool choice.
- 🛠 Build: both prototype pools committed + benchmark tables in `benchmarks/results.md`.
- 🔁 Review: grade; <6 correct → redo days 163–166; re-run the process benchmark until the curve is instinct.
- 🧪 Extra: stress your FileBroker: 10 producers × 10 writes to one JSON file — count corrupted/overwritten writes.

---

## Week 4 — asyncio deep dive (Days 169–174)

### Day 169 — Event loop, coroutines & `await`
- 🔎 Learn: coroutines (`async def`), `await`, the event loop, cooperative scheduling — no parallelism, but no blocking either; *Python Concurrency with asyncio* ch. 1–2.
- ✍️ Code: 1) `async def hello()` + `asyncio.run()`. 2) two coroutines `await asyncio.sleep(1)` — total time ~1s, not 2s. 3) `asyncio.run` vs manual loop (`get_event_loop`) — see the difference.
- 🛠 Build: DESIGN.md: "asyncio worker (stretch): same broker API, one loop".
- 🔁 Review: what exactly happens at the `await` point — where does control go for that second?
- 🧪 Extra: draw the event loop timeline for two coroutines with different sleep lengths.

### Day 170 — Tasks, `gather` & `asyncio.sleep`
- 🔎 Learn: `create_task` (scheduled, not run), `asyncio.gather`, `return_exceptions`, `shield`; the `asyncio` docs: https://docs.python.org/3/library/asyncio.html
- ✍️ Code: 1) 10 `create_task` sleeps in 1.1s. 2) `gather` 20 fetches of `httpbin.org/delay/1`. 3) one task raising inside `gather` — with and without `return_exceptions`.
- 🛠 Build: benchmark: 20 sleeps with gather vs threads vs serial — add to results.md.
- 🔁 Review: `create_task` vs `await coro()`: what does scheduling *not* run do?
- 🧪 Extra: `asyncio.timeout(2)` (3.11+) around a slow coroutine.

### Day 171 — `asyncio.Queue` + async producer/consumer
- 🔎 Learn: `asyncio.Queue`, `put`/`get` are coroutines (they await), `maxsize`, no thread-safety needed (one loop); docs: https://docs.python.org/3/library/asyncio-queue.html
- ✍️ Code: 1) async producer/consumer with 1 queue, 3 consumers. 2) cancellation: stop consumers with a sentinel. 3) `get_nowait` when you can't afford to wait.
- 🛠 Build: this is your future `AsyncBroker` — sketch it beside the threaded design in DESIGN.md.
- 🔁 Review: what makes an asyncio.Queue safe without locks that a threads Queue needs one for?
- 🧪 Extra: backpressure with `maxsize=1` — watch the producer slow to the consumer's pace.

### Day 172 — `aiohttp` concurrent requests + `Semaphore`
- 🔎 Learn: `aiohttp` client (or httpx async), `ClientSession` reuse, and `asyncio.Semaphore` to cap concurrency; docs: https://docs.aiohttp.org/
- ✍️ Code: 1) 50 concurrent GETs with `gather` — time it. 2) add `Semaphore(5)` — time it again, watch the cap. 3) reuse one `ClientSession` (never one per request).
- 🛠 Build: run your thread-vs-async benchmark: same 50 fetches, serial vs threads(8) vs asyncio — publish the 3-column table.
- 🔁 Review: what does the semaphore cap — and why does unbounded `gather` on 10⁴ URLs hurt *you* more than the server?
- 🧪 Extra: timeouts + retry once on 429/5xx in the async fetcher.

### Day 173 — Mixing sync/async + `pytest-asyncio`
- 🔎 Learn: `loop.run_in_executor` (blocking calls in a thread off the loop), `asyncio.to_thread`, and testing async with `pytest-asyncio`; docs: https://docs.pytest.org/en/stable/how-to/async.html
- ✍️ Code: 1) call a blocking `time.sleep` inside async code via `run_in_executor` — the loop stays responsive. 2) `asyncio.to_thread` for the same. 3) an `@pytest.mark.asyncio` test with an async fixture.
- 🛠 Build: write 3 async tests for a tiny async function; wire `pytest-asyncio` into pyproject dev deps.
- 🔁 Review: why must a blocking call never run directly on the loop — and what does `to_thread` do instead?
- 🧪 Extra: `anyio` as an alternative — check why pytest-asyncio vs anyio matters for pluggability.

### Day 174 — Week 4 micro-check
- 🔎 Learn: skim your async scratch code; reread the asyncio chapter notes.
- ✍️ Code: quiz (8): coroutines, loop, gather, semaphore, mixing sync/async.
- 🛠 Build: benchmark tables complete (serial/thread/async); DESIGN.md covers threaded and async broker sketches.
- 🔁 Review: grade; <6 correct → redo days 169–172; rewrite the 20-sleeps gather from memory.
- 🧪 Extra: port your day-153 echo server to asyncio and handle 3 clients "simultaneously".

---

## Week 5 — Mini Task Queue build + Milestone 3 (Days 175–180)

### Day 175 — Progress check & project kickoff
- 🔎 Learn: fix every wrong quiz answer from weeks 1–4; then read `projects/05-task-queue/spec.md` end-to-end — the test skeleton is the contract.
- ✍️ Code: package scaffold: `miniq/__init__.py`, `MiniQ`, `task` decorator stubs matching the spec's import surface.
- 🛠 Build: port the spec's `tests/test_miniq.py` skeleton; watch the import errors, make them import.
- 🔁 Review: restate the acceptance criteria in your own words — which two scare you most?
- 🧪 Extra: DESIGN.md: draw the full lifecycle `send() → broker → worker → done/dead` with the 4 state names.

### Day 176 — Broker: in-memory deque + file-persisted backend
- 🔎 Learn: broker abstraction (`enqueue/dequeue/ack`) with two backends; `collections.deque` for the memory backend; atomic file writes (write temp + `os.replace`) for the file backend.
- ✍️ Code: 1) `MemoryBroker` with `deque` + lock (enqueue/dequeue/ack + `pending` count). 2) `FileBroker`: load/save JSON, atomic replace, no partial writes. 3) tests for both via `_drain_once()`.
- 🛠 Build: spec's broker tests green: `pending` counts, memory drain empties the queue.
- 🔁 Review: why is `os.replace` the atomic primitive — and what breaks if the file is half-written at crash?
- 🧪 Extra: `FileBroker` concurrency: 2 writers racing — design a lock or single-writer rule and test it.

### Day 177 — Worker loop + `@task` registry + `send`/`send_at`
- 🔎 Learn: registry (name → function), the poll loop, `run_for(duration)` / `_drain_once()` test hooks, and delayed tasks via `apply_async(delay=)` (priority-heap or sorted timestamps).
- ✍️ Code: 1) `@task` decorator registering into a global registry (and callable directly — both must work). 2) `send(task, *args, priority=0)` and `send_at(task, when, ...)`. 3) the poll loop: take next, run, ack; honor `run_for` deadline.
- 🛠 Build: spec's direct-call + enqueue tests green (`test_enqueue_runs_in_worker`, `test_task_calls_directly`).
- 🔁 Review: why must `@task`-wrapped functions stay callable *directly* — what does that guarantee about the wrapper?
- 🧪 Extra: `send_at` with a past timestamp must run immediately (spec: no busy-wait) — implement and test.

### Day 178 — Retries, exponential backoff, dead-letter & priority
- 🔎 Learn: retry math (`backoff_base ** attempt`), `max_retries`, `TaskError` vs unexpected errors, dead-letter as a separate queue, and priority ordering (higher first, unless scheduled).
- ✍️ Code: 1) retry-on-failure with backoff and attempt counting. 2) after `max_retries` → move to `deadletter`. 3) priority: heap-ordered dequeue in the broker; scheduled tasks skip priority.
- 🛠 Build: spec's retry, dead-letter and priority tests green (`test_retry_backoff_counts`, `test_deadletter_after_max_retries`, `test_priority_respected`).
- 🔁 Review: why exponential (not constant) backoff — and what does dead-letter *preserve* for debugging?
- 🧪 Extra: jitter (`random.uniform(0, backoff)`) and why thundering-herd retries are worse than honest failures.

### Day 179 — Concurrency, graceful shutdown & `miniq status` CLI
- 🔎 Learn: run workers in a thread pool then a process pool; SIGINT handling (`KeyboardInterrupt`, drain in-flight then stop); the `status` CLI: pending/in-flight/done counts; logging to `miniq.log`.
- ✍️ Code: 1) `worker --concurrency 4` with a ThreadPoolExecutor; then a `ProcessPoolExecutor` variant. 2) graceful shutdown: catch SIGINT → stop taking → drain → exit 0. 3) `miniq status` reading counts; per-task timings into `miniq.log`.
- 🛠 Build: run the spec's concurrency scenario (100 tasks, correct total, no duplicates) on both pools; record numbers.
- 🔁 Review: which pool would you ship by default for `send_email` — and what does your own benchmark table say?
- 🧪 Extra: run `checkpoints/code-review-rubric.md` on the repo; fix the top-3 findings tonight.

### Day 180 — **MILESTONE 3** (full-day checkpoint)
- 🔎 Learn: open `checkpoints/milestone-03.md` and follow it top to bottom: exit criteria, then the 90-minute timed task.
- ✍️ Code: timed task (90 min): the mini job scheduler — `schedule(func_handle, at)` with past timestamps running immediately, `heapq`-based `sleep-until-next` (no busy-wait), a `status` of pending/running/done, 3 edge tests.
- 🛠 Build: verify each exit criterion: 100-task concurrency run, backoff + dead-letter proof, file broker restart, SIGINT drain, `pytest` green + `ruff` clean + typed.
- 🔁 Review: the paper task — the lifecycle of one task from `send()` to acked work, in ≤10 lines. Score the rubric rows; write the retrospective.
- 🧪 Extra: record a 3-minute screencast: run the worker, kill it mid-task, restart, show the drain and the recovered file.

## ✅ Month 6 checkpoint
- [ ] `miniq` in-memory broker: `@task` registry, `send`/`send_at`, retry+backoff, dead-letter, priority — all spec tests green.
- [ ] File broker survives a worker restart; writes are atomic (no half-written files).
- [ ] `miniq worker --concurrency 4` (threads and processes) runs 100 tasks with exactly-once results; SIGINT drains cleanly.
- [ ] `miniq status` CLI + per-task logging to `miniq.log`; `checkpoints/code-review-rubric.md` findings fixed.
- [ ] **Milestone 3** completed: timed job scheduler built, exit criteria checked, 10-line lifecycle written, rubric scored, retrospective committed.
- [ ] Decision matrix + benchmark tables (serial/thread/process/async) in the repo; quizzes graded with wrong answers fixed.

## 📚 This month's resources
- *Python Concurrency with asyncio* (Fowler) — ch. 1–2 (month's spine) + Beazley & Jones "Python Concurrency" talk (resources.md).
- Python docs: `socket` https://docs.python.org/3/library/socket.html · `http.client` https://docs.python.org/3/library/http.client.html · `ssl` https://docs.python.org/3/library/ssl.html · `threading` https://docs.python.org/3/library/threading.html · `queue` https://docs.python.org/3/library/queue.html · `concurrent.futures` https://docs.python.org/3/library/concurrent.futures.html · `multiprocessing` https://docs.python.org/3/library/multiprocessing.html · `pickle` https://docs.python.org/3/library/pickle.html · `asyncio` https://docs.python.org/3/library/asyncio.html · `asyncio-queue` https://docs.python.org/3/library/asyncio-queue.html
- aiohttp: https://docs.aiohttp.org/ · curl manual: https://curl.se/docs/manpage.html · pytest async: https://docs.pytest.org/en/stable/how-to/async.html
- Celery (what you're rebuilding, reference only): https://docs.celeryq.dev/ · msgpack: https://msgpack.org/
- Project spec (the contract): `projects/05-task-queue/spec.md` · Milestone: `checkpoints/milestone-03.md` · Review: `checkpoints/code-review-rubric.md`
