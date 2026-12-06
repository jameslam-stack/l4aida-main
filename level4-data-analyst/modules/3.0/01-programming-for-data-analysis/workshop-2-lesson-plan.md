# M01: Programming for Data Analysis — Workshop 2 lesson plan

## Session overview

| Field | Details |
| --- | --- |
| Module | `M01` — Programming for Data Analysis |
| Session | Workshop 2 |
| Duration | 3 hours (180 minutes) |
| DEAR stage | Apply (following Define in `module-overview.md` and Explain / E-learn in `handbook-source.md` `1.01`–`1.06`) |
| Prerequisites | Workshop 1, Practice Activity 1, and Handbook sections `1.01`–`1.06` |
| **Mapped learning outcomes** | `LO2`, `LO3`, `LO4` (reinforcing `K6` schema classification from `LO5` and Git habits from `LO1`) |
| Mapped KSBs | `K6`, `K11`, `K12`, `S7`, `S8`, `B3` |
| Required tools | Python 3.11+, Miniconda / conda (`l4-da`), VS Code, Jupyter Notebook, Git (local CLI) |
| Optional tools | GitHub Copilot or organisation-approved IDE LLM (schema-only), `sqlite3` (built into Python 3.11+) |

Workshop 2 is a 3-hour practical session focused on modular Python functions (`def` and `lambda`), dictionaries, nested JSON records and hierarchical trees, the early SQLite (`sqlite3`) comparison bridge, and structured human-in-the-loop verification of AI-generated code. Building directly on Workshop 1's environment setup and flat control-flow basics, learners apply `K11`, `K12`, `S7`, `S8`, and `B3` inside the programme Virtual Machine (`conda activate l4-da`) while reinforcing `K6` data classification before writing any AI prompt.

The case study running throughout (`case-file-2.md`) follows Priya Nair from her Workshop 1 dispatch audit at Severn Valley Supply Co. into a partner operations audit at Northgate Civic Services, where she receives a mixed CSV and nested JSON operational export containing legitimate `£0.00` fee-waived requests, `"pending"` and ragged rows, a 3-level department taxonomy tree (`A -> C -> D` pattern), and `Confidential` resident identifiers. Learners strip personal data before schema-only prompting, audit and repair two defective AI-generated Python scripts using the 4-step verification loop (`Inspect`, `Execute`, `Edge-test`, `Document`), reconcile Python totals against an in-memory `sqlite3` query, and commit verified code with Git.

## Required session assets

- **Slide deck:** M01 Workshop 2 facilitator deck (modular Python, probabilistic LLMs, schema-only prompting, 4-step AI audit, SQLite bridge).
- **Dataset:** Self-contained `case-file-2.md` inline setup script generating `requests_raw.csv` and `department_tree.json` locally in `~/m01-w2/data/` (kept out of Git via `.gitignore`).
- **Guided learner notebook:** `workshop-2-guided.ipynb` specification in `case-file-2.md` (scaffolded cells for PII classification, buggy AI code audit, `def`/`lambda` refactoring, tree walk, `sqlite3` check, and stakeholder note).
- **Completed learner notebook:** `workshop-2-completed.ipynb` learner reference specification with clean `Restart & Run All` outputs and `assert` verification suite.
- **Completed teacher notebook:** `workshop-2-completed.ipynb` facilitator annotated edition containing model solutions, live-demo bug traps, and breakout check-in answers.
- **Menti / live poll link:** 4 diagnostic MCQs covering Python 3.7+ dictionary insertion order, LLM next-token hallucinations, schema-only prompt rules, and the `0.0` truthiness trap.
- **Attendance sheet and LSC handover notes:** Cohort register, SEND/accessibility adjustments, and Practice Activity 1 completion notes.
- **Module overview:** `module-overview.md` (`LO1`–`LO5`, verbatim `ST0118` v1.2 KSBs, and wider curriculum map).

## Learning objectives and outcomes

