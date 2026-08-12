# Month 3 — Pythonic Power (Days 061–090)

> Theme: **Write Python, not Java-with-semicolons.** Generators, comprehensions, decorators, context managers, `functools` — the idioms that separate "writes Python" from "thinks in Python".

**Program days:** 061–090 · **Project:** 📊 Word Frequency Analyzer · **Checkpoint:** `checkpoints/milestone-02.md` (day 90)

## 🎯 Goals
- Chain lazy streams with generators; know when laziness matters.
- Prefer comprehensions & the `collections` toolbox over hand-rolled loops.
- Write and understand decorators & context managers (including `contextlib`).
- Add typing, then introduce `ruff` lint+format so quality is mechanical.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 61–66 | Iterators, iterables & generators |
| 2 | 67–72 | Comprehensions & `collections` toolbox |
| 3 | 73–78 | Context managers & decorators |
| 4 | 79–84 | `functools`, typing & code quality |
| 5 | 85–90 | Project crunch + **Milestone 2** |

## 📦 Project — Word Frequency Analyzer
`projects/03-word-frequency/spec.md`. The generator pipeline (tokenize→count) is week 1; CLI + formatters week 2–3; packaging week 4; ship day 88.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Iterators & generators (Days 61–66)

### Day 61 — Iterators everywhere
- 🔎 Learn: iterables vs iterators, `iter()`, `next()`, `StopIteration`, `for` desugaring; docs §5.3 + "Iterator Types".
- ✍️ Code: 1) manual `next()` walk over a list. 2) `iter("abc")` — strings are iterables too. 3) a custom `Countdown` class with `__iter__`/`__next__`.
- 🛠 Build: write `read_file_lines(path)` yielding lines (the analyzer's raw stream).
- 🔁 Review: what makes an object *iterable*? What makes it an *iterator*?
- 🧪 Extra: `zip` is an iterator — prove `next(zip("ab", "xy"))`.

### Day 62 — Generators: `yield` turns functions into streams
- 🔎 Learn: generator functions, lazy evaluation, single-pass semantics; docs §9.10 + Beazley's generator talk notes.
- ✍️ Code: 1) `squares(n)` generator. 2) infinite `fib()` — print first 20. 3) `window(xs, 3)` sliding windows with `yield`.
- 🛠 Build: `tokenize(path)` generator (lowercase, split non-alpha).
- 🔁 Review: what happens to a generator's local state between `next()` calls?
- 🧪 Extra: time `sum(1 for _ in infinite())` with `itertools.islice`.

### Day 63 — Laziness & the "pull" model
- 🔎 Learn: generator pipeline: `map`/`filter` as streams; "pull not push"; memory story.
- ✍️ Code: 1) chain `filter`→`map`→`islice` over a huge range — measure memory. 2) `take(n, gen)` helper. 3) `first(gen, pred)` finder.
- 🛠 Build: `stream = normalize(tokenize(read_lines(path)))` — full pipeline, still lazy.
- 🔁 Review: how is memory saved when you *don't* `list()` a generator chain?
- 🧪 Extra: `itertools.tee` — watch it materialize.

### Day 64 — `yield from` & generator delegation
- 🔎 Learn: `yield from`, `send`/`throw` (what coroutines felt like pre-async), `itertools` chain/islice; docs §9.10 + "itertools" docs.
- ✍️ Code: 1) `chain_all(*gens)` with `yield from`. 2) a generator that resets/restarts another. 3) `countdown` via `yield from reversed(range(n))`.
- 🛠 Build: `flatten_file_sources(paths)` using `yield from` over per-file tokenizers.
- 🔁 Review: what problem does `yield from` actually solve vs a plain loop?
- 🧪 Extra: `gen.send(10)` — a coroutine pre-`async`; sketch why `async/await` replaced this.

