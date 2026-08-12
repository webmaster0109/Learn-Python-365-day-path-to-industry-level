# Month 5 — Algorithms & Reusable Libraries (Days 121–150)

> Theme: **Measure, don't guess.** Big-O becomes instinct, you write sorts and searches from scratch, and you ship the production-grade rate limiter that interviews and real services actually use.

**Program days:** 121–150 · **Project:** 🚦 Rate Limiter library · **Checkpoint:** month-end self-check

## 🎯 Goals
- Big-O reasoning that is *fast*: spot O(n²) in a glance and know what to swap in.
- Binary search, three sorts, and hashing from scratch — not "I've seen the code".
- The three rate-limiter algorithms (fixed window, sliding log, token bucket) implemented, tested, and understood at formula level.
- A pip-installable, thread-safe library: injectable clock, `max_keys` pruning, decorator for sync + async.
- Month-4 tooling as the floor: pytest suite green, `ruff` clean, typed signatures, README with benchmarks.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 121–126 | Big-O & measuring |
| 2 | 127–132 | Algorithm core: search, sort, hash |
| 3 | 133–138 | Caching & window algorithms |
| 4 | 139–144 | Rate limiter implementation |
| 5 | 145–150 | Library ship & month checkpoint |

## 📦 Project — 🚦 Rate Limiter library
`projects/04-rate-limiter/spec.md` — a *library*, not a script: `from ratelimit import FixedWindow, SlidingWindowLog, TokenBucket`, no third-party runtime deps. The spec's test skeleton is the contract (injectable `clock=`, keyed `allow(key)`, thread-safety test that must fail on the naive version). Weeks 1–3 feed the algorithms; weeks 4–5 implement, harden, package and ship. Acceptance criteria: all three algorithms, ≤ `max_keys` memory, decorator on sync+async, suite green, `ruff` clean.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`. Never skip the daily `🛠` step for more than 2 days in a row.

---

## Week 1 — Big-O & measuring (Days 121–126)

### Day 121 — Time complexity & Big-O growth classes
- 🔎 Learn: Big-O notation; growth classes O(1), O(log n), O(n), O(n log n), O(n²), O(2^n); *Grokking Algorithms* ch. 1.
- ✍️ Code: 1) order the growth classes fastest→slowest and write one real function per class. 2) `linear_search(xs, t)` and `sum_of_squares(n)` with operation counters. 3) hand-count operations for n=2, 8, 64 and verify the class.
- 🛠 Build: `uv init rate-limiter`; scaffold the package from your month-4 `textutils` template (src layout, pyproject, ruff/mypy config).
- 🔁 Review: name one line of real code that's accidentally O(n²) and the one-line fix that drops it to O(n).
- 🧪 Extra: draw n, n log n, n² on log paper (or Desmos) until the curves are in your head.

### Day 122 — Measuring with `timeit` & profiling
- 🔎 Learn: `timeit` module, `cProfile`, `time.perf_counter`; docs: https://docs.python.org/3/library/timeit.html and https://docs.python.org/3/library/profile.html.
- ✍️ Code: 1) time `list.append` vs `list.insert(0, x)` at 10⁶ items. 2) time `x in list` vs `x in set` at n=10⁶. 3) time your three O(1)/O(n)/O(n²) functions from yesterday and record a table.
- 🛠 Build: `benchmarks/bench.py` in the repo: reusable `time_it(fn, number=...)` helper that prints ms/op.
- 🔁 Review: why does `timeit` run the code repeatedly? what do `number=` and `repeat=` control?
- 🧪 Extra: `cProfile` a recursive fib(30); name the single biggest cost and why.

### Day 123 — Space complexity & collection operation costs
- 🔎 Learn: O(n)/O(n²) *auxiliary* memory; the operation-cost table for list/dict/set: https://wiki.python.org/moin/TimeComplexity.
- ✍️ Code: 1) build an n×n matrix as nested lists vs dict-of-keys; compare `sys.getsizeof` growth. 2) predict-then-measure `list.pop(0)` vs `collections.deque.popleft()`. 3) find the hidden allocation: `s += c` in a loop vs `"".join(...)`.
- 🛠 Build: write `DESIGN-notes.md` section "memory": per-key counters can grow forever → the `max_keys` + `prune()` plan (a hash table of bounded size).
- 🔁 Review: a copy of an n-item list is O(n) *space* — when does an in-place algorithm beat it in practice?
- 🧪 Extra: `tracemalloc` to see the exact peak bytes of the matrix version.

