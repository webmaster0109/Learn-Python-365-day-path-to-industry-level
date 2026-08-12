# Month 2 — OOP & Debugging (Days 031–060)

> Theme: **Objects & organization.** By the end you'll model problems as classes, package your code, test it, and debug it properly.

**Program days:** 031–060 · **Project:** 🃏 Flashcards CLI · **Checkpoint:** month-end self-check (Milestone 2 comes at day 90)

## 🎯 Goals
- Model real problems with classes: attributes, methods, `dataclass`, protocols.
- Use composition over inheritance, and understand *when* to subclass.
- Organize code into modules & packages; manage environments with `uv`.
- Write meaningful tests with `pytest` (fixtures, parametrize) and debug with `pdb`.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 31–36 | Classes, attributes & `dataclasses` |
| 2 | 37–42 | Inheritance, protocols & composition |
| 3 | 43–48 | Modules, packages & environments |
| 4 | 49–54 | pytest mastery & `pdb` debugging |
| 5 | 55–60 | Flashcards polish + project review |

## 📦 Project — Flashcards CLI
`projects/02-flashcards-cli/spec.md`. `Card`/`Deck`/`Session` classes land during week 1–2; JSON persistence in week 3; command-line subcommands in week 4.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Classes & dataclasses (Days 31–36)

### Day 31 — Your first classes
- 🔎 Learn: `class`, `__init__`, `self`, instance vs class attributes; docs §9.3.
- ✍️ Code: 1) `Dog` with `name`, `bark()`, `fetch(item)`. 2) `BankAccount` with balance + deposit/withdraw. 3) class attribute `species = "Canis"` — change it on an instance, observe.
- 🛠 Build: define `Card` (front/back/tags) as a plain class with an `__init__`.
- 🔁 Review: what does `self` actually get? Trace `a.method()` to `method(a)`.
- 🧪 Extra: `__repr__` and `__str__` — why they differ and when each is used.

### Day 32 — `__init__` discipline & properties
- 🔎 Learn: validation in `__init__`, `@property`/setter for invariants; docs §9.3 + "property" recipe.
- ✍️ Code: 1) `Person` that rejects empty names. 2) `Temperature` with property `celsius`/`fahrenheit` conversions. 3) read-only property without setter.
- 🛠 Build: `Card` now validates non-empty front/back.
- 🔁 Review: what's the difference between `@property` and a plain method?
- 🧪 Extra: property with a private `_value` — trace the getter/setter.

### Day 33 — `dataclasses` & why they win
- 🔎 Learn: `@dataclass` (fields, defaults, frozen, `__post_init__`); docs "dataclasses" HOWTO.
- ✍️ Code: 1) rewrite `Card` as a dataclass. 2) frozen dataclass that raises on mutation. 3) `__post_init__` to normalize a field. 4) `field(default_factory=list)` vs mutable default.
- 🛠 Build: `Deck` as a dataclass holding a `list[Card]` with `add`, `remove`, `__len__`, `__getitem__`.
- 🔁 Review: why is `field(default_factory=…)` required instead of `=[]`?
- 🧪 Extra: `dataclasses.asdict` and `astuple` — the bridge to JSON.

### Day 34 — `__repr__`, equality & the dunder catalog
- 🔎 Learn: `__eq__`, `__lt__`, `__hash__` interactions; the dunder data model; docs "Data model".
- ✍️ Code: 1) two equal cards are `==` (default vs custom). 2) sorting cards by front using `__lt__` or `key=`. 3) `__hash__` drama: make a dataclass usable in a set (frozen).
- 🛠 Build: `Deck` search: `card in deck` uses `__contains__` you write.
- 🔁 Review: why does defining `__eq__` silently remove `__hash__`?
- 🧪 Extra: implement `__call__` on a class — a callable object.