### Day 65 — Generators that solve systems problems
- 🔎 Learn: "Generator Tricks for Systems Programmers" (Beazley) — chunking, batching, pipelining ideas; read the cheat sheet.
- ✍️ Code: 1) `chunks(xs, n)` generator. 2) `batched_json(items, 50)` yielding JSON lines. 3) `tail(file, n)` — last n lines streaming.
- 🛠 Build: `top_n(stream, n)` using a generator + `heapq.nlargest` (no full list!).
- 🔁 Review: why `nlargest` beats `sorted(stream)[-n:]` on big data?
- 🧪 Extra: pipe your tokenizer into `Counter` incrementally with `.update(stream)`.

### Day 66 — Week 1 micro-check
- 🔎 Learn: skim your notes; docs §9.10 again.
- ✍️ Code: quiz: 8 iterator/generator problems (laziness, delegation, state).
- 🛠 Build: analyzer pipeline produces a `Counter` end-to-end; commit.
- 🔁 Review: grade; <6 → redo days 62–63; 3 exercism generator katas.
- 🧪 Extra: measure peak memory for 50MB text: list-based vs generator-based.

---

## Week 2 — Comprehensions & the collections toolbox (Days 67–72)

### Day 67 — Comprehension mastery
- 🔎 Learn: list/dict/set/generator comprehensions, conditional clauses, flat vs nested; docs §5.1.3.
- ✍️ Code: 1) `[x**2 for x in range(20) if x % 2]`. 2) dict comprehension `{word: len(word) ...}`. 3) set of first letters. 4) generator expression as function arg `sum(x*x for x in ...)`.
- 🛠 Build: rewrite `top_n`'s candidate extraction as a comprehension.
- 🔁 Review: comprehension vs loop with `.append` — same result; when do you *prefer* the loop?
- 🧪 Extra: nested comprehension for a 3×4 grid; then a flat chain version.

### Day 68 — `collections`: `Counter`, `defaultdict`, `OrderedDict`
- 🔎 Learn: `Counter` (+most_common, arithmetic), `defaultdict`, `OrderedDict` (and dict-order reality), `namedtuple`; docs "collections" page.
- ✍️ Code: 1) word counts with `Counter`. 2) `defaultdict(list)` grouping. 3) `namedtuple` for stats records. 4) `Counter(a=[1,2,2,3,3,3])` — count elements of a list!
- 🛠 Build: analyzer stats via `Counter.most_common` + `namedtuple("Stats", ...)`.
- 🔁 Review: when would you *still* hand-roll a dict count?
- 🧪 Extra: `Counter | Counter` (union, min) vs `+` (addition) semantics.

### Day 69 — `deque` & the container arsenal
- 🔎 Learn: `deque` (appendleft/popleft, maxlen), when lists are O(n) at the front; docs "collections.deque".
- ✍️ Code: 1) rolling last-5 log window. 2) `deque(maxlen=10)` — auto-evict. 3) stack vs queue with deque; 4) `Heapq`? no — save for week 4, but try `bisect` for sorted inserts.
- 🛠 Build: `RecentLines(path, n=5)` context for error reports (sneak peek of tomorrow!).
- 🔁 Review: what's the time complexity of `list.pop(0)` vs `deque.popleft()`?
- 🧪 Extra: `heapq` sneak: `heapq.nlargest(3, [4,1,7])`.

### Day 70 — Sorting like a pro
- 🔎 Learn: `sorted(key=...)`, `operator.itemgetter`, `attrgetter`, stable sorts, `list.sort` vs `sorted`; docs §"Sorting HOW TO".
- ✍️ Code: 1) sort words by length, then alphabetically (stable two-pass). 2) sort dict items by value desc. 3) `sorted(..., key=lambda x: (-x[1], x[0]))` — understand the tuple key.
- 🛠 Build: `top` command with stable tie-break (test asserts it).
- 🔁 Review: why is the sort stable, and when does that matter?
- 🧪 Extra: `functools.cmp_to_key` for legacy comparisons.

