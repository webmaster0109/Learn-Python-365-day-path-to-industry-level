# Month 9 — Data & Automation (Days 241–270)

> Theme: **Automate with respect.** A data pipeline that fetches politely, cleans hard, analyzes with pandas, and schedules itself — and survives when a source dies.

**Program days:** 241–270 · **Project:** 🧹 Scheduled data pipeline · **Checkpoint:** month-end self-check

## 🎯 Goals
- Scrape several sources politely: robots.txt, User-Agent, retries with backoff, your own rate limiter.
- Parse and clean HTML into validated, deduped, typed records with per-source fault isolation.
- Load idempotently into SQLite; analyze with pandas; render a Markdown report + chart.
- Schedule runs with APScheduler; structured JSON logs and a `runs` table that observes the pipeline.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 241–246 | Scraping politely |
| 2 | 247–252 | Cleaning & structuring |
| 3 | 253–258 | pandas: analysis & reporting |
| 4 | 259–264 | ETL & scheduling |
| 5 | 265–270 | Observability & ship |

## 📦 Project — Scheduled Data Pipeline
`projects/08-data-pipeline/spec.md`. One source end-to-end by day 252, pandas + report by day 258, ETL + scheduler by day 264, observed and shipped by day 270 — the reference test skeleton and its failure-isolation clauses are the contract.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Scraping politely (Days 241–246)

### Day 241 — requests: sessions, headers, timeouts
- 🔎 Learn: `requests.Session` reuse, per-request headers, `timeout` — never a naked `requests.get`; docs: https://requests.readthedocs.io/.
- ✍️ Code: 1) a Session with a browser-ish User-Agent. 2) `get(url, timeout=10)` three times and time it. 3) read `response.json()` / `.status_code` gracefully.
- 🛠 Build: `pipeline/fetch.py` — a module-level `fetch(url)` built on a configured Session.
- 🔁 Review: why reuse a Session, and what exactly does `timeout` protect you from?
- 🧪 Extra: `raise_for_status()` plus a mapping of 4xx vs 5xx to distinct exceptions.

### Day 242 — robots.txt, User-Agent & your rate limiter in front of requests
- 🔎 Learn: robots.txt semantics, `urllib.robotparser`, polite defaults — and dogfood your month-5 rate limiter.
- ✍️ Code: 1) check `can_fetch` for your 3 sources. 2) wrap `fetch` with your month-5 limiter (import the library, don't rewrite). 3) a fake slow server asserting request spacing.
- 🛠 Build: `pipeline/sources.py` — a `Source(name, url, ...)` registry; `fetch` is now robots-aware + rate-limited.
- 🔁 Review: beyond ethics — what do `Crawl-delay` and a 429 tell you about a host's limits?
- 🧪 Extra: a `--dry-run` mode printing only the robots decisions per source.

### Day 243 — Retries with backoff on 429/503
- 🔎 Learn: retry policies, exponential backoff + jitter, honoring `Retry-After`; never retry 4xx.
- ✍️ Code: 1) a retry loop: 3 attempts, backoff, only for 429/503/5xx. 2) honor `Retry-After` when present. 3) confirm a 404 never retries.
- 🛠 Build: `fetch_with_retry(url)` in `pipeline/fetch.py`, used by `collect`.
- 🔁 Review: why jitter the backoff, and why is a 400 a permanent (non-retryable) answer?
- 🧪 Extra: a fake server failing the first 2 calls then succeeding — your retry test.

### Day 244 — HTML structure & browser devtools
- 🔎 Learn: DOM/tags/attributes/classes; DevTools "Inspect" to locate data; choose selectors per source.
- ✍️ Code: 1) fetch one listing page into `raw/`. 2) find where title/date/link live in DevTools. 3) record the selectors as plain strings in the source registry.
- 🛠 Build: `pipeline/sources.py` grows `title_sel`, `url_sel`, `date_sel` for all 3 sources.
- 🔁 Review: is the data a text node, an attribute (`href`), or an aria label — how do you decide?
- 🧪 Extra: `curl` the same page twice and diff — catch server-side rendering drift early.

