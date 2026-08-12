# Month 1 — Core Fundamentals (Days 001–030)

> Theme: **First principles.** Everything from now on sits on the bedrock you build this month.

**Program days:** 001–030 · **Project:** 🎮 Text Adventure · **Checkpoint:** `checkpoints/milestone-01.md`

## 🎯 Goals
- Fluently use data types, control flow, functions, strings, files, and error handling.
- Read & write small programs without looking up syntax.
- Set up your workspace and start the **daily git commit** habit.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 1–6 | Data types & control flow |
| 2 | 7–12 | Functions & scope |
| 3 | 13–18 | Strings, formatting & files |
| 4 | 19–24 | Built-in collections, decoded |
| 5 | 25–30 | Text adventure crunch + **Milestone 1** |

## 📦 Project — Text Adventure
`projects/01-text-adventure/spec.md`. Design by day 15, first playable scene by day 22, hero + combat by day 27, ship by day 29.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Data types & control flow (Days 1–6)

### Day 1 — Your toolchain, then Hello World
- 🔎 Learn: install Python 3.12+, VS Code + Python extension; run your first program. Read "The Python Tutorial" §1–2 (https://docs.python.org/3/tutorial/index.html).
- ✍️ Code: 1) run the classic `print("Hello, Python")`. 2) compute `2**100` and print it. 3) interactive mode vs script: do `python` then `python hello.py`.
- 🛠 Build: `git init` this repo today. Add `README.md` and commit `start: python year plan`.
- 🔁 Review: write 3 facts you learned in a `notes/` file. What is the REPL?
- 🧪 Extra: `python -c "print(1+1)"` — introduce yourself to the CLI.

### Day 2 — Numbers, variables & types
- 🔎 Learn: int/float/bool/None, arithmetic operators, assignment, `type()`; docs §3.1. Try `type(7)`, `type(7.0)`.
- ✍️ Code: 1) calculate your age in seconds. 2) Celsius→Fahrenheit. 3) spot the bug: `x = "10"; y = 3; print(x + y)`. 4) a float formatting bug from `0.1 + 0.2`.
- 🛠 Build: add a `scripts/` folder; every exercise this week goes in `scripts/day02.py`.
- 🔁 Review: what does `type()` return? What is `bool` an instance of?
- 🧪 Extra: check `int("255")` vs `int(255.9)` — coercion rules.

### Day 3 — Strings: the friendly workhorse
- 🔎 Learn: indexing, slicing, immutability, `len`, `in`, escaping; docs §3.1.2.
- ✍️ Code: 1) reverse a string with `[::-1]`. 2) take a slice of every 2nd char. 3) palindrome checker (one-liner). 4) `"a" * 3` experiments.
- 🛠 Build: print a little ASCII art using string repetition from `scripts/day03.py`.
- 🔁 Review: why can't you assign `s[0] = 'x'`?
- 🧪 Extra: find every `'a'` in `"banana"` with `index`/`find`.

### Day 4 — Booleans, `if/elif/else` & membership
- 🔎 Learn: comparison operators, `and/or/not`, truthiness; docs §4.1.
- ✍️ Code: 1) leap-year checker. 2) grade calculator (A–F). 3) truthiness quiz: which of `[]`, `0`, `""`, `None` are falsy? 4) write `is_between(x, lo, hi)`.
- 🛠 Build: a tiny yes/no input handler using `in` on a tuple.
- 🔁 Review: `1 < 2 < 3` — how does chaining work?
- 🧪 Extra: `True + True` — why is it 2?

### Day 5 — `while` loops & `random`
- 🔎 Learn: `while`, `break`, `continue`, `else` on loops, `random` module; docs §4.2.
- ✍️ Code: 1) number guessing game. 2) sum until negative sentinel. 3) FizzBuzz (classic). 4) print a multiplication table.
- 🛠 Build: a 5-question math drill loop with scoring.
- 🔁 Review: difference between `break` and `continue`; when does a loop's `else` run?
- 🧪 Extra: simulate 1000 coin flips, count heads.

### Day 6 — Week 1 micro-check
- 🔎 Learn: re-read your `notes/` for week 1; the Python tutorial §4.
- ✍️ Code: timed quiz (30 min): 8 short problems mixing days 1–5 — write each from scratch.
- 🛠 Build: finish any exercise you skipped; commit all `scripts/`.
- 🔁 Review: grade your quiz: ≤6 correct → redo days 4–5 tomorrow before moving on.
- 🧪 Extra: teach the truthiness table to your rubber duck in writing.

---

## Week 2 — Functions & scope (Days 7–12)

