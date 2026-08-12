"""Tests for the tracker's pure logic (no CLI, no filesystem writes)."""

import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tracker import (  # noqa: E402
    TOTAL_DAYS,
    day_to_month,
    month_file,
    month_starts,
    next_milestone,
    program_day_for,
    streak_length,
)


def test_total_days_is_365():
    assert TOTAL_DAYS == 365


def test_month_starts():
    starts = month_starts()
    assert starts == [1, 31, 61, 91, 121, 151, 181, 211, 241, 271, 301, 331]
    assert len(starts) == 12


def test_day_to_month_boundaries():
    assert day_to_month(1) == (1, 1)
    assert day_to_month(30) == (1, 30)
    assert day_to_month(31) == (2, 1)
    assert day_to_month(60) == (2, 30)
    assert day_to_month(90) == (3, 30)
    assert day_to_month(91) == (4, 1)
    assert day_to_month(330) == (11, 30)
    assert day_to_month(331) == (12, 1)
    assert day_to_month(365) == (12, 35)


def test_day_to_month_out_of_range():
    try:
        day_to_month(0)
        day_to_month(366)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_program_day_calculation():
    start = dt.date(2026, 8, 13)
    assert program_day_for(start, dt.date(2026, 8, 13)) == 1
    assert program_day_for(start, dt.date(2026, 8, 14)) == 2
    assert program_day_for(start, dt.date(2026, 8, 30)) == 18
    assert program_day_for(start, dt.date(2026, 9, 11)) == 30
    assert program_day_for(start, dt.date(2026, 9, 12)) == 31
    # clamping at both ends
    assert program_day_for(start, dt.date(2025, 1, 1)) == 1
    assert program_day_for(start, dt.date(2029, 1, 1)) == 365


def test_streak():
    done = [1, 2, 3, 5, 6, 7, 8]
    assert streak_length(done, up_to=8) == 4
    assert streak_length(done, up_to=6) == 2
    assert streak_length(done, up_to=3) == 3
    assert streak_length(done, up_to=2) == 2
    assert streak_length([], up_to=10) == 0


def test_milestones_and_next():
    assert next_milestone(1)[0] == 30
    assert next_milestone(30)[0] == 30
    assert next_milestone(31)[0] == 90
    assert next_milestone(300)[0] == 300
    assert next_milestone(365)[0] == 365


def test_month_file_name():
    assert month_file(1).name == "month-01-core-fundamentals.md"
    assert month_file(12).name == "month-12-industry-readiness.md"
    assert month_file(7).name == "month-07-web-services-and-fastapi.md"