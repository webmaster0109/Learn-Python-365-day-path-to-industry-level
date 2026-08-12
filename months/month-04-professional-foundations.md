# Month 4 — Professional Foundations (Days 091–120)

> Theme: **Ship like a professional.** By the end of this month your workflow matches a working backend team: git collab, packaging, testing rigor, typing, linting, CI.

**Program days:** 091–120 · **Project:** 📦 `textutils` (small library — spec inline below) · **Checkpoint:** month-end self-check

## 🎯 Goals
- Collaborative git: branches, PRs, merge strategies, rebasing `main`.
- Reproducible environments & packaging (`uv`, `pyproject.toml`, wheel).
- Test rigor: fixtures at the right scope, `parametrize`, mocks where they belong.
- Static quality: `mypy`, `ruff`, pre-commit, and a GitHub Actions CI that blocks merges.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 91–96 | git & GitHub collaboration |
| 2 | 97–102 | Environments & packaging |
| 3 | 103–108 | pytest mastery |
| 4 | 109–114 | Typing, linting, pre-commit & CI |
| 5 | 115–120 | `textutils` v1.0 ship |

## 📦 Project — `textutils`
The *perfect* small library to learn packaging on. Ship, install, test, publish.
```python
from textutils import slugify, truncate, wrap_columns, pluralize, title_case, mask

slugify("Hello, World!")       # -> "hello-world"
truncate("x"*200, max_len=40)  # -> "xxxx…xxxx (200 chars)"
mask("sanjubross@gmail.com")   # -> "sanj***@gmail.com"
```
Acceptance criteria (all before day 120):
- [ ] src-layout package, `pyproject.toml`, console helper `textutils` (demo or `slugify` CLI).
- [ ] Every public function typed + documented + tested (edge cases: empty, None, unicode).
- [ ] Published installable wheel + a GitHub Actions CI that runs pytest/mypy/ruff and blocks on failure.
- [ ] One real feature was developed on a branch → PR → review → merge (not pushed to `main`).

---

## Week 1 — git & GitHub collaboration (Days 91–96)

### Day 91 — Branches & merge history
- 🔎 Learn: `git branch`, `checkout -b`, `merge`, merge vs rebase, why feature branches; git book §3.
- ✍️ Code: textutils repo: create `feature/slugify`, commit 3 commits, merge with `--no-ff`; look at `git log --graph`.
- 🛠 Build: set up the `textutils` repo + `README` skeleton on `main`.
- 🔁 Review: when would you *ever* want to merge `main` into a feature branch?
- 🧪 Extra: `git merge --abort` — get yourself out of a conflict safely.

### Day 92 — Pull requests & code review etiquette
- 🔎 Learn: GitHub flow; PR anatomy (title, description, checklist); review comments that help; docs: https://docs.github.com/en/pull-requests.
- ✍️ Code: open a WIP PR for `textutils`; approve your own with a review comment; merge.
- 🛠 Build: branch naming convention (`feature/`, `fix/`, `chore/`) adopted.
- 🔁 Review: what makes a PR *reviewable* (size, scope, test coverage)?
- 🧪 Extra: review a stranger's merged PR on a popular repo — read what seniors comment on.

### Day 93 — Handling conflicts like an adult
- 🔎 Learn: why conflicts happen; resolving in the editor; `git mergetool`, `rebase -i` interactivity.
- ✍️ Code: craft a deliberate conflict on the same file, resolve it, commit the merge.
- 🛠 Build: add `LICENSE` (MIT) + `.gitignore` (`__pycache__`, `.venv`, `dist/`) — merge via `chore/` branch.
- 🔁 Review: conflict resolution — when to keep theirs / ours / both?
- 🧪 Extra: `git diff` vs `git diff --word-diff` for doc-heavy files.

