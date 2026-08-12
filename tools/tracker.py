#!/usr/bin/env python3
"""Personal tracker for the 365-day Learn Python program.

Usage examples:
    python tools/tracker.py                    # today's session
    python tools/tracker.py start --date 2026-08-13
    python tools/tracker.py done               # mark today complete
    python tools/tracker.py undo --day 12
    python tools/tracker.py status             # progress, streak, next milestone
    python tools/tracker.py streak
    python tools/tracker.py list --month 4
    python tools/tracker.py next-milestone
    python tools/tracker.py open               # open today's month file

State lives in tools/data/progress.json (stdlib only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"
MONTHS_DIR = HERE.parent / "months"

MONTH_TOTAL_DAYS = [30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 35]
MONTH_META = [
    ("01", "core-fundamentals", "Core Fundamentals"),
    ("02", "oop-and-debugging", "OOP & Debugging"),
    ("03", "pythonic-power", "Pythonic Power"),
    ("04", "professional-foundations", "Professional Foundations"),
    ("05", "algorithms-and-rate-limiting", "Algorithms & Rate Limiting"),
    ("06", "concurrency-and-task-queue", "Concurrency & Task Queue"),
    ("07", "web-services-and-fastapi", "Web Services & FastAPI"),
    ("08", "databases-and-orm", "Databases & Mini ORM"),
    ("09", "data-and-automation", "Data & Automation"),
    ("10", "developer-tooling-and-linter", "Developer Tooling & Mini Linter"),
    ("11", "capstone", "Capstone"),
    ("12", "industry-readiness", "Industry Readiness"),
]
assert len(MONTH_TOTAL_DAYS) == len(MONTH_META) == 12
TOTAL_DAYS = sum(MONTH_TOTAL_DAYS)  # 365

# Day numbers that are full milestone checkpoints.
MILESTONE_DAYS = {30: "Milestone 1", 90: "Milestone 2", 180: "Milestone 3",
                  240: "Milestone 4", 300: "Milestone 5", 365: "Final Milestone"}


# ---------------------------------------------------------------- pure logic

def month_starts() -> list[int]:
    """Return a 12-element list: the first day number of each month."""
    starts, acc = [], 0
    for n in MONTH_TOTAL_DAYS:
        starts.append(acc + 1)
        acc += n
    return starts


def day_to_month(day: int) -> tuple[int, int]:
    """Map a program day to (month_number, day_within_month). 1-based."""
    if not 1 <= day <= TOTAL_DAYS:
        raise ValueError(f"day must be in 1..{TOTAL_DAYS}, got {day!r}")
    starts = month_starts()
    month_idx = 0
    for idx, start in enumerate(starts):
        if day >= start:
            month_idx = idx
        else:
            break
    return month_idx + 1, day - starts[month_idx] + 1


def month_file(month_num: int) -> Path:
    """Path of a month's plan file."""
    zero, slug, _ = MONTH_META[month_num - 1]
    return MONTHS_DIR / f"month-{zero}-{slug}.md"


def program_day_for(start: dt.date, today: dt.date | None = None) -> int:
    """Program day (1..365) for a real date vs the anchor start date."""
    today = today or dt.date.today()
    dy = (today - start).days + 1
    return min(max(dy, 1), TOTAL_DAYS)


def milestone_for(day: int) -> str | None:
    return MILESTONE_DAYS.get(day)


def milestone_days() -> list[int]:
    return list(MILESTONE_DAYS)


def next_milestone(day: int) -> tuple[int, str]:
    for d in sorted(MILESTONE_DAYS):
        if d >= day:
            return d, MILESTONE_DAYS[d]
    return day, MILESTONE_DAYS[day]  # already past all; show final


def daily_check_days_in_month(month_num: int, day_in_month: int) -> bool:
    """Days 6, 12, 18, 24 and the review week (25-30) are lighter micro-checks."""
    return day_in_month in (6, 12, 18, 24) or day_in_month >= 25


# ---------------------------------------------------------------- persistence

