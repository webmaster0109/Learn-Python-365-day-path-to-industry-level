# Month 10 — Developer Tooling & the Mini Linter (Days 271–300)

> Theme: **Behind the curtain.** Stop running *on* Python and start reading it — tokenizer, AST, bytecode — then build a tool (your linter) that does what riff and ruff do.

**Program days:** 271–300 · **Project:** 🔍 Mini Linter · **Checkpoint:** `checkpoints/milestone-05.md` (day 300)

## 🎯 Goals
- Explain the pipeline tokenize → parse → compile → execute and where each error type lives.
- Read bytecode and inspect code objects, frames, and memory basics like a PL person.
- Build `minilint` from scratch: pluggable rules, exact line/col diagnostics, `--fix`, `--json`, exit codes.
- Dogfood it on your own old projects, add a plugin system, and hit Milestone 5.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 271–276 | Inside the parser: tokenize & AST |
| 2 | 277–282 | Bytecode & objects, memory & dispatch |
| 3 | 283–288 | Linter core + first rules W001–C001 |
| 4 | 289–294 | Rules E001–E002, `--fix` engine & plugins |
| 5 | 295–300 | Parallel scan, dogfood, review & **Milestone 5** |

## 📦 Project — 🔍 Mini Linter
`projects/09-mini-linter/spec.md`. Weeks 1–2 are the AST/`tokenize`/bytecode gym (days 271–282); weeks 3–4 ship rules W001–E002 plus `--fix` and entry-point plugins (days 283–294); week 5 parallelizes scanning, dogfoods, and reviews for Milestone 5 (day 300).

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Inside the parser (Days 271–276)

### Day 271 — The compiler pipeline & why Python is "compiled"
- 🔎 Learn: source → tokenize → parse (AST) → compile (code object) → execute (VM); where bytes and line numbers survive. Doctrine: docs "Python Bytecode" intro + `roadmap/resources.md` talks (Beazley "Build Your Own Python").
- ✍️ Code: 1) `python -m dis` on a tiny function and count distinct opcodes. 2) `compile("x=1", "<s>", "exec")` then `exec()` it. 3) catch a `SyntaxError` programmatically.
- 🛠 Build: create the `minilint/` repo (src-layout from month 4) + `notes/pipeline.md` diagram of the 4 stages.
- 🔁 Review: a friend says "Python is interpreted, not compiled" — correct them precisely.
- 🧪 Extra: watch "Build Your Own Python" (Beazley) and steal 5 facts into `notes/`.

### Day 272 — The `tokenize` module
- 🔎 Learn: the true tokenizer — `tokenize.tokenize`/`generate_tokens`, token kinds (NAME, OP, STRING, NEWLINE, NL), tokenize docs: https://docs.python.org/3/library/tokenize.html.
- ✍️ Code: 1) print every token of a 10-line file. 2) find all string literals. 3) locate comments. 4) percent-wise breakdown of token kinds in `requests/urllib3/connection.py` (asterisk on 3).
- 🛠 Build: `minilint/lexer.py` — a thin, typed wrapper returning token records for later rules.
- 🔁 Review: tokenizer vs regex — why is the tokenizer "correct" where a regex misses `"#"` inside a string?
- 🧪 Extra: tokenize a f-string and a docstring — where do the boundaries surprise you?

### Day 273 — `ast.parse`, `ast.dump` & `NodeVisitor`
- 🔎 Learn: AST as the parse tree; `ast.parse`, `ast.dump(..., annotate_fields=True, indent=4)`, `ast.walk`, `NodeVisitor` dispatch; docs https://docs.python.org/3/library/ast.html.
- ✍️ Code: 1) dump the AST of 10 small programs (print, loop, function, try, import). 2) a `NodeVisitor` that counts `FunctionDef`. 3) `ast.literal_eval` a dict literal safely.
- 🛠 Build: `minilint/ast_utils.py` — a `Collect` visitor exposing `(node, parent, line)` ready for rules.
- 🔁 Review: which stage does the AST live in — and what do your `visit_*` methods actually dispatch on?
- 🧪 Extra: print the AST of a generator expression vs a list comprehension; spot the difference.

