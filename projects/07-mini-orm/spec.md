# Project 7 — 🗄 SQL Query Builder + Mini ORM (from scratch)

**Month 8 · days 211–240 · level: advanced · the project that turns you into a "real" backend engineer**

Goal: **do not use SQLAlchemy.** Build your own small ORM on raw `sqlite3` (or `psycopg`) so you truly own the SQL generation, parameter binding, and object mapping. You will never fear an ORM again.

## Learning goals
- SQL mastery: DDL/DML/joins/aggregates/`GROUP BY`/indexes/transactions.
- **Query builder**: fluent, chainable, injection-proof (always `?` params).
- **Mini ORM**: models → tables; rows → typed objects; relationships; eager loading.
- Transaction & connection handling, `autocommit` semantics, isolation for the mini-ORM.
- Performance: `EXPLAIN QUERY PLAN` on your generated SQL; index design on the Notes DB.

## Spec — the surface
```python
# 1) Query builder
from sqlbuilder import Select
q = Select("users").join("notes", "users.id = notes.user_id") \
      .where("users.active = ?", True) \
      .order_by("users.created_at DESC").limit(10)
q.sql()    # -> "SELECT * FROM users JOIN notes ... WHERE users.active = ? ORDER BY ... LIMIT 10"
q.params() # -> (1,)
rows = q.execute(conn)

# 2) Mini ORM
from minorm import Model, Column, ForeignKey, has_many
class User(Model):
    __table__ = "users"
    id = Column(int, primary_key=True)
    name = Column(str)
    email = Column(str)
    notes = has_many("Note", "user_id")

u = User(name="Ada", email="ada@x.com")
u.save(conn)                      # INSERT
u.email = "ada@lovelace.com"; u.save(conn)   # UPDATE (dirty-tracking!)
users = User.select().where("name = ?", "Ada").all(conn)
assert users[0].notes(conn)       # relationship query, lazy by default
```

Hard rules:
- **No f-strings into SQL.** Every value goes through `?` bindings. A unit test must prove `where("x = ?", "' OR 1=1 --")` returns 0 rows and doesn't break.
- Builder returns *new* objects (immutability) so partial queries are reusable: `base = Select("t").where(...)` then `base.limit(5)` and `base.limit(20)` are independent.
- ORM `save()` decides INSERT vs UPDATE via dirty tracking of attributes.
- Support `delete`, `count`, `first`, `limit/offset`, `order_by`, `group_by`, `having`.

## Weekly mapping (from `months/month-08`)
- Days 211–222: SQL deep (write 20 hand-written queries against a sample DB first).
- Days 223–231: the query builder + injection-proofing + builder immutability.
- Days 232–239: the mini-ORM (mapping, save/update, relationships, eager loading).
- Day 240: Milestone 4 — full test suite + benchmark `EXPLAIN QUERY PLAN`.

## Acceptance criteria
- [ ] Builder can reproduce every one of the 20 hand-written SQL queries from week 1, byte-for-byte SQL output (modulo formatting).
- [ ] No SQL injection: the attack test passes.
- [ ] ORM round-trip: `save → select → mutate → save` persists correctly.
- [ ] Relationships lazy + eager (`prefetch_related` style) both work and are tested.
- [ ] Transactions: a mid-batch failure rolls back cleanly.
- [ ] Tests cover: empty results, missing columns (clear error), type coercion (int vs str), NULL handling.
- [ ] `pytest` suite green; README with a migration story (schema evolution) for 2 versions.

## Stretch (`🧪`)
- Migrations mini-framework (`schema_migrations` table + `up/down`).
- `ON CONFLICT` upserts · batch insert (executemany) · `psycopg` backend behind a small driver-interface.

## Reference test skeleton (`tests/test_minorm.py`)
```python
import sqlite3
from sqlbuilder import Select
from minorm import Model, Column, has_many

@pytest.fixture
def conn(tmp_path):
    c = sqlite3.connect(tmp_path / "t.db")
    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    c.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, user_id INT, body TEXT)")
    return c

def test_builder_sql_injection_safe(conn):
    q = Select("users").where("email = ?", "' OR '1'='1")
    rows = q.execute(conn)
    assert rows == []

def test_builder_immutability():
    base = Select("users").where("active = ?", 1)
    assert base.limit(5).sql() != base.limit(20).sql()
    assert base.params() == (1,)   # base unchanged

def test_model_save_and_dirty_update(conn):
    class User(Model):
        __table__ = "users"
        id = Column(int, primary_key=True)
        name = Column(str)
        email = Column(str)
    u = User(name="Ada", email="ada@x.com")
    u.save(conn)
    assert u.id is not None
    u.name = "Ada L."  # dirty
    u.save(conn)
    assert User.select().first(conn).name == "Ada L."

def test_has_many_relationship(conn):
    class User(Model):
        __table__ = "users"
        id = Column(int, primary_key=True)
        name = Column(str)
        notes = has_many("Note", "user_id")
    class Note(Model):
        __table__ = "notes"
        id = Column(int, primary_key=True)
        user_id = Column(int)
        body = Column(str)
    u = User(name="Ada"); u.save(conn)
    Note(user_id=u.id, body="first").save(conn)
    assert u.notes(conn)[0].body == "first"

def test_transaction_rollback(conn):
    try:
        with conn:  # sqlite atomic context
            conn.execute("INSERT INTO users (name) VALUES (?)", ("x",))
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    assert User.select().count(conn) == 0
```
*The behaviors are the contract — your own API names are fine.*