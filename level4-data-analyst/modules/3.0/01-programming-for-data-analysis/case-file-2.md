# M01 Workshop 2 case file — Northgate Civic Services service-request audit

## Context, objective, and audience

- **Context:** Building on her initial dispatch audit at Severn Valley Supply Co. in Workshop 1, Priya Nair (Operations Data Analyst supporting **Northgate Civic Services**, a UK local public-services partnership managing community grants, housing repairs, and accessibility triage) received two urgent exports ahead of tomorrow's Operations Board meeting: a CSV log of recent service requests (`requests_raw.csv`) and a nested JSON department taxonomy (`department_tree.json`). A junior colleague used a public chatbot to draft a quick Python summary script, which ran without raising an error on two clean test rows—yet finance believes the reported regional totals and average request values are wrong.
- **Objective:** Classify every field (`K6`), protect `Confidential` resident data before schema-only prompting (`K12`), audit and fix two defective AI-generated Python snippets using the 4-step Human-in-the-Loop Verification & Audit Framework (`S8`), traverse the 3-level department taxonomy (`LO2`), prove Python matches an in-memory `sqlite3` query (`S7`), and commit verified code with Git (`B3`).
- **Audience:** Head of Civic Operations (non-technical decision-maker needing a 3-sentence verified summary) and the Analytics Engineering peer reviewer (checking your Git commit, `assert` suite, and AI audit log).

## Self-contained VM setup (zero changes to shared `datasets/`)

### What this setup script does (in 3 plain steps)

Do not be put off by the 60-line script below—it is just an automatic folder builder so everyone starts with identical practice files:
1. **Creates a local practice folder (`~/m01-w2/data/`):** Safely stores your files inside your user home directory without altering shared module datasets.
2. **Writes `.gitignore` first:** Places a "Do Not Photograph" exclusion rule (`data/`, `*.csv`, `*.json`, `.env`) before generating any data so private files never enter Git history.
3. **Creates two sample files:** Writes a 9-row civic requests table (`requests_raw.csv` with intentional data traps) and a 3-level department folder tree (`department_tree.json`).

Run this setup cell once inside `workshop-2-guided.ipynb` (or a Python script in `~/m01-w2/` inside your `l4-da` Conda environment). It creates local working files under `~/m01-w2/data/` and adds a `.gitignore` so raw data never enters Git history.

```python
from pathlib import Path
import json

work_dir = Path.home() / "m01-w2"
data_dir = work_dir / "data"
data_dir.mkdir(parents=True, exist_ok=True)

# 1) Create .gitignore before creating raw data files
(work_dir / ".gitignore").write_text(
    "data/\n*.csv\n*.json\n.env\n.ipynb_checkpoints/\n",
    encoding="utf-8",
)

# 2) Write synthetic civic requests CSV with intentional quality traps:
# - REQ-202: valid £0.00 fee-waived accessibility triage (catches truthiness bug)
# - REQ-203 & REQ-206: non-numeric strings ("pending", "N/A")
# - REQ-205: ragged row missing trailing column (dict value becomes None -> TypeError)
# - REQ-207: negative adjustment (-25.00)
# - Row 8 (REQ-204 duplicate): duplicate request_id matching row 4
# - Confidential columns: resident_email, postcode (must strip before AI prompts)
csv_content = """request_id,region,service_code,amount,resident_email,postcode,notes
REQ-201,North,A-C-D,120.00,a.patel@example.co.uk,LS1 4AP,Standard grant
REQ-202,North,A-C-D,0.00,b.jones@example.co.uk,LS2 7EN,Fee-waived triage
REQ-203,South,A-B,pending,c.smith@example.co.uk,SO14 2AB,Awaiting quote
REQ-204,North,A-C-E,80.00,d.khan@example.co.uk,LS6 3AA,Home rail install
REQ-205,Midlands,A-C-D
REQ-206,South,A-C-D,N/A,e.brown@example.co.uk,SO15 1XY,Cancelled duplicate
REQ-207,South,A-C-E,-25.00,f.clark@example.co.uk,SO16 4ZZ,Erroneous negative test
REQ-204,North,A-C-E,80.00,d.khan@example.co.uk,LS6 3AA,Duplicate export row
REQ-209,South,A-C-D,150.00,g.evans@example.co.uk,SO17 1BJ,Emergency ramp grant
"""
(data_dir / "requests_raw.csv").write_text(csv_content, encoding="utf-8")

# 3) Write 3-level department taxonomy tree matching the 2-02 Fig 2.01 A -> C -> D structure
dept_tree = {
    "A": {
        "name": "Northgate Civic Services",
        "B": {"name": "General Enquiries", "lead": "H. Davies", "budget_gbp": 15000.0},
        "C": {
            "name": "Community & Housing Support",
            "D": {
                "name": "Accessibility Triage",
                "lead": "P. Nair",
                "fee_waived_allowed": True,
                "budget_gbp": 42000.0,
            },
            "E": {
                "name": "Home Adaptations",
                "lead": "R. Patel",
                "fee_waived_allowed": False,
                "budget_gbp": 65000.0,
            },
        },
    }
}
(data_dir / "department_tree.json").write_text(
    json.dumps(dept_tree, indent=2),
    encoding="utf-8",
)
print("Local Workshop 2 files created at:", work_dir)
```

