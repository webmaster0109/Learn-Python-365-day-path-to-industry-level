# Month 7 — Web Services & FastAPI (Days 181–210)

> Theme: **Make the wire real.** You go from HTTP theory to a Dockerized, authenticated REST API — tested end-to-end — by the end of the month.

**Program days:** 181–210 · **Project:** 📝 Notes REST API · **Checkpoint:** month-end self-check

## 🎯 Goals
- Read and design HTTP APIs: verbs, status codes, headers, content negotiation, error payloads.
- Build a typed FastAPI service with Pydantic validation and dependency injection.
- Authenticate users (argon2/bcrypt + JWT), scope notes to owners, rate-limit logins with your month-5 limiter.
- Test everything with TestClient against temp DBs, then ship it in Docker.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 181–186 | HTTP & REST |
| 2 | 187–192 | FastAPI & Pydantic |
| 3 | 193–198 | Persistence & testing |
| 4 | 199–204 | Auth & rate limiting |
| 5 | 205–210 | Docker, review & ship |

## 📦 Project — Notes REST API
`projects/06-notes-api/spec.md`. Routes designed by day 192, persistence + auth by day 204, tests + Docker by day 210 — acceptance criteria and the reference test skeleton are your contract.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — HTTP & REST (Days 181–186)

### Day 181 — HTTP verbs, status codes & headers
- 🔎 Learn: request line, methods (GET/POST/PUT/PATCH/DELETE), status classes 1xx–5xx, request/response headers; MDN HTTP overview: https://developer.mozilla.org/en-US/docs/Web/HTTP.
- ✍️ Code: 1) curl a public API (e.g. `https://api.github.com`) with `curl -i` and read the headers. 2) map 10 statuses to their meaning (200/201/204/301/400/401/403/404/429/500). 3) curl a POST and a 404, and read the bodies.
- 🛠 Build: create the `notes/` repo skeleton (`app/` + `tests/`) per the spec layout; commit `start: notes api`.
- 🔁 Review: which 4xx means "don't retry", and which 5xx is safe to retry with backoff?
- 🧪 Extra: read the MDN "Overview of HTTP" page; note when a HEAD request is the right call.

### Day 182 — REST design: resources, naming, versioning, pagination
- 🔎 Learn: collection vs member URIs, noun-based naming, API versioning (path vs header), offset vs cursor pagination.
- ✍️ Code: 1) design the URI table for the notes API: list/create/read/update/delete + `/users/me`. 2) sketch the `GET /notes` pagination payload `{items, total, next}`. 3) write a one-paragraph versioning decision (why a `v1` prefix).
- 🛠 Build: write `notes/API_DESIGN.md` documenting URIs, verbs, statuses, and the pagination contract.
- 🔁 Review: when is a 204 better than echoing the resource, and when is PATCH vs PUT the honest choice?
- 🧪 Extra: sketch the same API in an RPC style — which design reads better for a public consumer?

### Day 183 — curl + OpenAPI fundamentals
- 🔎 Learn: `curl -X/-H/-d/-i/--json`, exit codes; OpenAPI 3.0 structure (paths, operations, schemas) and its three consumers (docs, clients, mocks); spec: https://swagger.io/specification/.
- ✍️ Code: 1) a five-command curl workflow against a public API (GET list, GET one, 404, POST, bad POST). 2) hand-write a minimal `openapi.yaml` for `GET /notes`. 3) fetch a published spec and find where path/query/body parameters are typed.
- 🛠 Build: `notes/app/main.py` — a FastAPI skeleton with one route, ready to grow into the real spec.
- 🔁 Review: what does an OpenAPI spec give you beyond a README (name three consumers)?
- 🧪 Extra: paste a hand-written spec into https://editor.swagger.io and try "Generate Client".

### Day 184 — JSON + content negotiation + error payload conventions
- 🔎 Learn: JSON as the wire format, `Content-Type`/`Accept`, an RFC-7807-style error shape; the `json` module: https://docs.python.org/3/library/json.html.
- ✍️ Code: 1) `json.dumps`/`loads` a nested dict with dates. 2) build the error payload `{"type","title","status","detail"}` by hand. 3) fetch a JSON endpoint "wrongly" and explain the content-negotiation failure.
- 🛠 Build: `notes/app/errors.py` — one helper that renders consistent JSON errors for the API.
- 🔁 Review: why should a 500 body never leak a Python `traceback`, and what should it contain instead?
- 🧪 Extra: `json.dumps(..., indent=2, sort_keys=True)` plus a custom `default=` for `datetime`.