### Day 7 — `git` for humans (commit every day from now on)
- 🔎 Learn: `git init/add/commit/status/log`; git docs: https://git-scm.com/book/en/v2 §2.1–2.2.
- ✍️ Code: set user.name/email; make 3 small commits with meaningful messages.
- 🛠 Build: organize today's exercises into `functions.py` with a `main()` and call it.
- 🔁 Review: what does `git status` tell you? Why commit *daily*?
- 🧪 Extra: read `git log --oneline` and `git diff` output.

### Day 8 — Functions: parameters & returns
- 🔎 Learn: `def`, parameters, `return`, positional vs keyword args, defaults; docs §4.7.
- ✍️ Code: 1) `area_and_perimeter(w, h)` returning a tuple. 2) default param `greet(name, greeting="Hi")`. 3) keyword-arg order bug exercise. 4) `func(a, b=1, c=2)` — call it 4 ways.
- 🛠 Build: refactor yesterday's calculator into small functions.
- 🔁 Review: can a default param be mutated safely? (don't use mutable defaults — experiment!).
- 🧪 Extra: `print(print("x"))` — trace through it.

### Day 9 — Scope, `global`/`nonlocal` & name resolution
- 🔎 Learn: LEGB rule, scope in loops/functions, `global`, `nonlocal`; docs §9.1.
- ✍️ Code: 1) predict-then-verify 3 scope puzzles. 2) counter function using `nonlocal`. 3) fix the `UnboundLocalError` bug.
- 🛠 Build: your text-adventure `setup_game()` returns a game state dict (start of project!).
- 🔁 Review: name the 4 scopes in LEGB order and give an example of each.
- 🧪 Extra: nested function reading an outer variable — which scope?

### Day 10 — Recursion & thinking recursively
- 🔎 Learn: recursion basics: base case + recursive case, call stack; docs §4.7 (no recursion section — use resources.md + pythontutor).
- ✍️ Code: 1) `factorial(n)`. 2) `fib(n)` (naive then memoized). 3) `countdown(n)`. 4) trace `factorial(4)` on paper.
- 🛠 Build: write `flatten(items)` recursively.
- 🔁 Review: what happens without a base case? What's the max recursion depth in Python?
- 🧪 Extra: rewrite `fib` with an explicit stack of tuples to see the stack discipline.

### Day 11 — Docstrings, annotations & readability
- 🔎 Learn: docstrings, `TypeVar`-free annotations (`def f(x: int) -> str:`), `__name__ == "__main__"`; docs §5.3, "Type Hints" page.
- ✍️ Code: 1) add full docstrings+annotations to this week's functions. 2) `is_even(n: int) -> bool`. 3) run `python myfile.py` vs `import myfile` — explain the effect.
- 🛠 Build: annotate the text-adventure state functions.
- 🔁 Review: what is `__name__` when imported vs run as script?
- 🧪 Extra: try `from __future__ import annotations` and explain why it exists.

### Day 12 — Week 2 micro-check
- 🔎 Learn: skim Effective Python items 19, 20, 21 (mixin/composition topics later; now: def & keywords).
- ✍️ Code: quiz: 8 function/scope/recursion problems.
- 🛠 Build: `git log --oneline` — you must have ≥8 commits by now.
- 🔁 Review: grade; <6 correct → redo days 8–9 and add a recursion kata from exercism.
- 🧪 Extra: write `add(x, *args)` that takes a variable number of ints.

---

## Week 3 — Strings, formatting & files (Days 13–18)

### Day 13 — Advanced strings & `f-strings`
- 🔎 Learn: format spec (`:.2f`, `:>10`, `:^20`, `:#x`), `f"{x=}"`, `.join`, `.split`, `str.format`; docs §7.1 + "Format Specification Mini-Language".
- ✍️ Code: 1) print a right-aligned price table with `:>10`. 2) CSV line from a list with `.join`. 3) `f"{2/3:.1%}"` experiments. 4) split a name into first/last.
- 🛠 Build: write the game's intro text with `textwrap.dedent`.
- 🔁 Review: what does `f"{n:08b}"` produce? Why `f"{x=}"` is great for debugging.
- 🧪 Extra: `str.format_map` with a dict of templates.

### Day 14 — The Text Adventure design (project kickoff)
- 🔎 Learn: project spec `projects/01-text-adventure/spec.md`; write a short design doc: rooms, objects, commands, win condition.
- ✍️ Code: model the world as plain dataclass-free structures (dicts/tuples): `rooms = {"forest": {...}}`.
- 🛠 Build: implement `move(current_room, direction)` + `look()` on top of your room graph.
- 🔁 Review: list your game's commands and what each does.
- 🧪 Extra: design a JSON serialization of the game map.