### Day 274 — AST node catalog
- 🔎 Learn: nodes you'll *actually* walk: `Module, FunctionDef, AsyncFunctionDef, Import, ImportFrom, Call, Name, Attribute, Assign, AnnAssign, Return, arguments`; their fields.
- ✍️ Code: 1) list a file's imports. 2) list every `Call` with its func.*name. 3) list all `Name` loads. 4) list function definitions + their `args.args` names.
- 🛠 Build: `minilint/nodes.py` — three walkers: imports, assignments, calls; unit-check them against fixtures.
- 🔁 Review: for `len(x)`, which node is the `Call` and which the `Name`? How does `Attribute` change it?
- 🧪 Extra: use `ast.get_source_segment(src, node)` to re-print a chosen subtree.

### Day 275 — Parseable vs executable; syntax vs runtime errors
- 🔎 Learn: `SyntaxError` at compile time vs exceptions at runtime; "valid but broken" programs; why linting runs on the parse stage only.
- ✍️ Code: 1) catch a `SyntaxError` from `ast.parse`. 2) a file that parses but `IndexError`s at runtime — which phase caught which? 3) `compile("1/0",…,"exec")` succeeds, `exec` it → the error moves.
- 🛠 Build: `minilint/loader.py` — read + parse many files; on failure return a `Diagnostic`-style parse error with line/col, never crash.
- 🔁 Review: draw the pipeline and mark where each error *type* appears; what can a linter catch?
- 🧪 Extra: look up `PyCF_COMPILE_ONLY` flag and what `compile(..., flags=…)` could gate.

### Day 276 — Week 1 micro-check
- 🔎 Learn: re-read your `notes/` for week 1 — repair anything now.
- ✍️ Code: timed quiz (30 min): 8 problems on tokens, AST nodes, visitors, syntax-vs-runtime errors.
- 🛠 Build: `lexer.py`+`nodes.py` pass their fixture checks; commit everything.
- 🔁 Review: grade; <6 → redo days 271–274 and add 3 exercism AST-adjacent katas (regex/sets).
- 🧪 Extra: write a `print_ast` CLI that pretty-dumps any `.py` file's tree.

---

## Week 2 — Bytecode & objects (Days 277–282)

### Day 277 — The `dis` module: reading bytecode
- 🔎 Learn: `dis.dis`, opcode table, stack discipline, `LOAD_CONST/STORE_FAST/CALL`; docs https://docs.python.org/3/library/dis.html.
- ✍️ Code: 1) disassemble a 6-line function and trace each opcode by hand. 2) disassemble a list comprehension vs a loop — where's the difference? 3) `dis.dis` a class definition.
- 🛠 Build: `notes/bytecode.md` — glossary of the 15 opcodes you keep seeing.
- 🔁 Review: bytecode vs machine code — what actually reads and executes your bytecode?
- 🧪 Extra: `dis.show_caches` and hunt an `Instr` for a simple op sequence (preview of day 290's fix work).

### Day 278 — Frames & `function.__code__`
- 🔎 Learn: frame objects, `__code__` attributes (`co_consts, co_names, co_varnames, co_filename`), `inspect` module; docs https://docs.python.org/3/reference/datamodel.html.
- ✍️ Code: 1) print `f.__code__.co_names` and `co_consts` for an import-heavy function. 2) walk `inspect.currentframe().f_back` up a call chain. 3) read a co_filename/co_firstlineno for a parsing report.
- 🛠 Build: `minilint/code_report.py` — dump code-object stats (names, varnames, line ranges) for a module.
- 🔁 Review: frame vs function vs module — which holds the local vars? Which is recreated each call?
- 🧪 Extra: `inspect.getclosurevars` on a closure — which names come from where?

