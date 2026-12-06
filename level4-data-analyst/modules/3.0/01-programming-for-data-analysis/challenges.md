# M01: Programming for Data Analysis — post-workshop challenges

## Purpose and structure

This document specifies **6.0 hours (`2 × 3.0 hours`)** of self-paced, scaffolded practice activities reinforcing Workshop 1 and Workshop 2 inside the programme Virtual Machine (`conda activate l4-da`). Following the **DEAR** pedagogical model (**Apply** stage) and progressive lab design, each 3-hour block is staged into three tiers—**Recap (optional)**, **Core challenges (required)**, and **Stretch (optional)**—with runnable starter checks and `assert` verification tests.

> **Notebook specification note:** Referenced `.ipynb` filenames (such as `challenges-1-guided.ipynb` and `challenges-2-completed.ipynb`) define the learner VM notebook structure aligned to `builder.toml` (`optional_supporting`). All exercises, starter datasets, and runnable `assert` verification suites below execute standalone in Python 3.11+ without modifying shared module datasets.

## How to use these challenges (beginner guide)

If you are new to programming, treat these challenges as structured practice rather than a test:

1. **Start with Recap (45 mins — strongly recommended for newcomers):** Do not skip **Tier 1: Recap** if Conda, Git, or Python tracebacks still feel unfamiliar. It warms up your environment and checks core basics before anything gets nested.
2. **Use the 3-step Core loop:** On every **Tier 2: Core** challenge, follow this rhythm:
   - **Step 1 — Read the plain-English goal:** Understand *what* data problem you are solving before reading syntax.
   - **Step 2 — Try the Starter Hints / step-by-step loop first:** Sketch the plain `for` loop or `def` version before looking at compact shortcuts (like list comprehensions or `lambda`).
   - **Step 3 — Compare with the verified `assert` solution:** Run the verified block and read each `assert` line as an automated sanity check proving the code handles edge cases (`0.0`, `None`, `"pending"`).
3. **Treat Stretch (30 mins) as genuinely optional:** **Tier 3: Stretch** is bonus depth for learners who finish Core comfortably. If you spend the full 3 hours securing Recap and Core cleanly, you have met every module practice goal.

---

## Practice activity 1 (post-Workshop 1 — 3.0 hours)

| Field | Details |
| --- | --- |
| Target time | 3.0 hours (180 minutes: 45m Recap + 105m Core + 30m Stretch) |
| DEAR stage | Apply (reinforcing `1.01`–`1.03` and Workshop 1) |
| Mapped learning outcomes | `LO1`, `LO2`, `LO5` |
| Mapped KSBs | `K6`, `S7`, `S8`, `B3` |
| Bloom's taxonomy range | Understand, Apply, Analyse |
| Functional Skills & Sustainability | `FSE1.11`, `FSE1.15`, `FSE1.22`, `FSM1.1`, `FSM1.2`, `FSM1.12`, `FSM1.25`, `FSS1.3`, `FSS1.5` |
| Guided / completed notebook specs | `workshop-1-recap-guided.ipynb` / `completed.ipynb`; `challenges-1-guided.ipynb` / `completed.ipynb`; `challenges-1-stretch-guided.ipynb` / `completed.ipynb` |

### Tier 1: Recap (optional — 45 minutes)

- **Target audience:** Learners who want structured reinforcement on Conda, Git hygiene, core operators, and reading tracebacks before tackling the core tasks.
- **Notebook spec:** `workshop-1-recap-guided.ipynb` and `workshop-1-recap-completed.ipynb`
- **Tasks:**
  1. **Environment and Git check (`LO1`, `S7`, `B3`):** In the VS Code terminal, run `conda activate l4-da`, verify `python --version` reports `3.11+`, create a `.gitignore` excluding `*.csv`, `.env`, and `.ipynb_checkpoints/`, and confirm `git status` ignores test data files.

