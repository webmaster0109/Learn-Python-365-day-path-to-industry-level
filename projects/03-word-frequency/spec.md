# Project 3 — 📊 Word Frequency Analyzer

**Month 3 · days 61–90 · level: intermediate · data structures + generators + packaging**

## Learning goals
- Producer/consumer via **generators** (tokenizer → normalizer → counter as streams).
- `collections.Counter`, `defaultdict`, `OrderedDict`-casing, top-N via `heapq`.
- Beautiful **CLI via monospace tables and `rich`** (optional), argparse subcommands.
- Package it: `pyproject.toml`, console-script entrypoint `wfa`.

## Spec
Analyze text files / stdin and print statistics:
1. `wfa top file.txt [--n 10]` → top-N words with counts and bar chart.
2. `wfa stats file.txt` → tokens, unique words, avg word length, lexical diversity, sentences.
3. `wfa search file.txt KEYWORD [--case-sensitive]` → lines & contexts containing the keyword.
4. `wfa compare a.txt b.txt` → words only in A, only in B, in both (set ops!).
5. Stream from stdin: `cat lyrics.txt | wfa top --n 5`.
6. Handle `.md/.txt` and encoding `utf-8`; skip `stopwords.txt` (small optional list) with `--stop-words`.
7. `pytest` suite green.

Pipeline design (the month's lesson in disguise):
```python
def read_file(path)                -> Iterator[str]     # lines
def tokenize(line)                 -> Iterator[str]     # lowercase, split on non-alpha
def normalize(word)                -> str               # strip accents/punct
def count(tokens)                  -> Counter
def top(counter, n)                -> list[tuple[str, int]]
def spaced(tokens)                 -> int  # 1 from A/B tokens
```
Every stage is a generator — no full-materialized intermediate lists except the final display.

## Weekly mapping (from `months/month-03`)
- Days 61–72: tokenizer as generators; `Counter`/`defaultdict` usage.
- Days 73–84: CLI + formatters + stop words.
- Days 85–90: packaging, tests, `compare`/`search`, polish.

## Acceptance criteria
- [ ] `wfa top` output table, sorted desc, stable tie-break.
- [ ] `compare` correctly separates A-only / B-only / both.
- [ ] stdin mode works: `echo "the the a a b" | wfa top --n 3` → `the 2` first.
- [ ] Empty file and huge file (feed a full novel) don't crash or blow memory (generators!).
- [ ] Console-script installed via `pip install -e .` and `wfa --help` works.
- [ ] `pytest` covers counter semantics (case, punctuation, unicode à la “café”).

## Stretch (`🧪`)
- `--bigrams` · part-of-speech via `nltk` or `spacy` · word-length distribution chart · regex CLI flag.

## Reference test skeleton (`tests/test_wfa.py`)
```python
from wfa import tokenize, count, top, compare

def test_tokenize_drops_punctuation_and_case():
    assert list(tokenize("Hello, world!  HoWdy.")) == ["hello", "world", "howdy"]

def test_count_counts():
    c = count(["a", "a", "b", "c", "c", "c"])
    assert dict(c) == {"a": 2, "b": 1, "c": 3}

def test_top_stable_ordering():
    c = count(["x", "y", "x"])
    assert top(c, 2) == [("x", 2), ("y", 1)]

def test_compare_sets():
    only_a, only_b, both = compare("a b c".split(), "b c d".split())
    assert only_a == {"a"} and only_b == {"d"} and both == {"b", "c"}

def test_unicode_accent():
    assert list(tokenize("café")) == ["café"]
```