### Day 279 — `compile()`/`exec`/`eval` & namespaces
- 🔎 Learn: the builtins you can call on strings-machinery; globals/locals dicts; why `eval` of user input is a danger.
- ✍️ Code: 1) `compile(src, "<stdin>", "exec")` then exec with a *fresh* globals dict. 2) `eval("2*21")` vs exec — which returns a value? 3) `exec` two programs sharing a globals dict → observe leaks. 4) `{"__builtins__": {"…"}}` locked-down namespace.
- 🛠 Build: a `sandbox.py` util that executes a snippet in an isolated namespace (for experiments, not the linter!).
- 🔁 Review: which of `compile/exec/eval/ast.parse` does a *linter* want — and why must it never exec?
- 🧪 Extra: `eval("__import__('os').system('id')")` — then write the 2-line guard that blocks it.

### Day 280 — CPython memory: refcounts & the GC
- 🔎 Learn: reference counting (`sys.getrefcount`), why lifetimes are deterministic; `gc` for cycles; weakrefs; docs https://docs.python.org/3/library/gc.html.
- ✍️ Code: 1) `sys.getrefcount(x)` before/after aliasing. 2) build a cycle, `gc.collect()` and watch it vanish. 3) weakref dies when the strong ref does.
- 🛠 Build: `notes/memory.md` — the refcount/gc story in your own words + a diagram of a cycle.
- 🔁 Review: what does refcounting give you that a pure GC can't (prompt) — and what does the cyclic collector add?
- 🧪 Extra: `tracemalloc` — snapshot the top-3 allocations of a 1M-element list build.

### Day 281 — Dict internals peek + objects: slots & types
- 🔎 Learn: how dicts work — hash tables, collisions, insertion order; why keys must be hashable; typed objects, each instance = dict (or `__slots__`); read *CPython Internals* dict chapter.
- ✍️ Code: 1) memory-`__sizeof__` a dict/set/list of the same 1k elements. 2) two classes, one with `__slots__` — compare instance `__sizeof__()`. 3) `hash()` of int, str, tuple; what happens with a `list` key?
- 🛠 Build: a small model of open-addressing (a `LinearProbeDict`) in Python, tested against `dict`.
- 🔁 Review: why can't a `set` hold another `set` — and what does that tell you about hashability?
- 🧪 Extra: time `dict` lookups vs a linear scan on 100k keys; write the ratio in `notes/bytecode.md`.

### Day 282 — Week 2 micro-check
- 🔎 Learn: skim the `dis` + `gc` + `sys` docs you used this week.
- ✍️ Code: timed quiz (8): opcodes, co_names, exec/eval, refcounts, dict internals.
- 🛠 Build: `code_report.py` runs on 3 stdlib-adjacent files; `notes/` updated; commit.
- 🔁 Review: grade; <6 → redo days 277–280 with a second disassemble-and-trace pass.
- 🧪 Extra: use `dis` on an f-string vs concat — explain the difference you see.

---

## Week 3 — Linter core + first rules (Days 283–288)

### Day 283 — Project kickoff: spec, diagnostics, exit codes
- 🔎 Learn: `projects/09-mini-linter/spec.md` — the rule table, CLI contract, acceptance criteria; diagnostic model `{filename, line, col, rule, message}`; exit codes 0 clean / 1 issues / 2 crash.
- ✍️ Code: a `Diagnostic` dataclass; `lint_source(src, config) -> list[Diagnostic]` returning `[]` for clean code.
- 🛠 Build: `minilint` src-package + `run`/`fix` CLI stubs + `fixtures/` with 2 pass + 2 fail samples per future rule.
- 🔁 Review: why should a linter report *col* (not just line) — what does CI/editor use it for?
- 🧪 Extra: design the `--json` output schema (`{"files": [{filename, diagnostics}]}`) before you build it.

### Day 284 — W001 unused import
- 🔎 Learn: `Import`/`ImportFrom` aliasing (`import os as o`), tracking *referenced* names, `ast.NodeVisitor` for cleanup.
- ✍️ Code: implement W001: name from an import never used elsewhere in the module → flag. Handle `os.path` attribute use = used. `_`-aliases exempt.
- 🛠 Build: register W001 in a `rules.py` via a `@rule` decorator; run CLI on fixtures; assert exact line *and* col.
- 🔁 Review: what counts as "used" for `import os` but not for `import datetime` in `datetime.datetime.now()` — trace it.
- 🧪 Extra: `from x import *`: silently skip but log a diagnostic you'll revisit.

