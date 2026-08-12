# Month 12 — Industry Readiness (Days 331–365)

> Theme: **The last mile.** Review like a senior, contribute to real open source, rehearse interviews, build a portfolio that survives scrutiny — then cross the finish line at Milestone 6.

**Program days:** 331–365 · **Project:** 🚀 Capstone + OSS PR · **Checkpoint:** `checkpoints/milestone-06.md` (day 365)

## 🎯 Goals
- Read and review code like a senior: scan order, review questions, security & performance checklists.
- Submit a real PR to an open-source Python project (merged or a documented maintainer discussion).
- Train the interview muscles: algorithms (LeetCode/NeetCode), system design *of your own systems*, behaviorals out loud.
- Portfolio, résumé, Year-2 plan, and a 3-minute showcase — then Milestone 6.

## 🗓 Syllabus at a glance
| Week | Days | Focus |
|---|---|---|
| 1 | 331–336 | Code review practice |
| 2 | 337–342 | Real OSS contribution |
| 3 | 343–348 | Algorithmic interview gym |
| 4 | 349–354 | System design for Python services |
| 5 | 355–360 | Portfolio & specialization |
| Final stretch | 361–365 | Rubric finals, before/after, recap & **Milestone 6** |

## 📦 Project — 🚀 Capstone + OSS PR
The capstone (feature-frozen at day 350) is your portfolio centerpiece; this month adds a real OSS PR plus the review, interview, and portfolio work that turns it into a résumé. The final five days are the stretch block: rubric finals, the Milestone-1 ATM before/after, the year recap, the Year-2 path, and **Milestone 6** on day 365 — `checkpoints/milestone-06.md`.

## Rhythm reminder
`🔎 Learn (45min) · ✍️ Code (90min) · 🛠 Build (60min) · 🔁 Review (30min) · 🧪 Extend (30min)` — see `roadmap/00-overview.md`.

---

## Week 1 — Code review practice (Days 331–336)

### Day 331 — Reading code fast: scan order & entry points
- 🔎 Learn: the fast-read method — README → package entry point → trace one feature end-to-end; grep the callers before reading the callee.
- ✍️ Code: open a pip-installed library you love, find its entry point, trace one feature, and write a 100-word summary + diagram.
- 🛠 Build: 30-min timed read of a capstone file you wrote months ago; list the questions a stranger would ask.
- 🔁 Review: what 3 places do you look first in an unfamiliar codebase — and why those?
- 🧪 Extra: pick one merged PR on a big Python project and trace the diff's ripple through its tests.

### Day 332 — Reviewing large PRs: which questions matter
- 🔎 Learn: review heuristics — scope, correctness, tests, naming; read how seniors comment (blocking vs nit).
- ✍️ Code: take a 100+ line PR from a public Python repo; write your review: 2 blockers, 2 nits, 1 praise — verify each against the code.
- 🛠 Build: apply `checkpoints/code-review-rubric.md` to that PR; keep the review log in `notes/review-log.md`.
- 🔁 Review: what separates "request changes" from "approve with comments" — where's your line?
- 🧪 Extra: re-review one of your own month-11 PRs as the reviewer this time.

### Day 333 — Reviewing your own capstone with fresh eyes
- 🔎 Learn: the "joined this week" trick — review the repo as if you'd never seen it.
- ✍️ Code: fresh-eyes pass: find 3 real smells (naming, dead code, unhandled edge) and fix them now.
- 🛠 Build: a `TOP5.md` of issues found with file:line, top-2 scheduled for fixing before day 365.
- 🔁 Review: if a stranger opened your README — which thing would stop them from running it?
- 🧪 Extra: a `demo.sh` that boots the whole stack and exercises all 5 core features.

