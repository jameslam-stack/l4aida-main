# Case file 1: Severn Valley Supply Co. weekly dispatch audit

## Workplace context

- **Organisation:** Severn Valley Supply Co. (Bristol, UK) — regional B2B and NHS clinical supplies distributor operating across four UK delivery zones (`North`, `South`, `East`, `West`).
- **Analyst persona:** Priya Nair, Junior Data Analyst.
- **Stakeholder:** David Brooks, Operations Lead.
- **Source files:** `datasets/sv_data_dictionary.json`, `datasets/sv_dispatch_demo.csv` (15 rows for whole-group demonstration), and `datasets/sv_orders_w1.csv` (60 rows for breakout analysis).

Every Monday at 08:30, David Brooks chairs an operational review covering weekly dispatch revenue, average order values by region, warranty replacement volumes, and delivery issues. Until now, Priya opened the warehouse CSV export manually in Excel, deleted bad rows by eye, typed regional `AVERAGEIF` formulae, and emailed the workbook to operations managers.

Last Monday, three failures exposed the limits of that manual spreadsheet workflow:

1. **Fragile manual parsing:** An unexpected `"pending"` string in `order_amount_gbp` and a truncated export row caused lookup errors that delayed the 08:30 briefing.
2. **Data privacy breach risk (`Confidential` PII):** A colleague forwarded the raw spreadsheet without removing `customer_email` addresses, exposing client contact details unnecessarily under UK GDPR.
3. **No version history or verification trail:** Someone overwrote Friday's formula adjustments without a backup, and an untested AI-generated helper snippet suggested by a teammate silently inflated average order values by skipping legitimate `£0.00` warranty dispatches.

Priya must replace this fragile manual process with a reproducible Python 3.11 pipeline inside an isolated Miniconda, VS Code, Jupyter Notebook, and Git workspace.

### Beginner Quick-Start: What You Are Building (In Plain English)

If you have never coded before, picture your Python pipeline as **four familiar Excel jobs automated so they never break on Monday morning**:

1. **Open the CSV safely without loading customer emails:** Read each row from `sv_orders_w1.csv` one by one and drop `customer_email` immediately (`FSS1.5` data parsimony / UK GDPR).
2. **Put bad or incomplete rows into a quarantine tray (`malformed_rows`):** Catch text like `"pending"` or truncated lines without crashing the whole script, just like wrapping an Excel formula in `IFERROR`.
3. **Separate negative refunds from valid sales while keeping `£0.00` warranties:** Move negative credit notes into `flagged_credits`, and keep `£0.00` warranty dispatches inside `valid_orders` so averages stay honest.
4. **Calculate regional averages and verify the maths automatically:** Compute totals and `safe_mean()` per region (`North`, `South`, `East`, `West`) and check every number with `assert` sanity checks before writing David Brooks' brief.

---

## Data dictionary and `K6` classification summary

Before writing any transformation code or prompting an AI assistant, classify every column in `datasets/sv_data_dictionary.json` along the `ST0118` `K6` axes (`structured` vs `unstructured`, `qualitative` vs `quantitative`) and organisational security tiers (`Public`, `Internal`, `Confidential`, `Restricted`):

| Column | Expected Python type | `K6` structure | `K6` nature | Security tier | Handling and data parsimony rule |
| --- | --- | --- | --- | --- | --- |
| `dispatch_id` | `str` | Structured | Qualitative | `Internal` | Keep as unique record identifier (`SVD-XX` or `SV-XXXX`) for row reconciliation. |
| `dispatch_date` | `str` (`YYYY-MM-DD`) | Structured | Quantitative | `Internal` | Keep in ISO-8601 date format for chronological ordering. |
| `region` | `str` | Structured | Qualitative | `Internal` | Normalise whitespace and casing with `.strip().title()` before grouping. |
| `channel` | `str` | Structured | Qualitative | `Internal` | Categorical sales channel (`B2B Portal`, `Direct Account`, `NHS Clinic`, `Phone Order`). |
| `customer_email` | `str` | Structured | Qualitative | `Confidential` | **UK GDPR / `FSS1.5` rule:** Exclude on load; omit from all printed summaries, JSON exports, Git commits, and AI prompts. |
| `items_count` | `int` | Structured | Quantitative | `Internal` | Parse with `int()` inside `try/except (ValueError, TypeError)`. |
| `order_amount_gbp` | `float` | Structured | Quantitative | `Internal` | Parse with `float()` inside `try/except (ValueError, TypeError)`. Preserve `0.00`; route `< 0` to `flagged_credits`. |
| `delivery_note` | `str` | Unstructured | Qualitative | `Internal` | Free-text operational note; inspect qualitatively for `"warranty"` or `"late"`/`"delay"` themes. |

*(Note: all email addresses in the training datasets use the synthetic `@example.test` domain and contain zero real customer data.)*

---

## Six deliberate data quality quirks in the export

Both `sv_dispatch_demo.csv` (15 rows) and `sv_orders_w1.csv` (60 rows) reproduce the exact operational quirks Priya encounters on Monday mornings:

1. **Confidential customer identifiers (`K6`, `FSS1.5`):** Every row includes `customer_email`. Your pipeline must exclude this column immediately on load so downstream dictionaries and JSON outputs carry zero personal identifiers.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1001,...,client.1001@example.test,...` -> Keeps email visible in the workbook or copies it into outputs -> Drops `customer_email` immediately on read so zero PII enters `valid_orders` or JSON exports.
2. **Non-numeric strings (`ValueError`):** Warehouse and finance holds leave text such as `"N/A"`, `"pending"`, or `"TBD"` in `order_amount_gbp` (and `"two"` in `items_count` inside `sv_orders_w1.csv`). Targeted `try/except` must capture and count these rows without crashing the loop.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1020,2026-11-10,South,B2B Portal,...,2,pending,...` -> `=VALUE!` error in Excel or uncaught `ValueError` crash in `float("pending")` -> `parse_amount()` catches `ValueError` and returns `None`, routing `SV-1020` cleanly into `malformed_rows`.
3. **Ragged rows missing trailing fields (`TypeError`):** Export glitches occasionally truncate trailing commas, causing `csv.DictReader` to yield `None` for `order_amount_gbp`. Because `float(None)` raises `TypeError`, your exception tuple must catch `(ValueError, TypeError, KeyError)`.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1017,2026-11-10,east ,B2B Portal,client.1017@example.test,3` (missing amount & note) -> Shifts columns or crashes with `TypeError: float() argument must be a string or a real number, not 'NoneType'` -> `parse_amount(None)` catches `TypeError`/`AttributeError`, returns `None`, and logs `SV-1017` in `malformed_rows`.
4. **Negative credit adjustments (`if/elif/else` routing):** Finance issues credit notes as negative amounts (such as `-15.00` in the demo file and four credit notes in `sv_orders_w1.csv`). Route negative values into `flagged_credits` rather than including them in valid sales revenue.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1010,2026-11-09,South,...,1,-12.50,Credit note...` -> Naive `SUM` subtracts `-12.50` from gross dispatch sales -> `elif amount < 0:` routes `SV-1010` to `flagged_credits` for separate audit.
5. **Legitimate `£0.00` warranty replacements (boundary rule):** Approved warranty replacements dispatch with `order_amount_gbp` equal to `0.00` and `"Warranty replacement - zero charge"` in `delivery_note`. These rows are valid dispatches and **must** stay in `valid_orders` and `safe_mean()` denominators—never filter with `if amount:` truthiness.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1006,2026-11-09,south ,NHS Clinic,...,1,0.00,Warranty replacement - zero charge` -> Naive AI helper `if row.get("order_amount_gbp"):` treats `0.0` as `False` and drops it, inflating South mean to `£117.67` -> `amount >= 0` keeps `SV-1006` in `valid_orders`, preserving the true South mean of `£96.27`.
6. **Inconsistent region casing/whitespace and unstructured notes (`K6`):** Region labels arrive as `" north "`, `"NORTH"`, `"south "`, or `" WEST "`, requiring `.strip().title()` before regional aggregation, while `delivery_note` illustrates unstructured qualitative operational context.
   - *Raw CSV row -> Excel/naive Python -> Your pipeline:* `SV-1014,2026-11-10, WEST ,Direct Account,...` -> Excel/naive `== "West"` misses `" WEST "` and splits regions into duplicate groups -> `.strip().title()` normalises `" WEST "` to `"West"` before grouping.

---

## Acceptance criteria for Workshop 1

To sign off Priya's Workshop 1 pipeline for David Brooks, your team's completed `workshop-1-guided.ipynb` must satisfy all seven checks:

1. **Environment and Git hygiene (`LO1`):** Confirm Python 3.11+ inside the isolated environment, load files via relative `pathlib.Path` paths, and keep raw/output CSVs excluded via `.gitignore`.
2. **Governance gate (`LO5`):** Document the `K6` classification and confirm `customer_email` is dropped on load and excluded from all outputs and AI prompts.
3. **Defensive parsing (`LO2`):** Parse every row with `with open(..., encoding="utf-8", newline="")` and `csv.DictReader`, catching `(ValueError, TypeError, KeyError)` cleanly.
4. **Accurate routing and regional KPIs (`LO2`):** Separate `valid_orders`, `flagged_credits`, and `malformed_rows`, normalise region names, compute total valid revenue (`£`), order counts, min, max, and `safe_mean()` without dropping `0.00` rows or raising `ZeroDivisionError`.
5. **Automated verification (`LO2`, `LO5`):** Pass all `assert` checks proving row conservation (`len(valid_orders) + len(flagged_credits) + len(malformed_rows) == total_rows`), zero PII leakage, and exact boundary behaviour.
6. **AI verification and bug fix (`K12`, `S8`):** Inspect and test the supplied AI-generated helper `ai_calculate_regional_mean()`, expose its silent truthiness and division-by-zero defects with `assert` tests, implement `verified_regional_mean()`, and document the rule, evidence, and business impact.
7. **Reproducible run and stakeholder brief (`LO1`, `LO5`):** Export an anonymised `Internal`-tier summary JSON inside a temporary directory, write a plain-English 100–150 word Monday brief for David Brooks, and confirm the full notebook passes **Restart & Run All** cleanly from top to bottom.

---

## Bridge to Workshop 2

Once this Monday CSV audit pipeline is reliable, Severn Valley Supply Co. faces a larger integration step: suppliers begin sending nested JSON stock feeds alongside an internal SQLite staging database (`case-file-2.md`). In **Workshop 2**, you will refactor Priya's code into modular `def` and `lambda` helpers, walk nested JSON trees, compare Python aggregations directly against SQLite (`sqlite3`) queries, construct schema-only prompt templates (`K12`), and execute a full four-step AI verification audit (`LO2`, `LO3`, `LO4`).

---

## Breakout step-by-step checklist (Tasks 5–11)

Use this checklist inside `workshop-1-guided.ipynb` during your 45-minute breakout. **Driver** types slowly while **Navigator** reads each step aloud; **swap roles after `Task 8`**.

| Task | Plain-English goal | How to know this step worked |
| --- | --- | --- |
| **Task 5** *(Min 0–5)* | Write the `K6` classification and UK GDPR `customer_email` exclusion rule in the Markdown cell. | All 3 bullets completed before running Task 6 code. |
| **Task 6** *(Min 5–13)* | Build `parse_int`, `parse_amount`, and `load_and_route_orders` to clean and route all 60 rows. | Prints `Total: 60 \| Valid: 50 \| Credits: 4 \| Malformed: 6` and Task 6 `assert` cell passes. |
| **Task 7** *(Min 13–20)* | Build `summarise_region` and loop over `["North", "South", "East", "West"]`. | Task 7 `assert` cell passes (`South` `warranty_zero_count == 2`, `mean_gbp == 96.27`, total `5718.50`). |
| **Task 8** *(Min 20–27)* | Complete the full pipeline `assert` cell (row conservation, valid `>= 0`, credits `< 0`, `"Midlands"` safety). | Zero `AssertionError`s; every check passes quietly. |
| **Task 9** *(Min 27–35)* | Expose `ai_calculate_regional_mean()`'s 3 bugs, write `verified_regional_mean()`, and document findings. | `verified_regional_mean` passes `0.00`, `" south "`, `None`, and `"Midlands"` `assert`s. |
| **Task 10** *(Min 35–45)* | Export anonymised JSON inside `tempfile.TemporaryDirectory()`, write David Brooks' 100–150 word brief, and run **Restart & Run All**. | Notebook runs top-to-bottom cleanly with zero PII in the JSON output; 3-minute readout ready. |
| **Task 11** *(Optional Stretch)* | Only if `Tasks 5–10` are verified: wrap the audit in `audit_dispatch_file(csv_path)` with `delivery_note` theme counts. | `w1_audit["valid_orders"] == 50` and `demo_audit["valid_orders"] == 12` pass. |

### Beginner starter scaffolds for `Task 6` and `Task 7` (`workshop-1-guided.ipynb`)

If you are unsure how to start `Task 6` or `Task 7`, follow these step-by-step pseudocode patterns rather than staring at a blank cell:

```text
# Task 6 starter pattern — parse_int & parse_amount
def parse_int(raw_value):
    try:
        return int(raw_value.strip())      # .strip() trims spaces; raises AttributeError if None
    except (ValueError, TypeError, AttributeError):
        return None                        # Catches "two", empty/None, or non-string safely

