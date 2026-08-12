# Milestone 4 — "A Mini-ORM Someone Could Actually Use"

**When: end of month 8 (program day 240)** · Pre-condition: SQL deep-dive done, notes API shipped in month 7.

## Exit criteria
- [ ] Query builder reproduces the 20 hand-written SQL statements byte-for-byte.
- [ ] Injection-attack test passes (0 rows leaked on `"' OR 1=1 --"`).
- [ ] Builder immutability proven by test; `save()` dirty-tracking proven.
- [ ] Relationships (lazy + eager) tested; transactions roll back cleanly.
- [ ] Annotation on the Notes API: `db.py` swapped to the mini-ORM, app tests still green.
- [ ] `pytest` green; `EXPLAIN QUERY PLAN` documented on 2 hot queries.

## Timed task (90 minutes)
Write a **sales report** query in raw SQL: given tables `orders(id, user_id, total, created_at)` and `users(id, email)`, return per-user: email, #orders, total spend, last order date — only users with ≥ 1 order, ordered by total desc, top 10. Then re-express the same query with your **query builder** and assert the results match. 3 tests including an empty-orders case.

## Self-assessment rubric
| Skill | 1 | 3 | 5 | Score |
|---|---|---|---|---|
| SQL | copy-paste joins | joins/aggregates/CTEs comfortably | index-aware; explains execution plans |
| Query builder | string concat (injection!) | parameterized, chainable | immutable + safe + covered by adversarial tests |
| ORM mapping | rows→dicts | typed Model objects with dirty-tracking | relationships/eager-loading design clean |
| Transactions | autocommit defaults | explicit transactions | isolation + rollback tested + documented |
| Driver knowledge | sqlite only | sqlite→psycopg swap latent | driver-interface abstraction ready |

## What to do if you scored low
- <3 on **SQL**: 2 days of raw-SQL katas (join, group by, window functions) — SQLBolt interactive: https://sqlbolt.com/
- <3 on **injection**: re-watch/read the "SQL injection" explanation in the OWASP cheat sheet, then make the adversarial test your first test next project.
- <3 on **transactions**: re-test rollback with a mid-batch failure; add a test asserting count before/after.

## Retrospective
Did building the ORM make you trust SQLAlchemy more or less, and why? Which part of SQL was most surprising vs what the tutorials showed?