### Day 245 — Parsing with selectolax or BeautifulSoup
- 🔎 Learn: one parser well — CSS select, extraction, `.text` vs attributes; selectolax docs: https://selectolax.readthedocs.io/ or bs4: https://www.crummy.com/software/BeautifulSoup/bs4/doc/.
- ✍️ Code: 1) load a saved `raw/*.html` and parse. 2) extract titles/hrefs/date text with `.css()`. 3) a missing element → None, not a crash.
- 🛠 Build: `pipeline/parse.py` — turn one saved raw page into candidate record dicts.
- 🔁 Review: `.text` vs `.get("href")` — which needs cleanup after extraction, and why?
- 🧪 Extra: a 30-line parser on `html.parser` alone — see what the library saves you.

### Day 246 — Week 1 micro-check
- 🔎 Learn: skim the requests + robotparser docs; re-read your notes.
- ✍️ Code: quiz (8): sessions, robots, retries, DevTools, parsing.
- 🛠 Build: `collect()` fetches all 3 sources politely; one source parsed end-to-end; commit `raw/` samples.
- 🔁 Review: grade; <6 → redo days 241–243; add a jitter assertion to your backoff test.
- 🧪 Extra: the spec's rate-limit test — 20 fetches via a fake server, spacing asserted.

---

## Week 2 — Cleaning & structuring (Days 247–252)

### Day 247 — Datetime parsing (datetime/zoneinfo)
- 🔎 Learn: `datetime`/`time`, `zoneinfo`, `fromisoformat`, `strptime` format codes; docs: https://docs.python.org/3/library/datetime.html + https://docs.python.org/3/library/zoneinfo.html.
- ✍️ Code: 1) parse RFC-822 `"Mon, 10 Aug 2026 09:00:00 +0000"`. 2) parse `"2026-08-10T09:00:00Z"` and convert to UTC. 3) normalize everything to ISO-8601 UTC strings.
- 🛠 Build: `pipeline/clean.py` — `clean_datetime(raw)` matching the spec's expected output exactly.
- 🔁 Review: aware vs naive — why must the DB never hold wall-clock timestamps?
- 🧪 Extra: a 4-format table (RFC-822, ISO-Z, plain date, epoch) → one canonical string.

### Day 248 — Number cleaning + validation
- 🔎 Learn: currency/thousands separators, units, int vs float; validation so garbage never lands in the DB.
- ✍️ Code: 1) `"1,234"` → 1234. 2) `"$12.50"` → 12.50. 3) `clean_score` returning int or None. 4) reject `"N/A"` and log it.
- 🛠 Build: `clean_number(raw)` + `clean_record(dict)` returning validated dicts (spec test shape).
- 🔁 Review: define "valid but wrong" — how would you catch a score that is 1,000× off?
- 🧪 Extra: per-field invariants (type + bounds) enforced before load.

### Day 249 — Dedupe via URL normalization + hashing
- 🔎 Learn: URL normalization (scheme/host/case, trailing slash, query strip), a stable digest for the key.
- ✍️ Code: 1) `normalize_url` on your sources' real links. 2) `hashlib.sha256` of the normalized URL. 3) dedupe a record list before load.
- 🛠 Build: `pipeline/dedupe.py` + the spec's `test_dedupe_on_url` green (same URL → one row).
- 🔁 Review: why key on URL instead of title — name two title collisions that would break dedupe.
- 🧪 Extra: strip `?utm_source=` params and dedupe the survivors.

### Day 250 — Dataclasses + JSONL output
- 🔎 Learn: dataclasses (`frozen=True`, `__post_init__`), JSONL as line-per-record audit; docs: https://docs.python.org/3/library/dataclasses.html.
- ✍️ Code: 1) `@dataclass Article` with typed fields. 2) `asdict` → one `json.dumps` per line → `articles.jsonl`. 3) read JSONL back into dataclasses in a test.
- 🛠 Build: `clean` writes `data/articles.jsonl`; the load path consumes it.
- 🔁 Review: why JSONL beats one JSON array for an append-only pipeline (crash mid-file)?
- 🧪 Extra: `dataclass(slots=True)` + a `__post_init__` re-validating numbers.

### Day 251 — Per-source fault isolation
- 🔎 Learn: design so one dead source can't kill the run; per-source `try/except`, log, continue.
- ✍️ Code: 1) `collect()` wraps each source separately. 2) a `failing_source` fixture — collect still returns the good data. 3) log the failure with its traceback.
- 🛠 Build: the spec's `test_source_failure_isolated` green.
- 🔁 Review: what else can fail besides HTTP (parser drift, schema change) — is your design ready?
- 🧪 Extra: per-source batch JSONL, so one wrecked source never loses the other files.