```text
# Exact terminal prompt check (run inside your project folder in VS Code):
conda activate l4-da      # Prompt changes from (base) to (l4-da)
python --version          # Expected: Python 3.11.x
git status                # Expected: *.csv and .env files do NOT appear under Untracked files
```

  2. **Division, casting, and boolean operators (`LO2`, `S7` — refreshed from `1-04` Task 1 & `1.03`):** Verify why `type(2 / 3)` returns `float` rather than `int`, cast string inputs explicitly before arithmetic, and practise Python's `and`, `or`, and `not` (replacing legacy `1-02` `&`, `|`, and `!` notes).
  3. **Traceback clinic (`LO2`, `S8`):** Read the bottom exception line first to distinguish `NameError`, `TypeError`, and `ValueError`.

**What output means success:** Running the check cell below should print `Practice 1 Recap checks passed.` with zero errors. The line `assert isinstance(ratio, float)` proves that single-slash division (`2 / 3`) produces a decimal `float` (`0.6666...`) rather than truncating to a whole-number `int`.

```python
# Practice 1 Recap — Runnable verification checks (1-03 & 1-04 Task 1)
ratio = 2 / 3
assert isinstance(ratio, float)

# Boolean logic in core Python uses `and`, `or`, `not` (never `!`)
is_valid_age = (21 >= 18) and (not False)
assert is_valid_age is True

# Explicit casting avoids string concatenation ("1" + "3" == "13")
assert int("1") + int("3") == 4
print("Practice 1 Recap checks passed.")
```

### Tier 2: Core challenges (required — 105 minutes)

- **Notebook spec:** `challenges-1-guided.ipynb` and `challenges-1-completed.ipynb`

#### Core 1.1: Conditionals and threshold router debugging (`Apply` — `1-04` `if_statements` Task 9)

A colleague left five bugs in an operational threshold router (`var = "8"` string comparison `TypeError`, invalid `else var < 0:` instead of `elif`, a missing closing parenthesis `)` on `print("sub zero"`, `elif 10 < 20:` omitting `var`, and `else` missing a colon `:`). Inspect the defective snippet below, wrap numeric conversion in `try/except ValueError`, and verify all boundary inputs (`-5`, `0`, `8`, `15`, `20`, `"bad"`).

**Starter Hints (Think Before Coding):**
1. **Scan for grammar (`SyntaxError`) first:** Look for missing colons `:`, missing closing brackets `)`, and `else` followed by a condition (Python requires `elif` when there is a condition).
2. **Fix the comparison gap:** `elif 10 < 20:` checks whether 10 is less than 20 (always `True`!) instead of checking `var`; write `elif 10 <= var < 20:` so `10` through `19` are covered cleanly without leaving `10` out.
3. **Handle text inputs safely:** The type hint `raw_value: int | float | str` simply means the function accepts a whole number (`int`), a decimal (`float`), or text (`str`). Try converting with `int(raw_value)` inside `try/except (ValueError, TypeError):` and test each branch manually first before running the `assert` suite.

```text
# DEFECTIVE STARTER CODE (1-04 Task 9 — inspect and fix, do not run unmodified)
var = "8"
if var == 0:
    print("zero")
else var < 0:
    print("sub zero"
elif 0 < var < 10:
    print("low")
elif 10 < 20:
    print("medium")
else
    print("high")
```

**Verified solution and `assert` checks:**

```python
from __future__ import annotations


def classify_score(raw_value: int | float | str) -> str:
    """Parse raw_value safely and return an operational threshold label."""
    try:
        var = int(raw_value)
    except (ValueError, TypeError):
        return "invalid"

    if var == 0:
        return "zero"
    elif var < 0:
        return "sub zero"
    elif 0 < var < 10:
        return "low"
    elif 10 <= var < 20:
        return "medium"
    else:
        return "high"


# Manual branch checks first (read -> predict -> run)
print("Manual check (-5, 0, '8', 15, 20, 'bad'):",
      classify_score(-5), classify_score(0), classify_score("8"),
      classify_score(15), classify_score(20), classify_score("bad"))

assert classify_score(-5) == "sub zero"
assert classify_score(0) == "zero"
assert classify_score("8") == "low"
assert classify_score(15) == "medium"
assert classify_score(20) == "high"
assert classify_score("not_a_number") == "invalid"
print("Core 1.1 conditional checks passed.")
```