### Day 185 — An HTTP server, from the wire up
- 🔎 Learn: how a server parses a request (request line → headers → body); `http.server` + `BaseHTTPRequestHandler`: https://docs.python.org/3/library/http.server.html.
- ✍️ Code: 1) a handler that prints method/path/headers for every request. 2) `do_GET` vs `do_POST` branches. 3) return JSON with the right status and `Content-Type: application/json`.
- 🛠 Build: run your micro-server and hit it with curl — screenshot the raw request-line output.
- 🔁 Review: what is literally the first line a client sends, and where does the body sit relative to the headers?
- 🧪 Extra: read `Content-Length` yourself and consume exactly that many body bytes.

### Day 186 — Week 1 micro-check
- 🔎 Learn: re-read `notes/API_DESIGN.md` and your week-1 notes.
- ✍️ Code: quiz (8): verbs, statuses, headers, REST naming, OpenAPI, JSON errors.
- 🛠 Build: `notes/` skeleton + micro-server must run; commit the week.
- 🔁 Review: grade; <6 → redo days 182–183; curl every endpoint of a public API blind.
- 🧪 Extra: measure header-vs-body size on one API response you fetched today.

---

## Week 2 — FastAPI & Pydantic (Days 187–192)

### Day 187 — Your first FastAPI app & typed routes
- 🔎 Learn: `FastAPI()`, `@app.get`, path & query params, automatic `/docs`; tutorial: https://fastapi.tiangolo.com/tutorial/.
- ✍️ Code: 1) `GET /` returning a dict. 2) `/items/{item_id}` with an `int` path param. 3) `q: str | None = None` and `limit: int = 10`. 4) run `uvicorn` and curl each route.
- 🛠 Build: `notes/app/main.py` — `GET /health` and a stub `GET /notes` returning `[]`.
- 🔁 Review: what does FastAPI generate in `/docs` for free, and what makes the route's return type enough for docs?
- 🧪 Extra: run with `--reload`; add a typed route that fails validation to see the auto-422.

### Day 188 — Pydantic models, validation & nested schemas
- 🔎 Learn: `BaseModel`, field types/defaults, `Field(min_length=...)`, nested models, validator hooks; https://docs.pydantic.dev/.
- ✍️ Code: 1) `NoteIn(title: str, body: str, tags: list[str])`. 2) title with `min_length=1`. 3) an `Owner` nested inside `NoteOut`. 4) observe what Pydantic does with `{"tags": "work"}`.
- 🛠 Build: `notes/app/models.py` — `UserCreate`, `NoteIn`, `NoteOut`, `NoteList` (items/total/next).
- 🔁 Review: what status does a missing required field produce — and why is 422 more precise than 400 here?
- 🧪 Extra: a validator that strips title whitespace and lowercases tags.

### Day 189 — Response models, status codes, HTTPException & error handlers
- 🔎 Learn: `response_model`, `status_code=`, `HTTPException(detail)`, custom exception handlers; FastAPI "Response Model" + "Handling Errors" sections.
- ✍️ Code: 1) return `NoteOut` filtered by `response_model`. 2) `@app.post("/notes", status_code=201)`. 3) `HTTPException(404)` for a missing note. 4) a handler turning a custom `NoteNotFoundError` into your RFC-style body.
- 🛠 Build: wire `errors.py` into `main.py` so every 4xx/5xx body matches the day-184 contract.
- 🔁 Review: when does `response_model` silently hide fields you meant to expose — and how do you catch it?
- 🧪 Extra: a catch-all handler that turns uncaught exceptions into 500 JSON (no traceback leak).

### Day 190 — Dependencies & dependency injection basics
- 🔎 Learn: `Depends`, reusable callables, dependencies with parameters, `yield` dependencies; FastAPI "Dependencies" tutorial.
- ✍️ Code: 1) a `common(q, skip, limit)` dependency. 2) `get_db()` yielding a connection. 3) a stub auth dependency attaching a user to the request.
- 🛠 Build: `notes/app/deps.py` — `get_db` and `get_current_user` stubs; routes now consume them via `Depends`.
- 🔁 Review: what exactly does DI make swappable in tests (the one override you'll write)?
- 🧪 Extra: a dependency with sub-dependencies — `require_note(note_id, db)` guarded by your auth stub.

### Day 191 — Background tasks, lifespan & middleware
- 🔎 Learn: `BackgroundTasks`, the `lifespan` context manager, `@app.middleware("http")`; FastAPI "Middleware" + "Bigger Applications".
- ✍️ Code: 1) middleware logging method/path/duration per request. 2) `lifespan` running a boot-time sanity check. 3) a background task writing a delayed log line.
- 🛠 Build: add request-logging middleware + lifespan to `main.py`.
- 🔁 Review: what does `lifespan` replace and why is the context-manager form safer than `@app.on_event`?
- 🧪 Extra: background task for a "welcome email" stub — and note when you'd need a real task queue instead.