| Learning Objectives | Learner Outcomes | KSB |
| --- | --- | --- |
| Refactor repetitive inline scripts into PEP 8/257 `def` functions, `lambda` sort keys, and `try/except` handlers (Apply). | Write modular, reusable Python functions using `return`, `sorted(..., key=lambda ...)`, and targeted exception handling to process messy CSV and JSON inputs (`LO2`). | `S7` |
| Model nested records and hierarchical taxonomies (`A -> C -> D`) using Python 3.7+ insertion-ordered dictionaries and classify sensitive fields before processing (Apply / Analyse). | Traverse nested dictionaries and multi-level trees accurately, distinguish `list`/`tuple`/`dict`/`numpy.array`, and strip `Confidential` PII fields under `K6` rules (`LO2`, `LO5` refresher). | `K6`, `S7` |
| Contrast deterministic Python execution with probabilistic LLM next-token prediction and evaluate governance risks (Understand / Analyse). | Explain why LLMs hallucinate APIs, introduce silent logic errors, or reflect training bias, and uphold UK GDPR and ICO rules when using AI tools (`LO3`). | `K11`, `B3` |
| Design structured 4-element schema-only prompts (`Role`, `Schema Context`, `Constraints`, `Output Format`) without exposing PII (Apply). | Construct reproducible, schema-only debugging and transformation prompts (`PL-PY-01` / `PL-SQL-01` style) that enforce edge-case handling (`LO4`). | `K12` |
| Execute the 4-step human-in-the-loop AI Verification & Audit Framework (`Inspect`, `Execute`, `Edge-test`, `Document`) and cross-check outputs with `sqlite3` (Evaluate). | Catch silent AI defects (such as `if row.get("amount"):` dropping `0.0`), prove Python and SQLite outputs agree with `assert`, and commit verified code in Git (`LO4`). | `S8`, `B3` |

## Teacher pre-session checklist

1. **LSC handover:** Meet the cohort LSC at least 24 hours before delivery to review attendance risks, SEND/accessibility requirements (font scaling, screen-reader compatibility, extra breakout time), and Practice Activity 1 blockers.
2. **VM and Conda verification:** Launch the programme Virtual Machine, run `conda activate l4-da`, and confirm `python --version` (`3.11+`), `sqlite3`, `numpy`, `pytest`, and `git --version` work cleanly.
3. **Case-file dry run:** Run the inline setup and verification solution in `case-file-2.md` top-to-bottom to confirm all `assert` checks pass (`py_total == sql_total`) and `.gitignore` blocks local `.csv`/`.json` data files.
4. **Poll and safeguarding readiness:** Verify the 4 Menti diagnostic questions load correctly and confirm `safeguarding@decoded.com` is visible on the opening and closing slides.

## Session timings (180 minutes)

