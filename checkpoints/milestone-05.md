# Milestone 5 — "A Linter That Outrocks a Script"

**When: end of month 10 (program day 300)** · Pre-condition: month-9 pipeline shipped; Python internals (AST/tokenize) studied.

## Exit criteria
- [ ] ≥ 10 rules implemented; 2+ with working `--fix`; fixtures per rule (pass+fail).
- [ ] Exact line/col diagnostics; `--json` output parseable.
- [ ] `minilint` on `minilint`'s own source → 0 issues at default settings.
- [ ] Plugin loading via entry-points works with a demo third-party rule.
- [ ] Ran against 3 of your old projects and filed a markdown report of what it found.
- [ ] `pytest` green; ruff+mypy clean.

## Timed task (90 minutes)
Given the AST `ast.FunctionDef`, write a rule `E003 unused-argument` (arguments never referenced in the body) with a fixture pair (pass/fail) and exact line/col assertions. Bonus 20 min: a `--fix` that prefixes the arg with `_unsed_` (silly but legal).

## Self-assessment rubric
| Skill | 1 | 3 | 5 | Score |
|---|---|---|---|---|
| AST literacy | guessed at nodes | fluent `Visitor` walks | compiler-lever knowledge (token/parse/compile) usable |
| Rule engine | if-chain mess | pluggable registry | entry-point extensibility + config schema |
| Fix engine | naive regex | safe string edits with offsets | diff-verified; non-fixable rules skipped safely |
| Tooling UX | CLI "works" | exit codes + colors + `--json` | CI-ready; runs fast on 100k LoC |
| Systems instinct | lints one file | parallel scan | incremental/repo-aware architecture notes |

## What to do if you scored low
- <3 on **AST**: do 10 "print the AST of X" drills from month-10 day 1 and inspect with `ast.dump(annotate_fields=True)`.
- <3 on **plugin/fix**: hold a mini office-hours: write one rule both as (a) function and (b) plugin; delete yours and re-add it next week.
- <3 on **speed**: add `concurrent.futures.ThreadPoolExecutor` scanning, compare timings, write the numbers in the README.

## Retrospective
You now read tools like ruff differently — what do you still not understand about how real linters handle "source code rewrites"? Note it; it's a Year-2 research thread.