#### Core 1.2: Loops, `csv.DictReader`, and safe averaging (`Apply` — `1-04` `loops` + `1.03`)

1. Verify `range(0, 5)` summation (`0 + 1 + 2 + 3 + 4 == 10`) and filter characters in `"everything"` excluding `"e"`.
2. Write an isolated CSV pipeline using `pathlib.Path`, `with open(..., encoding="utf-8", newline="")`, and `csv.DictReader` that skips malformed strings (`"pending"`) and ragged rows (`None` -> `TypeError`) via `try/except (ValueError, KeyError, TypeError)`, retains `0.0`, and guards `ZeroDivisionError` inside `safe_average()` (`FSM1.1`, `FSM1.25`).

> **Beginner notes:** In step 1, try writing the plain `for` loop first before comparing it to the 1-line list comprehension shortcut (`[ch for ch in "everything" if ch != "e"]`). In step 2, `tempfile.TemporaryDirectory()` creates a **temporary scratch folder** that Python deletes automatically when the `with` block finishes, so your practice run leaves zero clutter behind.

```python
import csv
import tempfile
from pathlib import Path

# 1) Loop fundamentals from 1-04
range_sum = 0
for i in range(0, 5):
    range_sum += i
assert range_sum == 10

# Plain for-loop version (build this mental model first)
filtered_loop = []
for ch in "everything":
    if ch != "e":
        filtered_loop.append(ch)
assert "".join(filtered_loop) == "vrything"

# List comprehension shorthand doing the exact same thing
filtered_chars = [ch for ch in "everything" if ch != "e"]
assert "".join(filtered_chars) == "vrything"
assert filtered_loop == filtered_chars


# 2) Resilient csv.DictReader aggregation
def safe_average(total: float, count: int) -> float:
    """Return mean value, returning 0.0 if count is zero."""
    try:
        return round(total / count, 2)
    except ZeroDivisionError:
        return 0.0


with tempfile.TemporaryDirectory() as tmp_dir:
    csv_path = Path(tmp_dir) / "dispatch.csv"
    csv_path.write_text(
        "order_id,amount\nA1,45.00\nA2,0.00\nA3,pending\nA4\nA5,15.00\n",
        encoding="utf-8",
    )
    total = 0.0
    valid_count = 0
    skipped = 0
    with open(csv_path, mode="r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            try:
                val = float(row["amount"])
            except (ValueError, KeyError, TypeError):
                skipped += 1
                continue
            if val >= 0:
                total += val
                valid_count += 1

    assert valid_count == 3  # 45.00, 0.00, 15.00
    assert skipped == 2      # "pending" and ragged row A4 (None)
    assert safe_average(total, valid_count) == 20.0
    assert safe_average(total, 0) == 0.0

print("Core 1.2 loop and CSV aggregation checks passed.")
```

#### Core 1.3: Lists, `.remove()` first-match behaviour, comprehensions, and `K6` classification (`Analyse` — `1-05` `lists`)

1. Manipulate lists using `.append()`, `.extend()`, negative indexing (`[-1]`), slicing (`[1:3]` and `[2:4]`), and `.remove()`—proving `.remove(1)` deletes only the **first** occurrence of `1`.
2. Refactor a `for` loop doubling `1..1000` into a single list comprehension `[x * 2 for x in range(1, 1001)]`.
3. Classify a 3-column operational dataset (`ticket_id`, `wait_minutes`, `free_text_feedback`) along both `K6` axes (`structured` vs `unstructured`, `qualitative` vs `quantitative`) and security tier (`Internal` vs `Confidential`), run **Restart & Run All**, and commit your notebook (`git add` + `git commit`).

**Index ruler for `x = [2, 3, 4, 1, 5]`:**
- **Negative indexing (`x[-1]`):** Counts backwards from the end of the list (`-1` is the last item `5`).
- **Slicing (`x[start:stop]`):** Starts at `start` (included) and stops **just before** `stop` (excluded), so `x[1:3]` takes indices `1` and `2` (`[3, 4]`).

```text
Items:           [  2,   3,   4,   1,   5  ]
Positive index:     0    1    2    3    4
Negative index:    -5   -4   -3   -2   -1
                    ^---- x[1:3] = [3, 4] (starts at 1, stops before 3)
                                      x[-1] = 5
```

