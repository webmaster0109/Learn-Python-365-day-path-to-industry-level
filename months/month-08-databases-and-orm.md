# Month 8 — Databases & the Mini ORM (Days 211–240)

> Theme: **Own the database layer.** You hand-write 20 SQL queries, build an injection-proof query builder, then a tiny ORM with dirty-tracking and relationships — and prove it on the Notes API.

**Program days:** 211–240 · **Project:** 🗄 SQL Query Builder / Mini ORM · **Checkpoint:** `checkpoints/milestone-04.md` (day 240)

## 🎯 Goals
- Hand-write SQL: DDL, CRUD, filters, aggregates, joins, subqueries, window functions.
- Design a fluent, immutable, parameterized query builder; prove it injection-safe.
- Build a mini-ORM: models → DDL, dirty-tracking `save()`, relationships, eager loading.
- Handle transactions, indexes and `EXPLAIN QUERY PLAN` like a DBA-in-training.
- Swap month-7's Notes `db.py` to your own ORM and keep the app tests green.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 211–216 | SQL fundamentals |
| 2 | 217–222 | Joins & subqueries |
| 3 | 223–228 | Indexes, transactions & the query builder |
| 4 | 229–234 | Mini ORM core |
| 5 | 235–240 | Relationships + **Milestone 4** |

## 📦 Project — SQL Query Builder / Mini ORM
`projects/07-mini-orm/spec.md`. 20 hand-written queries by day 222, builder by day 228, mini-ORM core by day 234, relationships + Notes swap by day 239 — then **Milestone 4** (`checkpoints/milestone-04.md`) on day 240. Do not use SQLAlchemy; the spec's hard rules and test skeleton are the contract.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — SQL fundamentals (Days 211–216)

### Day 211 — SELECT/WHERE/ORDER/LIMIT in the sqlite3 REPL
- 🔎 Learn: `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`/`OFFSET`; docs: https://sqlite.org/lang_select.html + Python `sqlite3`: https://docs.python.org/3/library/sqlite3.html.
- ✍️ Code: 1) seed `practice.db` with sample users/notes/orders. 2) select all notes for one user. 3) order by `created_at DESC LIMIT 5`. 4) combine WHERE + ORDER + LIMIT in one query.
- 🛠 Build: create `sql_kata/` — today's queries as runnable `.sql` files.
- 🔁 Review: recite the SQL evaluation order (FROM → WHERE → GROUP → HAVING → SELECT → ORDER → LIMIT) from memory.
- 🧪 Extra: `EXPLAIN QUERY PLAN` on your query — find the "SCAN" vs "SEARCH" lines.

### Day 212 — DDL: CREATE/ALTER/DROP, types & constraints
- 🔎 Learn: column types, `PRIMARY KEY`/`AUTOINCREMENT`, `NOT NULL`/`UNIQUE`/`CHECK`/`DEFAULT`/`FOREIGN KEY`; https://sqlite.org/lang_ddl.html.
- ✍️ Code: 1) `CREATE TABLE users(...)`. 2) `ALTER TABLE` to add a column. 3) `DROP TABLE` cleanup. 4) a constraint violation that rejects a bad insert (read the error).
- 🛠 Build: write the `articles` DDL (id, url UNIQUE, title, published_at, score, source) — month 9 reuses it.
- 🔁 Review: when is `INTEGER PRIMARY KEY` an alias for ROWID, and why does that matter for speed?
- 🧪 Extra: `PRAGMA table_info(users)` and `PRAGMA foreign_keys=ON` — inspect what you built.

### Day 213 — INSERT/UPDATE/DELETE & upsert
- 🔎 Learn: DML; `ON CONFLICT ... DO UPDATE` vs `DO NOTHING`; `RETURNING`; https://sqlite.org/lang_dml.html.
- ✍️ Code: 1) bulk INSERT via `executemany`. 2) an UPDATE whose `rowcount` you check. 3) a filtered DELETE. 4) upsert on a UNIQUE url — run it twice, no duplicates.
- 🛠 Build: a `seed.py` that loads the sample DB idempotently (safe to re-run).
- 🔁 Review: how is `INSERT OR REPLACE` different from `ON CONFLICT DO UPDATE`, and which is safer?
- 🧪 Extra: `RETURNING id` — grab generated keys in one statement.

