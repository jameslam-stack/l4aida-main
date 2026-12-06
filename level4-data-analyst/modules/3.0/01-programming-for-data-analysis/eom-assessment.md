# M01: Programming for Data Analysis — end-of-module assessment

## Purpose and assessment guidance

- **DEAR stage:** Reflect (summative module check paired with the Work-Based Assignment for EPA portfolio readiness).
- **Duration:** 30 minutes (`0.5` OTJ hours).
- **Format:** 20 scenario-based multiple-choice questions (`A`–`D`), closed-book conceptual and diagnostic reasoning (no rote-recall trivia).
- **Pass benchmark:** `70%` (`14 / 20`). Consistent with programme assessment standards, this EOM assessment checks knowledge and analytical judgement across `LO1`–`LO5`; practical skill (`S7`, `S8`) and workplace behaviour (`B3`) are evidenced alongside it through the Work-Based Assignment (`EV-M01-WBA-01` to `EV-M01-WBA-04`).

## Learner pre-assessment guide

Use these practical test-taking habits during the 30-minute closed-book assessment:

1. **Pace yourself across 30 minutes:** Aim for roughly **90 seconds per question**. If a scenario feels dense, make your best provisional pick, note the question number, and revisit it with any remaining minutes at the end.
2. **Read in order (Scenario -> Stem -> Options):** Read the **Scenario** facts first, then read the **Stem** carefully to confirm *what* is being asked, before comparing options `A`–`D`.
3. **Trace short code on paper:** Whenever a question shows Python code, write down variable values line-by-line on scrap paper using concrete sample inputs (such as `0`, `None`, or a small 2–3 item list) before choosing your answer.

## Assessment blueprint

| Outcome (from `module-overview.md`) | Target questions | Bloom's level | Mapped KSBs | Handbook refs |
| --- | ---: | --- | --- | --- |
| **LO1:** Set up a reproducible Python programming environment using Miniconda and VS Code. | 4 | Understand (1), Apply (2), Analyse (1) | `K11`, `S7`, `B3` | `1.02`, `1.05` |
| **LO2:** Apply core Python data types, structures, functions, loops, and conditionals to access and process simple data structures. | 4 | Apply (2), Analyse (2) | `K6`, `S7` | `1.03`, `1.04` |
| **LO3:** Explain foundational Generative AI and LLM concepts, capabilities, and limitations in a data analysis context. | 4 | Understand (1), Analyse (2), Evaluate (1) | `K11`, `K12`, `B3` | `1.05`, `1.06` |
| **LO4:** Apply a structured human-in-the-loop verification and audit framework to evaluate AI-generated code and identify risks or errors. | 4 | Apply (2), Analyse (1), Evaluate (1) | `K12`, `S8`, `B3` | `1.03`, `1.06` |
| **LO5:** Classify data using organisational data classification schemes and identify commonly used data tools. | 4 | Apply (2), Evaluate (2) | `K6`, `S7`, `S8` | `1.01`, `1.04`, `1.06` |
| **Total** | **20** | **Understand (2), Apply (8), Analyse (6), Evaluate (4)** | **`K6`, `K11`, `K12`, `S7`, `S8`, `B3`** | **`1.01`–`1.06`** |

---

## Answer key summary

| Question | Answer | Learning outcome | Mapped KSBs | Bloom's level | Handbook section |
| --- | :---: | --- | --- | --- | --- |
| Q1 | B | `LO1` | `S7`, `B3` | Understand | `1.02` |
| Q2 | C | `LO1` | `S7`, `B3` | Apply | `1.02` |
| Q3 | A | `LO1` | `S7` | Analyse | `1.02` |
| Q4 | D | `LO1` | `K11`, `S7`, `B3` | Apply | `1.02`, `1.05` |
| Q5 | C | `LO2` | `S7` | Analyse | `1.03` |
| Q6 | B | `LO2` | `S7` | Apply | `1.03` |
| Q7 | A | `LO2` | `K6`, `S7` | Apply | `1.04` |
| Q8 | D | `LO2` | `K6`, `S7` | Analyse | `1.04` |
| Q9 | B | `LO3` | `K11` | Understand | `1.05` |
| Q10 | D | `LO3` | `K11`, `B3` | Analyse | `1.05` |
| Q11 | A | `LO3` | `K11`, `K12` | Evaluate | `1.05` |
| Q12 | C | `LO3` | `K11`, `B3` | Analyse | `1.05`, `1.06` |
| Q13 | D | `LO4` | `K12`, `S8` | Apply | `1.06` |
| Q14 | B | `LO4` | `S8` | Analyse | `1.06` |
| Q15 | A | `LO4` | `K12`, `S8` | Apply | `1.06` |
| Q16 | C | `LO4` | `K12`, `S8`, `B3` | Evaluate | `1.06` |
| Q17 | C | `LO5` | `K6` | Apply | `1.01`, `1.04` |
| Q18 | D | `LO5` | `K6`, `S8` | Evaluate | `1.01` |
| Q19 | B | `LO5` | `S7` | Apply | `1.01`, `1.06` |
| Q20 | A | `LO5` | `K6`, `S7`, `S8` | Evaluate | `1.01`, `1.04`, `1.06` |