### Day 285 — W002 unused variable (scope-aware)
- 🔎 Learn: assignment vs read (`NameStore` vs `NameLoad`), function-local scope, `_`-prefixed conventions, unpacking targets.
- ✍️ Code: implement W002: asssigned but never read → warn unless name starts with `_`; skip when only written in a loop-`_`.
- 🛠 Build: track reads per scope so `x = 1; print(x)` stays silent; fixtures cover shadowing and re-binding.
- 🔁 Review: `x += 1` — is that store, load, or both? How should your walker treat it?
- 🧪 Extra: W002 over `for`-targets and `with ... as` targets.

### Day 286 — W003 print · W004 bool-identity · W005 mutable defaults
- 🔎 Learn: config-driven rules (`--allow-print`), identity comparisons to singletons, mutable default arguments — why they're traps.
- ✍️ Code: 1) W003: any `Call` to `print` flagged unless configured off. 2) W004: `x == True`/`!= False` → `x is True`-style. 3) W005: `def f(x=[])` → default is list/dict/set.
- 🛠 Build: config dict flows through `lint_source`; all three rules registered with 2 pass + 2 fail fixtures.
- 🔁 Review: `x == True` vs `x is True` — when are they *not* equivalent? (truthy ints, numpy…)
- 🧪 Extra: extend W004 to `x == None` → `x is None`.

### Day 287 — W006 bare `except` · F001 duplicate funcs · C001 complexity
- 🔎 Learn: what bare `except:` swallows, module-level name uniqueness, McCabe complexity counting `if/for/while/except`.
- ✍️ Code: 1) W006: `except:` (no tuple/name) flagged. 2) F001: two `def f` in one module. 3) C001: complexity = count of branch nodes, config `max_complexity`.
- 🛠 Build: register all three; fixtures; confirm a nested function triggers C001 at a low threshold.
- 🔁 Review: what runtime bugs does a bare `except:` *hide in production* that a linter would have surfaced?
- 🧪 Extra: run C001 on every file in this repo — count how many smoke a threshold of 5.

### Day 288 — Week 3 micro-check
- 🔎 Learn: skim the spec's acceptance criteria — which of the 7 are still red?
- ✍️ Code: timed quiz (8): AST walkers, config, W001–C001 behaviors.
- 🛠 Build: all 8 rules (W001–C001, F001) registered with pass/fail fixtures and exact line/col assertions.
- 🔁 Review: grade; <6 → redo days 283–286; re-run every rule against a fresh fixture.
- 🧪 Extra: write a `rules.json` snapshot test locking each rule's diagnostics.

---

## Week 4 — Rules E001–E002, the fix engine & plugins (Days 289–294)

### Day 289 — E001 builtin shadowing + E002 dangerous calls
- 🔎 Learn: the builtins namespace you can shadow, "dangerous call" detection (`os.system`, `eval`) and why false positives matter.
- ✍️ Code: 1) E001: assignment/def whose name collides with a builtin → flag (compare `dir(builtins)`). 2) E002: `os.system(...)` or `eval(...)` call detection, allow-listable.
- 🛠 Build: severity split — W/E/C classes in the diagnostic report and in `--json`.
- 🔁 Review: is `def print(...)` always wrong? State a case where shadowing a builtin is legitimate.
- 🧪 Extra: E001 also flags function *parameters* that shadow (`def f(list)`).

