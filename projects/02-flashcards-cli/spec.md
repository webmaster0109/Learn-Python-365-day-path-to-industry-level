# Project 2 — 🃏 Personalized CLI Flashcards App

**Month 2 · days 31–60 · level: beginner→intermediate · first test-driven-ish project**

## Learning goals
- OOP done right: `Card` (dataclass), `Deck`, `Session` with single responsibilities.
- Persistence to JSON with round-trip integrity.
- Principles: don't repeat yourself, prefer composition over inheritance (use protocols later).
- Meaningful pytest: fixtures reduce test boilerplate.

## Spec
A **flashcard CLI** for whatever you're learning (Python terms, vocabulary, tech interviews, anything):
1. `Card`: front, back, optional tags, optional `ease`/`interval` if you implement spaced repetition.
2. `Deck`: load/save cards to a JSON file; add/remove/list cards.
3. `Session`: quiz loop that shows front, compares your answer loosely (case/whitespace insensitive), tracks correct/incorrect, and repeats misses.
4. Commands: `add <front>|<back>`, `list [--tag T]`, `import deck.json`, `study [--shuffle] [--n N]`, `stats`.
5. Progress stat: total cards, cards due today, accuracy per session.
6. **Stretch baseline that must be solid**: empty deck, missing file, duplicate card — handled nicely.

Suggested layout:
```
flashcards/
├── flash.py          # Card (dataclass) + Deck + Session
├── cli.py            # argparse command dispatch
└── tests/test_flash.py
```

## Weekly mapping (from `months/month-02`)
- Days 31–40: `Card`, `Deck`, JSON persistence, then OOP topics sharpen the design.
- Days 41–48: `Session` quiz loop + loose answer matching.
- Days 49–56: subcommands, tags, filtering, `stats`.
- Days 57–60: pytest hardening (fixtures), README, usability pass.

## Acceptance criteria
- [ ] Smoke test: end-to-end run of add → study → save → reload → study works.
- [ ] Answer matching ignores case and surrounding whitespace (`"  SWIFT  "` ≈ `"swift"`).
- [ ] Cards persist across runs (assert JSON structure round-trips).
- [ ] No tracebacks for wrong input: unknown subcommands, empty decks, unreadable file.
- [ ] `pytest` suite covers add/import/study/stats paths.
- [ ] README with install + usage.

## Stretch (`🧪`)
- Spaced repetition (ease factor, intervals, due dates) — Leetcode-study decks love this.
- Tag-by-tag study · export to Anki/CSV · markdown rendering with `rich` · high-index history.

## Reference test skeleton (`tests/test_flash.py`)
```python
import pytest
from flash import Card, Deck, Session

def test_card_equality():
    assert Card("x", "y") == Card("x", "y")

def test_deck_round_trips_json(tmp_path):
    f = tmp_path / "deck.json"
    d = Deck(path=f)
    d.add(Card("pytest", "a testing framework"))
    d.save()
    d2 = Deck(path=f)
    d2.load()
    assert d2.cards == [Card("pytest", "a testing framework")]

def test_session_marks_correct(tmp_path):
    d = Deck(tmp_path / "deck.json")
    d.add(Card("async", "a way to do concurrency"))
    d.save()
    s = Session(d)
    s.guess("asyncio")  # design the signature yourself: s.guess(front_answer) -> bool
    assert s.correct == 1

def test_answer_matching_is_loose():
    s = Session.matches("  Swift  ", "swift")
    assert s is True
```
Keep the *own* exact signatures — the behaviors are the contract.