```python
# Core 1.3 — List methods, first-match .remove(), slicing, and comprehensions (1-05)
x = [1, 2, 3]
x.extend([4, 1, 5])
x.remove(1)  # Removes only the first 1; the second 1 remains
assert x == [2, 3, 4, 1, 5]
assert min(x) == 1
assert len(x) == 5
assert x[-1] == 5
assert x[1:3] == [3, 4]
assert x[2:4] == [4, 1]

# Step 1: Plain for-loop version
doubled_loop = []
for n in range(1, 1001):
    doubled_loop.append(n * 2)

# Step 2: Equivalent list comprehension shorthand
doubled = [n * 2 for n in range(1, 1001)]
assert doubled_loop == doubled
assert len(doubled) == 1000 and doubled[0] == 2 and doubled[-1] == 2000

# K6 field classification mapping
field_classification = {
    "ticket_id": ("structured", "qualitative", "Internal"),
    "wait_minutes": ("structured", "quantitative", "Internal"),
    "free_text_feedback": ("unstructured", "qualitative", "Confidential"),
}
assert field_classification["wait_minutes"][1] == "quantitative"
print("Core 1.3 list and K6 classification checks passed.")
```

### Tier 3: Stretch (optional — 30 minutes)

- **Notebook spec:** `challenges-1-stretch-guided.ipynb` and `challenges-1-stretch-completed.ipynb`
- **Task (migrated and hardened from `1-06` Calculations Challenge):** Implement the 9-step calculator specification (`add`, `subtract`, `multiply`, `divide`, `randint(0, 10)`, `num1 * randint(5, 15)`). In legacy `1-06`, dividing `num2 / num1` raised an uncaught `ZeroDivisionError` whenever `num1 == 0`, and bare `input()` blocked automated `Restart & Run All` checks. Refactor the calculator into testable `def` functions with `try/except ValueError` and a `ZeroDivisionError` guard, verify with `assert`, and place interactive `input()` calls only inside an `if __name__ == "__main__":` guard (which only runs interactive `input()` when the `.py` file is launched directly, so `Restart & Run All` in Jupyter never freezes).

```python
from __future__ import annotations

from random import randint, seed


def parse_whole_number(raw_text: str) -> int:
    """Convert raw text to an integer, raising ValueError with clear guidance."""
    try:
        return int(raw_text.strip())
    except ValueError as exc:
        raise ValueError(f"Expected a whole number, received {raw_text!r}") from exc


def run_calculations(num1: int, num2: int) -> dict[str, float | int | None]:
    """Execute the 1-06 calculation specification safely without crashing on zero."""
    try:
        quotient = round(num2 / num1, 4)
    except ZeroDivisionError:
        quotient = None

    rand_small = randint(0, 10)
    rand_scaled = num1 * randint(5, 15)
    return {
        "sum": num1 + num2,
        "difference": num1 - num2,
        "product": num1 * num2,
        "quotient_num2_div_num1": quotient,
        "random_0_to_10": rand_small,
        "num1_times_random_5_to_15": rand_scaled,
    }


# Deterministic test run for Jupyter Restart & Run All
seed(42)
assert parse_whole_number(" 7 ") == 7
res_ok = run_calculations(4, 10)
assert res_ok["sum"] == 14 and res_ok["difference"] == -6 and res_ok["product"] == 40
assert res_ok["quotient_num2_div_num1"] == 2.5
assert 0 <= res_ok["random_0_to_10"] <= 10
assert 20 <= res_ok["num1_times_random_5_to_15"] <= 60

res_zero = run_calculations(0, 10)
assert res_zero["quotient_num2_div_num1"] is None
print("Stretch 1 calculator checks passed:", res_ok)
```

---

## Practice activity 2 (post-Workshop 2 — 3.0 hours)