### Day 71 — The `itertools` toolbelt
- 🔎 Learn: `chain`, `islice`, `groupby`, `pairwise`, `zip_longest`, `product`; docs "itertools" (read the recipes section!).
- ✍️ Code: 1) `pairwise` for bigram counts. 2) `groupby` consecutive runs. 3) `islice` on a stream. 4) `zip_longest` with fill.
- 🛠 Build: bigram mode (`--bigrams`) via `pairwise` — stretch that becomes real.
- 🔁 Review: what must be true about data for `groupby` to work as expected?
- 🧪 Extra: the recipes: `takewhile`, `partition`, `ncycles` — implement 2.

### Day 72 — Week 2 micro-check
- 🔎 Learn: skim "collections" + "itertools" docs reference pages.
- ✍️ Code: quiz: 8 comprehension/collections/sorting problems.
- 🛠 Build: `stats`, `top`, `bigrams` functional; commit.
- 🔁 Review: grade; <6 → redo days 67–70; add 2 exercism "collections" katas.
- 🧪 Extra: rewrite `top` once with `heapq` and once with `sorted`; compare on 1M tokens.

---

## Week 3 — Context managers & decorators (Days 73–78)

### Day 73 — `with`: context managers under the hood
- 🔎 Learn: `__enter__`/`__exit__`, the contract (return values, exceptions, `True` swallow), `with` for locks/files/db-cursors; docs §8.7 + "With Statement Context Managers" PEP 343.
- ✍️ Code: 1) `open` file with `with`. 2) `threading.Lock` with `with`. 3) a timer context manager class.
- 🛠 Build: `AtomicFile(path)` — write-then-rename context for the analyzer's output.
- 🔁 Review: what does `__exit__` return and what does returning `True` *do*?
- 🧪 Extra: `contextlib.closing`, `suppress`, `redirect_stdout`.

### Day 74 — `contextlib`: the fast lane
- 🔎 Learn: `@contextmanager` generator decorator, `ExitStack`, `nullcontext`, `suppress`, `redirect_*`; docs "contextlib".
- ✍️ Code: 1) rewrite the timer as `@contextmanager`. 2) `with suppress(FileNotFoundError)`. 3) `ExitStack` for N files.
- 🛠 Build: `timed(fn)` context logging per-run stats for the analyzer.
- 🔁 Review: when is `@contextmanager` cleaner than a full class?
- 🧪 Extra: a `time_limit(seconds)` context that raises if the block is too slow.

### Day 75 — Decorators: functions that modify functions
- 🔎 Learn: function-as-object, closures, simple decorator, `functools.wraps`, decorators with arguments; docs "Decorators" + Real Python tutorial.
- ✍️ Code: 1) `@logged` prints calls. 2) `@timed` records duration. 3) `@requires_type(int, str)` validating args. 4) decorator factory `@retry(times=3)`.
- 🛠 Build: `@timed` on `wfa` subcommands — the CLI now reports elapsed time.
- 🔁 Review: why `functools.wraps`? What breaks without it?
- 🧪 Extra: stacked decorators — order of application, order of execution.

### Day 76 — Decorators in the wild: caching & dispatch
- 🔎 Learn: `lru_cache`, `cache`, `singledispatch`; docs "functools".
- ✍️ Code: 1) `@lru_cache` on `fib` — watch it fly. 2) `@singledispatch` for `format_value` (str/int/list). 3) `@cache` on a slow pure function.
- 🛠 Build: `lru_cache` on the analyzer's `normalize` (dedupe repeated words).
- 🔁 Review: what requirement must a function satisfy to be safely `lru_cache`-able?
- 🧪 Extra: a custom `@once` decorator that runs a function only once.