def load_progress() -> dict:
    data = {"start_date": None, "done": [], "notes": {}}
    if PROGRESS_FILE.exists():
        try:
            loaded = json.loads(PROGRESS_FILE.read_text())
            data.update(loaded)
            data["done"] = sorted({int(x) for x in list(data.get("done", []))})
        except (json.JSONDecodeError, OSError):
            pass  # start fresh but keep a backup marker in notes
    return data


def save_progress(data: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PROGRESS_FILE.write_text(json.dumps(data, indent=2, sort_keys=True))


def get_start() -> dt.date | None:
    data = load_progress()
    return dt.date.fromisoformat(data["start_date"]) if data.get("start_date") else None


# ---------------------------------------------------------------- CLI views

def _day_summary(day: int) -> str:
    month_num, dim = day_to_month(day)
    title = MONTH_META[month_num - 1][2]
    path = month_file(month_num)
    m = milestone_for(day)
    tag = f" | 🏁 {m}" if m else ""
    if dim >= 25:
        tag += " (review/checkpoint week)"
    flag = "✅" if day in load_progress()["done"] else "◻️"
    return f"{flag} Program day {day:03d} · Month {month_num} ({title}) · day {dim} of {MONTH_TOTAL_DAYS[month_num - 1]}{tag}\n    plan file: {path}\n    (open it, follow 🔎 ✍️ 🛠 🔁 🧪)"


def cmd_today(_args) -> int:
    start = get_start()
    if not start:
        print("Not started yet. Run: python tools/tracker.py start")
        return 1
    day = program_day_for(start)
    today = dt.date.today()
    print(f"📅 Today: {today.strftime('%a, %d %b %Y')} · day {day} of {TOTAL_DAYS}")
    print(_day_summary(day))
    if day >= TOTAL_DAYS:
        print("🏆 Program complete. Celebrate!")
    return 0


def cmd_start(args) -> int:
    date = args.date or dt.date.today().isoformat()
    try:
        start = dt.date.fromisoformat(date)
    except ValueError:
        print(f"Bad date: {date!r}. Use YYYY-MM-DD.")
        return 1
    data = load_progress()
    data["start_date"] = start.isoformat()
    save_progress(data)
    print(f"Started on {start.isoformat()}. Today is program day {program_day_for(start)}.")
    return 0


def cmd_done(args) -> int:
    start = get_start()
    if not start:
        print("Run 'start' first.")
        return 1
    data = load_progress()
    day = args.day or min(program_day_for(start), TOTAL_DAYS)
    if not 1 <= day <= TOTAL_DAYS:
        print(f"day out of range: {day}")
        return 1
    if day not in data["done"]:
        data["done"].append(day)
        save_progress(data)
        print(f"Marked day {day} done. Streak now {streak_length(data['done'], day)}.")
    else:
        print(f"Day {day} was already done.")
    return 0


def cmd_undo(args) -> int:
    data = load_progress()
    start = get_start()
    day = args.day or (program_day_for(start) if start else None)
    if day is None:
        print("Start first.")
        return 1
    if day in data["done"]:
        data["done"].remove(day)
        save_progress(data)
        print(f"Unmarked day {day}.")
    else:
        print(f"Day {day} was not marked done.")
    return 0


def streak_length(done: list[int], up_to: int) -> int:
    done = set(done)
    n = 0
    d = up_to
    while d in done:
        n += 1
        d -= 1
    return n


def cmd_streak(_args) -> int:
    data = load_progress()
    if not data.get("start_date"):
        print("Start first.")
        return 1
    day = min(program_day_for(dt.date.fromisoformat(data["start_date"])), TOTAL_DAYS)
    s = streak_length(data["done"], day)
    print(f"🔥 Current streak: {s} day(s)" + (" — today not marked yet" if day not in data["done"] else ""))
    return 0


def cmd_status(args) -> int:
    data = load_progress()
    if not data.get("start_date"):
        print("Not started. Run: python tools/tracker.py start")
        return 1
    start = dt.date.fromisoformat(data["start_date"])
    day = program_day_for(start)
    done = data["done"]
    pct = round(100 * len(done) / TOTAL_DAYS, 1)
    nm, nm_label = next_milestone(day)
    month_num, dim = day_to_month(day)
    in_month = [d for d in done if d <= day if day_to_month(d)[0] == month_num]
    print(f"Progress: {len(done)}/{TOTAL_DAYS} days complete ({pct}%)")
    print(f"Current:  month {month_num} · day {dim}/{MONTH_TOTAL_DAYS[month_num - 1]}")
    print(f"Streak:   {streak_length(done, day)} · done today: {'yes' if day in done else 'no'}")
    print(f"Next:     {nm_label} at day {nm} ({nm - day} days away)")
    if args.month:
        print_week_bars(done, args.month)
    return 0


def print_week_bars(done: list[int], month_num: int = 1, days: int = 30) -> None:
    start_of_month = month_starts()[month_num - 1]
    widths = [6, 6, 6, 6, 6] if days == 30 else [6, 6, 6, 6, 11]
    done_set = set(done)
    for week, w in enumerate(widths):
        labels = []
        for i in range(w):
            d = start_of_month + week * 6 + i
            labels.append("🟩" if d in done_set else "⬜")
        print(f"week {week + 1}: {' '.join(labels)}")


def cmd_list(args) -> int:
    data = load_progress()
    month_num = args.month or day_to_month(program_day_for(get_start()))[0]
    days = MONTH_TOTAL_DAYS[month_num - 1]
    print(f"Month {month_num}: {MONTH_META[month_num - 1][1]}")
    print_week_bars(data["done"], month_num, days)
    return 0


def cmd_next_milestone(_args) -> int:
    data = load_progress()
    if not data.get("start_date"):
        print("Start first.")
        return 1
    day = program_day_for(dt.date.fromisoformat(data["start_date"]))
    d, label = next_milestone(day)
    start = dt.date.fromisoformat(data["start_date"])
    real = start + dt.timedelta(days=d - 1)
    print(f"{label} at program day {d} (aim: {real.strftime('%d %b %Y')})")
    return 0


def cmd_open(_args) -> int:
    start = get_start()
    if not start:
        print("Start first.")
        return 1
    day = program_day_for(start)
    month_num, _ = day_to_month(day)
    path = month_file(month_num)
    if not path.exists():
        print(f"File not found: {path}")
        return 1
    editor = os.environ.get("EDITOR") or (
        ["xdg-open"] if sys.platform.startswith("linux") else ["open"])
    if editor and os.environ.get("EDITOR"):
        subprocess.call([editor, str(path)])
    else:
        subprocess.call(editor + [str(path)])
    return 0


# ---------------------------------------------------------------- routing

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tracker.py", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("today")
    s = sub.add_parser("start", help="set the program anchor date")
    s.add_argument("--date", default=None, help="YYYY-MM-DD (default: today)")
    d = sub.add_parser("done", help="mark a day complete (default: today)")
    d.add_argument("day", nargs="?", type=int, default=None)
    u = sub.add_parser("undo", help="unmark a day")
    u.add_argument("day", nargs="?", type=int, default=None)
    sub.add_parser("streak", help="show the current streak")
    st = sub.add_parser("status", help="progress dashboard")
    st.add_argument("--month", type=int, default=None, help="show week bars for month N")
    ls = sub.add_parser("list", help="week bars per month")
    ls.add_argument("--month", type=int, default=None)
    sub.add_parser("next-milestone", help="next checkpoint and its real date")
    sub.add_parser("open", help="open today's month plan in your editor")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    handler = {
        None: cmd_today, "today": cmd_today, "start": cmd_start, "done": cmd_done,
        "undo": cmd_undo, "streak": cmd_streak, "status": cmd_status,
        "list": cmd_list, "next-milestone": cmd_next_milestone, "open": cmd_open,
    }
    return handler.get(args.cmd, cmd_today)(args)


if __name__ == "__main__":
    sys.exit(main())