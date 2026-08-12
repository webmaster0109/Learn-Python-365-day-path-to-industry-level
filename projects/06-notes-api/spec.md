# Project 6 — 📝 Notes REST API

**Month 7 · days 181–210 · level: advanced · web + auth + tests + Docker**

## Learning goals
- REST API design (verbs, status codes, versioning, pagination).
- FastAPI + Pydantic validation (the modern standard), typed routes.
- TestClient tests that hit the real router; dependency injection for clean test DBs.
- JWT auth with scopes; password hashing (never plaintext); secrets out of code.
- Containerize and run locally with Docker.

## Spec
A **notes service**:
1. `POST /users` (register) · `POST /auth/token` → JWT · `GET /users/me`.
2. `GET/POST/PUT/DELETE /notes` — notes belong to the authenticated user.
3. Notes have `title`, `body`, `tags[]`, timestamps; `GET /notes?tag=work&search=python` filters.
4. Validation: empty title 422, unknown user 404, wrong password 401 — never 500.
5. `GET /notes/{id}` access-control: user A cannot read user B's note (403/404 — pick and document why).
6. Pagination: `GET /notes?limit=10&offset=0` returns `{items, total, next}`.
7. Rate limiting note: hook up **your month-5 Rate Limiter** on `/auth/token` (5/min/IP) — dogfooding!
8. `pytest` suite green; `Dockerfile` + `docker run -p 8000:8000` runs it against SQLite (Month 8 upgrades the DB layer to your own Mini ORM).

Suggested layout:
```
notes/
├── app/
│   ├── main.py        # FastAPI app + router wiring
│   ├── models.py      # Pydantic schemas
│   ├── auth.py        # hashing + JWT
│   ├── db.py          # sqlite3 layer (Week 2: swap to mini-orm in M8)
│   └── ratelimit_hook.py
├── tests/test_api.py  # TestClient-based end-to-end
└── Dockerfile
```

## Weekly mapping (from `months/month-07`)
- Days 181–192: HTTP/REST + FastAPI basics, first route, validation.
- Days 193–204: persistence, users+JWT, access control, filters+pagination.
- Days 205–210: tests everywhere, rate limit integration, Docker, README.

## Acceptance criteria
- [ ] curl smoke: register → login → CRUD note → list → logout, all documented in README.
- [ ] JWT works; expired/forged tokens → 401.
- [ ] `/auth/token` bursts 6 requests → 6th gets 429 (your rate limiter).
- [ ] Access control test proves user isolation.
- [ ] 100% of documented error cases return proper statuses, no stack traces in JSON.
- [ ] `docker build` succeeds; container serves on 8000.
- [ ] pytest: ≥15 passing tests covering auth+CRUD+access+validation.

## Stretch (`🧪`)
- Refresh tokens · OpenAPI custom docs page · pagination via cursor · `httpx` async client tests · pre-commit hooks.

## Reference test skeleton (`tests/test_api.py`)
```python
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def _register_and_token():
    client.post("/users", json={"username": "alice", "password": "s3cret!"})
    r = client.post("/auth/token", json={"username": "alice", "password": "s3cret!"})
    return r.json()["access_token"]

def test_register_login_note_flow():
    token = _register_and_token()
    h = {"Authorization": f"Bearer {token}"}
    r = client.post("/notes", json={"title": "buy milk", "body": "2L", "tags": ["todo"]}, headers=h)
    assert r.status_code == 201
    nid = r.json()["id"]
    r = client.get(f"/notes/{nid}", headers=h)
    assert r.json()["title"] == "buy milk"

def test_auth_required():
    assert client.get("/notes").status_code == 401

def test_user_isolation():
    token_a = _register_and_token()
    h_a = {"Authorization": f"Bearer {token_a}"}
    client.post("/users", json={"username": "bob", "password": "pw"})
    token_b = client.post("/auth/token", json={"username": "bob", "password": "pw"}).json()["access_token"]
    h_b = {"Authorization": f"Bearer {token_b}"}
    nid = client.post("/notes", json={"title": "a's secret"}, headers=h_a).json()["id"]
    assert client.get(f"/notes/{nid}", headers=h_b).status_code == 403

def test_rate_limit_on_token():
    for _ in range(5):
        client.post("/auth/token", json={"username": "alice", "password": "bad"})
    assert client.post("/auth/token", json={"username": "alice", "password": "bad"}).status_code == 429

def test_validation_422():
    assert client.post("/notes", json={"body": "no title"}).status_code == 422
```
Behaviors are the contract — adapt paths/statuses if you design differently, but document every deviation.