## Breakout task workflow (`workshop-2-guided.ipynb` — 45 minutes)

### Task 1: Classify fields and lock down Git (`K6`, `S7`, `B3`)

1. Open a terminal in VS Code inside `~/m01-w2`, activate `conda activate l4-da`, and run `git init` followed by `git status`. Confirm `data/requests_raw.csv` and `data/department_tree.json` do **not** appear as untracked files because `.gitignore` blocks them.
2. Complete the `K6` classification table below before inspecting or prompting any AI tool:

| Field / artefact | Structured vs unstructured | Qualitative vs quantitative | Security tier | Prompting & storage action |
| --- | --- | --- | --- | --- |
| `request_id`, `region`, `service_code` | Structured | Qualitative (identifiers/categories) | Internal | Safe to describe as schema types (`str`) |
| `amount` | Structured | Quantitative (`float`) | Internal | Include schema & edge rules (`0.00`, `"pending"`) |
| `resident_email`, `postcode` | Structured | Qualitative (personal identifiers) | **Confidential** | Drop early (`FSS1.5`); **never** paste into AI prompts or Git |
| `notes` | Unstructured | Qualitative (free text) | Internal / Confidential if names appear | Drop from numeric aggregation pipeline |
| `department_tree.json` | Semi-structured (hierarchical tree) | Mixed (labels + `budget_gbp` float) | Internal | Share key structure (`A -> C -> D`) only |

### Task 2: Draft a 4-element schema-only AI prompt (`K12`)

Before touching any defective script, write a schema-only prompt following the `PL-PY-01` pattern (`1.06`) containing zero real resident emails or postcodes:

```text
Role: Act as a Python 3.11 data engineer mentoring a UK public-sector data analyst.
Context (schema only): Input CSV rows from `csv.DictReader` have columns `request_id: str`,
`region: str`, `service_code: str`, `amount: str | None`. Drop `resident_email` and `postcode`.
Constraints:
1) Deduplicate repeated `request_id` rows (keeping the first occurrence).
2) Treat `amount == "0.00"` (0.0) as valid; skip `None`, negative values, `"pending"`, and `"N/A"`.
3) Guard against `ZeroDivisionError` when computing group averages.
Output format: Provide modular PEP 8/257 `def` functions using `return` and 4 `assert` edge tests.
```

### Task 3: Audit two defective AI snippets via the 4-step HITL framework (`LO2`, `LO4`, `S8`)

Inspect, execute on synthetic samples, edge-test, and repair the two defective colleague/AI drafts below. **Do not copy the defective drafts into production unmodified.**

**Defective AI Draft A (dictionary syntax + function bugs inspired by `2-02` and legacy `multiply_three`):**

