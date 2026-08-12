# Projects — the portfolio pipeline

Ten projects, one per month (11–12 share the capstone). Each has a **spec** with learning goals, architecture guidance, acceptance criteria, and a **tests/** skeleton. The month files reference these specs daily via the `🛠 Build` step.

## The pipeline

| # | Project | Month | Spec | Why it matters |
|---|---|---|---|---|
| 1 | 🎮 Text Adventure | 1 | [spec](01-text-adventure/spec.md) | Logic, data structures, files, "ship a game". |
| 2 | 🃏 Flashcards CLI | 2 | [spec](02-flashcards-cli/spec.md) | OOP, persistence, first pytest. |
| 3 | 📊 Word Frequency Analyzer | 3 | [spec](03-word-frequency/spec.md) | collections, generators, packaging. |
| 4 | 🚦 Rate Limiter library | 5 | [spec](04-rate-limiter/spec.md) | algorithms, thread-safety, library craft. |
| 5 | 🧵 Mini Task Queue | 6 | [spec](05-task-queue/spec.md) | async, workers, retries, brokers. |
| 6 | 📝 Notes REST API | 7 | [spec](06-notes-api/spec.md) | web, auth, tests, Docker. |
| 7 | 🗄 SQL Query Builder / Mini ORM | 8 | [spec](07-mini-orm/spec.md) | SQL, drivers, from-scratch ORM. |
| 8 | 🧹 Scheduled data pipeline | 9 | [spec](08-data-pipeline/spec.md) | scraping, pandas, ETL, scheduling. |
| 9 | 🔍 Mini Linter | 10 | [spec](09-mini-linter/spec.md) | AST, static analysis, plugins. |
| 10 | 🚀 Capstone service | 11–12 | [spec](10-capstone/spec.md) | everything, production-style. |

## Common standards (every project)

1. **Own repo**: `python-projects/` with one git repo per project (or one repo with root-level folders — pick one and stay consistent).
2. **Runnable**: `README.md` explains what it is, how to install, and how to run.
3. **Tested**: `pytest tests/` is green when you close the month. The `tests/` skeleton in each spec is your *contract* — the daily `🛠` steps are "make the next test pass".
4. **Structured** (from month 4): `pyproject.toml`, src-layout, typed signatures, ruff-clean.
5. **Committed**: last day of the month is a tagged release commit (`v0.1`, `milestone-1`, …).
6. **Reviewed**: on ship day, run `checkpoints/code-review-rubric.md`.

## Time-boxing rule
The project is the sponge for the month's learning, not a weekend cram. Spend it on **scheduled daily 60-minute blocks**, never more than 2h/day. If you finish early, do the `🧪 Extra` stretch features — they're the interview stories.