### Day 214 — Filtering: LIKE/IN/BETWEEN/NULL handling
- 🔎 Learn: `LIKE` with `%`/`_` and `ESCAPE`, `IN` lists, `BETWEEN` ranges, `IS NULL` vs `= NULL`; https://sqlite.org/lang_expr.html.
- ✍️ Code: 1) `LIKE 'c%'` for names. 2) `IN` a list of ids. 3) timestamps `BETWEEN` two dates. 4) rows where email `IS NULL`.
- 🛠 Build: `sql_kata/kata-01-filters.sql` — 5 queries you'll later re-express with the builder.
- 🔁 Review: why does `x = NULL` never match — what does SQL actually return for that predicate?
- 🧪 Extra: search for the literal string `"50%"` using `ESCAPE '\'`.

### Day 215 — Aggregates: COUNT/SUM/AVG + GROUP BY + HAVING
- 🔎 Learn: `COUNT`/`SUM`/`AVG`/`MAX`/`MIN`, `GROUP BY` semantics, `HAVING` vs `WHERE`; https://sqlite.org/lang_aggfunc.html.
- ✍️ Code: 1) count notes per user. 2) `SUM(total)` per customer with a HAVING threshold. 3) `AVG(score)` per source. 4) one query with `COUNT(DISTINCT ...)`.
- 🛠 Build: `sql_kata/kata-02-aggregates.sql` — 4 queries, including the sales-report shape from milestone-04.
- 🔁 Review: WHERE filters rows, HAVING filters groups — draw the pipeline order again.
- 🧪 Extra: `GROUP BY` on a non-aggregated column and explain why SQLite allows it.

### Day 216 — Week 1 micro-check
- 🔎 Learn: skim the sqlite3 SQL docs index; re-read your notes.
- ✍️ Code: quiz (8): SELECT/DDL/DML/filters/aggregates against a fresh DB.
- 🛠 Build: commit `sql_kata/` with ≥ 9 queries; all run clean on a rebuilt DB.
- 🔁 Review: grade; <6 → redo days 211–214; write 5 more filters until reflexive.
- 🧪 Extra: normalize every kata result — named columns, sorted, dates formatted.

---

## Week 2 — Joins & subqueries (Days 217–222)

### Day 217 — INNER vs OUTER joins (LEFT/RIGHT/FULL)
- 🔎 Learn: join semantics, INNER/LEFT/RIGHT/FULL, ON vs WHERE placement; https://sqlite.org/lang_select.html (FROM clause).
- ✍️ Code: 1) INNER users→notes (only users with notes). 2) LEFT JOIN keeping users with none — observe NULLs. 3) a FULL OUTER via LEFT+RIGHT UNION trick. 4) a JOIN with an extra ON condition.
- 🛠 Build: `kata-03-joins.sql`; document the 4 result shapes against a 5-users/8-notes fixture.
- 🔁 Review: after a LEFT JOIN, how do you test "this side was empty" — and why is NULL ambiguous?
- 🧪 Extra: the LEFT JOIN vs correlated-subquery row-count divergence — trigger and explain it.

### Day 218 — Self-joins & multi-table joins
- 🔎 Learn: self-joins for hierarchies, chaining 3+ tables, table aliases.
- ✍️ Code: 1) employees→manager self-join. 2) users→notes→tags three-table join. 3) a comment-reply self-join.
- 🛠 Build: `kata-04-self-and-multi.sql` — ≥ 3 queries crossing 3 tables.
- 🔁 Review: why alias the same table twice, and how does column resolution behave then?
- 🧪 Extra: a self-join producing an adjacency list a BFS could walk.

