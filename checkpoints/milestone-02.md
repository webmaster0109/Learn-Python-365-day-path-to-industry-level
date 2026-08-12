# Milestone 2 — "Ship a Tested, Packaged CLI Tool"

**When: end of month 3 (program day 90)** · Pre-condition: `word-frequency` project polished, ruff wired in.

## Exit criteria
- [ ] `pip install -e .` works; console script `wfa` runs.
- [ ] stdin mode, `top`, `stats`, `compare`, `search` all function.
- [ ] `.py` typing: every public function typed; `mypy` on the package passes.
- [ ] `pytest` green (incl. unicode/punctuation cases); `ruff check` clean.
- [ ] The Word Frequency Analyzer can *self-analyze* a corpus of ≥ 1MB without blowing memory (generators working).
- [ ] `git log` shows a tagged `milestone-2`.

## Timed task (90 minutes, closed-book except stdlib)
Write a small **log-tail analyzer**: read a text file of lines `2026-08-13 10:02:03 ERROR something`, print per-level counts, the 5 most frequent messages, and the last occurrence time of each level. Requirements: a generator for reading big files, `Counter`, typed + documented + tested (write 3 tests).

## Self-assessment rubric
| Skill | 1 | 3 | 5 | Score |
|---|---|---|---|---|
| OOP | classes are dicts with extra steps | reasonable models, clear state | right abstractions, limited state, small APIs |
| Exceptions | broad catches | specific, chained, informative | error strategy documented; `raise … from` tells the story |
| Generators/comprehensions | copy-pasted loops | used correctly + explained | chosen over loops *with reason*; laziness respected |
| Testing | smoke script | pytest with fixtures + parametrize | tests fail *meaningfully*; behavior locked |
| Tooling | raw script | pytest+mypy+ruff configured | `pyproject.toml` + console script + CI wiring begun |

## What to do if you scored low
- <3 on **OOP**: replay month-2 with a tiny rewrite of the flashcards app as classes (1 day), re-read Effective Python items 22–26.
- <3 on **generators/unpacking**: build the day-65 "chunks" kata from scratch 3 times until memorized.
- <3 on **typing tooling**: set `mypy --strict` on a *small* file and make it pass, then grow.

## Retrospective
Which month-2/3 idiom changed how I write code? What did `mypy` catch that a runtime test didn't? Am I on pace with the daily-formula timings (note: spent more/less than planned on 🛠 vs ✍️)?