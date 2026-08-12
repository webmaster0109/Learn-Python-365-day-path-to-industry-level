# Project 4 — 🚦 Rate Limiter Library (from scratch)

**Month 5 · days 121–150 · level: intermediate→advanced · *library*, not a script**

The whole point: you build the thing that production services actually need, in a reusable, pip-installable library — **no third-party runtime deps**.

## Learning goals
- Understand the three classic algorithms deeply: **fixed window, sliding window log, token bucket** (and sliding-window counter as a bonus).
- Concurrency correctness: `threading.Lock`, atomic check-and-reserve, time from `time.monotonic()` (why *not* wall clock?).
- Library design: clean public API, docstrings, `pyproject.toml`, typed signatures, `ruff`-clean.
- Testing time-dependent code: inject a `clock`, use `freezegun`-style fakes *you* write.

## The API surface you'll ship
```python
from ratelimit import FixedWindow, SlidingWindowLog, TokenBucket

# 1) limit process by capacity
rl = TokenBucket(capacity=10, refill_rate=1.0)          # 10 tokens, +1/sec
rl.acquire()                                            # -> bool (immediate)
rl.wait()                                               # block until allowed
rl.wait(timeout=2.0)                                    # -> bool

# 2) keyed limiters (per-user / per-IP — super common)
from ratelimit import RateLimiter
rl = FixedWindow(limit=5, window=60)
user_ok = rl.allow("user-42")                           # 5 requests/minute/user

# 3) decorator
from ratelimit import limit
@limit(10, per=60)
def fetch(url): ...
```

Support keys within a single instance (`rl.allow("ip-1")`) via an internal `defaultdict`-of-counters, pruned periodically — memory must not grow forever (expose `rl.prune()` or `r.max_keys`).

## The 3 algorithms you must implement exactly
1. **Fixed window** — counter per `floor(t / window)` bucket. Crude at boundaries.
2. **Sliding window log** — keep timestamps of allowed requests, evict older than `window`.
3. **Token bucket** — tokens accrue at `refill_rate` up to `capacity`; each request spends one. Fastest, smoothest, most used in the field.
4. *(stretch)* **Sliding window counter** — hybrid approximation used by the big CDNs.

Thread-safety matters: two threads racing on day-140 concurrency bugs — then fix them. See `concurrent` tests.

## Weekly mapping (from `months/month-05`)
- Days 121–132: Big-O + algorithm theory; implement plain (non-thread-safe) versions with tests on an injected fake clock.
- Days 133–140: make them keyed, thread-safe, memory-frugal; write the race-condition test that *fails on the naive version*.
- Days 141–148: shape the library: clean API, decorator, packaging, docs.
- Days 149–150: Milestone-review-quality polish (code-review rubric).

## Acceptance criteria (the non-negotiable list)
- [ ] Ship package name `rattelimit-like`: `from ratelimit import ...` works after `pip install -e .`.
- [ ] All three algorithms exist; `TokenBucket` is the default across the API (`RateLimiter` alias).
- [ ] `allow(key)` never exceeds `limit/window` in a stress test (100 threads × burst) — **this test must fail on the naive single-counter version**.
- [ ] Time is injected: tests run in **milliseconds**, not sleeps.
- [ ] `prune()`/`max_keys` bounds memory; count grows to ≤ `max_keys` entries.
- [ ] Decorator form works on sync *and* async functions.
- [ ] No third-party runtime deps; `pytest` and your suite fully green; `ruff check` clean.

## Stretch (`🧪`)
- `--rate` human syntax (`"10/m"`, `"2/s"`, `"100/h"`).
- Distributed limiter backed by a simple file or optional `redis` adapter.
- Per-token rate limiting with arbitrary cost (weighted acquire).
- Expose stats: `rl.stats` → hits, rejects, current tokens.

## Reference test skeleton (`tests/test_ratelimit.py`)
```python
import threading, time
from ratelimit import TokenBucket, FixedWindow, SlidingWindowLog

class FakeClock:
    def __init__(self): self.now = 1000.0
    def monotonic(self): return self.now
    def advance(self, s): self.now += s

def test_token_bucket_refills_over_time():
    clock = FakeClock()
    rl = TokenBucket(capacity=3, refill_rate=1.0, clock=clock)
    assert [rl.acquire() for _ in range(3)] == [True, True, True]
    assert rl.acquire() is False          # bucket empty
    clock.advance(1.0)                     # +1 token
    assert rl.acquire() is True

def test_token_bucket_caps_at_capacity():
    clock = FakeClock()
    rl = TokenBucket(capacity=2, refill_rate=5.0, clock=clock)
    clock.advance(1000)
    assert [rl.acquire() for _ in range(2)] == [True, True]
    assert rl.acquire() is False           # still 2, not 5k

def test_fixed_window_resets_on_boundary():
    clock = FakeClock()
    rl = FixedWindow(limit=2, window=60, clock=clock)
    ok1 = rl.allow("user")
    ok2 = rl.allow("user")
    assert rl.allow("user") is False
    clock.advance(59.9999); assert True
    clock.advance(0.0001)                  # cross the boundary
    assert rl.allow("user") is True        # fresh window

def test_sliding_window_log_evicts():
    clock = FakeClock()
    rl = SlidingWindowLog(limit=2, window=10, clock=clock)
    rl.allow("k"); rl.allow("k")
    assert rl.allow("k") is False
    clock.advance(9.9)
    assert rl.allow("k") is False
    clock.advance(0.11)                    # first request falls out
    assert rl.allow("k") is True

def test_thread_safety_under_burst():
    rl = TokenBucket(capacity=5, refill_rate=1_000_000.0)  # enough refill to never matter
    allowed = []
    def worker():
        for _ in range(100):
            if rl.acquire(): allowed.append(1)
    ts = [threading.Thread(target=worker) for _ in range(10)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert len(allowed) == 500              # exactly the budget, no double-spends

def test_keyed_limiters_independent():
    clock = FakeClock()
    rl = FixedWindow(limit=1, window=60, clock=clock, max_keys=100)
    assert rl.allow("a") and rl.allow("b")  # different keys
    assert not rl.allow("a")                 # a exhausted
    assert len(rl) <= 3                      # keys bounded
```
This skeleton is the contract: **your clock is injectable** (`clock=` kwarg), your classes accept `limit/window/capacity/refill_rate`, and your thread-safety is real.