### Day 77 — Building the month-5 preview: a tiny decorator-based limiter
- 🔎 Learn: closure state & mutable default caches; why `lru_cache` matters at scale.
- ✍️ Code: `@limited(3, per=5)` — calls beyond the budget raise/return None. (Full rate limiter is month 5 — today's job is the *decorator* machinery.)
- 🛠 Build: add `--once` CLI flag implemented as a decorator around subcommand handlers.
- 🔁 Review: how does the decorator hold per-function state? (closure + dict keyed by function)
- 🧪 Extra: `@snoop`-style decorator printing locals before/after (5 lines).

### Day 78 — Week 3 micro-check
- 🔎 Learn: skim decorator + contextlib docs reference pages.
- ✍️ Code: quiz: 8 context/decorator problems (incl. one writing a `@memoize` from scratch).
- 🛠 Build: analyzer's CLI quality pass; commit.
- 🔁 Review: grade; <6 → redo days 73–76; write `memoize` + `retry` again from memory.
- 🧪 Extra: read how `@contextmanager` is implemented (stdlib source) — 30 minutes of gold.

---

## Week 4 — functools, typing & code quality (Days 79–84)

### Day 79 — `functools` beyond the cache
- 🔎 Learn: `partial`, `reduce`, `wraps`, `total_ordering`; docs "functools".
- ✍️ Code: 1) `partial(print, sep="|")`. 2) `reduce(operator.mul, ...)`. 3) `total_ordering` on a class. 4) `cmp_to_key` legacy.
- 🛠 Build: `partial` for CLI parser defaults (e.g., default `--n` handlers).
- 🔁 Review: when is `partial` better than a lambda? (hint: debugging — `__name__`, repr)
- 🧪 Extra: implement `reduce` with a loop yourself.

### Day 80 — Typing for humans & machines
- 🔎 Learn: `list[int]`, `dict[str, int]`, `Optional`, `Union`/`|`, `Sequence` vs `list`, `Iterator` vs `Iterable`; docs "typing".
- ✍️ Code: 1) type the analyzer's public functions. 2) `Generator[str, None, None]` vs `Iterator[str]`. 3) `Mapping` vs `dict` in signatures.
- 🛠 Build: `pyproject.toml` `[tool.mypy]` config; run `mypy` and fix every error.
- 🔁 Review: why `Iterable[str]` in a signature but `list[str]` inside a class?
- 🧪 Extra: `TypeAlias` and `NewType` — when they add value.

### Day 81 — `ruff`: linting & formatting as automation
- 🔎 Learn: `ruff check` + `ruff format`, rules, `pyproject` config, pre-commit hook; https://docs.astral.sh/ruff/
- ✍️ Code: 1) `ruff format .` — accept the churn once. 2) `ruff check --fix`. 3) select rules: E, F, W, B, I, UP. 4) add pre-commit config.
- 🛠 Build: analyzer is ruff-clean at default config; commit with `chore: ruff format`.
- 🔁 Review: why enforce formatting mechanically instead of arguing in review?
- 🧪 Extra: `ruff check --statistics` — read what your code was doing wrong.

### Day 82 — Docstrings that matter + the analyzer's API docs
- 🔎 Learn: PEP 257, Google vs NumPy style (pick one), documenting types; docs "Documentation".
- ✍️ Code: 1) docstring every public function in `wfa`. 2) module docstring for the package. 3) one-README-paragraph API summary.
- 🛠 Build: `README.md` with install + usage + examples (as in the project spec).
- 🔁 Review: what belongs in a docstring vs a comment vs a README?
- 🧪 Extra: `pydoc wfa` — how does your documentation render?

### Day 83 — The analyzer vs a big corpus (dogfooding)
- 🔎 Learn: skim a text corpus (Gutenberg `pg84.txt`, `pg11.txt` — Alice in Wonderland, On the Origin of Species).
- ✍️ Code: run `wfa` on a 1MB+ file: `top`, `stats`, `bigrams`, `compare`; fix any performance or memory surprise you hit.
- 🛠 Build: add the corpus to `fixtures/` (or a script to fetch it) + a perf smoke test.
- 🔁 Review: which generator choice mattered most for memory? Prove it with `tracemalloc`.
- 🧪 Extra: `tracemalloc` report in the README (MB for 5MB file).

### Day 84 — Week 4 micro-check
- 🔎 Learn: skim typing + ruff docs reference pages.
- ✍️ Code: quiz: 8 functools/typing/quality questions.
- 🛠 Build: `mypy` + `ruff` + `pytest` all green in one command (`uv run` script); commit.
- 🔁 Review: grade; <6 → redo days 79–81; set `mypy --strict` on one file and fix it.
- 🧪 Extra: add a `Makefile` (or `uv run` script) with `lint`, `test`, `typecheck` targets.