### Day 15 — Reading & writing files
- 🔎 Learn: `open`, `read`/`readlines`/`write`, `with` block, modes `r/w/a/x`; docs §7.2.
- ✍️ Code: 1) write 100 numbers, read them back, sum. 2) append log lines. 3) handle a missing file with `FileNotFoundError`.
- 🛠 Build: save the player's position to `savegame.txt` and load it back.
- 🔁 Review: why use `with open(...)` instead of close manually?
- 🧪 Extra: `with` + file objects — what happens on exception?

### Day 16 — Errors: `raise`-ing responsibly
- 🔎 Learn: `try/except/else/finally`, common exceptions hierarchy, `raise ... from`; docs §8.
- ✍️ Code: 1) safe division catcher. 2) input loop that never crashes. 3) raise `ValueError` with a helpful message. 4) finally execution experiment.
- 🛠 Build: game commands now raise `UnknownCommandError`; attach a global handler.
- 🔁 Review: when does `else` (vs `finally`) on a try-block run?
- 🧪 Extra: catch `(ValueError, KeyError)` together and `except Exception` last — order matters!

### Day 17 — Exceptions deep dive + logging intro
- 🔎 Learn: custom exception classes, exception chaining, `logging` module basics; docs §8 + logging HOWTO.
- ✍️ Code: 1) define `GameError(Exception)` hierarchy. 2) log (not print) an error path. 3) convert an unhelpful error to a helpful one with `raise ... from`.
- 🛠 Build: wire `logging` into the game loop (info for actions, error for crashes).
- 🔁 Review: `except: pass` — never. What should you always do instead?
- 🧪 Extra: `traceback.format_exc` to keep a crash log file.

### Day 18 — Week 3 micro-check
- 🔎 Learn: repair any gaps from your notes; re-read docs §8.
- ✍️ Code: quiz: 8 string/format/files/errors problems.
- 🛠 Build: game must now support save/load and logs; commit.
- 🔁 Review: grade; <6 correct → redo days 15–16, plus 3 exercism string katas.
- 🧪 Extra: make your quiz problems into a `quiz.py` that others can run.

---

## Week 4 — Built-in collections, decoded (Days 19–24)

### Day 19 — `list`, `tuple`, and when to use what
- 🔎 Learn: list methods, slicing, mutability vs immutability, `tuple` as record, alias vs copy; docs §5.
- ✍️ Code: 1) `comprehensions` warmup `[x*x for x in range(10)]`. 2) sort a list of tuples by 2nd value. 3) `list.copy()` vs `list[:]` vs assignment. 4) unpack a tuple.
- 🛠 Build: game inventory as a list with `.append`/`.remove`, and `describe_inventory()`.
- 🔁 Review: when is a tuple better than a list? What does `len(a) == len(set(a))` tell you?
- 🧪 Extra: implement a naive FIFO with `deque` — import and time it against list.

### Day 20 — `set` & `dict`: fast lookups
- 🔎 Learn: set ops (union/intersection/difference), dict methods, `dict.get`/`setdefault`/`defaultdict`, hashing; docs §5.5–5.8.
- ✍️ Code: 1) unique letters of a word. 2) count words with a dict. 3) `Counter` basics. 4) freeze user input into a dict keyed by command.
- 🛠 Build: game rooms map dict→dict (already done day 14) — now add keys as you go from `room["exits"]`.
- 🔁 Review: why can't a `list` be a dict key? What is a hash?
- 🧪 Extra: hash the text-adventure map into a graph and write BFS to find shortest path.

### Day 21 — Comprehensions & the Pythonic way
- 🔎 Learn: list/set/dict/generator comprehensions, conditional expressions; docs §5.1.3 + Exercism Python style.
- ✍️ Code: 1) comprehension chain: squares of evens. 2) dict comprehension inverting a mapping. 3) refactor 3 of this month's loops into comprehensions. 4) nested comprehension produces a matrix.
- 🛠 Build: `visible_objects = [o for o in room["items"] if o not in inventory]`.
- 🔁 Review: when should you NOT use a comprehension (side effects)?
- 🧪 Extra: two comprehension versions with a `walrus :=` — measure.

### Day 22 — Iteration protocols & `enumerate`/`zip`
- 🔎 Learn: iterables vs iterators, `iter()`/`next()`, `enumerate`, `zip` (incl. strict=True), `in` semantics; docs §5.3 + "Iterator protocol".
- ✍️ Code: 1) `for i, c in enumerate(word)`. 2) zip two lists into dict. 3) iterate two lists of unequal length safely. 4) manual `next()` until StopIteration.
- 🛠 Build: rooms positioned on a grid → `zip(rooms, coords)` for the map render.
- 🔁 Review: difference between an object that is iterable and its iterator.
- 🧪 Extra: build `chunks(xs, n)` generator using iter+zip (sneak preview of day 65).