---

## Scenario-based assessment items

### Question 1
- **Outcome:** `LO1` | **KSBs:** `S7`, `B3` | **Bloom's:** Understand | **Section:** `1.02`
- **Scenario:** At a UK logistics firm, an analyst installs `numpy 2.1` directly into the default `(base)` Miniconda environment for a new forecasting prototype. The next morning, an existing monthly invoicing script on the same VM crashes because it depends on an older library version.
- **Stem:** Why does creating a dedicated environment such as `conda create -n l4-da python=3.11` prevent this failure?
- **Options:**
  - A) It automatically rewrites older Python scripts to support newer package syntax.
  - B) It isolates Python interpreters and package versions per project so upgrades in one environment do not overwrite dependencies in another.
  - C) It locks all files in `.gitignore` so Python packages cannot be imported across folders.
  - D) It converts Jupyter Notebooks into standalone SQLite databases that need no Python runtime.
- **Answer:** B
- **Rationale:** Option B is correct because Miniconda environments store isolated Python binaries and package trees per project, preventing dependency clashes. Option A is wrong because Conda manages dependencies rather than rewriting source code. Option C confuses Git file exclusions with environment isolation. Option D is inaccurate because notebooks still require a Python kernel. **Beginner takeaway:** Think of each Conda environment as a separate labelled toolbox per project so installing a new package for one project cannot break an older script.

### Question 2
- **Outcome:** `LO1` | **KSBs:** `S7`, `B3` | **Bloom's:** Apply | **Section:** `1.02`
- **Scenario:** You finish cleaning a Python script inside `~/claims-audit/`. The folder contains `audit_claims.py`, `claims_live.csv` (`Confidential` policyholder data), `.env` (database credentials), and `.ipynb_checkpoints/`. You want to record a Git snapshot of your script.
- **Stem:** Which sequence of actions safely tracks your code without exposing sensitive files in Git history?
- **Options:**
  - A) Run `git add .` immediately, commit all files, and delete `claims_live.csv` from your folder afterwards.
  - B) Run `git commit -a -m "Add audit"` first, then add `*.csv` to `.gitignore` later.
  - C) Add `*.csv`, `.env`, and `.ipynb_checkpoints/` to `.gitignore`, run `git status` to confirm only `audit_claims.py` and `.gitignore` appear, then run `git add` and `git commit`.
  - D) Rename `claims_live.csv` to `claims_live.json` so Git automatically skips it during `git add .`.
- **Answer:** C
- **Rationale:** Option C is correct because configuring `.gitignore` and checking `git status` before staging ensures `Confidential` data and secrets never enter Git history. Option A commits secrets permanently into Git history even if deleted later. Option B also commits tracked changes before ignoring them and misses untracked `.env`/`.csv` checks. Option D is false because Git tracks `.json` files unless ignored. **Beginner takeaway:** Always set up `.gitignore` and check `git status` *before* running `git add`, because Git remembers everything once committed.

### Question 3
- **Outcome:** `LO1` | **KSBs:** `S7` | **Bloom's:** Analyse | **Section:** `1.02`
- **Scenario:** Before a team handover, an analyst runs cells in a Jupyter Notebook out of order inside VS Code: she defines `tax_rate = 0.20` in Cell 8, scrolls up to edit Cell 2 to use `tax_rate`, runs Cell 2 (`Shift + Enter`), saves the `.ipynb`, and emails it to a colleague. When the colleague runs the notebook from top to bottom, Cell 2 fails immediately with `NameError: name 'tax_rate' is not defined`.
- **Stem:** What caused the notebook to succeed on the analyst's machine yet fail for her colleague, and which check prevents this?
- **Options:**
  - A) Jupyter cells share one Python kernel in RAM, so running Cell 8 earlier cached `tax_rate`; running **Restart & Run All** clears RAM and exposes out-of-order errors before sharing.
  - B) Jupyter saves variable values permanently inside Markdown cells unless cleared with `d d`.
  - C) VS Code hides `NameError` exceptions whenever `Shift + Enter` is used instead of `Enter`.
  - D) Python 3.11 deletes global variables automatically when a file moves between VMs.