---

## Week 5 — Review, project crunch & Milestone 2 (Days 85–90)

### Day 85 — Space of program
- 🔎 Learn: re-read `notes/`; diff your month-3 code vs month-1 style.
- ✍️ Code: fix wrong quiz answers; add those cases as tests.
- 🛠 Build: run acceptance criteria in `projects/03-word-frequency/spec.md`; fix gaps.
- 🔁 Review: the 5 shakiest idioms → flashcards.
- 🧪 Extra: convert one of your old month-1 scripts to generator style.

### Day 86 — Project crunch: packaging & entrypoint
- 🔎 Learn: `pyproject.toml` `[project.scripts]`; src-layout vs flat; `pip install -e .`.
- ✍️ Code: `wfa` console script installed and runnable anywhere.
- 🛠 Build: `compare` + `search` commands polished; `--json` output option.
- 🔁 Review: what does `-e` (editable) install actually do?
- 🧪 Extra: build a wheel (`python -m build`) and install it into a fresh venv.

### Day 87 — Project crunch: unicode, encoding & stress
- 🔎 Learn: encodings (UTF-8, errors='replace'), BOM, why "café" breaks Latin-1 tools.
- ✍️ Code: tests for accent words, emoji, mixed encodings, CRLF files.
- 🛠 Build: handle files you didn't create: feed it a Windows .txt with a BOM.
- 🔁 Review: what does `encoding='utf-8'` default handle — and what does it not?
- 🧪 Extra: `errors='surrogateescape'` — the Unix filesystem's dirty secret.

### Day 88 — Project sign-off
- 🔎 Learn: open `checkpoints/code-review-rubric.md`; run every row.
- ✍️ Code: fix <3 items now; write the one-page recap.
- 🛠 Build: README + DESIGN.md + `git tag milestone-2`; suite green.
- 🔁 Review: answer the rubric's 5 retrospective questions in writing.
- 🧪 Extra: publish; share in r/learnpython; record 2-min demo.

### Day 89 — Buffer & community day
- 🔎 Learn: 30 min — one of the suggested month-3 talks (Hettinger's "Beautiful, Idiomatic Python").
- ✍️ Code: 2 exercism katas.
- 🛠 Build: leftover fixes only.
- 🔁 Review: prep for tomorrow's milestone (read `checkpoints/milestone-02.md`).
- 🧪 Extra: write a blog-style summary of "what I learned in months 1–3".

### Day 90 — **MILESTONE 2** (full-day checkpoint)
- 🔎 Learn: `checkpoints/milestone-02.md` — follow top to bottom.
- ✍️ Code: timed task (90 min) + rubric self-assessment (45 min).
- 🛠 Build: artifact checklist complete; final commit + tag; suite green.
- 🔁 Review: retrospective written; 3 improvements for month 4 chosen.
- 🧪 Extra: record your screen for the timed task — replay where you struggled.

## ✅ Month 3 checkpoint
- [ ] Generator pipeline ships the analyzer; `tracemalloc` proves laziness.
- [ ] Comprehensions/`collections`/`itertools` in daily code — count them in `git log`.
- [ ] At least 3 decorators + 3 context managers in the codebase (timed, logged, retry-ish).
- [ ] `mypy`, `ruff`, `pytest` green; pre-commit wired.
- [ ] `git tag milestone-2` after Milestone 2 day.

## 📚 This month's resources
- docs: `collections`, `itertools` (recipes!), `functools`, `contextlib`, `typing`, `logging`, "Data model" §3
- *Python Cookbook* — chapters on iterators/generators, decorators, classes.
- *Effective Python* items 7, 8, 17, 18, 27–31, 43, 44.
- Talks: Hettinger "Transforming Code into Beautiful, Idiomatic Python" (PyCon).
- ruff: https://docs.astral.sh/ruff/ · mypy: https://mypy-lang.org/