### Day 124 — Asymptotic analysis of your own months 1–4 code
- 🔎 Learn: reread 5 of your own functions from months 1–4 (inventory, parser, quiz scorer); hunt nested loops and hidden O(n) calls (`in` on a list, `.insert(0)`, `.count`, `.remove`).
- ✍️ Code: 1) annotate each chosen function's complexity in a docstring comment. 2) dedupe a 10⁵ list O(n²)→O(n) with a set. 3) rewrite a string-building loop with `join`.
- 🛠 Build: analyze the *planned* token bucket: list which ops must be O(1) (dict read, float math) — none may scan.
- 🔁 Review: name 3 list methods that *look* O(1) but walk the whole list.
- 🧪 Extra: pick your ugliest month-3 function, profile it, and cut its runtime in half.

### Day 125 — Logs, binary-search thinking & divide & conquer intro
- 🔎 Learn: `math.log2`, halving intuition (2²⁰ ≈ 10⁶, 2³⁰ ≈ 10⁹); binary-search mindset; divide-and-conquer pattern: *Grokking Algorithms* ch. 1 + 4.
- ✍️ Code: 1) compute how many halvings to find an item in 10⁹ entries (no loop, just logs). 2) `guess_the_number` game printing lo/hi each step. 3) recursive `find_max(xs)` that splits the list in half.
- 🛠 Build: add to DESIGN-notes.md: "why the limiter is a lookup problem (dict O(1)), never a scan".
- 🔁 Review: binary search needs sorted data — when is a dict a strictly better answer than sorting + searching?
- 🧪 Extra: binary-search the square root of 2 to 1e-9 using floats.

### Day 126 — Week 1 micro-check
- 🔎 Learn: skim *Grokking Algorithms* ch. 1–2.
- ✍️ Code: quiz (8): growth classes, timeit, space cost, hidden O(n) spots.
- 🛠 Build: repo baseline: `uv run pytest` collects zero-but-running suite; `uv run ruff check` clean; commit.
- 🔁 Review: grade; <6 correct → redo days 121–123, re-time everything until the numbers are instinct.
- 🧪 Extra: write `notes/complexity-cheatsheet.md` — tape it next to your monitor.

---

## Week 2 — Algorithm core: search, sort, hash (Days 127–132)

### Day 127 — Binary search: iterative + recursive
- 🔎 Learn: two-pointer halving, the invariant `lo <= mid < hi`, off-by-one pitfalls; *then* read the `bisect` docs: https://docs.python.org/3/library/bisect.html.
- ✍️ Code: 1) iterative `binary_search(xs, target) -> int` (index or -1). 2) recursive version. 3) compare your index with `bisect.bisect_left` on the same data. 4) find the *insertion point* that keeps the list sorted.
- 🛠 Build: create `scratch/` folder; commit all sort/search experiments there (not in the package).
- 🔁 Review: write binary search from memory on paper; what silently breaks if `xs` is unsorted?
- 🧪 Extra: binary search for the *first* occurrence of a repeated value.

### Day 128 — Insertion sort from scratch + stability
- 🔎 Learn: insertion sort mechanics, the invariant "left part is sorted", what *stable* means for equal keys; *Grokking Algorithms* ch. 2 (selection) + your notes.
- ✍️ Code: 1) implement `insertion_sort(xs)` in-place. 2) sort `[(name, score)]` by score only and verify equal scores keep original order. 3) count comparisons on random vs reverse-sorted input of n=100.
- 🛠 Build: DESIGN-notes.md: "what Python actually uses" — `sorted` is Timsort; note when insertion sort still wins (tiny / nearly-sorted input).
- 🔁 Review: show with a 2-item example how a stable sort differs from an unstable one.
- 🧪 Extra: binary-insertion via `bisect.insort` — same O(n²) swaps; explain why asymptotic class doesn't change.

### Day 129 — Merge sort from scratch with trace
- 🔎 Learn: divide & conquer: split in half, recurse, merge two sorted halves; the `merge` step is the heart; *Grokking Algorithms* ch. 4.
- ✍️ Code: 1) `merge(left, right)` → merged list. 2) full `merge_sort`. 3) trace `merge_sort([4, 2, 7, 1])` on paper: draw the recursion tree and every merge.
- 🛠 Build: benchmark merge vs insertion on n=1_000 and n=100_000; write the measured table into `benchmarks/results.md`.
- 🔁 Review: why is merge sort O(n log n), and where does its O(n) *space* actually appear?
- 🧪 Extra: count merge's comparisons vs insertion's on 1 000 random ints — verify the theory by hand.

