# Code-Review Rubric (use on every project ship day)

Rate each item 1–5 (`1` = not done/worse than a script, `3` = solid and professional, `5` = you'd ship it to production and defend it in review). **< 3 on anything → fix it this week or note it as a month-2 target.**

## Correctness
| Item | 1 | 3 | 5 |
|---|---|---|---|
| Handles edge cases | crashes on empty input | empty/None/EOF handled | boundary + race conditions covered |
| Error handling | bare `except: pass` | specific exceptions | raised-with-context, logged, user-friendly |
| Results | demo only | spot-checked | property/contract tests prove it |

## Design
| Item | 1 | 3 | 5 |
|---|---|---|---|
| Functions/classes | 1 giant `main()` | small functions, named well | single-responsibility pieces, testable in isolation |
| Coupling | global state everywhere | clear inputs/outputs | dependency injection, interfaces for change |
| Data modeling | parallel lists | dicts/tuples | typed classes/dataclasses, no magic strings (where they matter) |

## Readability & maintenance
| Item | 1 | 3 | 5 |
|---|---|---|---|
| Naming | `x`, `tmp`, `data2` | descriptive | matches domain (names tell the story) |
| Complexity | 500-line functions | functions <40 lines | complexity gated by your own linter (`C001`!) |
| Documentation | no docstrings | docstring per public function | module/design docs + README: "why" not just "what" |

## Testing (graded as real coverage, not line-count)
| Item | 1 | 3 | 5 |
|---|---|---|---|
| Coverage | no tests | happy path only | edge cases + failure injection |
| Isolation | depends on network/globals | single test hits one behavior | fixtures/mocks/DI make tests fast + deterministic |
| Meaning | tests for fun | tests catch regressions | tests *define* the acceptance criteria |

## Professionalism
| Item | 1 | 3 | 5 |
|---|---|---|---|
| Version control | no commits | daily commits with decent messages | feature commits + branches + tags + clean history |
| Tooling | scripts row | black/ruff clean | typed (`mypy`-clean) + linted + CI that blocks merge |
| Performance | naive but fine | conscious of complexity | measured, profiled where it matters, documented |

## Retrospective battery (answer in writing, 5 minutes)
1. What would I do differently if I redid this project from scratch?
2. Which error did I make the most? How do I stop repeating it?
3. What are my 3 best lines/sections — and why?
4. What would a senior engineer flag first in a review of this code?
5. Did any part of this project feel like "pressure I invented"? (deadlines you set, scope creep) — how to avoid next month?