### Day 35 — Class methods, static methods & helpers
- 🔎 Learn: `@classmethod`, `@staticmethod`, when to use each; docs §9.3.
- ✍️ Code: 1) `Deck.from_json(path)` classmethod. 2) `Card.is_valid(front, back)` staticmethod. 3) refactor a module-level helper into a static method.
- 🛠 Build: wire `Deck.from_json` as the primary loading path.
- 🔁 Review: how do you call a classmethod vs instance method vs staticmethod — and which gets `cls`/`self`/nothing?
- 🧪 Extra: classmethod that creates a subclass instance (factory pattern).

### Day 36 — Week 1 micro-check
- 🔎 Learn: re-read docs §9.1–9.3 quickly; skim your notes.
- ✍️ Code: quiz (30 min): 8 OOP problems — dataclass + property + dunder + classmethod.
- 🛠 Build: flashcards project compiles & imports cleanly; commit.
- 🔁 Review: grade; <6 correct → redo days 33–34 with 3 exercism OOP katas.
- 🧪 Extra: teach `__post_init__` to your rubber duck in 5 sentences.

---

## Week 2 — Inheritance, protocols & composition (Days 37–42)

### Day 37 — Inheritance: the useful 10%
- 🔎 Learn: subclassing, `super()`, method resolution order basics; docs §9.5.
- ✍️ Code: 1) `Animal` → `Dog`, `Cat` overriding `sound()`. 2) `super().__init__` chain with kwargs. 3) MRO puzzle: diamond layout — print `ClassName.__mro__`.
- 🛠 Build: introduce a `QuizMode` base? Better: don't — model the domain *without* inheritance if it fits (note the choice in DESIGN.md).
- 🔁 Review: when is `isinstance` a smell?
- 🧪 Extra: `issubclass`, `inspect.getmro`, and `type` vs `isinstance`.

### Day 38 — Abstract base classes & protocols
- 🔎 Learn: `ABC`, `@abstractmethod`, `typing.Protocol`, structural typing; docs §9.5 + typing docs.
- ✍️ Code: 1) `Shape` ABC with abstract `area()`. 2) `Protocol` `SupportsRead` used in a function. 3) register a class that satisfies a protocol structurally.
- 🛠 Build: `StudyStrategy` protocol: `next_card(deck) -> Card` with `Sequential` and `Shuffled` implementations.
- 🔁 Review: ABC (nominal) vs Protocol (structural) — when would you pick each?
- 🧪 Extra: `runtime_checkable` Protocol with `isinstance`.

### Day 39 — Composition over inheritance
- 🔎 Learn: "has-a vs is-a", delegating, the composition case; read the Python wiki "Composition vs Inheritance" discussion.
- ✍️ Code: 1) `Engine`, `Wheels` composed in `Car` (no subclassing). 2) a `Logger` injected into a `Calculator`. 3) refactor an inheritance you wrote in month 2 into composition.
- 🛠 Build: `Session` composes `Deck` + `Strategy` + `Logger` (3 small collaborators).
- 🔁 Review: name 2 signals that composition beats inheritance.
- 🧪 Extra: dependency injection by hand: constructor injection vs setter injection.

### Day 40 — Exceptions as classes: your first hierarchy
- 🔎 Learn: custom exception classes, best practice (per-use-case, not per-class); docs §8 + "Custom Exceptions" HOWTO.
- ✍️ Code: 1) `FlashError(ValueError)`, `EmptyDeckError`, `DuplicateCardError`. 2) catching the specific subclass. 3) `raise EmptyDeckError("no cards — add some first")`.
- 🛠 Build: flashcards operations raise the hierarchy; CLI catches at top.
- 🔁 Review: when should you subclass `Exception` vs `ValueError` vs `RuntimeError`?
- 🧪 Extra: exception groups (`ExceptionGroup`) — modern Python's `except*`.