### Day 130 — Quicksort + partitioning + practical comparison
- 🔎 Learn: Lomuto partition, pivot choice, the sorted-input worst case, why CPython uses Timsort instead; *Grokking Algorithms* ch. 4.
- ✍️ Code: 1) `partition(xs, lo, hi)` then full quicksort with a middle-element pivot. 2) construct the worst-case input and measure it. 3) cross-check: `sorted()` vs your quicksort on 100 random lists.
- 🛠 Build: DESIGN-notes.md: "the limiter's hot path sorts nothing — every op is dict read/write".
- 🔁 Review: describe the exact input that gives quicksort O(n²) and the pivot rule that dodges it.
- 🧪 Extra: in-place partition without extra lists; measure peak memory vs merge sort.

### Day 131 — Hashing: hash functions, collisions, dict internals
- 🔎 Learn: `hash()`, bucket/chaining vs open addressing (CPython uses open addressing), load factor, why keys must be immutable & hashable; docs: https://docs.python.org/3/glossary.html#term-hashable.
- ✍️ Code: 1) `hash("x")`, `hash((1, 2))`, `hash(2.0)` experiments — note types that refuse. 2) mini hash table: chaining buckets, then linear probing; search + insert. 3) dedupe a 10⁵ list via set vs via `in`-list — time both.
- 🛠 Build: DESIGN-notes.md: keys in the limiter are strings/IPs — confirm they're hashable; sketch the key→bucket dict.
- 🔁 Review: why can a tuple be a dict key but a list cannot — what role does immutability play?
- 🧪 Extra: define `__eq__` without `__hash__` on a class and explain the resulting unhashability.

### Day 132 — Week 2 micro-check
- 🔎 Learn: skim your week's scratch code once, top to bottom.
- ✍️ Code: quiz (8): binary search, insertion/merge/quicksort, stability, hashing & dict internals.
- 🛠 Build: `scratch/` committed; `uv run ruff check` clean on the whole repo.
- 🔁 Review: grade; <6 correct → redo days 127–130, re-implement each sort from memory once.
- 🧪 Extra: sort-off tournament: insertion vs merge vs quicksort vs `sorted()` on 10⁵ items — publish the table in results.md.

---

## Week 3 — Caching & window algorithms (Days 133–138)

### Day 133 — Caching theory + `lru_cache` review
- 🔎 Learn: why caches win (locality + hot keys), LRU vs LFU eviction, TTL; `functools.lru_cache` / `cache`; docs: https://docs.python.org/3/library/functools.html.
- ✍️ Code: 1) `@lru_cache` on fib; inspect `cache_info()` hits/misses. 2) `maxsize=2` + `cache_clear()` and watch evictions. 3) cache an expensive pure `hash_name(x)`; count calls saved.
- 🛠 Build: DESIGN-notes.md: "the limiter's per-key state *is* a bounded cache — prune() is eviction".
- 🔁 Review: what makes a cache *correct*? name a function you must never cache and why.
- 🧪 Extra: read 15 minutes of the `functools` cache source; note the lock guarding the dict.

### Day 134 — LRU cache from scratch (O(1))
- 🔎 Learn: the classic dict + `OrderedDict.move_to_end` trick; why a bare dict lacks recency; O(1) get/put.
- ✍️ Code: 1) `LRUCache(capacity)` with `OrderedDict`. 2) naive dict+list version — note the O(n) flaw. 3) get/put tests: capacity, overwrite, eviction order.
- 🛠 Build: note in DESIGN-notes.md how eviction order for rate-limiters differs (time-based prune, not LRU).
- 🔁 Review: what exactly does `move_to_end` buy you — why not rescan for the oldest hit?
- 🧪 Extra: implement LRU with a hand-rolled doubly-linked list; benchmark vs OrderedDict.