### Day 252 — Week 2 micro-check
- 🔎 Learn: skim the datetime/dataclasses docs; re-read your notes.
- ✍️ Code: quiz (8): datetimes, numbers, dedupe, dataclasses, fault isolation.
- 🛠 Build: clean → dedupe → JSONL for one source end-to-end; date/number/dedupe tests green.
- 🔁 Review: grade; <6 → redo days 247–249 with 5 fresh raw samples.
- 🧪 Extra: a corrupted-record test — a broken date goes to `rejects.jsonl`, the run continues.

---

## Week 3 — pandas: analysis & reporting (Days 253–258)

### Day 253 — Series & DataFrame basics
- 🔎 Learn: columns/index, Series ops, `head`, boolean selection; docs: https://pandas.pydata.org/docs/.
- ✍️ Code: 1) a DataFrame from your JSONL. 2) the `score` column's mean. 3) rows where `score > 100`.
- 🛠 Build: `pipeline/analyze.py` — `load_df(path)` returning a typed DataFrame.
- 🔁 Review: Series vs DataFrame vs plain list of dicts — when does each fit?
- 🧪 Extra: `df.info()` and `.dtypes` — see what pandas inferred about your columns.

### Day 254 — Reading CSV/JSON + dtypes + missing values
- 🔎 Learn: `read_csv`/`read_json`, dtype rescue, `NaN`/`NA`, `fillna`/`dropna`; pandas I/O + missing-data docs.
- ✍️ Code: 1) `pd.read_json("articles.jsonl", lines=True)`. 2) force `published_at` to datetime. 3) handle missing scores (count vs mean). 4) state what NaN means here.
- 🛠 Build: `load_df` sets dtypes; the missing-score policy is documented in the README.
- 🔁 Review: five things that can produce NaN — which indicate a parser bug vs legitimate absence?
- 🧪 Extra: `pd.to_numeric(errors="coerce")` + a test that a `"1.234,5"` value didn't silently drop.

### Day 255 — Filtering, grouping & aggregations
- 🔎 Learn: `groupby`, `.agg`, named aggregations, `value_counts`; pandas "Grouping" section.
- ✍️ Code: 1) top sources by article count. 2) mean score per source. 3) title keyword counting (`"python"`). 4) a source × day cross-tab.
- 🛠 Build: the spec's analyze outputs — top sources + keyword counts as DataFrames.
- 🔁 Review: after `groupby(...).agg(...)` what did the index become — and what does `as_index=False` change?
- 🧪 Extra: named aggs — `.agg(count=('id','count'), avg=('score','mean'))`.

### Day 256 — Time-series: resample + trends
- 🔎 Learn: datetime index, `resample("1D")`, rolling windows, `.shift`, pandas time-series docs.
- ✍️ Code: 1) daily counts from `published_at`. 2) a 7-day rolling mean. 3) a 3-day lag diff. 4) hour-of-day and day-of-week breakdowns.
- 🛠 Build: the spec's "busiest hour" + "n-day trend" from the analyze list.
- 🔁 Review: resample vs rolling vs shift — which answers "trend" and which answers "seasonality"?
- 🧪 Extra: `.resample("1h").count()` on 50k rows — sanity-check the cardinality.

### Day 257 — Markdown/CSV output + matplotlib basics
- 🔎 Learn: Markdown table rendering, `to_csv`, matplotlib line/bar basics; https://matplotlib.org/stable/.
- ✍️ Code: 1) render the trend DataFrame as a Markdown table. 2) a top-sources bar chart → `report.png`. 3) a daily-counts line chart → verify the file is non-empty.
- 🛠 Build: `analyze` writes `report.md` + charts (the spec item 4 contract).
- 🔁 Review: tables must be precise, charts must be evocative — where do readers check numbers?
- 🧪 Extra: a style pass — grid, readable ticks, no cut-off labels; render headless without X11.

