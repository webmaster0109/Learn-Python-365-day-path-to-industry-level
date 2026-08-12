# Project 9 — 🔍 Static Analysis Tool (Mini Linter)

**Month 10 · days 271–300 · level: advanced · you now understand how Python reads your code**

Goal: a real linter — parse source to an AST, run pluggable rules, report diagnostics, and auto-fix. This is also your intro to how **ruff** works (it uses the very same `ast` module under the hood).

## Learning goals
- `tokenize` vs `ast.parse` — when to use which.
- Walk the AST: `ast.NodeVisitor`, `visit_*` dispatch, nodes you'll visit (Module, FunctionDef, Name, Call, Import…).
- Diagnostic model: `{filename, line, col, rule, message}`; exit codes (0 clean, 1 issues, 2 crash).
- Plugin architecture: rules registered by decorator; a `--rules` selector.
- Autofix: an AST that supports *editing* — you'll implement safe string-level fixes for simple rules (that's what real tools do).

## Rules to ship (each also with `--fix` where marked)
| Code | Rule | FIX |
|---|---|---|
| `W001` | unused import (`ast.Import`+`ImportFrom` names never referenced) | ✅ remove line |
| `W002` | unused variable (assigned, never read, `_`-prefixed exempt) | — |
| `W003` | use `print()` (configurable via `--allow-print`) — flag production code | — |
| `W004` | `x == True` → `x` (identity comparisons to bool) | ✅ rewrite |
| `W005` | mutable default argument `def f(x=[])` | ✅ `x=None` |
| `W006` | bare `except:` | — |
| `C001` | complexity > threshold (McCabe on `if/while/for/except` nesting) | — |
| `F001` | duplicate function name in a module | — |
| `E001` | shadowing builtins (`list = ...`) | — |
| `E002` | `os.system`/`eval(` detected (dangerous call) | — |

CLI: `minilint run src/` → diagnostics with colors; `minilint run src/ --rules W001,W003`; `minilint fix src/` applies only `--fix`-marked rules; `minilint --json` for CI. Exit codes per the model above.

## Weekly mapping (from `months/month-10`)
- Days 271–282: `tokenize` + `ast` gym (print the AST of 10 programs); `NodeVisitor` walker.
- Days 283–294: rules W001–F001 with tests on small fixtures; CLI.
- Days 295–300: `--fix` engine + `--json` + plugin registration + run against your **own past projects** (find 10 real issues) + Milestone 5.

## Acceptance criteria
- [ ] Every rule has fixtures: 2 passing + 2 failing code samples in `fixtures/`.
- [ ] Line/col numbers in diagnostics are exact (test asserts them).
- [ ] `--fix` transforms a fixture with 3 fixable issues into clean code — verified by diff test.
- [ ] Running on `minilint`'s own source reports 0 issues at default settings (dogfood!).
- [ ] `--json` output is parseable (`json.loads` round-trip test).
- [ ] Plugins: a third-party-style rule package loads via entry-points (`pyproject.toml` `[project.entry-points."minilint.rules"]`).
- [ ] 100+ lines of our old projects scanned in CI and a report attached.

## Stretch (`🧪`)
- Complexity graph output · auto-fix for `W002` (delete assignment) with safety heuristics · decorators around rules (`@rule("W001", fix=True)`) · performance: parallelize file scanning (`concurrent.futures`) and time it.

## Reference test skeleton (`tests/test_minilint.py`)
```python
import json, subprocess
from minilint import lint_source, rules

def test_unused_import_w001():
    diags = lint_source("import os\nprint('hi')\n")
    assert any(d.rule == "W001" and d.line == 1 for d in diags)

def test_unused_variable_w002():
    diags = lint_source("def f():\n    x = 42\n    return 1\n")
    assert any(d.rule == "W002" and d.line == 2 for d in diags)

def test_print_flagged_w003():
    diags = lint_source("print('debug')\n")
    assert any(d.rule == "W003" for d in diags)

def test_mutable_default_fixable():
    fixed = apply_fix("def f(items=[]):\n    return items\n")
    assert "items=None" in fixed and "[]" not in fixed

def test_identity_bool_fixed():
    assert "x is True" in apply_fix("if x == True:\n    pass\n")

def test_complexity_rule():
    src = "def f(a):\n    if a:\n        for i in range(3):\n            while i:\n                try:\n                    pass\n                except:\n                    pass\n"
    assert any(d.rule == "C001" for d in lint_source(src, config={"max_complexity": 2}))

def test_json_output_roundtrip(tmp_path):
    (tmp_path / "bad.py").write_text("import os\n")
    out = subprocess.run(["minilint", "run", str(tmp_path), "--json"], capture_output=True, text=True)
    payload = json.loads(out.stdout)          # parseable
    assert payload["files"][0]["diagnostics"][0]["rule"] == "W001"
```
Behaviors are the contract — the rule codes stay as documented.