- **Answer:** A
- **Rationale:** Option A accurately diagnoses shared Jupyter kernel state in RAM and identifies **Restart & Run All** as the mandatory reproducibility check. Option B confuses Markdown cells with kernel memory and cell deletion (`d d`). Option C is false because `Shift + Enter` executes normally and displays tracebacks. Option D misrepresents Python scoping across machines. **Beginner takeaway:** Treat kernel RAM like a shared dry-erase whiteboard—**Restart & Run All** wipes the board clean and proves every cell works in top-to-bottom order.

### Question 4
- **Outcome:** `LO1` | **KSBs:** `K11`, `S7`, `B3` | **Bloom's:** Apply | **Section:** `1.02`, `1.05`
- **Scenario:** An apprentice needs to build a repeatable weekly KPI script for an insurance operations team. A colleague suggests skipping VS Code and Miniconda altogether and simply pasting weekly totals into a public browser chatbot whenever a report is needed.
- **Stem:** Which workflow aligns with `M01` reproducibility and technical best practice?
- **Options:**
  - A) Run Python inside the public chatbot window every Friday because chatbots maintain fixed package versions.
  - B) Write the script in Python 2 inside a single Word document so non-technical staff can read it.
  - C) Turn off `.gitignore` and email raw `.csv` files alongside unexecuted code snippets.
  - D) Develop and run the `.py`/`.ipynb` pipeline locally in VS Code under a pinned Conda Python 3.11+ environment, using an approved IDE assistant only for schema-safe drafting and tracking code in Git.
- **Answer:** D
- **Rationale:** Option D ensures deterministic local execution, version-pinned dependencies, Git traceability, and safe constrained AI use (`B3`). Option A loses determinism, version control, and data governance. Option B uses defunct Python 2 (EOL 2020) in an unexecutable format. Option C leaks data and prevents reproducibility. **Beginner takeaway:** Repeatable workplace pipelines belong in a local Python 3.11+ Conda environment tracked with Git, never inside ad-hoc public chat windows.

### Question 5
- **Outcome:** `LO2` | **KSBs:** `S7` | **Bloom's:** Analyse | **Section:** `1.03`
- **Scenario:** A retail analyst writes a Python script using `csv.DictReader` to sum `"amount"` values from a UTF-8 export. Row 4 contains `"N/A"` and Row 9 is a ragged row missing its trailing comma, causing `csv.DictReader` to assign `None` to `row["amount"]`. Running `float(row["amount"])` crashes with `TypeError: float() argument must be a string or a real number, not 'NoneType'`.
- **Stem:** Which exception-handling design safely isolates both `"N/A"` and the ragged `None` row without hiding genuine programming bugs?
- **Options:**
  - A) Wrap the entire script in `except: pass` so no error ever stops execution.
  - B) Replace `float(row["amount"])` with `int(row["amount"])`.
  - C) Wrap `float(row["amount"])` in `try: ... except (ValueError, KeyError, TypeError):` and increment a `skipped_rows` counter with logging.
  - D) Catch `ZeroDivisionError` around `csv.DictReader(handle)`.
- **Answer:** C
- **Rationale:** Option C targets the exact exceptions produced by malformed strings (`ValueError`), missing headers (`KeyError`), and ragged-row `None` values (`TypeError`) while logging skipped records. Option A (`except: pass`) silently suppresses syntax-adjacent or logic errors such as `NameError`. Option B still raises `ValueError` and `TypeError` and truncates pence. Option D catches the wrong exception type. **Beginner takeaway:** Name only the exact errors you expect in `try/except (...)` so messy data rows are skipped cleanly while real coding typos still show up loudly.

### Question 6
- **Outcome:** `LO2` | **KSBs:** `S7` | **Bloom's:** Apply | **Section:** `1.03`
- **Scenario:** A colleague shares a helper function meant to flag non-exempt orders and add a `£5.00` delivery fee:

```text
def add_delivery(amount, is_exempt):
    if !is_exempt:
        print(amount + 5.0)
```

When you run `total = add_delivery(20.0, False) + 10.0`, Python rejects the function definition first, and even after fixing the boolean check, calling `+ 10.0` raises `TypeError: unsupported operand type(s) for +: 'NoneType' and 'float'`.
- **Stem:** Which two corrections make `add_delivery` valid Python 3.11 and reusable in arithmetic expressions?
- **Options:**
  - A) Replace `!is_exempt` with `| is_exempt` and keep `print(amount + 5.0)`.
  - B) Replace `!is_exempt` with `not is_exempt` and replace `print(amount + 5.0)` with `return amount + 5.0` (plus a `return amount` branch when exempt).
  - C) Replace `def` with `lambda` and use `&` instead of `and`.
  - D) Cast `print(amount + 5.0)` with `float(...)`.