| Area | Activity and facilitator notes | Timing |
| --- | --- | --- |
| Intro and outro | Take attendance within the first 20 minutes. Welcome learners back from Practice Activity 1 with an explicit **Workshop 1 -> Workshop 2 Bridge**: *"Last time you cleaned flat CSV rows with `try/except`; today we package those lines into reusable `def` recipes, look up nested folders `{...}` inside JSON, and double-check AI code with a 4-step checklist + SQLite."* Run a 3-minute diagnostic recap ("Name one exception you caught in Practice 1"), restate safeguarding escalation (`safeguarding@decoded.com`) and ground rules, share Workshop 2 outcomes (`LO2`, `LO3`, `LO4`) and KSBs (`K6, K11, K12, S7, S8, B3`), and outline the 3-hour agenda. | 15m (0h15m) |
| Explain | **Workshop 1 -> Workshop 2 mental-model bridge:**<br>- **2-step `def -> lambda` bridge (`1.03`):** Show a normal 2-line `def get_amount(r): return r["amount"]` function *first*, then show `lambda r: r["amount"]` as an optional 1-line shorthand used inside `sorted(..., key=...)`.<br>- **Step-by-step nested dict unpacking (`1.04`):** Unpack `root = dept_tree["A"]`, `support = root["C"]`, `triage = support["D"]` one box at a time *before* showing the chained shortcut `dept_tree["A"]["C"]["D"]`, clarifying Python 3.7+ insertion-ordered `dict` rules and fixing legacy `'value'=5.95` syntax.<br>- **Excel Filter + PivotTable analogy for `sqlite3` (`1.06`):** Explain `sqlite3.connect(":memory:")` as a temporary scratchpad database in whiteboard RAM, `CREATE TABLE` as column headers, and `SELECT ... GROUP BY` as an automated Excel Filter + PivotTable.<br>- **Deterministic vs probabilistic AI (`1.05`, `K11`) & 4-step verification (`K12`, `S8`):** Contrast repeatable Python rules with LLM next-token prediction ("autocomplete on steroids"), then introduce 4-element schema-only prompting and `Inspect -> Execute -> Edge-test -> Document`.<br>**Formative check:** Ask *"Why does `if row.get('amount'):` pass a 2-row test yet silently corrupt a live finance mean?"*<br>**British Values & Prevent:** Link Rule of Law (UK GDPR/ICO compliance) and Individual Liberty (never leaking citizen PII) to schema-only AI use, and Prevent critical scrutiny of plausible automated claims. | 25m (0h40m) |
| Demo | Live VM walkthrough in VS Code (`conda activate l4-da`) using **Predict -> Run -> Inspect**:<br>1. **Setup & schema-only prompt:** Confirm `.gitignore` blocks raw data before `git status`, strip `Confidential` columns, and draft a `PL-PY-01` schema-only prompt.<br>2. **Predict -> Run -> Inspect on Draft A & Draft B (`case-file-2.md`):** Display Draft A *without running it first* and ask learners to spot `'value'=5.95` (`=` instead of `:`) and `def apply_vat[net, rate]:` (`[]` instead of `()`) visually. Then inspect Draft B and **predict** what `if row.get("amount"):` does on string `"0.00"` (kept because non-empty string is truthy) vs numeric `0.0` (silently dropped because `float(0.0)` is falsy) and `None` (`REQ-205` skipped silently before `float()`).<br>3. **Step-by-step repair & SQLite cross-check:** Refactor into a PEP 257 `def` function with `try/except (ValueError, KeyError, TypeError)`, sort with `lambda`, unpack `A -> C -> D`, cross-check against in-memory `sqlite3` `SELECT ... GROUP BY` using `assert`, and run `git status` -> `git diff` -> `git add` -> `git commit` with `.gitignore` active.<br>**British Values:** Highlight transparent audit trails and democratic peer review via Git diffs. | 20m (1h00m) |
| Group discussion | **Prompt:** *"A colleague pastes 30 real customer records into a public chatbot and receives a Python script that runs with zero errors. What are the two biggest governance and technical risks, and which four checks would you enforce before using that script in a team report?"* **Expected learner points:** UK GDPR / `Confidential` PII breach (`K6`, `K11`), hallucinated or silent zero-drop logic bugs (`S8`), plus `Inspect`, `Execute`, `Edge-test` (`0.0`, `None`, `[]`), and `Document`. **Facilitator nudges:** Ask how `FSS1.9` favours local Python over LLM arithmetic, practise clear verbal reasoning (`FSE1.5`, `FSE1.6`), and reinforce Prevent critical evaluation of biased/manipulative AI outputs. | 15m (1h15m) |
| Break | 15-minute screen break. Before stepping away, ask learners to open `case-file-2.md` in VS Code and confirm `conda activate l4-da` is active in their terminal. | 15m (1h30m) |
| Case study | Introduce `case-file-2.md` (Priya Nair at Northgate Civic Services). Walk through the stakeholder pain point: monthly public-service totals disagree because an unverified AI script silently dropped `£0.00` fee-waived cases and crashed on a ragged CSV row, while an upcoming audit needs nested JSON department tree roll-ups (`A -> C -> D`) verified against SQLite without exposing resident emails or postcodes (`K6`). Clarify the 5 breakout tasks and expected `assert` outputs. | 10m (1h40m) |
| Breakout | In groups of 3–4 (`workshop-2-guided.ipynb` / `case-file-2.md` workflow; **Navigator** reads the `case-file-2.md` building blocks aloud, **Driver** types slowly, swap roles after Task 3) with **tiered timeboxing**:<br>- **Minute 0–10 (`Tasks 1–2`):** Run the 3-step setup script, verify `.gitignore` blocks raw CSV/JSON (`git status`), classify fields (`K6`), and draft the schema-only prompt (`K12`).<br>- **Minute 10–25 (`Task 3`):** Audit and fix Draft A and Draft B using the **Spot-the-Bug Guided Walkthrough** (`Inspect`, `Execute`, `Edge-test` on `0.0`, `None`, `"pending"`, empty group) and a starter `try/except (ValueError, KeyError, TypeError):` scaffold if needed.<br>- **Minute 25–38 (`Task 4`):** Walk through the **Step-by-Step Building Blocks** first, then run the modular pipeline: unpack `dept_tree` (`A -> C -> D`), sort records with `lambda`, and prove Python matches `sqlite3` (`FSM1.2`, `FSM1.25`).<br>- **Minute 38–45 (`Task 5`):** Write the 3-sentence stakeholder note (`FSE1.22`), run **Restart & Run All**, and `git commit`.<br>**Facilitator support:** Rotate every 8–10 minutes; point hesitant groups to the plain-English walkthroughs in `case-file-2.md`, and offer an optional `numpy` vectorised VAT check only to early finishers who completed `Tasks 1–5`. | 45m (2h25m) |
| Presentations | Three or four groups share their screen for 4 minutes each: (1) verified regional totals and how Python matched `sqlite3`; (2) one subtle bug caught during `Edge-test`; (3) their 3-sentence stakeholder recommendation. Peers ask constructive challenge questions (`FSE1.5`, **British Values — Democracy & Mutual Respect**), checking statistical integrity and confirming no `0.00` or malformed rows were hidden. | 20m (2h45m) |
| Menti / poll | Run the 4 live diagnostic MCQs below (checking `dict` insertion order, LLM hallucinations, schema-only prompting, and `is not None` vs truthiness) and unpack common misconceptions immediately. | 5m (2h50m) |
| Reflection | Structured cohort reflection (`B3`): ask each learner to post in chat one `assert` edge case, Git habit, or verification rule they will apply to a real workplace script or spreadsheet check this week, noting how deterministic local Python saves energy over unnecessary AI calls (`FSS1.9`). | 5m (2h55m) |
| Intro and outro — next steps | Share the workshop feedback survey link; set clear next steps for Practice Activity 2 (`challenges.md`, 3.0h), the End-of-Module Assessment (`eom-assessment.md`, 0.5h), and the Work-Based Assignment (`work-based-assignment.md`, 8.0h); remind learners to book their LSC coaching call and confirm safeguarding contact (`safeguarding@decoded.com`); preview `M02: Data Manipulation` (`pandas` DataFrames and anonymisation). | 5m (3h00m) |

