# 00 — Overview: How This Program Works

> A personalized **4–5 hours/day, 365-day** path from "some basics" to **industry-level Python**. Not just theory — every month you build a real, reviewable artifact, and every session you write code.

---

## 1. The Big Picture

| Phase | Months | Days | Theme | Flagship Project |
|---|---|---|---|---|
| **1 — Core Mastery** | 1–3 | 001–090 | First principles → Pythonic power | Text adventure, Flashcards CLI |
| **2 — Professional Systems** | 4–6 | 091–180 | Engineering habits, algorithms, concurrency | Rate Limiter library, Mini Task Queue |
| **3 — Data & Services** | 7–9 | 181–270 | Web APIs, databases/ORM, data pipelines | Notes API, Mini ORM, Data pipeline |
| **4 — Mastery & Capstone** | 10–12 | 271–365 | Tooling, compiler internals, production service | Mini linter, Capstone service |

Day numbers are **program days**, not calendar days. Month boundaries:

| Month | Days | Month | Days |
|---|---|---|---|
| 1 | 001–030 | 7 | 181–210 |
| 2 | 031–060 | 8 | 211–240 |
| 3 | 061–090 | 9 | 241–270 |
| 4 | 091–120 | 10 | 271–300 |
| 5 | 121–150 | 11 | 301–330 |
| 6 | 151–180 | 12 | 331–365 (35 days) |

---

## 2. The Daily Formula (the ~4.5-hour day)

Every study day follows the same rhythm so you never have to decide *what* to do — only to do it.

| Block | Time | What it is |
|---|---|---|
| **1. Learn** (`🔎`) | ~0:45 | Read/watch the listed topic. Consume actively: annotate, run every snippet. |
| **2. Code** (`✍️`) | ~1:30 | Do the day's exercises. **2–4 concrete prompts per day** — write them from scratch, no copy-paste. |
| **3. Build** (`🛠`) | ~1:00 | One concrete step on the month's project. The project test file should pass more and more. |
| **4. Review** (`🔁`) | ~0:30 | Active recall: summarize today in your own words, run flashcards, fix yesterday's mistakes. |
| **5. Extend** (`🧪`) | ~0:30 | Optional stretch challenge, community, or research. **Skip it on hard days — the first 4 blocks are the contract.** |

The five `🔎 ✍️ 🛠 🔁 🧪` icons appear in every daily plan in `months/`.

> **The contract:** the first 4 blocks are mandatory. The 5th is a bonus. If today is hard, you are allowed to halve block 1 and do all of blocks 2–3. Never skip the daily `🛠 Project` step for more than 2 days in a row.

---

## 3. Weekly & Monthly Rhythm

- **Week = 6 study days.** Days 1–6, 7–12, 13–18, 19–24. Day 25–30 are a **review + checkpoint** week flowing into the next month.
- **Weekly micro-check**: on day 6/12/18/24 you do a small self-quiz (in the month file) — 10 rapid questions keyed to the week.
- **Month-end checkpoint**: days 25–30 include milestone project work and a written self-assessment, booked in `checkpoints/`.
- **6 full Milestone Checkpoints** at ends of months 1, 3, 6, 8, 10, 12. Each has an exit rubric, artifact list, and a retrospective prompt.

---

## 4. The Tools You Use From Day 1

We introduce professional tooling gradually but early — by month 4 you work exactly like a professional:

- **Editor**: VS Code (or your pick) with the Python extension. Configure it on **day 1**.
- **Environment**: `uv` (or `venv`+`pip`). Formal packaging in **month 4**.
- **Testing**: `pytest` from **month 2**, `pytest` + mocks from **month 4**.
- **Linting/formatting**: `ruff` formatter+linter from **month 3**, on from day one in week 2 of month 3.
- **Version control**: `git` from **day 7** — commit every day. No exceptions.
- **AI assistants**: optional and *only* as reviewers, never as the author of your exercises or projects. When stuck >40 min on a day's core exercise, ask for a hint, not the answer.

---

## 5. Project → Portfolio Pipeline

Every project gets a repo; by month 11 your GitHub has 9 reviewable repos. The project specs in `projects/` include **acceptance criteria and a `tests/` skeleton** — the month's daily `🛠` steps are literally "make the next acceptance test pass". At the end of each project, run the **universal code-review rubric** in `checkpoints/code-review-rubric.md`.

---

## 6. How to Use This Repository

1. `git init` today, commit this repo, then commit every single day (see **day 7**).
2. Install Python 3.12+ and `git`. Set your `git` identity on **day 1**.
3. `python tools/tracker.py start` on day 1 to set your anchor date.
4. Each morning: `python tools/tracker.py` → see today's program day → open the matching `months/month-NN-*.md` section → follow the 5 blocks.
5. At the end of the day: `python tools/tracker.py done` to mark the day complete and keep the streak.
6. At week 5 / each month end: open the checkpoint doc, self-assess, commit.

### Conventions used across this repo
- `🔎 Learn` — read/consume  `✍️ Code` — exercises  `🛠 Project` — build  `🔁 Review` — recall  `🧪 Extra` — optional stretch
- A **"stretch"** item is optional; **"hard requirement"** items are the floor.
- 1:1 sessions translate to: block 1 row in the daily table.
- Every resource URL points to official docs or well-known, trusted sources — if a link is a book, it's available on the publisher/O'Reilly/Amazon; when offline, read the official Python docs mirror instead.