### Day 94 — History hygiene: rebase & squash
- 🔎 Learn: `git rebase -i`, squash, amend (draft/squad patterns), never-force-on-shared; git book §7.6.
- ✍️ Code: squash 5 tiny commits into a logical one; rewrite 1 commit message.
- 🛠 Build: history for `textutils` tells a clean story; `git log --oneline` = README.
- 🔁 Review: why is "rewrite history before it leaves your machine" the rule?
- 🧪 Extra: `git reflog` — your safety net; recover a deleted commit.

### Day 95 — Remotes, forks & tags
- 🔎 Learn: `git remote`, `fetch/pull/push`, `pull --rebase`, tags, semver; git book §2.5 + §2.6.
- ✍️ Code: version-tag practice `v0.1.0`; create a fork and clone it; upstream workflow.
- 🛠 Build: tag `textutils@v0.1.0` (you'll bump it next week).
- 🔁 Review: `git pull` vs `git pull --rebase` when you work alone — same?
- 🧪 Extra: `git tag -a` annotated vs lightweight; `git push --tags`.

### Day 96 — Week 1 micro-check
- 🔎 Learn: skim git book §3.1–3.6.
- ✍️ Code: git quiz (8): branch commands, conflict, rebase, tags, remote.
- 🛠 Build: confirm branch-protection on GitHub (require PR + checks on `main`).
- 🔁 Review: grade; <6 → redo days 91–94 with a throwaway repo until it's reflexive.
- 🧪 Extra: git aliases: `git lg`, `git s`, `git undo`.

---

## Week 2 — Environments & packaging (Days 97–102)

### Day 97 — `uv` full workflow
- 🔎 Learn: `uv init`, `uv add/remove/sync`, `uv lock`, `uv run`, lockfiles & reproducibility; https://docs.astral.sh/uv/
- ✍️ Code: `uv init textutils && uv add --dev pytest ruff mypy` and structure the package.
- 🛠 Build: `pyproject.toml` with name/version/description/authors/licenses + `[project]` deps.
- 🔁 Review: what's actually in a lockfile, and why commit it?
- 🧪 Extra: `uv tree` — read your dependency graph.

### Day 98 — Packaging: src-layout, metadata, entry points
- 🔎 Learn: PEP 621 metadata, src-layout rationale, `[project.scripts]`, build backends; Python Packaging User Guide: https://packaging.python.org/
- ✍️ Code: `[project.scripts] textutils = "textutils.cli:main"`; build a wheel; install into a fresh venv.
- 🛠 Build: `textutils` console command works anywhere after `uv sync`.
- 🔁 Review: why src-layout over flat? (import pollution, tooling, tests)
- 🧪 Extra: `uv build` + `twine check dist/*` — pre-publish validation.

### Day 99 — Semantic versioning & release process
- 🔎 Learn: SemVer rules (MAJOR.MINOR.PATCH), pre-releases, changelog hygiene; https://semver.org/
- ✍️ Code: bump to `v0.2.0` for a backward-incompatible change you invent, `v0.2.1` for a fix.
- 🛠 Build: write a `CHANGELOG.md`; tag releases; `git tag` matches (`pyproject`) matches changelog.
- 🔁 Review: when must a change bump MAJOR — and do you feel the discipline?
- 🧪 Extra: automatic version from `setuptools_scm` — `__version__` from git tags.

### Day 100 — Dependencies: pinning vs ranges
- 🔎 Learn: `>=`, `~=`, exact pins; why ranges for apps vs libraries; the "upper bound" debate; pip docs.
- ✍️ Code: give `textutils` a runtime dep (use `typing_extensions`? or none — justify); set dev pins.
- 🛠 Build: `uv lock` regenerated; CI installs from the lock.
- 🔁 Review: for a *library*, why not pin exact versions?
- 🧪 Extra: `pip-tools`/`uv` compile — how lockfiles get made in mature projects.

### Day 101 — Virtual environments understood
- 🔎 Learn: what a venv actually is (bin/, site-packages/, pyvenv.cfg), PATH resolution; Python docs "venv".
- ✍️ Code: create venv by hand (`python -m venv`), activate, install, run; then destroy it.
- 🛠 Build: `.venv` in `.gitignore`; README shows exactly one install command.
- 🔁 Review: why don't we `pip install` globally anymore?
- 🧪 Extra: `which python` inside/outside the venv — explain the difference.

### Day 102 — Week 2 micro-check
- 🔎 Learn: skim the Python Packaging User Guide "Packaging and distributing projects".
- ✍️ Code: quiz (8): uv, pyproject, scripts, semver, venv.
- 🛠 Build: `textutils` installs + runs + is built as a wheel; commit + tag `v0.2.0`.
- 🔁 Review: grade; <6 → redo days 97–100; rebuild the wheel until it's muscle memory.
- 🧪 Extra: publish to TestPyPI and `pip install` it from there.

---

## Week 3 — pytest mastery (Days 103–108)

### Day 103 — Fixture scopes & the art of setup
- 🔎 Learn: textutils test plan; fixture `scope` matrix (function/class/module/session), yield fixtures, `autouse`; pytest docs "Fixtures".
- ✍️ Code: 1) `tmp_path` for file-based funcs. 2) a session-scoped fixture shared across tests. 3) an autouse fixture capping test time.
- 🛠 Build: `tests/conftest.py` holding the shared fixtures.
- 🔁 Review: rule of thumb for scope choice; when a fixture should NOT be `function`.
- 🧪 Extra: fixture depending on fixtures — compose `two_files(tmp_path)`.