### Day 41 — Object design workshop
- 🔎 Learn: read 1–2 short design walkthroughs (search "tiny design: flashcards app") or design a bank domain on paper; think in responsibilities.
- ✍️ Code: 1) draw a class diagram for flashcards on paper. 2) identify every magic string that should be an enum/constant. 3) refactor a long class into 2 smaller ones.
- 🛠 Build: finalize the flashcards class layout in `DESIGN.md` (one page: responsibilities + data flow).
- 🔁 Review: "if a class has >5 public methods, split it" — which class would you split first?
- 🧪 Extra: measure `len(dir(Deck))` — how many names does your class expose vs internal?

### Day 42 — Week 2 micro-check
- 🔎 Learn: skim Effective Python items 22–26 (mixins, public API, composition).
- ✍️ Code: quiz: 8 problems on inheritance/protocol/composition/exceptions.
- 🛠 Build: flashcards feature-complete on data layer; commit.
- 🔁 Review: grade; <6 → redo days 38–39; write "inheritance for reuse vs for polymorphism" in your notes.
- 🧪 Extra: write `isinstance` vs `hasattr` vs `Protocol` example snippets side by side.

---

## Week 3 — Modules, packages & environments (Days 43–48)

### Day 43 — Modules & imports, done right
- 🔎 Learn: import system, `from` vs `import`, `__init__.py`, relative imports, `sys.path`; docs §6 + "Modules".
- ✍️ Code: 1) split flashcards into `card.py`, `deck.py`, `session.py`. 2) import cycles: avoid one deliberately. 3) `python -m flashcards.cli` entry pattern.
- 🛠 Build: restructure into a real package layout.
- 🔁 Review: why `python -m package.module` instead of `python package/module.py`?
- 🧪 Extra: `PYTHONPATH` and `.pth` files — what are they for?

### Day 44 — Environments & dependency management with `uv`
- 🔎 Learn: venvs conceptually; `uv` quickstart: `uv init`, `uv add`, `uv run` (or venv+pip as fallback); docs: https://docs.astral.sh/uv/
- ✍️ Code: create `flashcards` env; `uv add pytest`; run pytest through it.
- 🛠 Build: flashcards env reproducible: `uv.lock` committed, README says how to install.
- 🔁 Review: what's the difference between a project's dependencies and the interpreter itself?
- 🧪 Extra: `uv sync` from scratch in a new folder — prove reproducibility.

### Day 45 — Your first pytest suite
- 🔎 Learn: pytest basics (test functions, asserts, `pytest.raises`, running subsets); https://docs.pytest.org/ §"Get Started".
- ✍️ Code: 1) test `Card.__eq__`. 2) test `Deck.add` + duplicate rejection with `pytest.raises`. 3) test `Deck.from_json` round-trip.
- 🛠 Build: 10+ tests for flashcards; run with `-q` and `-x`.
- 🔁 Review: why do tests use `assert` without Python's built-in `assert` concerns? (pytest rewrites it!)
- 🧪 Extra: `pytest --tb=short --maxfail=1` — the red-green loop made fast.

### Day 46 — pytest fixtures & tmp_path
- 🔎 Learn: fixtures (scope, yield), `tmp_path`; pytest docs "Fixtures" chapter.
- ✍️ Code: 1) a `deck_fixture` yielding a fresh deck per test. 2) test JSON round-trip using `tmp_path`. 3) autouse fixture that patches a logger.
- 🛠 Build: flashcards tests refactored to use fixtures.
- 🔁 Review: fixture `scope="function"` vs `"session"` — when each? What does `yield` turn a fixture into?
- 🧪 Extra: fixture parametrization `@pytest.fixture(params=[...])`.

### Day 47 — Parametrize & meaningful test names
- 🔎 Learn: `@pytest.mark.parametrize`; docstrings in tests; given/when/then naming; pytest docs "Parametrization".
- ✍️ Code: 1) parametrize answer-matching cases (case/space/None). 2) parametrize invalid-card inputs. 3) rename tests to read as sentences.
- 🛠 Build: session logic tests (correct/incorrect counts) parametrized.
- 🔁 Review: what makes a test *meaningful* vs *cover-the-lines*?
- 🧪 Extra: `pytest --collect-only` — read the story your tests tell.