### Day 192 — Week 2 micro-check
- 🔎 Learn: skim the FastAPI tutorial index; re-read your notes.
- ✍️ Code: quiz (8): typed routes, Pydantic, statuses/exceptions, Depends, lifespan.
- 🛠 Build: `notes` runs under uvicorn; `GET /health` + in-memory `GET/POST /notes` work via curl; commit.
- 🔁 Review: grade; <6 → redo days 187–189 by rewriting `app/main.py` from memory.
- 🧪 Extra: `curl /openapi.json | python -m json.tool | head -50` — read the spec FastAPI generated for you.

---

## Week 3 — Persistence & testing (Days 193–198)

### Day 193 — Raw sqlite3 CRUD for notes
- 🔎 Learn: `sqlite3` connections, parameterized queries, `row_factory`; docs: https://docs.python.org/3/library/sqlite3.html.
- ✍️ Code: 1) `CREATE TABLE notes`. 2) `INSERT` then select by id. 3) `UPDATE`. 4) `DELETE` — every value through `?` bindings, never f-strings.
- 🛠 Build: `notes/app/db.py` — `init_db`, `create_note`, `get_note`, `list_notes`, `update_note`, `delete_note`.
- 🔁 Review: show the input that breaks an f-string query but is harmless with `?` bindings.
- 🧪 Extra: `with conn:` around a batch — prove it commits only when nothing raises.

### Day 194 — TestClient end-to-end route tests
- 🔎 Learn: `fastapi.testclient.TestClient` + pytest; FastAPI "Testing" section.
- ✍️ Code: 1) `test_health`. 2) `test_create_note_returns_201`. 3) `test_get_note_404`. 4) a register→login→create flow mirroring the spec skeleton.
- 🛠 Build: `notes/tests/test_api.py` — the first four tests green against a temp DB file.
- 🔁 Review: what does TestClient give you that a live server doesn't (speed, isolation, no ports)?
- 🧪 Extra: assert the 422 validation payload shape on a missing-title POST.

### Day 195 — Dependency overrides & temp DB via fixtures
- 🔎 Learn: `app.dependency_overrides[get_db]`, pytest fixtures, `tmp_path`; compose them.
- ✍️ Code: 1) a `client` fixture building `TestClient(app)`. 2) override `get_db` to yield a `tmp_path` DB. 3) a fresh-DB fixture per test. 4) a test proving two tests don't share notes.
- 🛠 Build: refactor `test_api.py` onto fixtures; every test hits its own temp DB.
- 🔁 Review: why must tests never touch the repo's `notes.db`?
- 🧪 Extra: run `pytest -x -q` and check coverage; count how many tests touch real disk.

### Day 196 — Pagination, filtering & search on GET /notes
- 🔎 Learn: the `{items, total, next}` contract; tag filter + substring search; `LIKE` with escaping.
- ✍️ Code: 1) `list_notes(user_id, tag, search, limit, offset)`. 2) `COUNT(*)` for total and the `next` offset. 3) escape `%`/`_` in user input before `LIKE`.
- 🛠 Build: spec items 3 + 6 live: `GET /notes?tag=work&search=python&limit=10&offset=0`.
- 🔁 Review: why return `total` + `next` instead of just slicing — what does the client avoid?
- 🧪 Extra: offset vs cursor pagination on 10k rows — measure and note when you'd switch.

### Day 197 — Abstract the DB layer behind an interface
- 🔎 Learn: repository/port pattern; code against an interface, swap the implementation later; *Architecture Patterns with Python* ch. 2.
- ✍️ Code: 1) a `NoteRepo` protocol with method signatures. 2) `SqliteNoteRepo` implementing it. 3) routes depend on the repo via `get_note_repo`.
- 🛠 Build: `notes/app/repo.py` — the interface + sqlite impl (month 8 swaps this for your mini-ORM).
- 🔁 Review: what stays identical when month 8 replaces the sqlite impl behind this interface?
- 🧪 Extra: an in-memory fake `NoteRepo` for tests — proof the interface is real.

### Day 198 — Week 3 micro-check
- 🔎 Learn: skim the sqlite3 docs "how-to" sections; re-read your notes.
- ✍️ Code: quiz (8): sqlite3, TestClient, overrides, pagination, repository interface.
- 🛠 Build: ≥ 8 tests green on temp DBs; filters + pagination demonstrated via curl; commit.
- 🔁 Review: grade; <6 → redo days 194–196; add a red-then-green test for LIKE escaping.
- 🧪 Extra: a round-trip property: for random notes, create → list → get → update → delete.