### Day 104 — `parametrize` at scale
- 🔎 Learn: more params generators, `ids`, indirect, combos; pytest docs "Parametrized test functions".
- ✍️ Code: 1) truncate tested across 12 inputs+ids. 2) two-arg `parametrize` combos. 3) `params` from a module constant.
- 🛠 Build: every `textutils` function gets ≥3 parametrized cases (empty/typical/boundary).
- 🔁 Review: how do good `ids` make failures *tell you what broke*?
- 🧪 Extra: `pytest -k "truncate and not long"` — selecting tests by expression.

### Day 105 — Mock objects done right
- 🔎 Learn: `patch`, `patch.multiple`, context managers, `spec`, when mocks signal design smell; unittest.mock docs + pytest `monkeypatch`.
- ✍️ Code: 1) patch `textutils.net.fetch` in a test. 2) `monkeypatch.setattr` a function arg default. 3) a test asserting *how many times* a dep was called.
- 🛠 Build: an `smtp`-ish local mock for a "notify" feature inside textutils? If real code has no I/O edges yet, keep tests I/O-free — note that choice.
- 🔁 Review: "mock the boundary, not the behavior" — give both examples.
- 🧪 Extra: `ensure_dep_open(fetch)` — a hand-rolled fake instead of mock, and why that's sometimes better.

### Day 106 — Property-based & random testing
- 🔎 Learn: why random inputs find what hand-written cases miss; `hypothesis` basics (or a DIY property loop).
- ✍️ Code: 1) property: `slugify(clean_text(x)) == clean_text(slugify(x))`. 2) `truncate` never exceeds `max_len`. 3) `mask` never leaks email prefix beyond allowed.
- 🛠 Build: a `test_properties.py` with `hypothesis` on the pure functions.
- 🔁 Review: what makes a good *property* (vs a random one-off check)?
- 🧪 Extra: seed the fuzzer, reproduce a failure from the saved counterexample.

### Day 107 — Coverage: measuring what's untested
- 🔎 Learn: `coverage.py` + pytest-cov, coverage as a *directional* tool; https://coverage.readthedocs.io/
- ✍️ Code: run coverage; find the 3 least-tested branches; add tests.
- 🛠 Build: cover >90% lines for `textutils`; document the uncovered edge in the README.
- 🔁 Review: why is 100% line coverage not 100% confidence?
- 🧪 Extra: branch coverage (`--cov-branch`) — differences in what you now test.

