# Learn Python — a 4–5 h/day, 365-day path to industry level

A personalized one-year curriculum for someone who knows *a little* Python and wants to be **industry-ready** by the end: daily exercises, real mini-projects, milestone checkpoints, and curated resources. Optional CLI tracker included.

## Quick start (today)

```bash
git init && git add . && git commit -m "start: Python year plan"   # if you wish to track along
python tools/tracker.py start                                       # set your anchor date
python tools/tracker.py                                             # shows day 1 → open the month file
```

Then open `months/month-01-core-fundamentals.md` and follow **Day 1**.

## Program structure

```
Learn/
├── README.md                    ← you are here
├── roadmap/                     ← the plan
│   ├── 00-overview.md           ← daily formula, rhythm, how to use (READ FIRST)
│   ├── 01..04-phase-*.md         ← 12 months, 4 phases
│   └── resources.md              ← books, docs, courses, communities
├── months/                      ← the actual daily plans
│   ├── month-01-core-fundamentals.md    (days 001–030)
│   ├── ... 12 files, one per month ...  (days 001–365)
├── projects/                    ← 10 project specs + test skeletons
│   ├── 01-text-adventure … 10-capstone
├── checkpoints/                 ← milestone self-assessments + rubric
└── tools/                       ← CLI tracker (stdlib only) + tests
    ├── tracker.py
    └── tests/test_tracker.py
```

## The daily formula (each `🔎 ✍️ 🛠 🔁 🧪` day)

| Block | Time | What |
|---|---|---|
| 🔎 Learn | 45 min | read/watch the day's topic |
| ✍️ Code | 90 min | 2–4 concrete exercises |
| 🛠 Build | 60 min | one step on the month's project |
| 🔁 Review | 30 min | recall + flashcards + fix yesterday |
| 🧪 Extend | 30 min | optional stretch / community / blog |

Full details: `roadmap/00-overview.md`.

## Project pipeline (the portfolio)

| # | Project | Month | Category |
|---|---|---|---|
| 1 | 🎮 Text Adventure | 1 | game / logic |
| 2 | 🃏 Flashcards CLI | 2 | CLI + persistence |
| 3 | 📊 Word Frequency Analyzer | 3 | data structures + packaging |
| 4 | 🚦 Rate Limiter library (from scratch) | 5 | algorithms, thread-safety |
| 5 | 🧵 Mini Task Queue (Celery-style) | 6 | concurrency + async |
| 6 | ❤️ Notes REST API | 7 | web + auth + Docker |
| 7 | 🗄 SQL Query Builder / Mini ORM | 8 | SQL + drivers |
| 8 | 🧹 Scheduled data pipeline | 9 | scraping + pandas + ETL |
| 9 | 🔍 Mini Linter | 10 | AST / static analysis |
| 10 | 🚀 Capstone service | 11–12 | everything, production-style |

## Milestone checkpoints

Ends of months **1, 3, 6, 8, 10, 12** — see `checkpoints/milestone-01.md` … `checkpoints/milestone-06.md`. Each has an **exit rubric (1–5)**, a checklist, an artifact list, and "what to do if you scored low".

## Tracker CLI

```bash
python tools/tracker.py             # today's program day + tasks + month file
python tools/tracker.py done        # mark today complete (keeps the streak)
python tools/tracker.py streak      # current streak
python tools/tracker.py status      # % of the year, next milestone, week view
python tools/tracker.py open        # open today's month file in your editor
python tools/tracker.py start --date 2026-08-13
```

Forgive yourself on rough days: `tracker.py next-milestone` will always show what's really next.

## Golden rules

1. **Code daily.** Block `✍️` is non-negotiable. 2.
2. **Commit daily** (git from day 7). 3.
3. **Type + lint from the start** (mypy-ish + ruff by month 3). 4.
4. **Build, don't just study** — one project step per day. 5.
5. **AI writes nothing; you write everything.** Use it as a reviewer.