### Day 48 — Week 3 micro-check
- 🔎 Learn: skim pytest docs "How to write good tests" recommendations.
- ✍️ Code: quiz: 8 module/env/fixture questions; write a 4-test suite for `Deck` cold.
- 🛠 Build: flashcards importable as package + suite green; commit with messages like `test: add session round-trip`.
- 🔁 Review: grade; <6 → redo days 45–46 and rewrite one test using `tmp_path`.
- 🧪 Extra: add a `pytest.ini`/`pyproject.toml [tool.pytest.ini_options]` with `testpaths`.

---

## Week 4 — pytest mastery & debugging (Days 49–54)

### Day 49 — Testing everything a user does (black-box)
- 🔎 Learn: "tests as user stories"; interface-driven testing; read one case study.
- ✍️ Code: 1) end-to-end: add → study → save → reload → study → stats. 2) test the CLI subcommand paths via `capsys` capturing output. 3) test error messages exactly.
- 🛠 Build: a `tests/test_cli.py` driving `main()` through `capsys`.
- 🔁 Review: black-box vs white-box testing — which does pytest encourage more, and why?
- 🧪 Extra: `capsys` vs `monkeypatch.setattr("sys.stdin", ...)` for interactive input.

### Day 50 — Mocks & `monkeypatch`: testing around the edges
- 🔎 Learn: when mocks are needed (files, network, time, stdin) and when they hide bugs; pytest `monkeypatch` + `unittest.mock` basics.
- ✍️ Code: 1) mock `input()` in the session loop. 2) `monkeypatch.setenv` for a config flag. 3) patch `datetime.now` to test date logic.
- 🛠 Build: tests for the interactive study loop that never actually waits for input.
- 🔁 Review: "don't mock what you don't own" — why does that rule exist?
- 🧪 Extra: `pytest-timeout`-style guard (or `--timeout`) so hanging tests fail fast.

### Day 51 — `pdb`: the debugger, properly
- 🔎 Learn: `breakpoint()`, `n/s/c/q/p/x`, conditional breakpoints, `pdb` in VS Code; Python docs "pdb".
- ✍️ Code: 1) plant a bug, run under `pdb`, find it by stepping. 2) `p x` / `pp` at a breakpoint. 3) `python -m pdb mymodule.py`.
- 🛠 Build: debug one real failure in flashcards with the debugger (write down what the bug was).
- 🔁 Review: when is a debugger better than `print()`? (answer: when state changes across calls)
- 🧪 Extra: `breakpoint()` in a failing pytest test — use `--pdb` flag.

### Day 52 — Logging: production-grade visibility
- 🔎 Learn: `logging` levels, handlers/formatters, module loggers, config files; Python docs "Logging HOWTO".
- ✍️ Code: 1) replace `print` debug with `logger.debug/info/warning/error`. 2) log to file + console. 3) `logging.config` via dictConfig.
- 🛠 Build: flashcards logs a study-session summary; tests assert a log line via `caplog`.
- 🔁 Review: what's the difference between `logger = logging.getLogger(__name__)` and a bare `print`?
- 🧪 Extra: structured logging (`logging` + JSON formatter) — the modern standard.

### Day 53 — Refactoring with safety nets
- 🔎 Learn: "refactor only under green tests"; small steps; the 3-step dance (rename → move → reshape).
- ✍️ Code: 1) rename `Deck.add_card` → `Deck.add` everywhere (tests first). 2) extract `Session._grade` into a module function. 3) delete dead code the tests ignore.
- 🛠 Build: flashcards gets a final refactor pass; suite stays green the whole time.
- 🔁 Review: how do tests make you faster, not slower, when refactoring?
- 🧪 Extra: `git stash`/`git diff` rehearsal: commit before refactor, revert cleanly on a bug.