### Day 334 — Security review checklist
- 🔎 Learn: the abridged OWASP Top 10 — injection, SSRF, secrets, broken auth; https://owasp.org/www-project-top-ten/
- ✍️ Code: audit the capstone: injection surfaces, secrets in git history, `eval`/`os.system` (your own linter catches these!), authz bypass on DELETE.
- 🛠 Build: `SECURITY.md` with the checklist and a per-item verdict for each capstone endpoint.
- 🔁 Review: which capstone endpoint is the most exposed if published today — and what's the one-line mitigation?
- 🧪 Extra: prove the rate limiter as a security control: hammer an endpoint and show the 429 wall holds.

### Day 335 — Performance review checklist
- 🔎 Learn: latency budgets, N+1 queries, unbounded queries, sync DB calls blocking the event loop.
- ✍️ Code: profile the stats endpoint (N+1?), check for `SELECT *`-style unbounded reads, time the redirect path again.
- 🛠 Build: optimize one measured thing (index, batch insert, single query) and re-record the numbers.
- 🔁 Review: "good enough" for a hobby service vs a paid one — where is your line, written down?
- 🧪 Extra: add a performance regression test with a generous p95 budget to the suite.

### Day 336 — Week 1 micro-check
- 🔎 Learn: skim your `notes/review-log.md` — anything you'd now phrase differently?
- ✍️ Code: timed quiz (8): scan order, review questions, OWASP basics, N+1, latency budgets.
- 🛠 Build: TOP5 fixes scheduled; SECURITY.md + one measured optimization committed.
- 🔁 Review: grade; <6 → redo days 331–335; review one more public PR today.
- 🧪 Extra: write a one-page "how I review code" checklist you'll reuse on every future PR.

---

## Week 2 — Real OSS contribution (Days 337–342)

### Day 337 — Find beginner-friendly projects & good-first-issue
- 🔎 Learn: how to hunt — `good-first-issue` labels, CONTRIBUTING guides, responsiveness signals (recent commits, CI green, last-closed-PR date).
- ✍️ Code: shortlist 3 Python projects that match your strengths (a CLI you use, a testing helper, a small parse lib); save CONTRIBUTING + issue notes.
- 🛠 Build: pick a target; clone, install dev deps, run the test suite — green before you touch anything.
- 🔁 Review: what tells you a repo will *respond* to a PR within weeks rather than months?
- 🧪 Extra: choose a backup target in case your first issue stalls.

### Day 338 — Fork, build & run tests
- 🔎 Learn: the fork workflow — upstream remote, sync, local dev install (editable), CI config as documentation.
- ✍️ Code: fork on GitHub; add `upstream`; install dev extras; run the full suite plus the linter they use.
- 🛠 Build: `OSS-NOTES.md` documenting your local build for this repo.
- 🔁 Review: why run the entire test suite *before* writing a line of fix code?
- 🧪 Extra: find their CI workflow file and replicate its commands locally, step by step.

### Day 339 — Plan + implement the fix/feature
- 🔎 Learn: TDD in someone else's codebase — reproduce the bug first, then fix in *their* style.
- ✍️ Code: a failing test that reproduces the issue; then the fix, following their imports, naming, and comment conventions.
- 🛠 Build: the change is green on their full suite; the touched code is idiomatic to *that* repo, not to you.
- 🔁 Review: which convention in their repo clashed with your habits — and how did you adapt?
- 🧪 Extra: diff your first attempt against the final commit; annotate what you learned.

### Day 340 — Tests for your change + docs
- 🔎 Learn: what gates merges in mature repos: regression tests, docs for changed behavior, a changelog/`news` fragment.
- ✍️ Code: add regression tests; update the affected docs/example; add the changelog entry in their format.
- 🛠 Build: run their full local CI one more time; commit with their conventional-commit style.
- 🔁 Review: why do maintainers ask for a changelog fragment instead of a mention in the issue?
- 🧪 Extra: install their pre-commit hooks (per CONTRIBUTING) and let them gate you.