### Day 290 — The `--fix` engine (offsets, diff-verified)
- 🔎 Learn: why real tools fix at the *text* level; applying edits by byte offsets; re-linting after each fix to stay correct.
- ✍️ Code: implement fixes: W001 remove the import line, W004 rewrite `== True → is True`, W005 `x=[] → x=None`. Each fix is a (start-offset, end-offset, replacement).
- 🛠 Build: `minilint fix src/` applies only fixable rules; the spec's *diff test*: a 3-issue fixture becomes clean, verified by diff + re-lint.
- 🔁 Review: one edit shifts every later offset — how does your engine avoid corrupting the file?
- 🧪 Extra: W002 fix with safety heuristics (delete assignment only if never read anywhere).

### Day 291 — CLI polish: run/fix/`--json`, exit codes, colors
- 🔎 Learn: arg parsing, subcommands, stdout-vs-stderr discipline, ANSI colors only on a TTY; when to exit 0/1/2.
- ✍️ Code: `minilint run PATH [--rules W001,W003] [--json] [--allow-print]`; `minilint fix PATH`. Parallel to the spec's subprocess test.
- 🛠 Build: the spec's `--json` round-trip test (`json.loads(out.stdout)`), exit-code test, and a color test that disables color when piped.
- 🔁 Review: why must colors turn *off* when stdout isn't a terminal — what breaks in CI if you forget?
- 🧪 Extra: col is character-based while editors use byte offsets — split the two in the report.

### Day 292 — Plugin architecture via entry-points + rule selection
- 🔎 Learn: `pyproject.toml` entry-points, `importlib.metadata.entry_points`, late registration = a third-party rule ships without touching `minilint`.
- ✍️ Code: build a separate tiny package `myplugin==dummy` exposing one rule via `[project.entry-points."minilint.rules"]`; load it at runtime and run it.
- 🛠 Build: registration via the decorator is now also discoverable by entry-point; README "Writing a plugin" section.
- 🔁 Review: what does the plugin seam buy you that adding rules inline never could?
- 🧪 Extra: plugin rule ordering config (`priority` field), documented.

### Day 293 — Run the linter on your own old projects, file a report
- 🔎 Learn: adoption process — how ruff lands in a real repo; what a "linter report" should look like.
- ✍️ Code: run `minilint run` across 3 of your old month-1…9 projects; collect every diagnostic.
- 🛠 Build: `REPORT.md` — top 10 real issues with path:line:col and a one-line fix each; actually fix ≥3 in those old repos and re-lint.
- 🔁 Review: which rule caught the most *real bugs* (not noise) — what does that say about your habits?
- 🧪 Extra: per-project `minilint.toml` with rule selection, used on the report.

### Day 294 — Week 4 micro-check
- 🔎 Learn: skim milestone headers + fix-engine spec notes.
- ✍️ Code: timed quiz (8): builtin shadowing, fix offsets, CLI contract, entry-points.
- 🛠 Build: `--fix` diff test green; plugin loads; report from day 293 committed.
- 🔁 Review: grade; <6 → redo days 289–291 and add one more plugin demo rule.
- 🧪 Extra: fuzz the fix engine: generate 10 pathological sources; assert fixed output always re-parses.

---

## Week 5 — Parallel scan, dogfood, review & Milestone 5 (Days 295–300)

### Day 295 — Parallel file scanning + timing
- 🔎 Learn: `concurrent.futures.ThreadPoolExecutor` vs `ProcessPoolExecutor`, why file scanning parallelizes, GIL reality check.
- ✍️ Code: directory walker that lints a whole tree; measure serial vs `max_workers=4` on a 100k-LoC bundle.
- 🛠 Build: `minilint run PATH --parallel` + measured numbers (files/sec) added to the README.
- 🔁 Review: your linter is mostly C-based `ast.parse` under the GIL — why did parallelism still help? (I/O + parse release)
- 🧪 Extra: an incremental mode that skips re-linting unchanged files (hash-based cache).

### Day 296 — Dogfood: lint the linter itself + CI hook
- 🔎 Learn: dogsfooding as spec a condition; wiring a linter into CI like ruff in your own Actions.
- ✍️ Code: run `minilint run` on `minilint/`'s own source → fix until *0 issues at default settings*.
- 🛠 Build: GitHub Actions job that runs minilint (alongside pytest/mypy/ruff); push a broken rule to watch it go red.
- 🔁 Review: which issue did dogfooding force you to fix in your *own* preferred style?
- 🧪 Extra: add a pre-commit hook that runs minilint on staged files.