### Day 135 — Sliding-window pattern
- 🔎 Learn: sliding window for subarrays — max-sum length-k window, longest substring without repeats — maintaining state instead of recomputing.
- ✍️ Code: 1) max-sum of a length-k window in O(n). 2) longest substring with unique chars. 3) count ops: naive O(nk) vs sliding; verify on n=10⁴.
- 🛠 Build: bridge to the project: `SlidingWindowLog` *is* a sliding window over timestamps — sketch the deque-based `allow()`.
- 🔁 Review: which single piece of state makes the window O(1) per step instead of O(k)?
- 🧪 Extra: generalize to variable-length windows (two pointers) and solve "min window containing all target chars".

### Day 136 — Token bucket theory
- 🔎 Learn: the formula: `tokens = min(capacity, tokens + (now - last) * refill_rate)` then spend one; burst vs sustained rates; why `time.monotonic()` not wall time.
- ✍️ Code: 1) hand-simulate capacity=3, refill=1/s across a fake timeline; list each `allow()` outcome. 2) implement the raw formula on paper/REPL. 3) property: tokens never exceed capacity after 10⁵ refills.
- 🛠 Build: `ratelimit/token_bucket.py` — pure math only (no threading, no clock injection yet); annotated signatures.
- 🔁 Review: why does a long-idle bucket refill to exactly capacity — not overflow — and why do we check before spending?
- 🧪 Extra: inverse design: given burst=10/s and sustained=2/s, pick capacity and refill_rate; verify by simulation.

### Day 137 — Fixed-window & sliding-log designs + design doc start
- 🔎 Learn: fixed window = counter per `floor(t / window)` (crude at boundaries); sliding log = keep timestamps, evict older than window (exact, memory-heavy); compare via the spec's notes.
- ✍️ Code: write the state each algorithm keeps (dict bucket→count vs deque of floats) and pseudocode both `allow(key)` paths.
- 🛠 Build: create `DESIGN.md` in the repo: algorithms, API surface, injectable `clock`, `max_keys`, threading plan. Commit.
- 🔁 Review: at exactly which moment can the fixed window admit 2× the limit, and how does the sliding log avoid it?
- 🧪 Extra: sketch the sliding-window-counter hybrid (the CDN approximation) — how does it lower memory at a small accuracy cost?

### Day 138 — Week 3 micro-check
- 🔎 Learn: reread your DESIGN.md; skim the token-bucket section of *Grokking* if stuck.
- ✍️ Code: quiz (8): caching, LRU, sliding window, token-bucket formula, eviction.
- 🛠 Build: DESIGN.md covers all three algorithms + concurrency + memory bounds; commit.
- 🔁 Review: grade; <6 correct → redo days 133–136; rewrite the token-bucket formula from memory 5×.
- 🧪 Extra: implement the spec's `FakeClock` (monotonic + advance) and inject it into tomorrow's stub.

---

## Week 4 — Rate limiter implementation (Days 139–144)

### Day 139 — Project kickoff: spec, design, baseline
- 🔎 Learn: read `projects/04-rate-limiter/spec.md` end-to-end; the test skeleton is the contract.
- ✍️ Code: package scaffold: `ratelimit/__init__.py`, typed stubs for `FixedWindow`, `SlidingWindowLog`, `TokenBucket` (`limit/window` or `capacity/refill_rate`, `clock=None`, `max_keys`).
- 🛠 Build: port the spec's test skeleton to `tests/test_ratelimit.py`; watch it fail to import → make it import.
- 🔁 Review: restate acceptance criteria 1–4 in your own words, from memory.
- 🧪 Extra: add the `"--rate"` parser stretch early: `"10/m"`, `"2/s"`, `"100/h"` → (limit, window).

### Day 140 — FixedWindow implementation + injectable clock
- 🔎 Learn: why `time.monotonic()` (immune to clock jumps) vs `time.time()`; docs: https://docs.python.org/3/library/time.html.
- ✍️ Code: implement `FixedWindow.allow(key)` with the injected clock and `floor(t / window)` bucket; add your own edge tests (boundary crossing, independent keys).
- 🛠 Build: spec's fixed-window tests green: refill-reset with `FakeClock.advance(0.0001)`, keyed independence.
- 🔁 Review: monotonic vs wall clock — which survives an NTP sync mid-test, and which do we inject?
- 🧪 Extra: property test: within any window of length `window`, `allow` never returns True more than `limit` times.