| Field | Details |
| --- | --- |
| Target time | 3.0 hours (180 minutes: 45m Recap + 105m Core + 30m Stretch) |
| DEAR stage | Apply (reinforcing `1.04`–`1.06` and Workshop 2) |
| Mapped learning outcomes | `LO2`, `LO3`, `LO4`, `LO5` |
| Mapped KSBs | `K6`, `K11`, `K12`, `S7`, `S8`, `B3` |
| Bloom's taxonomy range | Understand, Apply, Analyse, Evaluate |
| Functional Skills & Sustainability | `FSE1.11`, `FSE1.22`, `FSE1.23`, `FSE1.25`, `FSM1.2`, `FSM1.3`, `FSM1.13`, `FSM1.25`, `FSS1.5`, `FSS1.9` |
| Guided / completed notebook specs | `workshop-2-recap-guided.ipynb` / `completed.ipynb`; `challenges-2-guided.ipynb` / `completed.ipynb`; `challenges-2-stretch-guided.ipynb` / `completed.ipynb` |

### Tier 1: Recap (optional — 45 minutes)

- **Target audience:** Learners who want focused drills on `def`, `lambda`, `tuple` immutability, and Python 3.7+ insertion-ordered dictionaries before completing Core 2.
- **Notebook spec:** `workshop-2-recap-guided.ipynb` and `workshop-2-recap-completed.ipynb`
- **Tasks:**
  1. **Repair legacy `multiply_three` (`LO2`, `S7`):** Fix the four bugs from the legacy workshop (`[a, b]` -> `(a, b, c)`, missing parameter `c`, `+` -> `*`, `Answer` -> `answer`, plus PEP 257 docstring and `return` instead of `print()`).
  2. **Sort records with `lambda` (`LO2`, `S7`):** Sort a list of dictionaries by `"value"` using `sorted(records, key=lambda r: r["value"])` (comparing it first with a 2-line `def get_value(r): return r["value"]` helper).
  3. **Tuples and insertion-ordered dicts (`LO2`, `K6`, `S7` — `2-01` Tasks 1–9):** Confirm `tu = (0.03, "parrot")` raises `TypeError` on item assignment (wrapping `tu[1] = "robin"` in `try/except TypeError` proves the tuple is locked against edits without crashing the notebook), and iterate `.keys()`, `.values()`, and `.items()` on `ages` remembering that Python 3.7+ preserves insertion order with unique keys.

```python
# Practice 2 Recap — Runnable verification (multiply_three, lambda, tuple, dict)
def multiply_three(a: float, b: float, c: float) -> float:
    """Return the product of three numeric arguments."""
    answer = a * b * c
    return answer


assert multiply_three(2, 3, 4) == 24

records = [
    {"item": "monitor", "value": 189.0},
    {"item": "cable", "value": 5.95},
    {"item": "dock", "value": 74.5},
]


def get_value(r: dict) -> float:
    """Return the numeric 'value' field from a record."""
    return r["value"]


# Both versions sort identically; lambda is just a 1-line shorthand for get_value
ordered_def = sorted(records, key=get_value)
ordered = sorted(records, key=lambda r: r["value"])
assert ordered_def == ordered
assert ordered[0]["item"] == "cable"

tu = (0.03, "parrot")
assert "parrot" in tu
try:
    tu[1] = "robin"  # type: ignore[index]  # Expect TypeError because tuples are immutable
except TypeError:
    immutable_confirmed = True
assert immutable_confirmed is True

ages = {"Sarah": 29, "James": 34, "John": 41, "Ana": 27}
assert list(ages.keys()) == ["Sarah", "James", "John", "Ana"]  # Insertion order preserved (3.7+)
assert "Kate" not in ages
print("Practice 2 Recap checks passed.")
```

### Tier 2: Core challenges (required — 105 minutes)

- **Notebook spec:** `challenges-2-guided.ipynb` and `challenges-2-completed.ipynb`

#### Core 2.1: Dictionaries, syntax repair, and nested records (`Apply` — `2-01` Tasks 10–13 & `2-02` p. 18)

1. Repair the legacy `2-02` `'value'=5.95` syntax error (`=` instead of `:`) in `expenses` and compute total spend (`FSM1.13`).
2. Extract `15` from the `2-01` `nested` structure (`nested[4]["blue"][1]`), unpacking one layer at a time first (`nested[4]` -> `["blue"]` -> `[1]`).
3. Analyse the `2-01` `scores` dictionary (`Monday` through `Sunday`) to find: (a) the days with the fewest recorded scores (`"Friday"` and `"Saturday"`), (b) the day with the lowest first score (`"Tuesday"`), and (c) the overall maximum score (`28`).