### Day 341 — Submit the PR + respond to maintainer review
- 🔎 Learn: PR etiquette — template filled, screenshots/logs, force-push rules during review, how to push back politely.
- ✍️ Code: open the PR with a full description; if comments arrive, address each one, re-run CI, reply concisely.
- 🛠 Build: PR is open with demo output; the interaction is logged in `OSS-NOTES.md` (that's portfolio material).
- 🔁 Review: a maintainer requests a change you disagree with — how do you push back professionally?
- 🧪 Extra: draft the "merged" paragraph for your résumé the moment it's merged (or the follow-up plan if backlogged).

### Day 342 — Week 2 micro-check
- 🔎 Learn: skim `OSS-NOTES.md` for the 5 things you'd tell a friend before *their* first PR.
- ✍️ Code: timed quiz (8): fork/upstream, good-first-issue, changelog fragments, review etiquette.
- 🛠 Build: PR submitted (or a documented maintainer-exchange if backlogged); `OSS-NOTES.md` current.
- 🔁 Review: grade; <6 → redo days 337–339; send one more comment on your own PR as "the maintainer".
- 🧪 Extra: write the backup plan PR now, in case the first target goes cold.

---

## Week 3 — Algorithmic interview gym (Days 343–348)

### Day 343 — Arrays & strings: two pointers, sliding window
- 🔎 Learn: the two-pointer and sliding-window patterns; when each shrinks an O(n²) into O(n).
- ✍️ Code: 1) two-sum with a hash map. 2) is-palindrome via two pointers. 3) longest substring without repeats (sliding window).
- 🛠 Build: a `gym/` folder with typed solutions + a one-line complexity note per file.
- 🔁 Review: what invariant does the sliding window maintain — and what violates it?
- 🧪 Extra: solve two-sum twice — brute force then hash — and time both on 100k elements.

### Day 344 — Hash maps/sets & frequency patterns
- 🔎 Learn: frequency-counting patterns, `Counter`, top-k, when hashing fails and sorting complements it.
- ✍️ Code: 1) valid anagram. 2) group anagrams. 3) top-k frequent elements.
- 🛠 Build: gym entries with space-vs-time tradeoff notes; typed, tested mentally.
- 🔁 Review: name a case where a hash map *can't* answer the question — what pattern replaces it?
- 🧪 Extra: implement top-k with a `heapq` of size k and compare to full sort.

### Day 345 — Stacks & queues: monotonic stack
- 🔎 Learn: stack invariants, next-greater-element via monotonic stack, `deque` for queue problems.
- ✍️ Code: 1) valid parentheses. 2) next greater element. 3) daily temperatures (monotonic stack).
- 🛠 Build: gym entries with a hand-drawn invariant sketch inside each docstring.
- 🔁 Review: why does the monotonic stack beat a nested loop — what information does it remember?
- 🧪 Extra: implement a min-stack with O(1) `get_min` and test it.

### Day 346 — Trees: traversal & BST
- 🔎 Learn: pre/in/post-order, BFS vs DFS, BST properties, when recursion is the natural translation.
- ✍️ Code: 1) max depth. 2) validate BST. 3) invert a tree. 4) iterative inorder with an explicit stack.
- 🛠 Build: gym entries; draw the recursion tree for one of them in `notes/`.
- 🔁 Review: when is recursion the *simplest correct* answer, and when does the explicit stack win?
- 🧪 Extra: level-order traversal printing each level on its own line (BFS + queue).

### Day 347 — Graphs: BFS/DFS & Dijkstra
- 🔎 Learn: adjacency list vs matrix, the visited-set, shortest-path on unweighted (BFS) vs weighted (Dijkstra + heap).
- ✍️ Code: 1) number of islands (DFS). 2) shortest path on a grid (BFS). 3) network-delay style Dijkstra with `heapq`.
- 🛠 Build: gym entries with a complexity note per algorithm.
- 🔁 Review: what does the visited set prevent — and when can you safely skip it (DAGs)?
- 🧪 Extra: cycle detection on a directed graph using 3-color marking.

