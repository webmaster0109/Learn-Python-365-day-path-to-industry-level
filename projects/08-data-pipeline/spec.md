# Project 8 — 🧹 Scheduled Data Pipeline (scraper → DB → report)

**Month 9 · days 241–270 · level: advanced · automation that runs on its own**

## Learning goals
- Respectful scraping: `robots.txt`, User-Agent, **your own rate limiter** in front of requests.
- HTML parsing with `selectolax` or BeautifulSoup + robust error handling (retry, respect 429/503).
- Clean to structured data (dates, numbers, currencies), dedupe, validate.
- Load into SQLite (or reuse your mini-ORM), then analyze with pandas and produce a Markdown/CSV report.
- Schedule with `APScheduler`/`cron`; structured logging + observability of the pipeline runs.

## Spec — "Today in Tech News" (pick your own flavor: movies, weather, stock, prices…)
1. `collect` — fetch article listings from 3+ sources (e.g., HN API, a blog RSS, a news page). Store raw HTML to `raw/` (auditable).
2. `clean` — parse, normalize fields (`title`, `url`, `published_at`, `score`, `source`), dedupe by URL hash.
3. `load` — upsert into SQLite `articles` table (unique on URL).
4. `analyze` — pandas: top sources by volume, busiest hour-of-day, title keyword counts, n-day trend; output `report.md` with a small table + chart (matplotlib PNG).
5. `run` — pipeline end-to-end; `scheduled` — run `collect+clean+load` every N hours (APScheduler or cron entrypoint), and `analyze` daily.
6. Every run writes structured logs (`pipeline.log` with timestamps, counts, errors) and a `runs` table row: `{run_id, started_at, ended_at, status, counts}`.

Design for **failure**: a dead source must not kill the run — per-source `try/except`, continue, log. Rate-limit politeness is graded in your tests: a fake source that asserts no more than X requests/minute.

## Weekly mapping (from `months/month-09`)
- Days 241–252: request layer + rate limiting + parsing one source end-to-end.
- Days 253–264: clean/load/dedupe + analyze with pandas + report.
- Days 265–270: scheduling, observability, fault-injection tests, README.

## Acceptance criteria
- [ ] 3 sources configured via a small registry; per-source failure isolation proven by a test with a dead endpoint.
- [ ] Rate limiter integrated: fake-HTTP test asserts max request rate is respected.
- [ ] Dedupe: re-running `clean` on the same raw files inserts nothing new.
- [ ] `report.md` regenerates from the DB; contains at least one table + one chart.
- [ ] Scheduled mode: a test runs a fast schedule (every 2s) twice and confirms two runs recorded.
- [ ] Logs exist per run; `runs` table reflects success/failure per run.
- [ ] `pytest` green; README documents `python pipeline.py collect|clean|load|analyze|run|scheduled`.

## Stretch (`🧪`)
- Browser-level source with `playwright` · notification (email/Telegram) when a keyword spikes · incremental refresh (only new articles) · warehouse schema with star tables.

## Reference test skeleton (`tests/test_pipeline.py`)
```python
import pytest, sqlite3
from pipeline import collect, clean, load, analyze

def test_dedupe_on_url(conn):
    a = {"title": "X", "url": "https://a.com/1", "published_at": "2026-08-10", "source": "hn"}
    load(conn, [a, {**a, "title": "X (dup)"}])     # same URL
    assert conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0] == 1

def test_normalize_dates_and_numbers(conn):
    raw = {"published_at": "Mon, 10 Aug 2026 09:00:00 +0000", "score": "1,234"}
    c = clean([raw])
    assert c[0]["published_at"] == "2026-08-10T09:00:00+00:00"
    assert c[0]["score"] == 1234

def test_source_failure_isolated(conn, failing_source):
    results = collect(sources=[failing_source, real_ok_source])
    assert len(results) == len(real_ok_source.pages)   # still got good data

def test_rate_limit_respected(mock_server):
    from pipeline import fetch
    for _ in range(20):
        fetch("https://example.com", limiter=limiter(5, per=60))
    assert mock_server.request_times[0] - mock_server.request_times[-1] <= 20  # spacing

def test_analysis_has_expected_columns(report):
    assert {"date", "count"} <= set(report.index.names or report.columns)
```
Adjust to your architecture — behaviors are the contract.