### Day 219 — Subqueries + EXISTS + IN
- 🔎 Learn: scalar/row/table subqueries, `EXISTS`, correlated subqueries; when a subquery beats a join.
- ✍️ Code: 1) users with above-average note counts. 2) `WHERE id IN (SELECT ...)`. 3) `EXISTS` users who have notes. 4) a correlated `EXISTS` for "note this week".
- 🛠 Build: `kata-05-subqueries.sql` — 3 queries, one correlated.
- 🔁 Review: `IN (NULL, 1, 2)` — what does SQLite do, and why is that NULL a trap?
- 🧪 Extra: rewrite one subquery as a join and prove identical results.

### Day 220 — Window functions: ROW_NUMBER/RANK/OVER
- 🔎 Learn: `PARTITION BY` + `ORDER BY` in `OVER()`, `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`, running sums; https://sqlite.org/lang_windowfunc.html.
- ✍️ Code: 1) `ROW_NUMBER()` per user by created_at. 2) `RANK()` notes by score within source. 3) a running SUM of order totals over time. 4) the top-1-per-group pattern.
- 🛠 Build: `kata-06-window.sql` — 3 window queries (top-per-group is interview gold).
- 🔁 Review: `RANK()` on ties is 1,1,3 — what does `DENSE_RANK()` do instead?
- 🧪 Extra: wrap your window in a subquery to filter `rank = 1`.

### Day 221 — The 20-query kata set, by hand
- 🔎 Learn: re-read milestone-04's timed task and the acceptance criteria for byte-for-byte SQL.
- ✍️ Code: write the full 20-query set from scratch: filters, joins, aggregates, subqueries, windows — plus the sales report.
- 🛠 Build: `sql_kata/kata-20-complete.sql` — 20 numbered queries with expected rowcounts as comments.
- 🔁 Review: which 3 queries were easy and which 3 need another pass (list them for day 222)?
- 🧪 Extra: add query 21 — your own hard one (self-join + window + aggregate).

### Day 222 — Week 2 micro-check
- 🔎 Learn: skim window-function docs; re-read your notes.
- ✍️ Code: quiz (8): joins, self-joins, subqueries, EXISTS, window functions.
- 🛠 Build: commit the 20-query set; every query returns its expected rowcount.
- 🔁 Review: grade; <6 → redo days 217–220; rewrite the last 5 queries from memory.
- 🧪 Extra: explain the execution plan of your hardest query out loud.

---

## Week 3 — Indexes, transactions & the query builder (Days 223–228)

### Day 223 — Indexes + EXPLAIN QUERY PLAN (B-tree intuition)
- 🔎 Learn: B-tree intuition, UNIQUE indexes, composite indexes, `EXPLAIN QUERY PLAN`; https://sqlite.org/lang_createindex.html.
- ✍️ Code: 1) index `notes(user_id)` — compare SCAN vs SEARCH. 2) composite `(source, published_at)`. 3) a query the index can't use (leading `%LIKE`) — see why.
- 🛠 Build: `kata-07-indexes.sql` — DDL + before/after EXPLAIN as comments.
- 🔁 Review: when is an index *slower* (small tables, heavy writes)? Say the trade-off.
- 🧪 Extra: `PRAGMA index_list(notes)` + `PRAGMA index_info(...)` on what you created.

### Day 224 — Transactions: ACID, isolation, sqlite pragmas
- 🔎 Learn: ACID, BEGIN/COMMIT/ROLLBACK, autocommit, WAL, `busy_timeout`, isolation; https://sqlite.org/lockingv3.html.
- ✍️ Code: 1) BEGIN → insert → ROLLBACK → assert nothing. 2) a mid-batch exception inside `with conn:` rolls back. 3) set `journal_mode=WAL` + `busy_timeout`.
- 🛠 Build: a `transactions.py` demo + a pytest proving rollback keeps the count at 0.
- 🔁 Review: what does `with conn:` do automatically, and why is autocommit dangerous for batches?
- 🧪 Extra: two connections — write from one while the other reads; observe locks/WAL.