### Day 348 — DP intro + a timed practice round
- 🔎 Learn: memoization vs tabulation, 1-D DP patterns (Fibonacci, climbing, house robber).
- ✍️ Code: 1) stair climbing. 2) house robber. 3) longes increasing subsequence.
- 🛠 Build: a 45-minute *timed* round: 3 unseen problems matched to this week's patterns; score yourself.
- 🔁 Review: which pattern took you longest to *recognize* — and what's your trigger phrase for it?
- 🧪 Extra: re-run the same timed round next week blind; compare scores.

---

## Week 4 — System design for Python services (Days 349–354)

### Day 349 — Design a rate limiter (your month-5!) verbally
- 🔎 Learn: budgets, clocks, storage backends, token bucket vs sliding window, single-node vs distributed.
- ✍️ Code: outline a 5-minute verbal walkthrough of your month-5 limiter — design, tradeoffs, failure modes.
- 🛠 Build: record it (audio or video); transcribe; tighten the two weakest sentences.
- 🔁 Review: token bucket vs sliding window — what does each do to a burst of traffic?
- 🧪 Extra: sketch how the same limiter would sit on Redis — what changes, what stays?

### Day 350 — Design a task queue (your month-6!)
- 🔎 Learn: broker, worker, durability, retries/backoff, dead-letter, priority, backpressure.
- ✍️ Code: a 5-minute recorded walkthrough of `miniq` — why file-broker durability is hard, and what you'd change.
- 🛠 Build: the recording is saved; a one-page design sketch joins `notes/design-walkthroughs/`.
- 🔁 Review: if a task is lost, what's the blast radius and how does your dead-letter detect it?
- 🧪 Extra: read Celery's docs on the same concepts and diff your answers: https://docs.celeryq.dev/

### Day 351 — Design the URL shortener (your capstone!)
- 🔎 Learn: the funnel — POST → validate → persist → encode; redirect hot path; the analytics pipeline; scaling story.
- ✍️ Code: a 10-minute recorded design walkthrough: hot path, queue, DB, rate limits, failure modes.
- 🛠 Build: the recording + an annotated diagram in `notes/design-walkthroughs/`.
- 🔁 Review: what breaks *first* at 10× your load-test number — DB reads, queue lag, or log volume?
- 🧪 Extra: sketch a CDN/edge-cache story for redirects and note what stays in the DB.

### Day 352 — Design a news-feed-style async service
- 🔎 Learn: pull vs push fan-out, timeline generation, notification workers, rough capacity math.
- ✍️ Code: a 30-min design doc for an imaginary news feed: schema, push/pull choice, per-user timelines.
- 🛠 Build: `notes/design-walkthroughs/news-feed.md` — capacity estimate: events/day, storage, RPS.
- 🔁 Review: what data is *fan-out duplicated* vs *shared* — and which choice costs you writes?
- 🧪 Extra: do the math: how many events/day can one Postgres with your capstone schema plausibly ingest?

### Day 353 — Behavioral & tradeoff rehearsal (out loud, recorded)
- 🔎 Learn: STAR structure, honesty in tradeoff stories, the "what would you do differently" frame.
- ✍️ Code: STAR drafts for the capstone, the linter, and the OSS PR; one "hardest bug" story.
- 🛠 Build: record yourself answering 5 behavioral + 5 tradeoff questions; transcribe; cut the tics.
- 🔁 Review: which story sounded dishonest in playback — and how did you make it true?
- 🧪 Extra: re-answer under a 2-minute timer; rehearse the elevator pitch.

### Day 354 — Week 4 micro-check
- 🔎 Learn: re-listen to one recording; note the gap between what you *know* and what you *say*.
- ✍️ Code: timed quiz (8): limiter budgets, queue durability, hot-path design, fan-out, STAR.
- 🛠 Build: 3 design walkthroughs recorded + filed in `notes/design-walkthroughs/`.
- 🔁 Review: grade; <6 → redo days 349–353; re-record your weakest talk.
- 🧪 Extra: present the capstone design to your rubber duck in exactly 5 minutes, no notes.

