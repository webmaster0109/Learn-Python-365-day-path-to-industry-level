# Phase 3 — Data & Services (Months 7–9 · Days 181–270)

> Goal: build the full stack of a modern Python service: web layer, persistence, and data automation.

| Month | Days | Focus | Build |
|---|---|---|---|
| **7** | 181–210 | REST design, FastAPI, Pydantic, testing APIs, auth, Docker basics | 📝 Notes REST API |
| **8** | 211–240 | SQL deep, sqlite3/psycopg, query execution, own query builder/ORM | 🗄 SQL Query Builder / Mini ORM |
| **9** | 241–270 | Scraping, pandas, ETL, scheduling, logs & observability | 🧹 Scheduled data pipeline |

### By the end of Phase 3 you can
- Design and ship a typed, tested, documented REST API (CRUD, auth, error handling).
- Read and write SQL fluently, and explain how a query gets executed.
- Build a query builder and a mini-ORM that compile SQL safely — the project, not just use one.
- Automate a data job: scrape → clean → analyze → report, scheduled and monitored.

### Milestones
- `checkpoints/milestone-04.md` (end of month 8) — "A mini-ORM that someone could actually use."

### Project specs
- `projects/06-notes-api/spec.md` (month 7)
- `projects/07-mini-orm/spec.md` (month 8)
- `projects/08-data-pipeline/spec.md` (month 9)

### Phase-3 resources
Books: *Architecture Patterns with Python* (or SQLAlchemy docs), FastAPI docs, pandas docs, Docker docs. See `roadmap/resources.md`.

---

## Month 7 — Web Services & FastAPI (Days 181–210)
Themes: 1) HTTP & REST fundamentals, 2) FastAPI + Pydantic, 3) testing & dependency injection, 4) auth & deployment 5) review + polish.
**Project**: Notes REST API with users, JWT auth, pytest suite, Dockerfile.
Full daily plan: `months/month-07-web-services-and-fastapi.md`.

## Month 8 — Databases & the Mini ORM (Days 211–240)
Themes: 1) SQL deep (DDL/DML/joins/aggregates), 2) indexes, transactions & drivers, 3) building a query builder, 4) building a mini-ORM (models, relationships, eager loading), 5) review + Milestone 4.
**Project**: SQL Query Builder + Mini ORM on top of raw `sqlite3`/`psycopg`. Tests must run without SQL injection.
Full daily plan: `months/month-08-databases-and-orm.md`.

## Month 9 — Data & Automation (Days 241–270)
Themes: 1) scraping (politely: rate limits!), 2) pandas & schemas, 3) ETL & formats, 4) scheduling & observability, 5) review + polish.
**Project**: Scheduled scraper → normalized database → daily report, with logging and a cron/APScheduler entrypoint.
Full daily plan: `months/month-09-data-and-automation.md`.