## Diagnostic poll questions (Menti)

1. **(`LO2` | `S7` | Understand)** Which statement accurately describes a dictionary in Python 3.11?
   - A) Unordered with duplicate keys allowed
   - B) Insertion-ordered (since Python 3.7+) with unique keys and mutable values
   - C) Immutable once created, like a tuple
   - D) Indexed strictly by integer position `0, 1, 2`
   - **Answer:** B. Dictionaries preserve insertion order in Python 3.7+, enforce unique keys, and support fast key-based updates.
2. **(`LO3` | `K11` | Understand)** Why might an LLM invent a non-existent parameter such as `csv.DictReader(f, ignore_errors=True)`?
   - A) It compiles your local Conda environment before answering
   - B) It samples statistically plausible next tokens rather than executing Python or checking live library signatures
   - C) Python 3.11 dynamically creates unknown keyword arguments
   - D) Git merged an outdated branch into your prompt
   - **Answer:** B. Next-token prediction generates plausible-looking syntax that must be checked against real execution and official docs.
3. **(`LO4` | `K12` | Apply)** Before asking an approved IDE assistant to fix a `KeyError` on a `Confidential` export, what should you share?
   - A) The first 50 raw customer rows so it sees real names
   - B) Only the error traceback, anonymised column names/types, and synthetic dummy values
   - C) Your `.env` file and database connection string
   - D) Nothing—disable all constraints so the model guesses freely
   - **Answer:** B. Schema-only context protects `Confidential` data under UK GDPR while giving the model exact structural details.
4. **(`LO4` | `S8` | Analyse)** An AI function filters rows with `if row.get("amount"):`. Why does it pass `[{"amount": 50.0}, {"amount": None}]` yet fail a real audit?
   - A) `None` evaluates to `True` in Python
   - B) `0.0` evaluates to `False`, silently dropping valid zero-fee transactions and inflating averages
   - C) `.get()` converts floats into tuples
   - D) `if` statements cannot read dictionary values
   - **Answer:** B. Using `is not None` retains legitimate `0.0` records while excluding `None`.

## Wider curriculum and safeguarding