- **Answer:** B
- **Rationale:** Option B fixes both defects: Python uses `not` (never standalone `!`, which raises `SyntaxError`) and `return` passes a `float` back to callers whereas `print()` returns `None`. Option A uses bitwise `|` (invalid unary) and still returns `None`. Option C misapplies bitwise `&` and `lambda`. Option D attempts `float(None)`, which raises `TypeError`. **Beginner takeaway:** `print()` only displays text on screen and hands back `None`, whereas `return` sends a real value back for later arithmetic—and Python negates conditions with `not`, never `!`.

### Question 7
- **Outcome:** `LO2` | **KSBs:** `K6`, `S7` | **Bloom's:** Apply | **Section:** `1.04`
- **Scenario:** You are building a Python script for a fleet team with three requirements:
  1. A fixed `(latitude, longitude)` depot coordinate pair that must raise an error if accidentally overwritten.
  2. A tag list `tags = ["late", "priority", "late"]` checked right after calling `tags.remove("late")`.
  3. A valid dictionary literal for an expense item.
- **Stem:** Which option correctly applies Python 3.11 collection behaviour?
- **Options:**
  - A) Store coordinates as a `tuple` `(53.80, -1.55)`, expect `tags` to be `["priority", "late"]` (`.remove()` deletes only the first match), and write `{"id": 1, "value": 5.95}`.
  - B) Store coordinates as a `list` `[53.80, -1.55]` because lists are immutable, expect `tags` to be `["priority"]`, and write `{"id": 1, "value"=5.95}`.
  - C) Store coordinates as a `dict` because dicts have no insertion order in Python 3.11, and expect `tags.remove("late")` to delete all occurrences.
  - D) Store coordinates as a `tuple` and call `coords.append(0)` to add elevation later.
- **Answer:** A
- **Rationale:** Option A accurately uses an immutable `tuple`, recognises that `list.remove()` deletes only the first match (`["priority", "late"]`), and uses valid colon `:` dictionary syntax (`"value": 5.95`). Option B confuses `list` mutability, `.remove()` scope, and uses invalid `=` syntax inside a dict literal. Option C repeats the outdated pre-3.7 "unordered dict" myth and misstates `.remove()`. Option D fails because tuples have no `.append()` method. **Beginner takeaway:** Use `(a, b)` tuples when values must stay locked, remember `.remove(x)` deletes only the *first* match, and always separate dictionary keys and values with a colon `:` rather than `=`.

### Question 8
- **Outcome:** `LO2` | **KSBs:** `K6`, `S7` | **Bloom's:** Analyse | **Section:** `1.04`
- **Scenario:** An analyst models an NHS clinic taxonomy as a nested dictionary `clinic_tree` following an `A -> C -> D` hierarchy and holds net treatment prices in a `numpy` array:

```python
import numpy as np

clinic_tree = {
    "A": {
        "B": {"lead": "T. Reed"},
        "C": {"D": {"lead": "S. Khan", "active": True}, "E": {"lead": "M. Cole"}},
    }
}
net_prices = np.array([20.0, 50.0, 100.0])
```

- **Stem:** Which expression extracts `"S. Khan"` from `clinic_tree`, and what happens when you compute `net_prices * 1.20`?
- **Options:**
  - A) `clinic_tree["A"]["B"]["D"]["lead"]`; `net_prices * 1.20` raises `TypeError` because arrays cannot multiply floats.
  - B) `clinic_tree[0][1][0]["lead"]`; `net_prices * 1.20` returns a mixed-type Python list `[24.0, "50.0", 120.0]`.
  - C) `clinic_tree["C"]["D"]["lead"]`; `net_prices * 1.20` repeats the array elements without multiplying values.
  - D) `clinic_tree["A"]["C"]["D"]["lead"]`; `net_prices * 1.20` performs fast vectorised multiplication returning homogeneous `float64` values `[24.0, 60.0, 120.0]`.
- **Answer:** D
- **Rationale:** Option D walks `A -> C -> D -> lead` accurately and reflects NumPy's homogeneous vectorised arithmetic (`[24.0, 60.0, 120.0]`). Option A follows the wrong branch (`B` has no `D`) and misstates NumPy arithmetic. Option B uses integer positional keys on dicts (raising `KeyError`) and claims heterogeneous output. Option C skips root `"A"` and confuses Python list repetition (`[1, 2] * 2`) with NumPy elementwise multiplication. **Beginner takeaway:** Unpack nested dictionaries one folder key at a time from the root (`"A"` -> `"C"` -> `"D"` -> `"lead"`), and remember NumPy multiplies every number in an array at once.