```python
# Core 2.1 — Dictionary syntax fix, nested extraction, and scores analysis
expenses = [
    {"ID": 1, "type": "miscellaneous", "value": 5.95},  # Fixed from legacy 'value'=5.95
    {"ID": 2, "type": "groceries", "value": 30.24},
    {"ID": 3, "type": "electronics", "value": 59.99},
]
assert round(sum(e["value"] for e in expenses), 2) == 96.18

nested = [
    (1, 2, 3),
    (4, 5, 6),
    {"A": 37, "B": 24},
    ("DO", "TO", "UP", "AT"),
    {"red": [45, 16, 113], "blue": [4, 15, 8]},
]
# Layer-by-layer unpacking before the chained lookup:
layer_4_dict = nested[4]       # {"red": [45, 16, 113], "blue": [4, 15, 8]}
blue_list = layer_4_dict["blue"]  # [4, 15, 8]
target_value = blue_list[1]       # 15
assert target_value == nested[4]["blue"][1] == 15

scores = {
    "Monday": [12, 18, 22],
    "Tuesday": [5, 19, 24],
    "Wednesday": [14, 28, 17],
    "Thursday": [9, 15, 21],
    "Friday": [11, 16],
    "Saturday": [8, 20],
    "Sunday": [10, 14, 19],
}

# Readable for-loop version (build this first before using generator shorthands)
min_len_loop = min(len(v) for v in scores.values())
fewest_days_loop = []
for day, vals in scores.items():
    if len(vals) == min_len_loop:
        fewest_days_loop.append(day)

lowest_first_day_loop = None
lowest_first_val = None
for day, vals in scores.items():
    if lowest_first_val is None or vals[0] < lowest_first_val:
        lowest_first_val = vals[0]
        lowest_first_day_loop = day

overall_max_loop = None
for vals in scores.values():
    for val in vals:
        if overall_max_loop is None or val > overall_max_loop:
            overall_max_loop = val

# Compact generator / comprehension solution (same answers in fewer lines)
min_count = min(len(v) for v in scores.values())
fewest_days = [day for day, vals in scores.items() if len(vals) == min_count]
lowest_first_day = min(scores, key=lambda day: scores[day][0])
overall_max = max(val for vals in scores.values() for val in vals)

assert fewest_days_loop == fewest_days == ["Friday", "Saturday"]
assert lowest_first_day_loop == lowest_first_day == "Tuesday"
assert overall_max_loop == overall_max == 28
print("Core 2.1 dictionary and nested record checks passed.")
```

#### Core 2.2: NumPy homogeneous arrays and hierarchical tree walk (`Apply` / `Analyse` — `2-02` + Fig 2.01)

1. Build 1D and 2D `numpy.array` metrics (`net_prices * 1.20` for UK VAT `FSM1.13`), inspect `.ndim`, `.shape`, and `.dtype`, compute `axis=0` and `axis=1` sums, and reshape a `(3, 2)` matrix so it adds cleanly to a `(2, 3)` matrix.
2. Demonstrate why NumPy enforces a single homogeneous type: catch the `ValueError` raised in NumPy 1.24+/2.x when passing a ragged nested sequence `[[1, 1, 1], [3, 5, 7, 9]]`.
3. Model and walk the `2-02` Figure 2.01 tree (`A -> C -> D`) as a nested dictionary (`K6`).

**Visual grid: `(3, 2)` vs `.reshape(2, 3)` and `axis=0` vs `axis=1`:**

```text
matrix_a (3 rows x 2 cols):     matrix_a.reshape(2, 3) (2 rows x 3 cols):
  [1, 2]                          [1, 2, 3]
  [3, 4]    -- reshape(2, 3) -->  [4, 5, 6]
  [5, 6]

Adding matrix_b [[10, 20, 30], [40, 50, 60]] gives combined (2 x 3):
                 col0  col1  col2
  row 0:        [ 11,   22,   33 ]  ---> axis=1 sums across row 0 = 66
  row 1:        [ 44,   55,   66 ]  ---> axis=1 sums across row 1 = 165
                   |     |     |
  axis=0 sums      v     v     v
  down columns: [ 55,   77,   99 ]
```