| Strand | Mapped codes and principles | How Workshop 2 embeds and checks it |
| --- | --- | --- |
| **Functional Skills English** | `FSE1.1`, `FSE1.5`, `FSE1.6`, `FSE1.11`, `FSE1.22` | Listening to live explanations and peer demos (`FSE1.1`); discussing AI risks and defending breakout findings with evidence (`FSE1.5`, `FSE1.6`); reading Python tracebacks and `case-file-2.md` accurately (`FSE1.11`); writing a clear 3-sentence non-technical stakeholder summary (`FSE1.22`). |
| **Functional Skills Maths** | `FSM1.1`, `FSM1.2`, `FSM1.3`, `FSM1.13`, `FSM1.25` | Handling positive, negative, and `0.00` values (`FSM1.1`); checking totals via `assert` and SQLite reconciliation (`FSM1.2`); substituting inputs into `def` and `lambda` expressions (`FSM1.3`); calculating VAT/cost adjustments (`FSM1.13`); computing group means safely with zero-denominator guards (`FSM1.25`). |
| **Sustainability** | `FSS1.3`, `FSS1.5`, `FSS1.9` | Avoiding duplicate data commits via `.gitignore` (`FSS1.3`); dropping unused PII columns early via data parsimony (`FSS1.5`); running deterministic local Python/SQLite arithmetic instead of energy-intensive LLM calls (`FSS1.9`). |
| **British Values** | Democracy, Rule of Law, Individual Liberty, Mutual Respect and Tolerance | Peer questioning and transparent evidence in Presentations (Democracy); UK GDPR/ICO and data classification adherence in Explain and Breakout (Rule of Law); PII stripping before prompting (Individual Liberty); scrutinising AI bias and writing accessible summaries (Mutual Respect). |
| **Prevent and safeguarding** | Critical evaluation of automated claims; `safeguarding@decoded.com` | Signposted in Intro, Explain, Group Discussion, and Outro: challenge plausible but misleading AI outputs critically, and escalate any safeguarding or Prevent concern immediately to `safeguarding@decoded.com`. |

---

## Beginner facilitation and rescue toolkit

### Top 4 Workshop 2 stumbling blocks (and tutor rescue scripts)

| Stumbling block | Plain-English cause | Tutor rescue script / fix |
| --- | --- | --- |
| `KeyError` on nested tree (`dept_tree["A"]["C"]["D"]`) | Skipping a level (e.g. `dept_tree["D"]`) or misspelling a string key. | *"Unpack one folder at a time: print `dept_tree.keys()` first, then `dept_tree['A'].keys()`, then `['C']`, then `['D']` so you see every key."* |
| `lambda` confusion in `sorted(..., key=lambda r: r["amount"])` | Unfamiliar compact syntax compared to `def`. | *"Read `lambda r: r['amount']` aloud as 'given one record `r`, hand back its `amount` to sort by'—it works identically to a 2-line `def get_amount(r)`."* |
| `sqlite3` table or column mismatch (`OperationalError`) | Column name in `CREATE TABLE` or `SELECT` differs from dictionary keys (`:request_id`, `:amount`). | *"Check that the `:named` placeholders in `INSERT INTO` match the exact dictionary keys inside `valid_records` letter for letter."* |
| Forgetting `.gitignore` before `git add .` | Staging `requests_raw.csv` or `department_tree.json` into Git history. | *"Always run `git status` first—if `data/` or `*.csv` shows under Untracked files, create or fix `.gitignore` before touching `git add`."* |

### Stuck-group 2-minute unblocker checklist

1. **Setup check (30s):** Confirm `~/m01-w2/data/requests_raw.csv` and `department_tree.json` exist and `git status` does **not** list them.
2. **Read-before-run check (30s):** For `Task 3`, ask the Navigator to read the **Spot-the-Bug Guided Walkthrough** in `case-file-2.md` before debugging Draft A or Draft B.
3. **Chunk `Task 4` (30s):** Have the group verify steps `1`–`2` (`apply_vat` and `parse_valid_requests` returning `4` valid and `5` skipped) before running steps `3`–`6` (`lambda`, tree walk, and `sqlite3`).
4. **Wrap-up guard (30s):** At minute 38, pause extra tinkering so every group finishes the 3-sentence stakeholder brief, **Restart & Run All**, and `git commit`.
