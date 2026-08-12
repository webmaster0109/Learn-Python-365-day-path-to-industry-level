# Project 1 — 🎮 Text Adventure

**Month 1 · days 14–29 · level: beginner (your first real program)**

## Learning goals
- Design a small program before writing it (rooms graph, commands).
- Use dicts/tuples/lists to model a world without OOP yet.
- Files for save/load, `try/except` for robust input, `logging` for crashes.
- Basic pytest to lock behavior.

## Spec
Build a **text adventure** with a CLI:
1. Rooms connected by directions (north/south/east/west). At least **6 richly described rooms**.
2. Commands: `look`, `go <dir>`, `take <item>`, `drop <item>`, `inventory`, `help`, `quit`.
3. Items: at least **3 items**; some gate progress (e.g., `take key` unlocks a door).
4. **Win condition**: collect a target artifact and escape (reaching a special room with it).
5. **Save/load**: state persisted to `savegame.json`; auto-prompt on quit.
6. Never crashes on garbage input (`go nroth`, empty input, `take`).
7. `pytest tests/` green with the skeleton below.

Suggested module layout by the end:
```
adventure/
├── game.py          # main loop, command dispatch
├── world.py         # rooms, items, connections
├── player.py        # position + inventory
├── serialization.py # save/load
└── tests/test_game.py
```

## Weekly mapping (from `months/month-01`)
- Days 14–15: design doc + world model + `move`/`look`.
- Days 16–17: commands, error handling, logging.
- Days 19–23: inventory, parser, room-by-room features.
- Days 25–29: acceptance criteria, tests, polish, README.
- Day 28: code-review rubric run. Day 30: `git tag milestone-1`.

## Acceptance criteria (checklist)
- [ ] 6+ rooms with a connected graph (draw it — no dead-ends on the critical path).
- [ ] All 7 commands work; unknown commands get a friendly message.
- [ ] Save/load round-trips position + inventory (test it!).
- [ ] Win condition reachable and satisfying.
- [ ] Input sanitization: `"  GO  nOrTh "` works, `garbage` never crashes.
- [ ] `pytest` green + README with run instructions.

## Stretch (`🧪`)
- Combat with health/stamina · timed rooms · score + high-scores file · color output · JSON map editor.

## Reference test skeleton (`tests/test_game.py`)
```python
import pytest
from world import WORLD  # dict: {room_id: {"name":..., "desc":..., "exits": {...}, "items": [...]}}
from player import Player
from game import handle_command

def test_look_returns_room_desc():
    p = Player(start_room="forest")
    assert "desc" in handle_command(p, "look", WORLD)

def test_move_updates_position():
    p = Player(start_room="forest")
    handle_command(p, "go north", WORLD)
    assert p.room == WORLD["forest"]["exits"]["north"]

def test_unknown_direction_no_crash():
    p = Player(start_room="forest")
    out = handle_command(p, "go nowhere", WORLD)
    assert "can't" in out.lower() or "nowhere" in out.lower()

def test_take_moves_item_to_inventory():
    p = Player(start_room="cave")  # cave has "torch"
    handle_command(p, "take torch", WORLD)
    assert "torch" in p.inventory and "torch" not in WORLD["cave"]["items"]

def test_win_only_with_artifact():
    p = Player(start_room="treasure", inventory=["artifact"])
    assert handle_command(p, "look", WORLD)  # escapes
```
Adjust names to your design — the *behaviors* are the contract.