```python
import numpy as np

# 1) Vectorised VAT calculation and array metadata
net_prices = np.array([10.0, 25.0, 40.0])
gross_prices = np.round(net_prices * 1.20, 2)
assert gross_prices.tolist() == [12.0, 30.0, 48.0]
assert net_prices.ndim == 1 and net_prices.shape == (3,)

matrix_a = np.array([[1, 2], [3, 4], [5, 6]])  # (3, 2)
matrix_b = np.array([[10, 20, 30], [40, 50, 60]])  # (2, 3)
combined = matrix_a.reshape(2, 3) + matrix_b
assert combined.shape == (2, 3)
assert combined.sum(axis=1).tolist() == [66, 165]

# 2) Ragged array check (raises ValueError in NumPy on Python 3.11)
ragged_caught = False
try:
    np.array([[1, 1, 1], [3, 5, 7, 9]])
except ValueError:
    ragged_caught = True
assert ragged_caught is True

# 3) Hierarchical tree walk: A -> C -> D (2-02 Fig 2.01)
org_tree = {
    "A": {
        "B": {"team": "General"},
        "C": {
            "D": {"team": "Analytics", "headcount": 6},
            "E": {"team": "Operations", "headcount": 9},
        },
    }
}
assert org_tree["A"]["C"]["D"]["team"] == "Analytics"
print("Core 2.2 NumPy and tree-walk checks passed.")
```

#### Core 2.3: Human-in-the-loop AI audit, early SQLite bridge, and stakeholder summary (`Evaluate` — `1.05`–`1.06`)

1. Inspect the defective AI-generated function below: it uses `if row.get("amount"):` (silently dropping `0.0`), references a hallucinated key `"gross_amt"`, and forgets `ZeroDivisionError`.
2. Write a 4-element **schema-only** prompt (`Role`, `Context`, `Constraints`, `Output format` — zero PII) to regenerate the logic safely (`K12`).
3. Write the verified Python function, assert edge cases (`0.0`, `None`, `[]`), cross-check totals against an in-memory `sqlite3` `SELECT region, SUM(amount) ... GROUP BY region` query (`S7`, `S8`), and write a **120–150 word** plain-English stakeholder summary (`FSE1.22`, `FSE1.25`).

```text
# DEFECTIVE AI SNIPPET — inspect and audit via 4-step HITL framework
def ai_region_mean(rows):
    vals = [r["gross_amt"] for r in rows if r.get("amount")]  # Hallucinated key + drops 0.0!
    return sum(vals) / len(vals)  # ZeroDivisionError on empty list
```

**Verified solution, SQLite bridge, and stakeholder summary check:**