### Question 9
- **Outcome:** `LO3` | **KSBs:** `K11` | **Bloom's:** Understand | **Section:** `1.05`
- **Scenario:** During a morning sprint, an analyst asks an LLM assistant twice for code to clean missing CSV values. The first response uses valid Python standard library syntax; the second invents a non-existent keyword argument `csv.DictReader(handle, clean_na=True)`, which raises `TypeError: 'clean_na' is an invalid keyword argument` when run.
- **Stem:** What fundamental property of Large Language Models explains this behaviour?
- **Options:**
  - A) The LLM connects directly to PyPI to test code inside a hidden Conda kernel before replying.
  - B) LLMs are probabilistic next-token predictors that sample statistically plausible text rather than executing deterministic code or querying live API specifications.
  - C) Python 3.11 randomly disables keyword arguments across consecutive runs.
  - D) Git automatically rewrites library signatures after each prompt.
- **Answer:** B
- **Rationale:** Option B explains `K11` accurately: next-token prediction can produce confident, plausible-looking hallucinations (`clean_na=True`) unless checked by execution and docs. Option A is false—standard chat LLMs do not verify every token against your local Python interpreter. Options C and D invent non-existent Python/Git behaviours. **Beginner takeaway:** An LLM predicts likely next words like supercharged autocomplete—it does not run Python in its head, so always execute and check unfamiliar arguments in Conda.

### Question 10
- **Outcome:** `LO3` | **KSBs:** `K11`, `B3` | **Bloom's:** Analyse | **Section:** `1.05`
- **Scenario:** An analyst asks a Generative AI tool to suggest Python rules for prioritising loan-review audits. The AI suggests an opaque numeric threshold rule that disproportionately flags applicants from two urban postcodes without any documented business rationale or supporting historical evidence.
- **Stem:** Which two `K11` limitations are demonstrated here, and what is the analyst's responsible action?
- **Options:**
  - A) Deterministic execution and syntax safety; deploy the rule immediately because the code runs without error.
  - B) Hardware memory overflow and Git conflict; convert the rule into a tuple so bias disappears.
  - C) Hallucinated `ZeroDivisionError`; increase the threshold until all postcodes trigger equally.
  - D) Algorithmic training-data bias and lack of explainability; reject opaque unverified thresholds, inspect underlying domain drivers, and escalate governance/fairness concerns before any deployment.
- **Answer:** D
- **Rationale:** Option D identifies both `K11` concepts—skewed training bias and low explainability—and applies `B3`/Prevent critical scrutiny rather than blind trust. Option A mistakes error-free syntax for fair business logic. Option B invents an irrelevant tuple fix. Option C misdiagnoses the governance issue as a runtime division error. **Beginner takeaway:** Code that runs cleanly without syntax errors can still encode unfair or unexplainable decisions—analysts must verify *why* a rule works, not just whether it runs.

### Question 11
- **Outcome:** `LO3` | **KSBs:** `K11`, `K12` | **Bloom's:** Evaluate | **Section:** `1.05`
- **Scenario:** An HR data analyst needs quick AI help to debug a `KeyError` on line 19 of a Python script:
  - **Input file:** A `Confidential` sickness-absence CSV containing employee names, National Insurance numbers, and medical absence notes.
  - **Goal:** Resolve the `KeyError` safely without violating UK data-protection rules.
- **Stem:** Which approach complies with UK GDPR, ICO AI guidance, UK Data Service anonymisation principles, and the GOV.UK AI Playbook?
- **Options:**
  - A) Strip all personal identifiers and real rows, then send only the anonymised `KeyError` traceback plus synthetic dummy column names/types to an organisation-approved IDE assistant.
  - B) Paste the first 25 rows of the real CSV into a free public web chatbot so it sees exact date formats.
  - C) Convert the CSV into a nested JSON file so it is classed as unstructured and exempt from UK GDPR.
  - D) Ask a public chatbot to calculate total departmental sick days directly from the uploaded spreadsheet.
- **Answer:** A
- **Rationale:** Option A upholds UK GDPR data minimisation, ICO/UK Data Service anonymisation, and GOV.UK AI Playbook accountability by keeping `Confidential`/`Restricted` PII out of prompts. Option B leaks special-category health and identity data. Option C is legally false—format conversion does not remove personal data obligations. Option D uploads sensitive records and outsources deterministic arithmetic to a probabilistic model. **Beginner takeaway:** AI debugging only needs the anonymised error message and column structure (schema)—never real people's names, IDs, or health notes.

### Question 12
- **Outcome:** `LO3` | **KSBs:** `K11`, `B3` | **Bloom's:** Analyse | **Section:** `1.05`, `1.06`
- **Scenario:** A team needs to calculate VAT-adjusted totals (`net * 1.20`) and monthly averages across 5,000 utility invoices every Monday. One colleague proposes sending all 5,000 rows in batches to an LLM API to compute the totals instead of writing a Python loop or `numpy` script.
- **Stem:** Why is deterministic local Python/NumPy strongly preferable to using an LLM API for this recurring arithmetic task?
- **Options:**
  - A) Python cannot handle decimals, whereas LLMs store exact IEEE floating-point numbers.
  - B) LLM APIs automatically create `.gitignore` files for every invoice batch.
  - C) Local Python/NumPy is deterministic, reproducible, auditable with `assert`, faster, and avoids unnecessary API cost and high compute energy (`FSS1.9`), whereas LLMs are probabilistic and can miscalculate arithmetic.
  - D) Sending 5,000 rows to an LLM guarantees zero bias and zero hallucinations.