---

## Week 4 — Auth & rate limiting (Days 199–204)

### Day 199 — Password hashing (argon2/bcrypt), never plaintext
- 🔎 Learn: why salted slow hashes beat SHA/MD5; argon2 vs bcrypt trade-offs; OWASP password-storage reasoning.
- ✍️ Code: 1) hash + verify with `bcrypt` (or `argon2-cffi`). 2) wrong password → `verify` returns False. 3) prove no plaintext ever reaches a log or the DB.
- 🛠 Build: `notes/app/auth.py` — `hash_password` + `verify_password` with unit tests.
- 🔁 Review: what makes a hash string "self-describing" (algorithm + params + salt + digest)?
- 🧪 Extra: time 100 verifies and pick a work factor your laptop tolerates (~250 ms).

### Day 200 — JWT: structure, signing, validation, statelessness
- 🔎 Learn: header/payload/signature, HS256, `exp`, why tokens are stateless; https://jwt.io/introduction + PyJWT docs: https://pyjwt.readthedocs.io/.
- ✍️ Code: 1) encode + decode a token with `pyjwt`. 2) an expired token raises the expected exception. 3) a tampered payload fails signature check. 4) put `sub` and `exp` in the claims.
- 🛠 Build: `notes/app/auth.py` — `create_token(user)` + `decode_token(token)` with tests.
- 🔁 Review: what does "stateless" cost you — and what do you need if you must revoke instantly?
- 🧪 Extra: decode your own token's three base64 segments by hand.

### Day 201 — /users, /auth/token, /users/me
- 🔎 Learn: register → login → identity flow; the 401-vs-404 choice for "user exists".
- ✍️ Code: 1) `POST /users` creates + hashes (409 on duplicate username). 2) `POST /auth/token` verifies and returns `{access_token}`. 3) `GET /users/me` via `Authorization: Bearer`.
- 🛠 Build: spec items 1 + 4 — all three routes live and tested; no plaintext anywhere.
- 🔁 Review: what status does a wrong password get, and why is "unknown user" often a 401 too?
- 🧪 Extra: a `response_model` for `/users/me` that can never serialize the hash.

### Day 202 — Ownership & access control on notes (403 vs 404)
- 🔎 Learn: object-level authorization; the 403-vs-404 information-leak trade-off (spec item 5).
- ✍️ Code: 1) notes carry `user_id` at creation. 2) `GET/PUT/DELETE /notes/{id}` scoped by owner. 3) user B touching user A's note gets your documented choice.
- 🛠 Build: the spec's `test_user_isolation` green; justify 403 or 404 in `API_DESIGN.md`.
- 🔁 Review: when is 404 the *safer* answer than 403 — and what do you leak either way?
- 🧪 Extra: implement both modes and argue each with a comment in the test.

### Day 203 — Wire the month-5 rate limiter on /auth/token → 429
- 🔎 Learn: dogfood `projects/04-rate-limiter` as a FastAPI dependency; per-IP bucket.
- ✍️ Code: 1) a `rate_limit` dependency reading `request.client.host`. 2) denied calls raise 429. 3) import your month-5 library as-is — no rewrite.
- 🛠 Build: spec item 7 — a burst of 6 `/auth/token` calls, 6th returns 429.
- 🔁 Review: why limit `/auth/token` but not `GET /notes`, and per IP vs per user?
- 🧪 Extra: switch the key to username and add a `Retry-After` header assertion.

### Day 204 — Week 4 micro-check
- 🔎 Learn: skim the OWASP API Security Top 10 — tick the three you've addressed.
- ✍️ Code: quiz (8): hashing, JWT, endpoints, access control, rate limiting.
- 🛠 Build: ≥ 15 tests green (spec item 8): auth + isolation + 429 all proven; commit.
- 🔁 Review: grade; <6 → redo days 199–201; decode one expired token by hand.
- 🧪 Extra: run the spec's `test_api.py` skeleton unchanged — every test must pass.

---

## Week 5 — Docker, review & ship (Days 205–210)

### Day 205 — Docker basics + month progress check
- 🔎 Learn: images vs containers, layers, `Dockerfile`, port mapping; https://docs.docker.com/get-started/.
- ✍️ Code: 1) `docker pull python:3.12-slim` and run it interactively. 2) `docker run -p` a container serving something. 3) `docker ps` / `docker images` / cleanup.
- 🛠 Build: progress check first — run the full notes suite; fix every red test before touching Docker.
- 🔁 Review: image vs running container, in one sentence.
- 🧪 Extra: `docker image history python:3.12-slim` — see the layers you inherit.

