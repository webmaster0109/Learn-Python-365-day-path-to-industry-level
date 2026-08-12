# Phase 4 — Mastery & Capstone (Months 10–12 · Days 271–365)

> Goal: go *behind* the language and then ship one professional-grade service, then get job-ready.

| Month | Days | Focus | Build |
|---|---|---|---|
| **10** | 271–300 | Python internals: AST, bytecode, tokenizer; static analysis design | 🔍 Mini Linter |
| **11** | 301–330 | Capstone: architecture, DB, API, queue, rate limits, CI/CD | 🚀 Capstone service |
| **12** | 331–365 | Code review, OSS contribution, interview prep, specialization | Portfolio + PR |

### By the end of Phase 4 you can
- Explain roughly how CPython executes your code, and use that to write tooling.
- Build a functioning static-analysis linter with pluggable rules and a `--fix` mode.
- Architect, build, test, and deploy a multi-piece service (API + queue + DB + rate limiting).
- Walk into an interview and discuss systems *you built*.

### Milestones
- `checkpoints/milestone-05.md` (end of month 10) — "A linter that outrocks a script."
- `checkpoints/milestone-06.md` (end of month 12) — final portfolio review.

### Project specs
- `projects/09-mini-linter/spec.md` (month 10)
- `projects/10-capstone/spec.md` (months 11–12)

### Phase-4 resources
Books: *CPython Internals* (Anthony Shaw), *Crafting Interpreters* (free). Talks: Beazley "Build Your Own Python". See `roadmap/resources.md`.

---

## Month 10 — Inside Python & the Mini Linter (Days 271–300)
Themes: 1) tokenize & AST, 2) bytecode & `dis`, 3) rule architecture & from-scratch linter, 4) fixers & plugins, 5) review + Milestone 5.
**Project**: Static Analysis Tool that flags unused imports, unused vars, complexity, print-statements (configurable), with `--fix` and plugin registration.
Full daily plan: `months/month-10-developer-tooling-and-linter.md`.

## Month 11 — Capstone (Days 301–330)
Themes: architecture/design docs, schema + Mini ORM, FastAPI service, task queue + rate limiting, observability, CI/CD + Docker Compose, load testing, harden. Deliver MVP by day 320, polish to day 330.
**Project**: Production-grade service combining your queue, rate limiter, ORM, API, linter, and CI — e.g., a "URL shortener with background workers + rate-limited API".
Full daily plan: `months/month-11-capstone.md`.

## Month 12 — Industry Readiness (Days 331–365)
Themes: 1) code review practice, 2) real OSS contribution, 3) algorithmic interview gym, 4) system-design for Python services, 5) specialization & portfolio, then Final Milestone.
**Project**: At least one real merged PR to an open-source Python project; finalize portfolio + a 3-page design doc for your capstone.
Full daily plan: `months/month-12-industry-readiness.md`.