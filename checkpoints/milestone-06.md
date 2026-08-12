# Milestone 6 / Final — "Portfolio & First OSS Contribution"

**When: end of month 12 (program day 365)** · The finish line.

## Exit criteria (all must hold by day 365)
- [ ] **Capstone** deployed (docker-compose full stack up), README with diagram, design doc committed.
- [ ] **Load test** number recorded & posted to repo (e.g., "≥300 RPS on redirect with 4 workers").
- [ ] **OSS PR** merged OR, if a maintainer backlog exists, a realistic PR with maintainer discussion + a polite follow-up (document it).
- [ ] **Portfolio page**: one page listing 10 projects, each with repo + one-line pitch + the metric that proves it works.
- [ ] Final code-review rubric run on the capstone: all rows ≥ 4.
- [ ] `git log` — 365 days of *roughly* daily commits. Where gaps exist, they're explained, not hidden.

## Final timed task (90 minutes)
Re-run **Milestone 1's ATM simulator** from scratch, but this time the code should look like a professional wrote it: dataclasses, typed signatures, pytest tests with fixtures, ruff-clean, docstrings, a `README`. Diff it mentally against day-30 you. This is your "before/after" photo.

## Self-assessment rubric (full year)
| Skill | Day-30 you | Day-365 you |
|---|---|---|
| Language fluency | could read simple scripts | writes idiomatic, typed Python in any domain |
| Systems thinking | single-file scripts | distributes work across processes/async/queues |
| Databases | "some SQL string" | designs schemas, optimizes queries, writes an ORM |
| Engineering practice | "code first" | design → test → review → CI → ship |
| Career confidence | "learn Python someday" | interview-ready with a portfolio of built systems |

## What to do if something's still low
Be precise and honest: pick **one** gap, and give it a 2-week sustained follow-up (not "redo the whole year"):
- Weak SQL → 2 weeks of SQLBolt + query kata.
- Weak concurrency → rebuild the task-queue worker in async-only mode.
- Weak system design → write the capstone's design doc *again*, 3 pages, from memory.
Put the plan in `notes/after-year-1.md` and start Year 2 with a fresh tracker day 1.

## Year-2 options (celebrate, then choose)
Continue with the strongest fit: (a) Django full-stack, (b) Data Science/ML with pytorch, (c) DevOps/SRE with scale engineering, (d) systems/embedded with Rust+Python interop, (e) become the reviewer: mentorship mode on `/r/learnpython`.

## Final retrospective (write this properly — 200+ words)
What made the difference between your Day-30 and Day-365 selves? Which habit (daily commit, project step, review block) had the highest ROI? What advice would you give your Day-0 self?