### Day 108 — Week 3 micro-check
- 🔎 Learn: skim pytest docs "Good Integration Practices" (conftest, structure).
- ✍️ Code: quiz (8): scope, parametrize, mock, property, coverage.
- 🛠 Build: suite ≥ 40 tests; `--cov` ≥ 90%; commit `test: awesome week`.
- 🔁 Review: grade; <6 → redo days 103–105; add 2 hypothesis properties.
- 🧪 Extra: make a flaky test (one that sleeps) — then make it deterministic.

---

## Week 4 — Typing, linting, pre-commit & CI (Days 109–114)

### Day 109 — `mypy` at `--strict`
- 🔎 Learn: mypy strict flags, `Any` leaks, generics `TypeVar`, `overload`; https://mypy-lang.org/
- ✍️ Code: take `textutils` to `strict`; fix every `Any` and missing return type.
- 🛠 Build: `mypy` command in `pyproject` (`[tool.mypy] strict = true`).
- 🔁 Review: what does adding a `TypeVar` buy you vs `list[Any]`?
- 🧪 Extra: `reveal_type(mask(...))` — the mypy debugger.

### Day 110 — `ruff` rules for real code
- 🔎 Learn: rule categories (E/F/W/B/I/UP/PYI/S), ignores, `# noqa`; ruff docs "Rules".
- ✍️ Code: enable `E,F,W,B,I,UP` + a subset of `S`; fix with `--fix`; add `noqa` only where argued.
- 🛠 Build: `[tool.ruff]` section; `ruff format` + `ruff check` both in scripts.
- 🔁 Review: which ruff rule changed how you *write* code, not just how it looks?
- 🧪 Extra: check `.pyi` stubs? (skip) — instead: `ruff rule W605` — read the docs page.

### Day 111 — pre-commit: quality as a gate
- 🔎 Learn: pre-commit framework, hooks (ruff, mypy via pre-commit-mirror or via action), `rev` pinning; https://pre-commit.com/
- ✍️ Code: `.pre-commit-config.yaml` with ruff + format hooks; run `pre-commit install`.
- 🛠 Build: a commit that breaks lint → hook blocks you → fix → passes.
- 🔁 Review: hooks for personal repos vs CI on shared repos — who enforces what?
- 🧪 Extra: hook that runs *only* ruff on staged files — why filter staged?

### Day 112 — GitHub Actions CI
- 🔎 Learn: workflow YAML, triggers (push/PR/cron), matrix, upload-artifact; https://docs.github.com/en/actions.
- ✍️ Code: `.github/workflows/ci.yml`: uv setup → install → pytest → mypy → ruff → coverage.
- 🛠 Build: push a deliberately failing test to see CI show red, then green.
- 🔁 Review: what's the difference between CI running tests and CI *enforcing* them? (branch protection!)
- 🧪 Extra: add a `docs` job building your README with mkdocs (optional if time-boxed).

### Day 113 — The README as documentation
- 🔎 Learn: README anatomy (badges, quickstart, usage, API, contributing, license); docs best practices.
- ✍️ Code: rewrite `textutils` README with badges (CI, coverage), copy-pasteable example, Table of Contents.
- 🛠 Build: README = the marketing page for this repo.
- 🔁 Review: what would a stranger need to contribute *their first PR* from your README?
- 🧪 Extra: add `docs/usage.md` + `docs/api.md`; link from README.

### Day 114 — Week 4 micro-check
- 🔎 Learn: skim ruff + pre-commit + Actions docs.
- ✍️ Code: quiz (8): mypy, ruff, hooks, CI.
- 🛠 Build: CI green; branch protection on `main`; `git tag v0.3.0`.
- 🔁 Review: grade; <6 → redo days 109–111; delete and re-add pre-commit once.
- 🧪 Extra: make CI faster: cache deps; read the cache docs and measure.

---

## Week 5 — textutils v1.0 ship (Days 115–120)