### Day 225 — Drivers: sqlite3/psycopg connection handling
- 🔎 Learn: connection lifecycle, `row_factory`, `executemany`, psycopg cursor semantics; psycopg docs: https://www.psycopg.org/docs/.
- ✍️ Code: 1) `connect(path)` returning dict-row connections. 2) a timed `executemany` batch. 3) a minimal psycopg (or stubbed second backend) insert behind one interface.
- 🛠 Build: `driver.py` — `connect/execute/query` interface with two backends (real or stubbed).
- 🔁 Review: what's the minimum interface for the rubric's "driver-interface abstraction ready" row?
- 🧪 Extra: parse connect strings (`sqlite:///path`, `postgresql://user:pw@host/db`).

### Day 226 — Query-builder design: fluent, immutable, parameterized
- 🔎 Learn: builder API design — chaining returns new objects, params grow with clauses; study the spec's `Select` example.
- ✍️ Code: 1) scaffold `class Select`. 2) `.where/.order_by/.limit` each returning a NEW Select. 3) params list staying in lock-step with the SQL.
- 🛠 Build: `sqlbuilder/` — `Select` with `.sql()` and `.params()`; the spec's `test_builder_immutability` green.
- 🔁 Review: what breaks if the same builder is reused after a `.limit(5)` (no immutability)?
- 🧪 Extra: write the immutability test first, then make it pass.

### Day 227 — Implement Select: where/order_by/limit/join with ? bindings
- 🔎 Learn: assembling valid SQL text; clause ordering; values always as `?` params, never inline.
- ✍️ Code: 1) `.where("email = ?", v)` appends clause + param. 2) `.join("notes", "users.id = notes.user_id")`. 3) `.limit(n)` (ints you generate are safe inline). 4) `.execute(conn)`.
- 🛠 Build: builder reproduces 6 of your 20 kata queries byte-for-byte — prove it in tests.
- 🔁 Review: which clauses take params and which can be inline safely — state the rule.
- 🧪 Extra: the injection kill-shot: `.where("email = ?", "' OR '1'='1")` returns 0 rows, tested.

### Day 228 — Week 3 micro-check
- 🔎 Learn: skim the OWASP SQL-injection cheat sheet intro; re-read your notes.
- ✍️ Code: quiz (8): indexes, EXPLAIN, ACID, drivers, builder design.
- 🛠 Build: sqlbuilder tests green — immutability + injection + SQL matching the kata set; commit.
- 🔁 Review: grade; <6 → redo days 226–227 by rebuilding Select from scratch once.
- 🧪 Extra: add `.group_by`/`.having` to the builder, tied by test to kata-02.

---

## Week 4 — Mini ORM core (Days 229–234)

### Day 229 — Model/column design → DDL generation
- 🔎 Learn: ORM design — how class attributes become columns via descriptors; `Column` metadata.
- ✍️ Code: 1) `Column(type_, primary_key=False)` knowing its field name. 2) inspect a `class User` to list columns. 3) generate `CREATE TABLE` (int → INTEGER, str → TEXT, etc.).
- 🛠 Build: `minorm/` — `Model` + `Column`; `User.create_table(conn)` produces viable DDL.
- 🔁 Review: why must a Column know its field name to generate DDL at all?
- 🧪 Extra: byte-compare generated DDL against the hand-written `kata-08-schema.sql`.

### Day 230 — Model registry + create_tables
- 🔎 Learn: a class-level registry of `Model` subclasses; `create_all(conn)` in dependency order.
- ✍️ Code: 1) register each subclass at class creation. 2) `create_all(conn)` loops the registry → DDL → execute. 3) idempotency: re-running is safe.
- 🛠 Build: `database.py` with `create_all(conn)`; `test_create_tables` green.
- 🔁 Review: why a registry — what breaks if tables are created in arbitrary order with FKs?
- 🧪 Extra: `IF NOT EXISTS` in generated DDL + a regression test that re-runs create_all.