### Day 258 — Week 3 micro-check
- 🔎 Learn: skim pandas "10 minutes to pandas"; re-read your notes.
- ✍️ Code: quiz (8): Series/DataFrame, dtypes/NaN, groupby, resample, output.
- 🛠 Build: `analyze` produces `report.md` with ≥ 1 table + ≥ 1 chart from the DB; the spec's column test green.
- 🔁 Review: grade; <6 → redo days 254–256 with a tiny hand-made CSV quiz set.
- 🧪 Extra: matplotlib style pinned in one call — every future chart looks identical.

---

## Week 4 — ETL & scheduling (Days 259–264)

### Day 259 — Pipeline architecture: collect/clean/load/analyze
- 🔎 Learn: staged design — each stage pure and independently runnable; the spec's six CLI commands.
- ✍️ Code: 1) `pipeline.py` exposing `collect|clean|load|analyze|run`. 2) `run` chains them and collects stage metadata. 3) a `--source` filter flag.
- 🛠 Build: `python pipeline.py run` works end-to-end — network → DB → report — on one source.
- 🔁 Review: what does stage separation buy you — which stage can you debug with a fixture alone?
- 🧪 Extra: a `--dry-run` printing the stage plan without touching the network.

### Day 260 — Load with upsert + idempotency
- 🔎 Learn: SQLite `ON CONFLICT(url) DO UPDATE`, idempotent re-runs, `INSERT OR IGNORE` semantics.
- ✍️ Code: 1) `load()` upserts on url. 2) clean+load twice — rowcount stays stable. 3) an `updated_at` bumped on conflict.
- 🛠 Build: `load(conn, records)` + the dedupe test green at the SQL level.
- 🔁 Review: what exact "input → output" guarantee must a re-run satisfy to be idempotent?
- 🧪 Extra: upsert vs insert-or-ignore on a duplicate — assert which fields change on run 2.

### Day 261 — APScheduler basics + cron syntax
- 🔎 Learn: `BackgroundScheduler`, cron triggers, timezone-aware jobs; docs: https://apscheduler.readthedocs.io/.
- ✍️ Code: 1) a job running collect+clean+load every 5 minutes cron-style. 2) analyze daily at 06:00. 3) a fast schedule (every 2s) fired twice in a test.
- 🛠 Build: `pipeline/scheduled.py` — your scheduler entrypoint; the two-runs test green.
- 🔁 Review: spell out "every 4 hours on weekdays" in cron fields — say each field aloud.
- 🧪 Extra: `add_job(..., max_instances=1)` so overlapping runs can't pile up.

### Day 262 — Run-history table + run metadata
- 🔎 Learn: a `runs(run_id, started_at, ended_at, status, counts)` table; recording per-stage counts.
- ✍️ Code: 1) DDL for `runs`; insert on start. 2) update ended_at/status at the end (success/failure). 3) record collected/cleaned/loaded counts.
- 🛠 Build: the spec's `runs` table reflecting success/failure + counts per run.
- 🔁 Review: "was the 3am run OK?" — does your table answer that in one SELECT?
- 🧪 Extra: a `last_run` helper returning status, duration and counts in one query.

### Day 263 — Environment config: .env & secrets
- 🔎 Learn: load `.env` + real-env override, 12-factor config; logs must never print secrets.
- ✍️ Code: 1) a `PipelineConfig` dataclass from env (db path, sources, schedule). 2) a `dev.env.example`. 3) a test asserting no secret ever reaches a log.
- 🛠 Build: `pipeline/config.py` — every stage reads from one config object.
- 🔁 Review: config vs hardcode — which of your 3 sources legitimately belongs in config?
- 🧪 Extra: run the pipeline with an empty env — which failure is loud and which is silent?

### Day 264 — Week 4 micro-check
- 🔎 Learn: skim the APScheduler docs; re-read your notes.
- ✍️ Code: quiz (8): stages, upsert, cron, runs table, config.
- 🛠 Build: `run` + `scheduled` both green; the `runs` table holds rows with statuses and counts.
- 🔁 Review: grade; <6 → redo days 261–262 with a manual cron checklist.
- 🧪 Extra: an overlap test — slow stage, two fast triggers, `max_instances=1` proven real.

---

## Week 5 — Observability & ship (Days 265–270)

### Day 265 — Structured logging: JSON logs, levels, correlation ids
- 🔎 Learn: structured log payloads, `logging` levels, a per-run `run_id` correlation thread.
- ✍️ Code: 1) a JSON `logging.Formatter`. 2) start/end entries carrying run_id + counts. 3) levels: info per stage, warning per dead source, error per crash.
- 🛠 Build: `pipeline/logging_setup.py` — the JSON formatter wired into every stage.
- 🔁 Review: why does grep-friendly JSON beat prose logs at 3am (what do you filter for)?
- 🧪 Extra: a trace_id threaded through fetch → clean → load — one grep is one run's story.