### Day 115 — Feature sprint on a branch (the full professional round-trip)
- 🔎 Learn: plan one real feature as a spec (name it, behavior, edge cases, tests-first).
- ✍️ Code: implement tests first (red), then code (green), on `feature/<name>`.
- 🛠 Build: PR with description; run CI; review with the rubric; merge with squash.
- 🔁 Review: how did TDD-on-a-branch feel vs "code then tests"?
- 🧪 Extra: use `git commit --amend` on a typo'd message pre-merge.

### Day 116 — v1.0 hardening
- 🔎 Learn: adversarial input day — Unicode, `None`, `""`, huge strings, weird whitespace.
- ✍️ Code: add the brutal cases to `truncate`/`slugify` tests; fix what fails.
- 🛠 Build: run `hypothesis` longer (larger example numbers).
- 🔁 Review: write the list of "things that could silently be slow" — profile them.
- 🧪 Extra: `cProfile` on `slugify` 1M times; micro-optimize the hot line.

### Day 117 — Docs & changelog for v1.0
- 🔎 Learn: semantic release notes for end-users (breaking changes section, migration guide).
- ✍️ Code: `CHANGELOG.md` v1.0 entry; docstrings for the final API; doc-tests for examples.
- 🛠 Build: `README` badges all green; `docs/` organized.
- 🔁 Review: read your README aloud as a stranger — where do you stumble?
- 🧪 Extra: verify examples in docs run (`doctest`) — `python -m doctest README.md`? (no; use code blocks in `docs/api.md`).

### Day 118 — Code review day
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row on `textutils`.
- ✍️ Code: fix <3 items now; answer the 5 retrospective questions.
- 🛠 Build: final commit; tag `v1.0.0`.
- 🔁 Review: which row is your weakest this month? write it on a card for month 5.
- 🧪 Extra: review a friend's or public repo's PR — apply the rubric to *their* code.

### Day 119 — Buffer & community day
- 🔎 Learn: 30 min — read "Building High-Quality Python Packages" (hynek.me) highlights.
- ✍️ Code: 2 exercism katas; rebuild the wheel blind.
- 🛠 Build: leftover fixes.
- 🔁 Review: write the one-page month-4 recap (tools you now use daily).
- 🧪 Extra: publish `textutils` to real PyPI (or TestPyPI) if you're comfortable — first published line of code.

### Day 120 — Month checkpoint
- 🔎 Learn: goals at top of file — check each; re-read `checkpoints/milestone-02.md` (done at day 90) and note how far you've come since.
- ✍️ Code: full matrix run: `uv run pytest -q && uv run mypy && uv run ruff check && uv run ruff format --check`.
- 🛠 Build: `git tag v1.0.0` final; CI badge green; repo public (optional).
- 🔁 Review: self-score: git collab / packaging / testing / tooling rows (1–5). Note targets for month 5 (the Rate Limiter library — the test of these foundations).
- 🧪 Extra: create a GitHub issue template + PR template for the repo.

## ✅ Month 4 checkpoint
- [ ] `textutils` v1.0.0 shipped: wheel installable, ≥40 tests, ≥90% cov, mypy strict, ruff clean.
- [ ] At least one PR merged through review (not pushed direct).
- [ ] CI on GitHub Actions green; branch protection on `main`.
- [ ] `CHANGELOG.md` + README badges + tagged releases.
- [ ] Your daily-writer habit now runs `uv run` scripts, not bare `python`.

## 📚 This month's resources
- git book: https://git-scm.com/book/en/v2 (§3, §7, §10)
- Python Packaging User Guide: https://packaging.python.org/
- uv docs: https://docs.astral.sh/uv/ · ruff: https://docs.astral.sh/ruff/ · pre-commit: https://pre-commit.com/
- GitHub docs (Actions, PRs): https://docs.github.com/en · SemVer: https://semver.org/
- Books: *Expert Python Programming* (ch. on packaging/tooling), *Python Distilled* (ch. on tools).