```text
# DEFECTIVE AI DRAFT A — FOR INSPECTION ONLY (contains 4 deliberate bugs)
expenses = [
    {"id": "REQ-201", "value"=120.0},   # Bug 1: '=' instead of ':' raises SyntaxError
    {"id": "REQ-202", "value": 0.0},
]

def apply_vat[net, rate]:              # Bug 2: square brackets [] instead of parentheses ()
    total = net + rate                 # Bug 3: '+' instead of 'net * (1 + rate)'
    print(Total)                       # Bug 4: wrong case 'Total' (NameError) and print() instead of return
```

**Defective AI Draft B (text block — FOR INSPECTION ONLY; runs without crashing on positive-only rows, fails edge cases silently):**

```text
# DEFECTIVE AI DRAFT B — FOR INSPECTION ONLY (do NOT copy into production)
def broken_mean_by_region(rows: list[dict], target_region: str) -> float:
    """Flawed AI draft: drops numeric 0.0, skips None, crashes on 'pending'/empty regions."""
    amounts = []
    for row in rows:
        if row["region"] == target_region:
            if row.get("amount"):  # BUG 1: skips numeric 0.0 and None (REQ-205), yet keeps string "0.00"
                val = float(row["amount"])  # BUG 2: raises ValueError on "pending" / "N/A"; naive float(None) without the truthiness check raises TypeError
                amounts.append(val)
    return sum(amounts) / len(amounts)  # BUG 3: ZeroDivisionError on empty lists ("Wales" or skipped "Midlands")
```

### Spot-the-Bug Guided Walkthrough (Try Before Looking at the Solution)

Before scrolling to Task 4, read through Draft A and Draft B line by line and check off every defect:

- **Draft A (4 syntax & logic bugs):**
  1. `"value"=120.0` uses `=` instead of `:` inside a dictionary -> **`SyntaxError`** (dictionaries always use `key: value`).
  2. `def apply_vat[net, rate]:` uses square brackets `[]` instead of parentheses `()` -> **`SyntaxError`** (`def` parameters always sit inside `()`).
  3. `total = net + rate` adds `0.20` (`£100.20`) instead of multiplying (`net * (1 + rate)` -> `£120.00`) -> **silent maths bug**.
  4. `print(Total)` uses capital `T` (**`NameError`** because Python is case-sensitive) and `print()` instead of `return`, so callers receive `None`.