### Day 23 — String methods for text-heavy games
- 🔎 Learn: string methods catalogue (`strip`, `lower`, `startswith`, `replace`, `translate`), `re` basics (`match/search/findall`); docs §7 + re HOWTO.
- ✍️ Code: 1) normalize command input (`"  Go  North  "` → `("go", "north")`). 2) synonym map with `.get`. 3) regex: find all integers in a string.
- 🛠 Build: game parser — plural/long-form commands (`"take the sword"` → `take sword`) via 3-line rules.
- 🔁 Review: why lowercase+strip the input? What are the 3 R's (read/search/match) for?
- 🧪 Extra: add a keyword-lookup that matches abbreviations: `'n': 'north'`.

### Day 24 — Week 4 micro-check
- 🔎 Learn: skim your notes; read Effective Python item 15/16 (dict/set) if you have the book.
- ✍️ Code: quiz: 8 collection/comprehension problems.
- 🛠 Build: game must handle arbitrary input without crashing; commit.
- 🔁 Review: grade; <6 correct → redo days 19–20 with 3 exercism sets/dicts katas.
- 🧪 Extra: time-count word frequency on `"The Raven"` text vs `Counter`.

---

## Week 5 — Review, project crunch & Milestone 1 (Days 25–30)

### Day 25 — Space of program: reflect, fix, tidy
- 🔎 Learn: re-read your `notes/` — correct anything you'd now write differently.
- ✍️ Code: fix every red quiz answer from weeks 1–4 with a working snippet.
- 🛠 Build: run `projects/01-text-adventure/tests/` against your game; make the failures green.
- 🔁 Review: list the 5 things you're *still* shaky on; put them on flashcards.
- 🧪 Extra: try to implement the same feature three different ways.

### Day 26 — Project crunch: rooms, items, win condition
- 🔎 Learn: skim spec acceptance criteria 1–6.
- ✍️ Code: implement items + take/drop/inventory commands.
- 🛠 Build: win condition (collect the artifact / escape the dungeon) fully wired.
- 🔁 Review: run the game start-to-finish twice, take notes on UX paper-cuts.
- 🧪 Extra: difficulty selection (easy/hard) as a startup option.

### Day 27 — Project crunch: hero, combat & polish
- 🔎 Learn: read the "closed-world testing" trick: run your game via scripted inputs.
- ✍️ Code: combat (or key/trap/stamina system) per spec; document decisions in `DESIGN.md`.
- 🛠 Build: add a help screen and a `quit` that saves.
- 🔁 Review: check for unhandled `IndexError`/`KeyError` paths — then write tests for them!
- 🧪 Extra: score + high-score persistence.

### Day 28 — Project sign-off
- 🔎 Learn: `checkpoints/code-review-rubric.md`; run every item.
- ✍️ Code: write a small pytest test file for your game (see `projects/01-text-adventure/tests/`).
- 🛠 Build: `README.md` for the project repo (how to run, controls, commands).
- 🔁 Review: step through your code with the debugger end-to-end once.
- 🧪 Extra: refactor your top-3 ugliest functions.

### Day 29 — Weekend-style buffer / community
- 🔎 Learn: 30 min — Real Python or Ned Batchelder article on lists/reference semantics.
- ✍️ Code: 2 exercises from exercism you haven't tried (any difficulty).
- 🛠 Build: polish anything unfinished; damage control on failing tests.
- 🔁 Review: write a one-page "what I learned this month" post (even if private).
- 🧪 Extra: share your game in r/learnpython and ask for a review.

### Day 30 — **MILESTONE 1** (full-day checkpoint)
- 🔎 Learn: open `checkpoints/milestone-01.md` and follow it from top to bottom.
- ✍️ Code: complete the milestone's timed tasks and artifact checklist.
- 🛠 Build: final commit: tag it `milestone-1`.
- 🔁 Review: self-assess each rubric row (1–5), write the retrospective, pick 3 improvements for month 2.
- 🧪 Extra: record a 3-minute screen-cast walkthrough of your game.

## ✅ Month 1 checkpoint
- Commits every day from day 7 (≥ 24 commits in `git log`).
- Text adventure: playable, saved/loaded, no crashes on garbage input, tests green.
- Week quizzes all graded; notes file exists; flashcards for shaky topics.
- [ ] `git tag milestone-1` pushed.

## 📚 This month's resources
- Official tutorial §1–9: https://docs.python.org/3/tutorial/
- Python Tutor (visualize scope/recursion): https://pythontutor.com/python-visualizer.html
- *Python Crash Course* (Matthes) — Part I exercises, all of them.
- Exercism Python track: https://exercism.org/tracks/python
- git basics: https://git-scm.com/book/en/v2/ch00/getting-started