### Day 266 — Metrics counters + health endpoints
- 🔎 Learn: simple counters (articles per source, failures, run duration) persisted per run; a `/health`-style check function.
- ✍️ Code: 1) a metrics dict bumped per event. 2) persist `metrics.json` per run. 3) `health()` — DB reachable + last run sane.
- 🛠 Build: `pipeline/metrics.py` — counters emitted in each run's summary line.
- 🔁 Review: which three metrics tell you a scraper is silently dying this week?
- 🧪 Extra: a trend view — daily counts so your report shows pipeline health over time.

### Day 267 — Reporting from the runs table
- 🔎 Learn: joining the pipeline to itself — run history trends: success rate, duration, counts/day.
- ✍️ Code: 1) `runs_report()` — success/failure per day. 2) min/avg/max duration. 3) a daily-collected-counts chart.
- 🛠 Build: a report section generated *from* `runs` — the pipeline now observes itself.
- 🔁 Review: what's the single most actionable number there — and who reads it first?
- 🧪 Extra: an alarm — two consecutive failed runs log CRITICAL and write `alarm.lastfail`.

### Day 268 — Code review + README (ship day)
- 🔎 Learn: `checkpoints/code-review-rubric.md` — run every row against the pipeline.
- ✍️ Code: fix the top-3 weakest items; write the README per spec — all six commands with examples.
- 🛠 Build: the acceptance walkthrough — 3 sources, dead-source test, rate-limit test, dedupe, report, scheduler, logs.
- 🔁 Review: which rubric row hurt most (fault injection? performance?) — note the month-10 target.
- 🧪 Extra: add one source you actually read (an RSS/blog you follow) so the pipeline runs for real.

### Day 269 — Buffer & community day
- 🔎 Learn: 30 min — skim the web-scraping chapter of *Automate the Boring Stuff* (https://automatetheboringstuff.com) + one pandas cookbook recipe.
- ✍️ Code: 2 exercism katas; run the full pipeline blind from a clean venv.
- 🛠 Build: leftover fixes; finish any red test.
- 🔁 Review: write the one-page month-9 recap — the three hardest moments and how you escaped.
- 🧪 Extra: post the report + repo to r/learnpython and ask for a review.

### Day 270 — Month checkpoint
- 🔎 Learn: tick each 🎯 Goal at the top of this file; skim the spec's acceptance list.
- ✍️ Code: full run — `python pipeline.py run`, `scheduled` smoke, `pytest -q`.
- 🛠 Build: tag `pipeline-v1`; `report.md` + chart regenerated; README matches the commands.
- 🔁 Review: self-score each goal 1–5; write the month-10 expectations (the mini linter — AST begins next).
- 🧪 Extra: leave the exact crontab line you'd use on a real server in your notes.

## ✅ Month 9 checkpoint
- [ ] 3 sources in a registry; fetch is polite — robots, rate limiter, retries with backoff.
- [ ] Dead-source test green; rate-limit test proves request spacing.
- [ ] Clean/load idempotent; dedupe on URL proven by a re-run.
- [ ] `report.md` + chart regenerated from the DB; analyze contract columns present.
- [ ] Scheduler runs; `runs` table + JSON logs reflect every run.
- [ ] Tagged `pipeline-v1`; README documents all six commands.

## 📚 This month's resources
- requests: https://requests.readthedocs.io/
- selectolax: https://selectolax.readthedocs.io/ · BeautifulSoup: https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- pandas: https://pandas.pydata.org/docs/ · matplotlib: https://matplotlib.org/stable/
- APScheduler: https://apscheduler.readthedocs.io/
- Python stdlib: `datetime` https://docs.python.org/3/library/datetime.html · `zoneinfo` https://docs.python.org/3/library/zoneinfo.html · `dataclasses` https://docs.python.org/3/library/dataclasses.html · `sqlite3` https://docs.python.org/3/library/sqlite3.html
- Free book (from roadmap/resources.md): *Automate the Boring Stuff* — https://automatetheboringstuff.com