### Day 141 — SlidingWindowLog + tests
- 🔎 Learn: evict-before-check ordering (drop stale timestamps, then count); why deque makes it amortized O(1).
- ✍️ Code: implement `SlidingWindowLog` per key with a `deque` of timestamps: evict while `deque[0] <= now - window`, then count.
- 🛠 Build: spec's eviction test green: `advance(9.9)` still blocked, `advance(0.11)` lets the first request out.
- 🔁 Review: write the eviction loop in pseudocode — why *evict before* counting, and why `<=` not `<`?
- 🧪 Extra: measure memory per key (timestamps) and add a `len()` on internal storage for the README later.

### Day 142 — TokenBucket + tests
- 🔎 Learn: the lazy-refill formula, cap-at-capacity (never overfill), and `acquire()` vs `wait()` semantics.
- ✍️ Code: 1) `acquire() -> bool` immediate. 2) `wait(timeout=None)` blocking with a real sleep target. 3) cap logic: 10⁶ refills over a fake clock still leaves ≤ capacity.
- 🛠 Build: spec's token-bucket tests green: refills over time, caps at capacity, `acquire` bool on empty bucket.
- 🔁 Review: in `wait()`, which measurement drives the *sleep*, and which drives the *bucket state*? (two uses of the same clock)
- 🧪 Extra: `RateLimiter` alias = `TokenBucket` (per spec) and a `stats` dict: hits, rejects, tokens left.

### Day 143 — Keyed limiters + `max_keys` + prune + `threading.Lock`
- 🔎 Learn: per-key state via a dict, bounded memory via `max_keys` + `prune()`, and `threading.Lock` around check-and-reserve; docs: https://docs.python.org/3/library/threading.html.
- ✍️ Code: 1) `allow(key)` on all three classes. 2) `prune()` removes stale/empty keys; `max_keys` evicts oldest when full. 3) wrap every state-mutating path in `with self._lock`.
- 🛠 Build: spec's keyed test green: `allow("a")` and `allow("b")` independent, `len(rl) <= max_keys`.
- 🔁 Review: why must the *check* and the *spend* be inside one lock — draw the race where they aren't.
- 🧪 Extra: `RLock` vs `Lock`: write a scenario where a plain Lock deadlocks on re-entry.

### Day 144 — Thread-burst race test (must fail on naive version)
- 🔎 Learn: reproduce the race: two threads read `tokens > 0`, both spend, total exceeds budget; the spec's `test_thread_safety_under_burst` is the judge.
- ✍️ Code: 1) copy the spec's burst test (10 threads × 100 acquires, capacity 5). 2) run it against a no-lock version — observe over-spend. 3) add the lock → exactly 500 allowed.
- 🛠 Build: prove it in CI-able form: `test_thread_safety_under_burst` green; write a comment in the test noting it fails without the lock.
- 🔁 Review: what *exact invariant* does the burst test check, and why is 500 the only acceptable number?
- 🧪 Extra: run the burst test with `--count 100` (pytest-repeat or a loop) until you see it fail once without the lock.

---

## Week 5 — Library ship & month checkpoint (Days 145–150)

### Day 145 — Progress check
- 🔎 Learn: reread the spec's acceptance criteria; open the month's goals at the top of this file.
- ✍️ Code: fix every wrong quiz answer from weeks 1–4 with a working snippet; re-run the three spec tests for the algorithms.
- 🛠 Build: run the full spec skeleton: burst + keyed + boundary tests all green; note any red in a TODO.
- 🔁 Review: list the 3 concepts you'd still mangle on a whiteboard; write them on flashcards.
- 🧪 Extra: try to make the burst test fail *on purpose* (temporarily remove the lock) — then restore it.

### Day 146 — Decorator API for sync AND async
- 🔎 Learn: decorators with arguments, `functools.wraps`, and why async functions need `await` in the wrapper; docs: https://docs.python.org/3/library/functools.html.
- ✍️ Code: 1) `@limit(10, per=60)` sync wrapper around a function. 2) async twin using `inspect.iscoroutinefunction`. 3) a test proving both forms enforce the window.
- 🛠 Build: export `limit` from `__init__.py`; add `test_decorator_sync_and_async.py`.
- 🔁 Review: what does the async wrapper await that the sync one doesn't — and why can't one wrapper serve both?
- 🧪 Extra: a `@limit` that re-raises `RateLimitExceeded` vs one that sleeps-and-retries; pick a default and justify.