### Day 231 — save() → INSERT + primary keys
- 🔎 Learn: mapping a model instance to an INSERT; `lastrowid`; populating the PK after insert.
- ✍️ Code: 1) `save(conn)` builds INSERT from non-PK columns, `?` placeholders. 2) set `instance.id = cursor.lastrowid`. 3) round-trip: save → select → compare fields.
- 🛠 Build: the spec's `test_model_save_and_dirty_update` first half — save sets the id.
- 🔁 Review: why let the DB assign the PK, and what changes with a UUID primary key?
- 🧪 Extra: `save_all(conn, instances)` via `executemany`, returning ids.

### Day 232 — Dirty tracking → UPDATE
- 🔎 Learn: intercepting writes with `__setattr__`; a `_dirty` set; the INSERT-vs-UPDATE decision in `save()`.
- ✍️ Code: 1) record changed fields in `__setattr__`. 2) `save()` UPDATEs only when dirty. 3) unchanged object → zero SQL (assert via `conn.total_changes`).
- 🛠 Build: full spec test green: save → mutate → save → `first(conn).name` reflects the update.
- 🔁 Review: what does dirty-tracking buy you in the real world (write volume, semantics)?
- 🧪 Extra: `refresh()` — reload from DB and clear the dirty set.

### Day 233 — delete/count/first + type coercion + NULL handling
- 🔎 Learn: `delete()` by PK, `count()`, `first()`/`all()`; row→model mapping; NULL → None.
- ✍️ Code: 1) `Model.delete(conn, id)`. 2) `Model.select().count(conn)` / `.first(conn)`. 3) coerce int columns on load (str `"5"` → `5`). 4) NULL → None, never the string "NULL".
- 🛠 Build: `test_delete_count_first` green — empty results, missing columns (clear error), coercion.
- 🔁 Review: why must `first()` be deterministic — and what's the default order without an ORDER BY?
- 🧪 Extra: `Column(datetime)` storing/loading ISO strings transparently.

### Day 234 — Week 4 micro-check
- 🔎 Learn: skim *Architecture Patterns with Python* ch. 2 (repository pattern); your notes.
- ✍️ Code: quiz (8): DDL generation, registry, save/dirty, delete/count, coercion.
- 🛠 Build: mini-ORM core suite green (≥ 8 tests); commit.
- 🔁 Review: grade; <6 → redo days 231–232 with a fresh Model class.
- 🧪 Extra: run the spec's `test_minorm.py` skeleton — adapt names where your API differs legally.

---

## Week 5 — Relationships + Milestone 4 (Days 235–240)

### Day 235 — ForeignKey + has_many + lazy loading (progress check)
- 🔎 Learn: FK columns, `has_many("Note", "user_id")` building a query on demand; start with a progress check on your 20 katas.
- ✍️ Code: 1) a `has_many` descriptor returning a builder filtered by FK. 2) `u.notes(conn)` lazy-loads. 3) fix the 3 hardest katas from day 221.
- 🛠 Build: the spec's `test_has_many_relationship` green — FK + lazy relationship working.
- 🔁 Review: what SQL does `u.notes(conn)` actually run, and what's "lazy" about it?
- 🧪 Extra: a `belongs_to` on Note back to User — both directions working.

### Day 236 — Eager loading (prefetch) avoiding N+1
- 🔎 Learn: the N+1 problem; a prefetch that fetches all related rows in one `WHERE id IN (...)`.
- ✍️ Code: 1) detect N+1: count queries for 100 users' `.notes(conn)`. 2) an `in_` helper for lists. 3) `prefetch("notes")` → 2 queries total, not 102.
- 🛠 Build: `test_eager_loading` green — spy on `conn.execute` and assert the query count.
- 🔁 Review: when is lazy loading still the right call (one note, deep trees)?
- 🧪 Extra: a grouped load returning notes keyed by user_id in a single pass.