- **Answer:** C
- **Rationale:** Option C captures determinism, accuracy, auditability, cost control, and `FSS1.9` compute sustainability. Option A reverses reality—Python handles numeric precision reliably while LLMs predict text tokens. Options B and D are false claims about LLM capabilities. **Beginner takeaway:** Use a calculator-like deterministic tool (Python/NumPy) for routine maths rather than asking a word-predicting LLM to add thousands of rows.

### Question 13
- **Outcome:** `LO4` | **KSBs:** `K12`, `S8` | **Bloom's:** Apply | **Section:** `1.06`
- **Scenario:** You need an approved IDE AI assistant to draft a Python 3.11 function that parses a supplier invoice CSV (`invoice_id: str`, `net_amount: str`, `supplier_email: str`). Some valid invoices have `"0.00"` net amount, while unapproved invoices show `"pending"`.
- **Stem:** Which prompt best satisfies `K12` (context, structure, specificity) and `S8` (privacy and verification)?
- **Options:**
  - A) "Clean my supplier CSV fast; here are the top 40 real invoices including supplier emails."
  - B) "Write Python code for invoices using whatever libraries work best."
  - C) "Calculate the sum of my confidential supplier file and suppress all exceptions with `except: pass`."
  - D) "Act as a Python 3.11 analyst (`csv`, `pathlib` only). Input schema: `invoice_id: str`, `net_amount: str` (may be `'0.00'` or `'pending'`); exclude `supplier_email`. Return a PEP 257 `def` function using `try/except ValueError` that retains `0.0`, guards `ZeroDivisionError`, and includes 3 `assert` edge tests."
- **Answer:** D
- **Rationale:** Option D includes all four structured prompt elements (Role, Schema-only Context without PII, explicit Edge-case Constraints, and Output Format with `assert` tests). Option A leaks `Confidential` emails and omits edge constraints. Option B is too vague, inviting hallucinated dependencies and silent bugs. Option C violates privacy and encourages dangerous `except: pass` error hiding. **Beginner takeaway:** Good technical prompts act like a clear job brief: specify the role, column schema (with zero real PII), edge-case rules like `0.00`, and `assert` checks.

### Question 14
- **Outcome:** `LO4` | **KSBs:** `S8` | **Bloom's:** Analyse | **Section:** `1.06`
- **Scenario:** An AI assistant generates the function below to compute the average valid grant value, and it passes your initial 2-row test (`[{"amount": 100.0}, {"amount": None}]` -> `100.0`):

```python
def mean_grant(rows):
    valid = [r["amount"] for r in rows if r.get("amount")]
    return sum(valid) / len(valid)
```

When finance tests it on a batch that includes legitimate `£0.00` fee-waived grants (`[{"amount": 100.0}, {"amount": 0.0}, {"amount": None}]`), the function reports `100.0` instead of `50.0`.
- **Stem:** Which verification steps in the 4-step framework expose this silent defect, and what fix resolves it?
- **Options:**
  - A) Step 4 (Document) alone; replace `sum(valid)` with `max(valid)`.
  - B) Step 1 (Inspect) and Step 3 (Edge-test with `0.0`); change `if r.get("amount")` to `if r.get("amount") is not None` (and guard empty `valid` against `ZeroDivisionError`).
  - C) Step 2 (Execute) on positive-only rows; convert `rows` into a tuple.
  - D) Switch the Jupyter cell from Code mode to Markdown mode so `0.0` is ignored cleanly.
- **Answer:** B
- **Rationale:** Option B diagnoses Python's truthiness rule (`bool(0.0) is False`), shows that Inspect + Edge-test (`0.0`) catch what positive-only execution missed, and fixes the filter to `is not None` plus an empty-list guard. Option A returns `max` instead of mean and skips debugging. Option C uses positive-only data that masks the bug. Option D stops code from running altogether. **Beginner takeaway:** `if x:` treats `0.0` the same as `None` (falsy!), so always write `is not None` when `£0.00` is a real, valid figure.