```python
import sqlite3


def verified_region_mean(rows: list[dict], target_region: str) -> tuple[float, float]:
    """Return (total, mean) for target_region, keeping 0.0 and skipping None."""
    vals = [
        r["amount"]
        for r in rows
        if r.get("region") == target_region and r.get("amount") is not None
    ]
    total = round(sum(vals), 2)
    if not vals:
        return 0.0, 0.0
    return total, round(total / len(vals), 2)


sample_rows = [
    {"region": "North", "amount": 120.0},
    {"region": "North", "amount": 0.0},
    {"region": "North", "amount": None},
    {"region": "South", "amount": 80.0},
]

north_total, north_mean = verified_region_mean(sample_rows, "North")
assert north_total == 120.0 and north_mean == 60.0  # 0.0 kept -> (120 + 0) / 2 = 60.0
assert verified_region_mean([], "North") == (0.0, 0.0)
assert verified_region_mean([{"region": "East", "amount": None}], "East") == (0.0, 0.0)

# Early SQLite bridge cross-check (:region and :amount are named placeholders matching each dict key)
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE claims (region TEXT, amount REAL)")
conn.executemany("INSERT INTO claims (region, amount) VALUES (:region, :amount)", sample_rows)
sql_rows = dict(
    conn.execute(
        "SELECT region, ROUND(SUM(amount), 2) FROM claims WHERE amount IS NOT NULL GROUP BY region"
    ).fetchall()
)
conn.close()

assert sql_rows["North"] == north_total == 120.0
assert sql_rows["South"] == verified_region_mean(sample_rows, "South")[0] == 80.0

stakeholder_summary = (
    "We audited the regional claims summary script and resolved two high-risk defects before "
    "publishing monthly figures. The initial AI-drafted code failed to reference the correct "
    "amount field and silently excluded valid zero-value fee-waived claims, which would have "
    "doubled the reported North region average from £60.00 to £120.00. After rewriting the "
    "logic with explicit None filtering and an empty-group guard, we verified boundary inputs "
    "including £0.00, missing values, and empty regions using automated assertion checks. "
    "We also reconciled Python totals (£120.00 North, £80.00 South) directly against an "
    "independent SQLite query to confirm full agreement. Going forward, no real customer "
    "identifiers will be shared with AI assistants; only anonymised schemas and unit-tested "
    "code committed to Git will be used for operational reporting."
)
word_count = len(stakeholder_summary.split())
assert 120 <= word_count <= 150
print(f"Core 2.3 checks passed (stakeholder summary: {word_count} words).")
```

### Tier 3: Stretch (optional — 30 minutes)

- **Notebook spec:** `challenges-2-stretch-guided.ipynb` and `challenges-2-stretch-completed.ipynb`
- **Task:** Parse a multi-level nested JSON payload using `pathlib.Path` and `json.loads()`, flatten the nested clinic records into a clean list of dictionaries (previewing `M02: Data Manipulation` with `pandas`), load those rows into `sqlite3`, sort by budget with `lambda`, and document a `PL-PY-01` / `PL-SQL-01` self-critique check before committing to Git (`git add`, `git commit`, `git log --oneline`).

```python
import json
import sqlite3
import tempfile
from pathlib import Path

nested_payload = {
    "organisation": "Northgate",
    "regions": {
        "North": [
            {"clinic": "Leeds Central", "tickets": 14, "budget": 42000.0},
            {"clinic": "York East", "tickets": 0, "budget": 18500.0},
        ],
        "South": [
            {"clinic": "Southampton Hub", "tickets": 9, "budget": 31000.0},
        ],
    },
}

with tempfile.TemporaryDirectory() as tmp_dir:
    json_file = Path(tmp_dir) / "clinics.json"
    json_file.write_text(json.dumps(nested_payload, indent=2), encoding="utf-8")

    data = json.loads(json_file.read_text(encoding="utf-8"))

    # Readable nested for-loop version (build this mental model first)
    flat_rows_loop = []
    for region, clinics in data["regions"].items():
        for c in clinics:
            flat_rows_loop.append(
                {
                    "region": region,
                    "clinic": c["clinic"],
                    "tickets": c["tickets"],
                    "budget": c["budget"],
                }
            )

    # Compact nested list comprehension shorthand (produces identical list)
    flat_rows = [
        {"region": region, "clinic": c["clinic"], "tickets": c["tickets"], "budget": c["budget"]}
        for region, clinics in data["regions"].items()
        for c in clinics
    ]
    assert flat_rows_loop == flat_rows
    by_budget = sorted(flat_rows, key=lambda r: r["budget"], reverse=True)
    assert by_budget[0]["clinic"] == "Leeds Central"

    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE clinics (region TEXT, clinic TEXT, tickets INTEGER, budget REAL)")
    # :region, :clinic, :tickets, :budget are named SQLite placeholders matching each dict key in flat_rows
    conn.executemany(
        "INSERT INTO clinics (region, clinic, tickets, budget) VALUES (:region, :clinic, :tickets, :budget)",
        flat_rows,
    )
    sql_total_budget = conn.execute("SELECT SUM(budget) FROM clinics").fetchone()[0]
    conn.close()
    assert sql_total_budget == sum(r["budget"] for r in flat_rows) == 91500.0

print("Stretch 2 nested JSON and SQLite bridge checks passed.")
```
