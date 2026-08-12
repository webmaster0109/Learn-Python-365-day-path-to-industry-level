# Milestone 1 — "Ship a Working Text Adventure"

**When: end of month 1 (program day 30)** · Pre-condition: month-1 quizzes all graded.

## Exit criteria (all must hold)
- [ ] The game runs start-to-finish: play, collect the artifact, escape → win screen.
- [ ] Save/load works across a *restart of the process*.
- [ ] Garbage input (random keystrokes, empty lines, `go zzz`) never crashes.
- [ ] `pytest tests/` green; `git tag milestone-1` exists.
- [ ] ≥ 20 commits since day 1.

## Timed task (60 minutes, closed-book except stdlib docs)
Build a small **ATM simulator** CLI with: a balance, `deposit`, `withdraw` (reject overdraw), `history` (last 10 ops), `quit` and password (…any 4-digit PIN) — plain functions + dict, files optional. Requirements: no unhandled `ValueError` from bad input, one clear function per concern, docstrings.

## Self-assessment rubric (score 1–5 each)
| Skill | 1 | 3 | 5 | Your score |
|---|---|---|---|---|
| Control flow & inputs | loops run, but crashes on odd input | all paths handled | handles malformed input gracefully + never blocks |
| Functions & scope | single mega-function | 5–8 small functions | functions are pure-ish, testable, clearly named |
| Data structures | parallel lists galore | dicts/tuples where obvious | clean room-graph/inventory models fit the problem |
| Files & errors | save/load manual test only | round-trip tested | failure modes (corrupt file) handled and logged |
| git discipline | commits exist | meaningful messages, daily | history tells the story; tagged milestone |

**Overall excitement is not graded — but it matters.** If the game bored you, that's your signal: future months lean into ambition.

## What to do if you scored low
- <3 on **control flow/data**: redo month-1 weeks 1–4 with 2 exercism katas/day until day 6 of month 2, then re-take the timed task.
- <3 on **git**: redo day 7 material; set a phone reminder "commit before bed".
- <3 on **files/errors**: rebuild save/load with `with` + specific exceptions; add a corrupt-file test.
- Otherwise: note 3 weaknesses, fold them into the month-2 flashcard deck, move on. **Perfect is the enemy of a finished year.**

## Retrospective (write 6–10 lines)
What surprised me this month? What part took double the expected time? What am I *now* confident I can teach to a beginner?