### Question 15
- **Outcome:** `LO4` | **KSBs:** `K12`, `S8` | **Bloom's:** Apply | **Section:** `1.06`
- **Scenario:** After refactoring an AI-suggested `safe_mean_amount(rows)` function, you want automated `assert` checks (Step 3: **Edge-test**) that fail immediately if a future edit reintroduces zero-dropping, crashes on `None`, or raises `ZeroDivisionError` on empty inputs.
- **Stem:** Which `assert` test suite verifies all three boundary conditions?
- **Options:**
  - A)
    `assert safe_mean_amount([{"amount": 100.0}, {"amount": 0.0}, {"amount": None}]) == 50.0`
    `assert safe_mean_amount([]) == 0.0`
    `assert safe_mean_amount([{"amount": None}]) == 0.0`
  - B)
    `assert safe_mean_amount([{"amount": 100.0}, {"amount": 200.0}]) == 150.0`
  - C)
    `print(safe_mean_amount([{"amount": 100.0}]))`
  - D)
    `assert type(safe_mean_amount) is dict`
- **Answer:** A
- **Rationale:** Option A explicitly asserts the expected result across `0.0` retention (`50.0`), an empty list (`0.0`), and all-`None` rows (`0.0`). Option B tests only positive numbers and misses all three edge cases. Option C prints visually without failing on regressions. Option D tests the function object type erroneously (`type(...)` is `function`, not `dict`). **Beginner takeaway:** A real `assert` test suite deliberately tries awkward inputs (`0.0`, `[]`, all `None`) so future edits fail loudly instead of giving silent wrong averages.

### Question 16
- **Outcome:** `LO4` | **KSBs:** `K12`, `S8`, `B3` | **Bloom's:** Evaluate | **Section:** `1.06`
- **Scenario:** You ask an approved AI assistant for both a Python summary and an equivalent `sqlite3` query (`PL-SQL-01`) to count active claims (`amount >= 0`). When you run both in your Conda environment, SQL returns `42` rows (`£1,200.00`), while Python returns `38` rows (`£1,200.00`). Inspection shows the AI wrote `if r["amount"] > 0` in Python instead of `>= 0`, excluding 4 legitimate `£0.00` rows.
- **Stem:** Which final sequence of actions completes the 4-step verification and `B3` quality cycle?
- **Options:**
  - A) Keep the Python code because `£1,200.00` totals match and nobody notices row counts.
  - B) Delete the SQLite check so the discrepancy no longer appears in your notebook.
  - C) Fix Python to `>= 0`, re-run `assert py_count == sql_count == 42 and py_total == sql_total`, log the `>= 0` constraint in your Prompt Library template, and commit via Git.
  - D) Ask the AI to overwrite the SQLite table so SQL also drops `0.0` rows.
- **Answer:** C
- **Rationale:** Option C resolves the boundary inconsistency (`>` vs `>=`), proves Python and SQLite agree on both count and total via `assert`, updates Prompt Library constraints (`K12`, `B3`), and versions the verified fix (`S8`). Options A, B, and D hide defects or corrupt valid data. **Beginner takeaway:** When Python and SQL disagree on row counts—even if money totals match—fix the boundary rule (`>= 0`), verify both counts and totals with `assert`, and update your prompt template.

### Question 17
- **Outcome:** `LO5` | **KSBs:** `K6` | **Bloom's:** Apply | **Section:** `1.01`, `1.04`
- **Scenario:** A customer-experience team hands you a weekly export containing three artefacts:
  1. A fixed-column CSV with `ticket_id`, `wait_minutes` (integer), and `refund_gbp` (float).
  2. A folder of unstructured `.txt` customer complaint emails.
  3. A column `channel` storing `"Web"`, `"Phone"`, or `"Branch"`.
- **Stem:** How should you classify these elements under `K6` (*structured vs unstructured, qualitative vs quantitative*)?
- **Options:**
  - A) `wait_minutes` is unstructured quantitative; complaint emails are structured qualitative; `channel` is unstructured quantitative.
  - B) Everything stored in a CSV is quantitative, and everything stored outside a CSV is qualitative.
  - C) The CSV table is structured (`wait_minutes` and `refund_gbp` are quantitative; `ticket_id` and `channel` are qualitative), whereas the free-text complaint emails are unstructured qualitative data.
  - D) Complaint emails are structured quantitative data once saved as `.txt` files.
- **Answer:** C
- **Rationale:** Option C accurately separates format structure (tabular CSV = structured; free-text emails = unstructured) from measurement nature (numeric measures = quantitative; categories/IDs/text = qualitative). Options A, B, and D conflate file format with data type. **Beginner takeaway:** `K6` asks two separate questions—*Shape* (fixed rows/columns = structured, free text = unstructured) and *Content* (numbers you calculate with = quantitative, labels/IDs/text = qualitative).