def parse_amount(raw_value):
    try:
        return float(raw_value.strip())
    except (ValueError, TypeError, AttributeError):
        return None

# Task 6 starter pattern — load_and_route_orders(csv_path)
1. Open csv_path with: with open(csv_path, mode="r", encoding="utf-8", newline="") as handle:
2. Loop: for row in csv.DictReader(handle):
     a. total_rows += 1
     b. items = parse_int(row.get("items_count"))
     c. amount = parse_amount(row.get("order_amount_gbp"))
     d. clean_region = (row.get("region") or "").strip().title()
     e. Build cleaned_row WITHOUT "customer_email" (keep dispatch_id, dispatch_date, region, channel, items_count, order_amount_gbp, delivery_note)
     f. Route with if / elif / else:
        - if items is None or items <= 0 or amount is None: append to malformed_rows
        - elif amount < 0: append to flagged_credits
        - else: append to valid_orders   # Keeps 0.00 warranties safely!
3. Return valid_orders, flagged_credits, malformed_rows, total_rows
```

```text
# Task 7 starter pattern — summarise_region(records, target_region)
1. Collect amounts using a plain for loop:
   amounts = []
   for row in records:
       if row["region"] == target_region:
           amounts.append(row["order_amount_gbp"])
2. Guard empty region before dividing (prevents ZeroDivisionError):
   if len(amounts) == 0:
       return {"region": target_region, "order_count": 0, "warranty_zero_count": 0,
               "total_gbp": 0.0, "min_gbp": 0.0, "max_gbp": 0.0, "mean_gbp": 0.0}
3. Otherwise count how many items in amounts equal 0.0 (warranty_zero_count),
   then return rounded sum(amounts), min(amounts), max(amounts), and sum(amounts) / len(amounts).
```