---

## Week 5 — Portfolio & specialization (Days 355–360)

### Day 355 — Portfolio page (10 projects, one-liners + metrics)
- 🔎 Learn: portfolio anatomy — repo link, one-line pitch, *the metric that proves it* per project.
- ✍️ Code: build `portfolio/index.html` (or markdown): 10 projects from months 1–12, each with link + pitch + metric.
- 🛠 Build: committed; if time allows, publish via GitHub Pages.
- 🔁 Review: for your 2 weakest projects — does the metric sound squishy? Rewrite the pitch with numbers.
- 🧪 Extra: a small favicon + theme so it doesn't look like 1998.

### Day 356 — Résumé rewrite with measurable results
- 🔎 Learn: one-page conventions; "improved X by Y%" over "worked on X".
- ✍️ Code: rewrite the projects section with measured numbers: RPS measured, test count, coverage %, eval timings, CI proof.
- 🛠 Build: two formats (PDF + plain markdown) committed to the portfolio repo.
- 🔁 Review: can a 20-second scan find your top-3 skills? Test it on a friend.
- 🧪 Extra: post it for a free critique (r/resume) and fix the stinging points.

### Day 357 — Choose a Year-2 specialization + start its study plan
- 🔎 Learn: the Year-2 options from `checkpoints/milestone-06.md` — Django / Data+ML / DevOps / systems / mentor.
- ✍️ Code: `notes/year-2-plan.md`: chosen track, 12-week outline, first-week syllabus.
- 🛠 Build: complete one working exercise from day-1 of the chosen track.
- 🔁 Review: which track maximizes the ROI of *your* strengths — and which is just trending?
- 🧪 Extra: post the plan publicly (dev.to / local user group) as an accountability anchor.

### Day 358 — Record a 3-minute capstone showcase video
- 🔎 Learn: demo-video anatomy — problem, architecture, live demo with real data, one headline metric.
- ✍️ Code: a shot-list script for 3 minutes, timed per scene.
- 🛠 Build: record + caption it (OBS or phone); upload (private or public); link from the portfolio.
- 🔁 Review: watch it muted — is the demo visually legible with no audio?
- 🧪 Extra: cut a 30-second teaser clip for LinkedIn/READMEs.

### Day 359 — Final review of top-2 projects; fix embarrassing issues
- 🔎 Learn: fresh-eyes priority: embarrassment over perfection — the two things that would hurt most if seen.
- ✍️ Code: run `checkpoints/code-review-rubric.md` on your top-2; fix the 3 most embarrassing items each.
- 🛠 Build: re-run CI for both; bump tags if fixes shipped; READMEs current.
- 🔁 Review: which issue, if still present on day 365, would you regret most — and is it gone?
- 🧪 Extra: add a "how to run" GIF/video to the capstone README.

### Day 360 — Week 5 micro-check
- 🔎 Learn: skim your portfolio + résumé as if you were an interviewer with 30 seconds.
- ✍️ Code: timed quiz (8): STAR, résumé metrics, demo structure, Year-2 plan.
- 🛠 Build: portfolio + résumé + Year-2 plan + video all committed; top-2 projects rubric-clean.
- 🔁 Review: grade; <6 → redo days 355–359; re-shoot the weakest portfolio item.
- 🧪 Extra: ask one mentor/friend to review the portfolio today — not later.

---

## Final stretch (Days 361–365)

### Day 361 — Full code-review rubric on the capstone
- 🔎 Learn: re-read `checkpoints/code-review-rubric.md` rows and the milestone-06 exit criteria.
- ✍️ Code: run every row on the capstone; fix everything below 4/5 (the milestone demands ≥4 per row).
- 🛠 Build: full matrix re-run (pytest/mypy/ruff/minilint + `docker compose up` smoke); commit rubric results to `RUBRIC.md`.
- 🔁 Review: which row is still your weakest — and what's the honest 2-week plan for it?
- 🧪 Extra: bonus pass — run the same rubric on the mini-linter.