### Question 18
- **Outcome:** `LO5` | **KSBs:** `K6`, `S8` | **Bloom's:** Evaluate | **Section:** `1.01`
- **Scenario:** Before building a Python pipeline for an internal dashboard, you inspect a logistics export:
  - **Available columns (6):** `order_id`, `region`, `dispatch_delay_mins`, `customer_name`, `home_address`, and `notes`.
  - **Analytical need:** Calculate regional delay averages only.
  - **Tool plan:** Ask an approved IDE AI assistant for helper syntax.
- **Stem:** Applying organisational data classification tiers and data parsimony (`FSS1.5`), which action is most defensible?
- **Options:**
  - A) Classify the file as `Public`, load all six columns into memory, and include sample `home_address` lines in your AI prompt.
  - B) Keep `customer_name` and `home_address` in Git history so teammates can verify every delay manually.
  - C) Classify `dispatch_delay_mins` as `Restricted` health data and delete all numeric columns.
  - D) Classify `customer_name` and `home_address` as `Confidential`, drop unused PII columns early (keeping only `order_id`, `region`, and `dispatch_delay_mins`), exclude raw `.csv` files via `.gitignore`, and share only synthetic column types in your AI prompt.
- **Answer:** D
- **Rationale:** Option D enforces accurate security tiering, data parsimony (`FSS1.5`), Git hygiene, and schema-only prompting (`S8`). Options A and B risk severe UK GDPR breaches. Option C misclassifies operational delay integers as special-category data and destroys the required metric. **Beginner takeaway:** Data parsimony means dropping personal columns you do not need (`customer_name`, `home_address`) right at the door, ignoring raw CSVs in `.gitignore`, and prompting with synthetic schemas only.

### Question 19
- **Outcome:** `LO5` | **KSBs:** `S7` | **Bloom's:** Apply | **Section:** `1.01`, `1.06`
- **Scenario:** Every Monday morning, an analyst receives `320,000` nested JSON service-desk events containing irregular missing keys and must produce a clean regional summary feeding an interactive leadership dashboard alongside existing relational SQL tables.
- **Stem:** Across the Access–Process–Store–Output cycle, which tool combination best fits this workflow?
- **Options:**
  - A) Open the `320,000`-record nested JSON directly in Excel and copy cells manually into PowerPoint slides.
  - B) Use a Python script (`json`, `pathlib`, `try/except`, `def`) to parse, validate, and flatten the JSON into clean tabular outputs stored in SQL/SQLite for relational joins, then visualise KPIs in Power BI or Tableau.
  - C) Paste the nested JSON into a chat prompt each Monday and ask the LLM to draw a dashboard screenshot.
  - D) Store the raw JSON inside a Python multiline string inside a notebook without parsing it.
- **Answer:** B
- **Rationale:** Option B matches each tool to its workplace strength across Access–Process–Store–Output (`1.01`): Python for nested JSON automation and validation, SQL for relational storage/joins, and Power BI/Tableau for interactive dashboards. Option A breaks under nested JSON and scale. Option C violates privacy, determinism, and sustainability. Option D performs no processing. **Beginner takeaway:** Good analysts pair tools rather than forcing one tool to do everything—Python cleans messy nested JSON, SQL stores/joins clean tables, and Power BI visualises the KPIs.

### Question 20
- **Outcome:** `LO5` | **KSBs:** `K6`, `S7`, `S8` | **Bloom's:** Evaluate | **Section:** `1.01`, `1.04`, `1.06`
- **Scenario:** A teammate proposes exporting an `800,000`-row `Confidential` banking complaints CSV into JSON format and makes two claims:
  1. *"JSON is completely unstructured, so UK GDPR classification rules no longer apply."*
  2. *"We can load all 800,000 records straight into a single Excel sheet for automated daily cleaning."*
- **Stem:** Which evaluation accurately identifies the two flaws in your teammate's proposal?
- **Options:**
  - A) Both claims fail: JSON is **semi-structured** (not exempt from `Confidential` UK GDPR protection), and `800,000` nested records exceed practical manual Excel reliability—requiring reproducible Python/SQL processing instead.
  - B) Only the Excel claim fails; converting CSV to JSON removes all UK GDPR obligations automatically.
  - C) Only the JSON claim fails; Excel is designed specifically for automated, unit-tested 800,000-row nested JSON pipelines.
  - D) Both claims are valid provided the JSON file is committed to a public Git repository.
- **Answer:** A
- **Rationale:** Option A spots both errors accurately: semi-structured JSON preserves named keys and personal data (`Confidential` tier still applies under `K6`/`S8`), and high-volume recurring pipelines belong in Python/SQL rather than manual Excel (`S7`). Options B, C, and D accept one or both flawed assumptions. **Beginner takeaway:** Changing a file from CSV to JSON never removes UK GDPR protection—JSON is semi-structured—and large recurring nested pipelines belong in reproducible Python/SQL rather than manual spreadsheets.