### Day 54 — Week 4 micro-check
- 🔎 Learn: skim "How to debug" in the Python docs + your own notes on pdb.
- ✍️ Code: quiz: 8 testing/debugging questions; a debugging drill: find the planted bug in a 40-line file.
- 🛠 Build: flashcards test suite ≥ 20 tests; commit + tag `v0.2-flashcards`.
- 🔁 Review: grade; <6 → redo days 50–51; add a "debugging log" file to your notes.
- 🧪 Extra: write a `docs/DEBUGGING.md` for flashcards (how to repro, debug, report).

---

## Week 5 — Review & project ship (Days 55–60)

### Day 55 — Space of program: full-suite red light hunt
- 🔎 Learn: re-read your notes; diff this month's style vs month 1.
- ✍️ Code: fix every wrong quiz answer with a working snippet; add those cases to tests.
- 🛠 Build: run acceptance criteria in `projects/02-flashcards-cli/spec.md`; fix gaps.
- 🔁 Review: list your 5 shakiest OOP concepts for the flashcard deck.
- 🧪 Extra: ask r/learnpython for a review of `DESIGN.md`.

### Day 56 — UX pass on the CLI
- 🔎 Learn: skim "designing CLI tools" notes (argparse vs click vs typer); read `argparse` docs.
- ✍️ Code: `--help` text that a stranger can follow; consistent error prefixes.
- 🛠 Build: subcommands `add/list/import/study/stats` all polished.
- 🔁 Review: run the app as a stranger would — note every confusion.
- 🧪 Extra: add a `--version` flag and an ASCII-art logo.

### Day 57 — Edge cases & the empty deck
- 🔎 Learn: adversarial thinking: empty, None, huge, unicode, duplicates.
- ✍️ Code: write tests for: empty deck study, missing file, corrupt JSON, duplicate card, emoji text.
- 🛠 Build: make those tests pass with *real* behavior (not hacks).
- 🔁 Review: which edge case surprised you most?
- 🧪 Extra: fuzz: feed 200 random inputs to `add` — no crashes allowed.

### Day 58 — Code review day
- 🔎 Learn: open `checkpoints/code-review-rubric.md`; run each row honestly.
- ✍️ Code: fix anything rated <3 this session.
- 🛠 Build: README (install/run/commands), `DESIGN.md` updated, commit.
- 🔁 Review: answer the rubric's 5 retrospective questions in writing.
- 🧪 Extra: pair-review a stranger's CLI project on GitHub (1 comment minimum).

### Day 59 — Buffer & community day
- 🔎 Learn: 30 min — Real Python article on dataclasses vs namedtuples.
- ✍️ Code: 2 exercism katas (any level).
- 🛠 Build: leftover fixes; publish flashcards repo public.
- 🔁 Review: write the one-page month-2 recap.
- 🧪 Extra: record a 2-minute demo of study mode.

### Day 60 — Month checkpoint
- 🔎 Learn: open this month's goals (top of file) — check each.
- ✍️ Code: re-run full suite `-q`; fix the last flaky test.
- 🛠 Build: `git tag v0.2-flashcards` final; commit history tidy.
- 🔁 Review: self-assess the 6 rubric rows from `checkpoints/milestone-02.md`? *(that's day 90 — today do a lighter one)*: score your OOP and testing rows now, note targets for month 3.
- 🧪 Extra: pre-read month 3's week-1 topics (generators) — plant curiosity.

## ✅ Month 2 checkpoint
- [ ] `Card`/`Deck`/`Session` design documented; composition over inheritance.
- [ ] Package imports clean; runs via `python -m flashcards`.
- [ ] ≥ 20 pytest tests; green; fixtures + parametrize in use.
- [ ] A real bug debugged with `pdb` (note in notes/).
- [ ] `git tag v0.2-flashcards`.

## 📚 This month's resources
- docs: https://docs.python.org/3/tutorial/classes.html · dataclasses HOWTO · logging HOWTO · pdb
- pytest: https://docs.pytest.org/
- *Effective Python* items 22–26, 32–33, 37–39.
- uv: https://docs.astral.sh/uv/