- **Draft B (3 runtime/logic bugs + missing deduplication):**
  1. **Truthiness trap (`if row.get("amount"):`):** Because `csv.DictReader` reads text, `"0.00"` is a non-empty string (`bool("0.00") == True`), so Draft B keeps `REQ-202` when read straight from CSV—*yet* if another function already converted `"0.00"` to the number `0.0`, `bool(0.0)` is `False` and Draft B silently drops it! Always test `is not None` explicitly.
  2. **Dirty text & ragged `None` (`float(row["amount"])`):** Calling `float("pending")` or `float("N/A")` crashes `"South"` with `ValueError`, and calling `float(None)` directly without a `try/except` crashes with `TypeError`. Meanwhile on `REQ-205` (`"Midlands"`), `if row.get("amount"):` sees `None` (`False`) and skips it silently, leaving `amounts = []`.
  3. **Empty list division (`sum(amounts) / len(amounts)`):** Calling this on `"Wales"` (no rows) or `"Midlands"` (all rows skipped) divides by `0` and crashes with **`ZeroDivisionError`**.
  4. **Missing duplicate check (`set()`):** `REQ-204` (`80.00`) appears twice in `requests_raw.csv`. In Task 4, `seen_ids = set()` acts like a **checklist of request IDs we have already processed**: checking `if req_id in seen_ids:` catches and skips the second `REQ-204` automatically (giving North's true mean of `£66.67` across 3 unique rows rather than `£70.00`).

Notice the exact runtime behaviour of Draft B on `requests_raw.csv`:
- **String `"0.00"` vs numeric `0.0`:** Because `csv.DictReader` yields strings, `bool("0.00")` is `True`, so Draft B retains `REQ-202` (`"0.00"`), whereas if an upstream parser converted `"0.00"` to `0.0`, `if row.get("amount"):` becomes `False` and silently drops it. On `"North"`, Draft B also fails to deduplicate `REQ-204` (`80.00` counted twice), returning `70.0` instead of the verified `66.67`.
- **`None` on `REQ-205` (`"Midlands"`):** `if row.get("amount"):` evaluates `bool(None)` as `False` and **silently skips** `REQ-205` before reaching `float(row["amount"])`, so `"Midlands"` crashes with `ZeroDivisionError` (whereas calling `float(row["amount"])` directly without a truthiness check raises `TypeError` on `None`).
- **Other uncaught defects:** `"South"` crashes with `ValueError` on `"pending"` (and would fail on `"N/A"` and accept negative `-25.00` if reached), while `"Wales"` crashes with `ZeroDivisionError`.

### Task 4: Verified modular Python pipeline, tree walk, and SQLite bridge (`LO2`, `LO4`, `S7`, `S8`)

#### Step-by-Step Building Blocks (Read This First!)

The complete Task 4 script below combines four small ideas you already know. Read each building block first so the full script reads clearly:

1. **`def` -> `lambda` equivalence (sorting by amount):**
   ```text
   # Familiar 2-line function:
   def by_amount(r):
       return r["amount"]

   # Exact 1-line lambda equivalent used inside sorted():
   sorted(valid_records, key=lambda r: r["amount"], reverse=True)
   ```
   Both tell `sorted()`: *"Look inside each dictionary `r` and sort by its `"amount"` number from highest to lowest."*

2. **Step-by-step tree unpacking (`A -> C -> D`):**
   ```text
   # Step-by-step (one nested folder at a time):
   root = dept_tree["A"]        # Northgate Civic Services
   support = root["C"]          # Community & Housing Support
   triage = support["D"]        # Accessibility Triage

   # Chained shortcut doing the exact same 3 steps in one line:
   triage_node = dept_tree["A"]["C"]["D"]
   ```

3. **Plain-English walkthrough of the `sqlite3` cross-check:**
   - `sqlite3.connect(":memory:")` opens a temporary scratchpad database in whiteboard RAM.
   - `CREATE TABLE requests (...)` sets the 4 column headers (`request_id`, `region`, `service_code`, `amount`).
   - `SELECT region, ROUND(SUM(amount), 2) FROM requests GROUP BY region` works just like an **Excel PivotTable grouped by `region` summing `amount`**.

4. **Reading `assert` checks as an automated receipt:** Each `assert` line verifies one expected fact (`len(valid_records) == 4`, `sql_rows["North"] == north["total"] == 200.0`). If every line passes silently and the final `print(...)` lines appear, your pipeline is verified!

Implement and verify the complete repaired pipeline (`workshop-2-completed.ipynb` target solution):

```python
import csv
import json
import sqlite3
from pathlib import Path

work_dir = Path.home() / "m01-w2"
csv_path = work_dir / "data" / "requests_raw.csv"
tree_path = work_dir / "data" / "department_tree.json"


def apply_vat(net: float, rate: float = 0.20) -> float:
    """Return gross amount after applying VAT rate to a non-negative net value."""
    return round(net * (1 + rate), 2)


def parse_valid_requests(path: Path) -> tuple[list[dict], int]:
    """Load CSV, strip Confidential PII, deduplicate IDs, and keep amounts >= 0.0."""
    seen_ids: set[str] = set()
    cleaned: list[dict] = []
    skipped = 0

    with open(path, mode="r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            req_id = row.get("request_id")
            if not req_id or req_id in seen_ids:
                skipped += 1
                continue
            try:
                amount = float(row["amount"])
            except (ValueError, KeyError, TypeError):
                # Handles "pending", "N/A", missing key, and ragged-row None
                skipped += 1
                continue
            if amount < 0:
                skipped += 1
                continue

            seen_ids.add(req_id)
            cleaned.append(
                {
                    "request_id": req_id,
                    "region": row["region"],
                    "service_code": row["service_code"],
                    "amount": amount,
                }
            )
    return cleaned, skipped


def safe_region_summary(records: list[dict], region: str) -> dict:
    """Return count, total, and safe mean for a region (preserving 0.00 rows)."""
    amounts = [r["amount"] for r in records if r["region"] == region and r.get("amount") is not None]
    count = len(amounts)
    total = round(sum(amounts), 2)
    try:
        mean = round(total / count, 2)
    except ZeroDivisionError:
        mean = 0.0
    return {"region": region, "count": count, "total": total, "mean": mean}


# 1) Execute and verify Draft A fix
assert apply_vat(100.0, 0.20) == 120.0
assert apply_vat(0.0, 0.20) == 0.0

# 2) Execute and edge-test CSV cleaning
valid_records, skipped_count = parse_valid_requests(csv_path)
assert len(valid_records) == 4  # REQ-201 (120), REQ-202 (0), REQ-204 (80), REQ-209 (150)
assert skipped_count == 5       # REQ-203, REQ-205, REQ-206, REQ-207, duplicate REQ-204

# 3) Sort cleaned records with lambda (highest amount first)
sorted_records = sorted(valid_records, key=lambda r: r["amount"], reverse=True)
assert sorted_records[0]["request_id"] == "REQ-209"
assert sorted_records[-1]["request_id"] == "REQ-202"  # £0.00 retained!

# 4) Verify regional summaries including zero-denominator edge case ("Wales")
north = safe_region_summary(valid_records, "North")
south = safe_region_summary(valid_records, "South")
wales = safe_region_summary(valid_records, "Wales")
assert north == {"region": "North", "count": 3, "total": 200.0, "mean": 66.67}
assert south == {"region": "South", "count": 1, "total": 150.0, "mean": 150.0}
assert wales == {"region": "Wales", "count": 0, "total": 0.0, "mean": 0.0}

# 5) Walk 3-level hierarchical taxonomy tree (A -> C -> D)
dept_tree = json.loads(tree_path.read_text(encoding="utf-8"))
triage_node = dept_tree["A"]["C"]["D"]
assert triage_node["name"] == "Accessibility Triage"
assert triage_node["fee_waived_allowed"] is True

# 6) Early SQL bridge: prove Python totals match in-memory sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE requests (request_id TEXT, region TEXT, service_code TEXT, amount REAL)")
conn.executemany(
    "INSERT INTO requests (request_id, region, service_code, amount) VALUES (:request_id, :region, :service_code, :amount)",
    valid_records,
)
sql_rows = dict(
    conn.execute("SELECT region, ROUND(SUM(amount), 2) FROM requests GROUP BY region").fetchall()
)
conn.close()

assert sql_rows["North"] == north["total"] == 200.0
assert sql_rows["South"] == south["total"] == 150.0
print("Verified North:", north)
print("Verified South:", south)
print("Verified Wales edge case:", wales)
print("Tree A -> C -> D:", triage_node["name"], "| Lead:", triage_node["lead"])
```

### Task 5: Document audit log, stakeholder summary, and Git commit (`FSE1.22`, `S8`, `B3`)

1. Record the two bugs caught in Draft A and Draft B inside your 4-step verification table (`Inspect`, `Execute`, `Edge-test`, `Document`).
2. Write a 3-sentence stakeholder note for the Head of Civic Operations explaining: (a) North's verified spend is `£200.00` across 3 valid requests (`£66.67` average, retaining 1 fee-waived `£0.00` case) and South's is `£150.00` across 1 valid request, reconciled against SQLite; (b) 5 defective or duplicate rows (`"pending"`, `"N/A"`, ragged row, `-25.00`, and duplicate `REQ-204`) were quarantined for source cleanup; and (c) resident emails and postcodes were excluded before any AI prompting under UK GDPR.
3. Run **Restart & Run All** in VS Code, check `git status` and `git diff`, and commit only your `.ipynb`/`.py` code (`git commit -m "Verify Workshop 2 civic audit pipeline and SQLite cross-check"`).