### Day 147 — Packaging + ruff/mypy clean
- 🔎 Learn: PEP 621 metadata, `[project.scripts]`, optional dev deps; reuse your month-4 knowledge + https://packaging.python.org/.
- ✍️ Code: complete `pyproject.toml` (name, version, description, authors); `[tool.ruff]` + `[tool.mypy]` sections; `pip install -e .` (or `uv pip install -e .`).
- 🛠 Build: `ruff check` clean, `mypy --strict` clean, full pytest green; commit `feat: ratelimit v0.1.0`.
- 🔁 Review: which mypy error this month was *hardest* to type — and did it expose a design flaw?
- 🧪 Extra: build a wheel (`uv build` or `python -m build`) and install it into a throwaway venv.

### Day 148 — Stress tests + benchmarks into README
- 🔎 Learn: how to write honest microbenchmarks (warmup, median of runs, fixed cost per op) and why the README numbers must be reproducible.
- ✍️ Code: 1) benchmark `allow()` ops/sec for each algorithm at capacity 10/100. 2) a 1 000-thread burst run. 3) a long-run memory test: 10⁶ keys + `max_keys` — assert memory stays bounded.
- 🛠 Build: add a "Benchmarks" section to README.md with the measured numbers and the command to regenerate them.
- 🔁 Review: what does ops/sec *not* tell you about a limiter (think: fairness, latency spikes)?
- 🧪 Extra: plot ops/sec vs capacity with matplotlib or plain text tables — spot the knee.

### Day 149 — Code review day
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row against the rate-limiter repo.
- ✍️ Code: fix the worst 3 findings now; answer the rubric's 5 retrospective questions in `notes/`.
- 🛠 Build: final polish commit: docstrings, README quickstart, `__all__`, version `v1.0.0` tag.
- 🔁 Review: which rubric row is your weakest this month? write it on a card for month 6 (the task queue will re-test it).
- 🧪 Extra: review the code of a public rate-limiter (e.g., limits/ratelimit on GitHub) and apply the rubric to *their* code.

### Day 150 — Month checkpoint
- 🔎 Learn: goals at top of this file — check each one honestly; skim `checkpoints/milestone-02.md` (done day 90) for contrast.
- ✍️ Code: full matrix: `uv run pytest -q && uv run mypy && uv run ruff check && uv run ruff format --check`.
- 🛠 Build: all spec acceptance criteria green; tag `v1.0.0`; README benchmarks present.
- 🔁 Review: self-score (1–5): Big-O instinct / sorts & searches / window algorithms / concurrency correctness / packaging. Note targets for month 6 (Mini Task Queue — concurrency month).
- 🧪 Extra: write the one-paragraph "what I'd tell last month's me" and commit it to `notes/`.

## ✅ Month 5 checkpoint
- [ ] `ratelimit` installs via `pip install -e .`; `from ratelimit import FixedWindow, SlidingWindowLog, TokenBucket, limit` works.
- [ ] All three algorithms implemented, injectable `clock=`, keyed `allow(key)`, `max_keys`/`prune()` bounding memory.
- [ ] Burst race test green (and documented to fail without the lock); decorator works on sync + async.
- [ ] `pytest` suite green, `mypy --strict` and `ruff check` clean, no third-party runtime deps.
- [ ] README with quickstart + benchmarks; repo tagged `v1.0.0`; quizzes all graded, wrong answers fixed.
- [ ] Month-5 notes + flashcards exist; concurrency weaknesses identified for month 6.

## 📚 This month's resources
- *Grokking Algorithms* (Bhargava) — ch. 1–2, 4 (the month's spine).
- Python docs: `timeit` https://docs.python.org/3/library/timeit.html · `profile` https://docs.python.org/3/library/profile.html · `functools` https://docs.python.org/3/library/functools.html · `time` https://docs.python.org/3/library/time.html · `threading` https://docs.python.org/3/library/threading.html · `bisect` https://docs.python.org/3/library/bisect.html
- Python wiki — collection operation costs: https://wiki.python.org/moin/TimeComplexity
- Python Packaging User Guide: https://packaging.python.org/ · uv: https://docs.astral.sh/uv/ · ruff: https://docs.astral.sh/ruff/
- LeetCode / Project Euler / Exercism for algorithm reps: https://leetcode.com/ · https://projecteuler.net/ · https://exercism.org/tracks/python
- Project spec (the contract): `projects/04-rate-limiter/spec.md`