### Day 237 — Transaction rollback tests + migration concept
- 🔎 Learn: wrapping batch ops in `with conn:`; a `schema_migrations` table idea for schema evolution.
- ✍️ Code: 1) batch save where one bad row rolls back all. 2) assert counts before/after in a test. 3) sketch `migrations/001_initial.sql` + `002_notes_updated_at.sql`.
- 🛠 Build: the spec's `test_transaction_rollback` green; a `migrations/` folder with 2 versions.
- 🔁 Review: why are migrations files (not ad-hoc DDL) even for a toy ORM?
- 🧪 Extra: an `apply_migrations` that tracks applied versions in `schema_migrations`.

### Day 238 — SQL-injection adversarial tests + EXPLAIN on hot queries
- 🔎 Learn: adversarial payloads (`'`, `--`, unions, `1=1`, `"' OR 1=1 --"`); structure vs values injection.
- ✍️ Code: 1) hammer builder + ORM save with attack payloads. 2) find the one path that could bypass `?` — identifiers — and validate them. 3) `EXPLAIN QUERY PLAN` the Notes hot queries.
- 🛠 Build: `test_injection.py` — every payload returns 0 rows; EXPLAIN notes in the README.
- 🔁 Review: which attack targets *values* and which targets *structure* (identifiers)? Say both.
- 🧪 Extra: a 100k-row table proving your indexed hot query SEARCHes instead of SCANs.

### Day 239 — Code review + README + swap the Notes API to the mini-ORM
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row against sqlbuilder + minorm.
- ✍️ Code: fix the top-3 weakest items; write the README (SQL→builder translation table, migration story).
- 🛠 Build: the milestone's big step — swap `notes/app/db.py` to your mini-ORM; the Notes suite must stay green.
- 🔁 Review: which rubric row stresses you most going into milestone 4 — answer honestly.
- 🧪 Extra: use your mini-framework to create `schema_migrations` in the Notes DB.

### Day 240 — **MILESTONE 4** (full-day checkpoint)
- 🔎 Learn: open `checkpoints/milestone-04.md` and follow it from top to bottom.
- ✍️ Code: the 90-minute timed task — the sales report in raw SQL, then re-expressed with your builder, 3 tests including the empty case.
- 🛠 Build: full suite green — builder byte-match, injection, dirty-tracking, relationships, Notes swap.
- 🔁 Review: self-assess the 5 rubric rows (1–5); write the retrospective; pick 3 improvements for month 9.
- 🧪 Extra: `EXPLAIN QUERY PLAN` your two hot queries one more time; tag `milestone-4`.

## ✅ Month 8 checkpoint
- [ ] 20 hand-written queries in `sql_kata/`; builder reproduces them byte-for-byte.
- [ ] Injection suite green (payloads → 0 rows); identifiers validated.
- [ ] Mini-ORM: save/dirty/delete/count + relationships (lazy & eager) tested.
- [ ] Transaction rollback proven; `migrations/` holds 2 versions.
- [ ] Notes API `db.py` swapped to the mini-ORM — app tests still green.
- [ ] `checkpoints/milestone-04.md` completed; tag `milestone-4`.

## 📚 This month's resources
- Python `sqlite3`: https://docs.python.org/3/library/sqlite3.html · SQLite SQL language: https://sqlite.org/lang.html
- SQLBolt (interactive SQL practice): https://sqlbolt.com/
- SQLAlchemy docs (design reference, not to use): https://docs.sqlalchemy.org/
- psycopg docs: https://www.psycopg.org/docs/
- OWASP SQL-injection cheat sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- Book (from roadmap/resources.md): *Architecture Patterns with Python* (Percival & Gregory) — repository/service patterns your ORM is built on.
- Checkpoint: `checkpoints/milestone-04.md`