### Day 297 — Code-review rubric + README
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row on `minilint`.
- ✍️ Code: fix anything scoring <4 (edge cases, docstrings, complexity).
- 🛠 Build: README: install, usage examples, full rules table, plugin guide, exit codes, perf numbers.
- 🔁 Review: which rubric row is hardest to satisfy for a *tooling* project — and how did you raise it?
- 🧪 Extra: add `CONTRIBUTING.md` telling someone how to add a rule in 15 lines.

### Day 298 — Buffer / community day
- 🔎 Learn: 30 min — ruff's docs on "Rules" and "Configuration" (the real gear you reimplemented).
- ✍️ Code: 2 exercism katas (any difficulty) you haven't touched.
- 🛠 Build: leftover fixes; fill any fixture gap you noticed.
- 🔁 Review: one-page month-10 recap — the compiler mental model in 10 lines.
- 🧪 Extra: cross-post your `REPORT.md` on r/learnpython and ask for feedback on a rule.

### Day 299 — Final polish
- 🔎 Learn: re-read the spec acceptance criteria checklist and `checkpoints/milestone-05.md` exit criteria.
- ✍️ Code: full run: `pytest`, `mypy --strict`, `ruff check . && ruff format --check`; confirm 2 pass + 2 fail fixtures per rule and exact line/col assertions.
- 🛠 Build: final commit; CI green; README badges; `git tag` prepared for tomorrow.
- 🔁 Review: pick your *weakest* rule — does it have a test that would catch a future break?
- 🧪 Extra: a `hypothesis`-style property: any fix leaves the fixed source parseable.

### Day 300 — **MILESTONE 5** (full-day checkpoint)
- 🔎 Learn: open `checkpoints/milestone-05.md` and follow it from top to bottom.
- ✍️ Code: complete the timed task — write rule `E003` (unused argument) with pass/fail fixtures and exact line/col; bonus: the described `--fix`.
- 🛠 Build: walk every exit criterion: ≥10 rules, 2+ with `--fix`, fixtures per rule, `--json` parseable, dogfood 0 issues, plugin loads, report committed, ruff+mypy clean. `git tag milestone-5`.
- 🔁 Review: self-assess the 5 rubric rows (1–5); write the retrospective; note the Year-2 thread: "how do ruff-style tools do source rewrites?"
- 🧪 Extra: record a 3-minute screencast: run, `--fix`, plugin load, `--json` — your DevTools demo reel.

## ✅ Month 10 checkpoint
- [ ] All 11 rules (W001–E002) implemented: 2 pass + 2 fail fixtures each, exact line/col asserted.
- [ ] CLI `run/fix/--json/--rules` contract works; exit codes 0/1/2; `--json` round-trip test green.
- [ ] `--fix` engine diff-verified; plugin loads via entry-points with a demo third-party rule.
- [ ] `minilint` on its own source = 0 issues at defaults; CI (pytest + mypy + ruff + minilint) green.
- [ ] `REPORT.md` from 3 old projects with ≥10 real issues; ≥3 fixed and re-linted.
- [ ] `git tag milestone-5` pushed; retrospective written.

## 📚 This month's resources
- tokenize: https://docs.python.org/3/library/tokenize.html · ast: https://docs.python.org/3/library/ast.html · dis: https://docs.python.org/3/library/dis.html · gc: https://docs.python.org/3/library/gc.html
- ruff (the gear you reinvented): https://docs.astral.sh/ruff/
- *Crafting Interpreters* (free): https://craftinginterpreters.com · *CPython Internals* (Anthony Shaw) — from `roadmap/resources.md`.
- Beazley, "Build Your Own Python" (PyCon talk) — in `roadmap/resources.md` videos list.
- pytest: https://docs.pytest.org/ · uv: https://docs.astral.sh/uv/ · mypy: https://mypy-lang.org/