### Day 362 — Re-run the Milestone 1 ATM task (before/after)
- 🔎 Learn: `checkpoints/milestone-01.md` timed task — the ATM simulator spec, 60 minutes, closed-book except stdlib.
- ✍️ Code: rebuild it the professional way: dataclasses, typed signatures, pytest with fixtures, docstrings, ruff-clean, README.
- 🛠 Build: record your time; diff against the day-30 implementation; write the comparison in `notes/before-after.md`.
- 🔁 Review: which rubric area improved the most — control flow, architecture, or testing discipline?
- 🧪 Extra: run your old month-1 ATM next to the new one; count the line delta.

### Day 363 — Write the one-year recap post
- 🔎 Learn: recap structure — growth arc, top-3 wins, biggest failure + lesson, advice to day-0 you.
- ✍️ Code: draft the ~1,000-word recap (blog/dev.to/LinkedIn — or private in `notes/` if you prefer).
- 🛠 Build: publish or commit it; link the capstone, the OSS PR, the portfolio, and the numbers.
- 🔁 Review: what 3 non-negotiable habits would you hand a friend starting day 1?
- 🧪 Extra: cross-post a summary thread on r/learnpython — pay the community back.

### Day 364 — Prepare the Year-2 path + resources list
- 🔎 Learn: re-read milestone-06's Year-2 options; commit to one with reasons written down.
- ✍️ Code: finalize `notes/year-2-plan.md` from day 357 — 12-week syllabus + resources list, refined with this year's hindsight.
- 🛠 Build: create the Year-2 tracker (fresh repo or folder); lay out the first week's tasks.
- 🔁 Review: which single skill (SQL / concurrency / system design) is your weakest — schedule the 2-week fix first.
- 🧪 Extra: write the first Year-2 note: "what I expect to be hardest".

### Day 365 — **MILESTONE 6 (FINAL)** (full-day checkpoint)
- 🔎 Learn: open `checkpoints/milestone-06.md` and follow it from top to bottom.
- ✍️ Code: walk the exit checklist — capstone up via docker-compose, load-test number posted, OSS PR merged-or-documented, portfolio page live, rubric all rows ≥4, `git log` tells the year's story.
- 🛠 Build: final matrix green; `git tag v1.0` + `git tag milestone-6`; final commit; run the 90-minute timed task *if not done on day 362*.
- 🔁 Review: self-assess the full-year rubric (day-30 → day-365); write the 200+ word final retrospective; choose the single Year-2 track.
- 🧪 Extra: record the closing screencast — capstone live + linter demo — your portfolio centerpiece for interviews.

## ✅ Month 12 checkpoint
- [ ] Capstone: `docker compose up` green, smoke passes, load-test number posted, README diagram + 3-page design doc.
- [ ] One real OSS PR submitted — merged or a documented maintainer discussion + polite follow-up.
- [ ] Portfolio page: 10 projects, each with repo + one-line pitch + a metric.
- [ ] Résumé rewritten with measured results; 3-minute showcase video recorded.
- [ ] Year-2 plan committed; top-2 projects pass the rubric at ≥4 per row.
- [ ] `git log` shows a year of ~daily commits; 200+ word final retrospective written; `git tag milestone-6`.

## 📚 This month's resources
- NeetCode (patterns + practice): https://neetcode.io/ · LeetCode: https://leetcode.com/ · Exercism: https://exercism.org/tracks/python
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- Celery docs (diff your queue against it): https://docs.celeryq.dev/ · FastAPI: https://fastapi.tiangolo.com/ · Docker: https://docs.docker.com/
- GitHub (find the good-first-issues): https://github.com/ · GitHub docs: https://docs.github.com/en
- Books: *Python Crash Course* + *Effective Python* re-reads at mastery level — per `roadmap/resources.md`.