### Day 206 — A production-minded Dockerfile for FastAPI
- 🔎 Learn: non-root `USER`, `HEALTHCHECK`, dependency-first copy ordering, `.dockerignore`; Dockerfile best practices.
- ✍️ Code: 1) copy `pyproject.toml`, install deps, then copy app. 2) create a non-root user. 3) `HEALTHCHECK` hitting `/health`. 4) run `uvicorn app.main:app --host 0.0.0.0 --port 8000`.
- 🛠 Build: `notes/Dockerfile` per spec item 8; `docker build -t notes-api .` succeeds.
- 🔁 Review: name three attack classes a non-root user slows down in a web container.
- 🧪 Extra: a `.dockerignore` (`__pycache__`, `.venv`, `.pytest_cache`) and a rebuilt image.

### Day 207 — docker-compose: api + db with volumes
- 🔎 Learn: `docker-compose.yml` services, networks, named volumes, `depends_on`; Compose docs.
- ✍️ Code: 1) `services.api` building from `.`. 2) `services.db` for SQLite (or a real db service) with a volume. 3) `volumes:` so data survives `up`/`down`.
- 🛠 Build: `docker compose up` serves the API on 8000; a created note survives a restart.
- 🔁 Review: why must the DB live *outside* the container — what breaks if it doesn't?
- 🧪 Extra: `docker compose logs -f` and `docker compose exec api pytest -q`.

### Day 208 — Secrets via env vars, CORS & hardening notes
- 🔎 Learn: 12-factor config — `SECRET_KEY`/`DB_PATH` from env, `CORSMiddleware`, security headers.
- ✍️ Code: 1) read settings from env with sane dev defaults. 2) `CORSMiddleware` limited to one dev origin. 3) a security header (`X-Content-Type-Options`). 4) a `dev.env.example`.
- 🛠 Build: compose passes `env_file`; a container smoke test returns 200 on `/health`.
- 🔁 Review: what does env-config buy you in prod that a hardcoded default cannot?
- 🧪 Extra: `docker compose down -v` then `up` — volume survives; rotate the secret by restart.

### Day 209 — Code review + README (ship day)
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row against `notes/`.
- ✍️ Code: fix the top-3 weakest rubric items; write the README (run, curl smoke, auth flow).
- 🛠 Build: the spec's curl smoke — register → login → CRUD → list → logout — executed live.
- 🔁 Review: which rubric row is your weakest and what is the one improvement for month 8?
- 🧪 Extra: post the repo to r/learnpython and ask for a review.

### Day 210 — Month checkpoint
- 🔎 Learn: tick each 🎯 Goal at the top of this file; skim the spec's acceptance list.
- ✍️ Code: full matrix run — `pytest -q`, `docker build`, `docker compose up`, curl smoke.
- 🛠 Build: tag `notes-api-v1`; write the one-paragraph month-7 recap into your notes.
- 🔁 Review: self-score each goal 1–5; list the month-8 targets (SQL + ORM keys).
- 🧪 Extra: pre-stage month 8 — create a scratch `practice.db` with sample users/notes data.

## ✅ Month 7 checkpoint
- [ ] `API_DESIGN.md` written; every 4xx/5xx uses the RFC-style JSON error contract.
- [ ] Auth done right: hashed passwords, JWT, expired/forged → 401, isolation test green.
- [ ] `/auth/token` burst → 6th call 429 from your month-5 limiter.
- [ ] ≥ 15 pytest tests green; no stack traces in JSON bodies.
- [ ] Dockerfile + compose; container serves 8000; config via env.
- [ ] Tagged `notes-api-v1`; README has the working curl walkthrough.

## 📚 This month's resources
- FastAPI docs & tutorial: https://fastapi.tiangolo.com/ · Pydantic: https://docs.pydantic.dev/
- PyJWT: https://pyjwt.readthedocs.io/ · bcrypt: https://pypi.org/project/bcrypt/
- MDN HTTP overview: https://developer.mozilla.org/en-US/docs/Web/HTTP
- OpenAPI spec: https://swagger.io/specification/ · editor: https://editor.swagger.io/
- Docker docs: https://docs.docker.com/
- Python stdlib: `http.server` https://docs.python.org/3/library/http.server.html · `json` https://docs.python.org/3/library/json.html · `sqlite3` https://docs.python.org/3/library/sqlite3.html
- Book (from roadmap/resources.md): *Web APIs with Python & FastAPI* — pair it with the official FastAPI tutorial.
