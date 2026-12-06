# M01: Programming for Data Analysis — work-based assignment

## Purpose, adult-learning framing, and pacing (8.0 OTJ hours)

- **Context:** Having completed e-learning sections `1.01`–`1.06`, Workshops 1 and 2, and Practice Activities 1 and 2, you now apply `M01` (`Programming for Data Analysis`, `ST0118` v1.2) inside your live workplace—or using the self-contained fallback dataset below inside your Virtual Machine.
- **Objective:** Deliver a reproducible, data-classified, human-verified analytical artefact alongside an AI Verification Log, a plain-English Stakeholder Summary, and a quantified Work Impact Log for your End-Point Assessment (EPA) portfolio (`EV-M01-WBA-01` to `EV-M01-WBA-04`).
- **Audience:** Primary — your line manager or operational stakeholder (reading your 300–500 word summary and acting on your recommendation); Secondary — your Learning Success Coach (LSC) and EPA assessor (reviewing rubric evidence, Git hygiene, and measurable workplace impact).

### Recommended 8.0-hour pacing plan

| Stage | Activity | Planned time |
| --- | --- | ---: |
| 1. Frame & classify | Select Brief 1, 2, or 3; classify dataset (`K6`); configure `conda activate l4-da` and `.gitignore` (`LO1`, `LO5`) | 1.0 hour |
| 2. Build & version-control | Implement your Python / SQL / BI workflow and commit incremental snapshots via Git (`LO1`, `LO2`, `S7`) | 3.5 hours |
| 3. Verify & edge-test | Run 4-step AI verification (`Inspect`, `Execute`, `Edge-test`, `Document`) and `assert` checks (`LO3`, `LO4`, `S8`) | 1.5 hours |
| 4. Communicate & log impact | Draft the 300–500 word Stakeholder Summary (`FSE`) and complete the Work Impact Log (`FSM`, `FSS`, `B3`) | 1.5 hours |
| 5. Pre-submission audit | Run `Restart & Run All`, check `git status`, verify zero PII exposure, and package deliverables (`EV-M01-WBA-01`–`04`) | 0.5 hours |

**Plain-English checklist per stage (what concrete proof to save as you go):**
- **Stage 1 proof:** One short classification table (`K6` + `Public`–`Restricted`), a working `conda activate l4-da` terminal check, and a saved `.gitignore` file.
- **Stage 2 proof:** Your adapted `.py` or `.ipynb` script plus `>= 3` incremental `git commit` snapshots (with `git status` confirming zero raw CSV/JSON data is tracked).
- **Stage 3 proof:** Passing `assert` test outputs (covering `0.0`, `None`, empty input, and bad strings) plus a completed row for every audited prompt/script in `EV-M01-WBA-02`.
- **Stage 4 proof:** A plain-English 300–500 word Stakeholder Summary (`EV-M01-WBA-03`) and every blank `<...>` row filled in inside the Work Impact Log (`EV-M01-WBA-04`).
- **Stage 5 proof:** Clean **Restart & Run All** output from cell 1 to the final cell, exported `git log --oneline`, and a final scan confirming zero customer emails or personal identifiers appear in any file.

## Beginner quick-start: choosing your brief without blank-page panic

If this is your first coding project, **do not start from a blank file**. You are expected to **adapt** the verified building blocks you already practised in Workshop 1 (`case-file-1.md`: `csv.DictReader`, `try/except`, `0.00` retention) and Workshop 2 (`case-file-2.md`: `def`, `lambda`, nested JSON lookup, `sqlite3` cross-check, and 4-step AI audit) rather than inventing syntax from memory.

**Which brief should you pick?**
- **Pick Brief 2 (*Data Classification and Environment Setup Audit*)** if you want a structured file-inspection script extending Workshop 1 (`case-file-1.md`)—great if you enjoy step-by-step CSV/JSON profiling and data-governance checklists.
- **Pick Brief 3 (*AI Output Verification Checklist and Code Audit*)** if you prefer inspecting, testing, and fixing AI-written Python/SQL code step-by-step like Workshop 2 (`case-file-2.md`)—great if you learn fastest by spotting bugs and writing `assert` checks.
- **Pick Brief 1 (*Departmental Prompt Library v1*)** if colleagues on your team already use AI assistants and you want to standardise safe, schema-only templates (extending `PL-PY-01` and `PL-SQL-01` from `1.06`) backed by runnable `assert` tests.

### Mandatory governance, UK GDPR, and safeguarding gate

Before collecting data or opening any AI assistant:
1. **Classify data first (`K6`):** Label every source as `Public`, `Internal`, `Confidential`, or `Restricted`.
2. **Protect PII (`Rule of Law` & `Individual Liberty`):** **Never** paste `Confidential` or `Restricted` records (names, emails, postcodes, NI numbers, health notes) into public or unapproved AI chatbots. Strip or anonymise identifiers and share schema metadata only.
3. **Lock down Git (`.gitignore`):** Exclude raw `.csv`/`.json` files, `.env` secrets, and `.ipynb_checkpoints/` before your first `git add`.
4. **Safeguarding and Prevent:** If any workplace or AI-generated content raises a wellbeing, safety, or Prevent concern, escalate immediately to **`safeguarding@decoded.com`**.

---

## Workplace project briefs (choose and adapt one)

### Brief 1: Departmental Prompt Library v1

- **Mapped LOs & KSBs:** `LO1`, `LO3`, `LO4` | `K11`, `K12`, `S7`, `S8`, `B3`
- **Workplace scenario & trigger:** Analysts in your team regularly ask AI copilots ad-hoc coding questions, receiving fragile scripts that fail on `0` values, ragged CSVs, or wrong library versions. Your team needs a version-controlled, reusable Prompt Library standardising safe schema-only AI use.
- **Core tasks:**
  1. Build and version-control in Git (`>= 3` commits, `.gitignore` active) a reusable Markdown/JSON library of **4–5 schema-only prompt templates** (extending `PL-PY-01` and `PL-SQL-01` from `1.06`) covering data ingestion/parsing, traceback debugging, edge-case `assert` test generation, and Python-to-SQL (`sqlite3`) translation.
  2. Enforce the 4-element `K12` structure in every template (*Role & goal*, *Schema-only context*, *Constraints & edge cases*, *Output format*).
  3. Test each prompt against real or fallback tasks in `conda activate l4-da`, proving improvements with before/after outputs and passing `assert` tests.
- **Tool-agnostic pathways:** Python `3.11+` (`csv`, `json`, `sqlite3`, `pytest`/`assert`) is the default; you may also include a Power Query / SQL template alongside Python provided every template enforces schema-only privacy and testable edge-case checks.
- **Minimum verification & Git evidence:** Passing `assert` test script, `git log --oneline` showing iterative refinements, and documented before/after defect catches.

### Brief 2: Data Classification and Environment Setup Audit

- **Mapped LOs & KSBs:** `LO1`, `LO2`, `LO5` | `K6`, `S7`, `S8`, `B3`
- **Workplace scenario & trigger:** Before onboarding new operational feeds into `M02` analytics pipelines, your manager needs an automated pre-flight utility that profiles incoming files, prevents accidental PII exposure, and recommends the right analytical tool (`Python`, `SQL`, `Excel`, or `Power BI`).
- **Core tasks:**
  1. Inside an isolated Miniconda environment and Git repository, write a PEP 8/257 Python utility (`pathlib`, `csv`, `json`, `def`, `try/except`) that inspects at least **two** sources (e.g., a tabular CSV and a nested JSON hierarchy).
  2. Classify fields across `structured` vs `unstructured`/`semi-structured` and `qualitative` vs `quantitative` (`K6`), flag potential PII/free-text columns, assign security tiers (`Public`–`Restricted`), and apply data parsimony (`FSS1.5`) by listing columns safe to drop early.
  3. Output a clean JSON/CSV audit report and document a justified tool recommendation across the Access–Process–Store–Output cycle (`S7`).
- **Tool-agnostic pathways:** Implement the inspection logic in Python; optionally compare findings against an Excel Power Query schema preview or an SQL `PRAGMA table_info` / `sqlite3` schema check.
- **Minimum verification & Git evidence:** Clean `Restart & Run All` run on valid and malformed inputs (`try/except`), passing `assert` checks on classification counts, and `.gitignore`-verified `git log`.

### Brief 3: AI Output Verification Checklist and Code Audit

- **Mapped LOs & KSBs:** `LO1`, `LO2`, `LO3`, `LO4` | `K11`, `K12`, `S7`, `S8`, `B3`
- **Workplace scenario & trigger:** Colleagues are increasingly pasting AI-generated scripts into shared folders without boundary testing. You are asked to audit three AI-assisted analytical scripts or queries and establish a repeatable Human-in-the-Loop verification checklist.
- **Core tasks:**
  1. Select **3 AI-generated scripts or queries** (from workplace tasks or generated via schema-only prompts for Python aggregation and `sqlite3` comparison).
  2. Audit every script through the 4-step framework (**1. Inspect**, **2. Execute**, **3. Edge-test**, **4. Document**), probing `0` / `0.0` truthiness traps, `None` / ragged CSV rows, empty lists `[]`, `ZeroDivisionError`, `KeyError`, and `TypeError`/`ValueError`.
  3. Deliver corrected PEP 8/257 scripts with passing `assert` suites, a root-cause defect log, and a reflection on probabilistic LLM failure modes (`K11`).
- **Tool-agnostic pathways:** Python is required for at least two audited scripts; the third item may be an AI-generated SQL query (verified in `sqlite3`) or an AI-generated Excel formula audited against Python outputs.
- **Minimum verification & Git evidence:** Before/after code diffs (`git diff`), passing `assert` suite across edge cases, and completed 4-step verification log (`EV-M01-WBA-02`).

---

## Fallback dataset option (self-contained — zero changes to `datasets/`)

If workplace data access is restricted by UK GDPR or timing, use the fictional **Northbridge Health & Wellbeing Services — Monthly Service Operations & Incident Feed** (`Internal` tier once anonymised).

### Local VM setup script (run once in `~/m01-wba/`)

**What this setup script creates (in 3 plain steps):**
1. Creates a private `~/m01-wba/` project folder and writes `.gitignore` **first** so raw `.csv` and `.json` files stay out of Git history automatically.
2. Writes `~/m01-wba/fallback_data/service_orders_raw.csv` (12 Northbridge Health rows containing realistic traps like `0.00`, `"pending"`, `"N/A"`, `-15.00`, a ragged row, and a duplicate ID).
3. Writes `~/m01-wba/fallback_data/clinic_hierarchy.json` (a nested clinic structure) and prints `WBA fallback files created at: ...`—confirm it worked by seeing that message and checking `git status` after `git init` shows `.gitignore` without listing `fallback_data/`.

Run this script inside `conda activate l4-da` to create `~/m01-wba/fallback_data/service_orders_raw.csv` (12 rows with intentional defects) and `~/m01-wba/fallback_data/clinic_hierarchy.json`, while adding `fallback_data/` to `.gitignore`:

```python
import json
from pathlib import Path

wba_dir = Path.home() / "m01-wba"
fb_dir = wba_dir / "fallback_data"
fb_dir.mkdir(parents=True, exist_ok=True)

(wba_dir / ".gitignore").write_text(
    "fallback_data/\n*.csv\n*.json\n.env\n.ipynb_checkpoints/\n",
    encoding="utf-8",
)

csv_rows = """record_id,clinic_region,service_category,wait_mins,net_cost_gbp,patient_ref,feedback_note
ORD-101,North,Physio,18,65.00,PT-9001,Prompt intake and clear guidance
ORD-102,North,Triage,10,0.00,PT-9002,Fee-waived community assessment
ORD-103,North,Physio,N/A,45.00,PT-9003,Wait time missing from desk log
ORD-104,Midlands,Counselling,25,80.00,PT-9004,Helpful follow-up appointment
ORD-105,Midlands,Triage,12,pending,PT-9005,Invoice awaiting supplier confirmation
ORD-106,South,Physio,30,110.00,PT-9006,Session ran smoothly
ORD-107,South,Counselling,15
ORD-108,South,Triage,8,-15.00,PT-9008,Erroneous negative test entry
ORD-104,Midlands,Counselling,25,80.00,PT-9004,Duplicate export line
ORD-110,North,Counselling,22,95.00,PT-9010,Evening slot well received
ORD-111,South,Physio,0,50.00,PT-9011,Walk-in seen immediately
ORD-112,Wales,Triage,bad_text,pending,PT-9012,No valid numeric cost for Wales
"""
(fb_dir / "service_orders_raw.csv").write_text(csv_rows, encoding="utf-8")

clinic_hierarchy = {
    "Northbridge": {
        "North": {
            "Leeds Clinic": {"staff_count": 14, "budget_gbp": 48000.0, "priority_tier": ["Tier 1", "Walk-in"]},
            "York Clinic": {"staff_count": 9, "budget_gbp": 31500.0, "priority_tier": ["Tier 2"]},
        },
        "Midlands": {
            "Derby Hub": {"staff_count": 11, "budget_gbp": 39000.0, "priority_tier": ["Tier 1"]},
        },
        "South": {
            "Southampton Hub": {"staff_count": 16, "budget_gbp": 54000.0, "priority_tier": ["Tier 1", "Physio"]},
        },
    }
}
(fb_dir / "clinic_hierarchy.json").write_text(json.dumps(clinic_hierarchy, indent=2), encoding="utf-8")
print("WBA fallback files created at:", fb_dir)
```

### Embedded fallback defects and brief mapping

- **Intentional data traps in `service_orders_raw.csv`:**
  - `ORD-102` (`net_cost_gbp = 0.00`) and `ORD-111` (`wait_mins = 0`) test whether your logic wrongly drops valid zeros via `if val:`.
  - `ORD-103` (`wait_mins = "N/A"`) and `ORD-105` (`net_cost_gbp = "pending"`) test `try/except ValueError`.
  - `ORD-107` is a ragged row missing trailing columns (`csv.DictReader` sets `net_cost_gbp` to `None`, catching `TypeError` in `float(None)`).
  - `ORD-108` (`-15.00`) tests negative-value filtering; `ORD-104` repeated at line 10 tests duplicate `record_id` handling; `"Wales"` (`ORD-112`) has zero valid costs, testing `ZeroDivisionError` in `safe_average()`.
- **How each Brief uses this fallback pack:**
  - **Brief 1:** Write 4–5 schema-only prompt templates (`PL-*`) targeting `service_orders_raw.csv` and `clinic_hierarchy.json` without referencing real patient details, and prove generated code passes `assert` tests on `0.00`, `None`, `"pending"`, and `"Wales"`.
  - **Brief 2:** Profile both files (`K6`), flag `patient_ref` (`Confidential`) and `feedback_note` (unstructured qualitative text) for early removal (`FSS1.5`), and output a tool recommendation report.
  - **Brief 3:** Audit 3 AI-generated Python/`sqlite3` aggregation snippets against the 12-row CSV and nested JSON tree, logging every defect caught in `EV-M01-WBA-02`.

---

## Required deliverables (`EV-M01-WBA-01` to `EV-M01-WBA-04`)

| Evidence ID | Deliverable | Required contents and format | Mapped LOs & KSBs |
| --- | --- | --- | --- |
| `EV-M01-WBA-01` | **1. Technical artefact** | Reproducible script(s)/notebook (`Restart & Run All` clean), `.gitignore`, `git log --oneline` export (`>= 3` commits), Conda environment note, and Brief-specific code + passing `assert` tests. Tool-agnostic SQL/Excel/BI elements must include verification checks and data classification. | `LO1`, `LO2`, `LO4`, `LO5` (`K6`, `K12`, `S7`, `S8`, `B3`) |
| `EV-M01-WBA-02` | **2. AI verification log** | Structured audit table capturing Prompt ID, schema-only privacy check (confirming zero PII), all 4 HITL steps (`Inspect`, `Execute`, `Edge-test`, `Document`), defects found, and human decision. If AI tools are restricted at work, document peer/manual `assert` checks plus an approved synthetic dry run in the VM. | `LO3`, `LO4` (`K11`, `K12`, `S8`, `B3`) |
| `EV-M01-WBA-03` | **3. Stakeholder summary (300–500 words)** | Plain-English UK operational brief addressed to a named stakeholder: business problem, `K6` classification and tool justification, method, verified metrics (`FSM`), risks/limitations, and recommended action (`FSE1.22`–`FSE1.25`). | `LO3`, `LO5` (`K6`, `K11`, `S8`, `B3`) |
| `EV-M01-WBA-04` | **4. Work impact log** | Completed Work Impact Log (template below) quantifying baseline vs post-M01 time, error reduction, data parsimony/compute impact (`FSS1.3`, `FSS1.5`, `FSS1.9`), continuous learning reflection (`B3`), and LSC sign-off. | `LO1`, `LO3`, `LO4` (`S8`, `B3`, `FSS`) |

### Worked mini-example for `EV-M01-WBA-02` (AI verification log)

Use this sample row as a pattern for every AI-assisted script or query you audit in `EV-M01-WBA-02`:

| Prompt ID | Schema-only check | 1. Inspect | 2. Execute | 3. Edge-test | 4. Document | Human decision |
| --- | --- | --- | --- | --- | --- | --- |
| `PL-PY-01` (v1.1) | Confirmed zero `patient_ref` or `feedback_note` text sent; shared synthetic column types only (`net_cost_gbp: str`). | Caught `if row.get("net_cost_gbp"):` truthiness bug that would drop `0.00` (`ORD-102`), plus missing `(ValueError, TypeError)` tuple. | Ran in `conda activate l4-da` on `ORD-101`–`ORD-103`; positive rows passed, `0.00` failed count check. | Added `assert` tests for `0.00` (`ORD-102`), `"pending"`, ragged `None` (`ORD-107`), and empty `"Wales"` (`0.0`). | Logged defect, updated `is not None` constraint in Prompt Library, committed fix (`git commit -m "Keep 0.00 costs"`). | **Accepted after fix** — safe for reporting. |

---

## LSC marking rubric

| Criterion & deliverables | Mapped LOs & KSBs | Not yet met (resubmission required) | Pass standard | Distinction indicator |
| --- | --- | --- | --- | --- |
| **1. Problem framing, data classification, and environment hygiene** (`EV-M01-WBA-01`) | `LO1`, `LO5` (`K6`, `S7`, `B3`) | Unclear workplace purpose; misclassifies structured/unstructured or qualitative/quantitative data; exposes PII or tracks raw data in Git; lacks Conda/environment evidence. | Clear business link; accurate `K6` classification and `Public`–`Restricted` tiering; isolated Conda environment with `.gitignore` excluding raw data; reasoned tool choice (`Python`/`SQL`/`Excel`/`BI`). | Proactive UK GDPR minimisation and data parsimony (`FSS1.5`) dropping unused columns early; quantified tool/compute trade-offs; clean multi-commit Git history (`>= 3` meaningful commits). |
| **2. Technical execution and data processing** (`EV-M01-WBA-01`) | `LO2`, `LO5` (`K6`, `S7`, `S8`) | Script or notebook fails top-to-bottom execution, lacks `try/except`, or silently drops valid `0`/`0.0` or malformed rows. | Clean PEP 8/257 implementation (`def`, control flow, `try/except`, collections/`csv`/`json`) yielding accurate, repeatable results on valid and dirty rows. | Modular functions with comprehensive `assert` edge-case tests (`0.0`, `None`, `[]`, `ZeroDivisionError`, duplicates) and verified Python-vs-SQL (`sqlite3`) reconciliation. |
| **3. Generative AI governance, prompting, and HITL verification** (`EV-M01-WBA-02`) | `LO3`, `LO4` (`K11`, `K12`, `S8`) | Prompts include sensitive records or lack constraints; AI outputs are accepted unverified without `Inspect`/`Execute`/`Edge-test`/`Document` evidence. | Schema-only 4-element prompts (`K12`), accurate explanation of probabilistic LLM limits (`K11`), and completed 4-step verification log catching at least one boundary bug or limitation. | Systematic defect taxonomy across outputs, documented self-critique iterations, explicit bias/explainability/sustainability (`FSS1.9`) assessment, and reusable Prompt Library templates. |
| **4. Stakeholder communication and Work Impact Log** (`EV-M01-WBA-03`, `EV-M01-WBA-04`) | `LO1`, `LO3`, `LO4`, `LO5` (`K6`, `K11`, `S8`, `B3`) | Summary falls outside 300–500 words, uses unexplained jargon, omits limitations, or submits an incomplete Work Impact Log without measurable comparison. | Active-voice 300–500 word UK English summary tailored to the stakeholder with explicit limitations (`FSE1.22`); Work Impact Log records realistic baseline vs post-M01 metrics and a concrete `B3` learning takeaway. | Quantified time, quality, and sustainability savings backed by evidence (`FSM1.2`, `FSM1.13`), clear operational recommendation, and a specific `B3` CPD action bridging `M01` into `M02`. |

---

## Work impact log template (`EV-M01-WBA-04`)

Complete every row below in plain language and review it with your Learning Success Coach (LSC) during your coaching call.

### Submission metadata

| Field | Learner entry |
| --- | --- |
| Learner name | `<Enter full name>` |
| Employer and department | `<Enter employer and team>` |
| Learning Success Coach (LSC) | `<Enter LSC name>` |
| Submission date | `<YYYY-MM-DD>` |
| Selected brief | `<Brief 1 / Brief 2 / Brief 3>` |
| Data source and classification tier | `<Workplace or Northbridge Fallback — state Public / Internal / Confidential / Restricted>` |
| Git repository commit count | `<Enter number of commits from git log --oneline>` |

### Impact metrics (`FSM1.2`, `FSM1.13`, `FSS1.3`, `FSS1.5`, `FSS1.9`)

| Impact dimension | Baseline (before M01) | Post-M01 outcome | Calculation or supporting evidence |
| --- | --- | --- | --- |
| Time saved per run / month | `<e.g., 45 mins manual CSV checks weekly>` | `<e.g., 5 mins automated run + review>` | `<e.g., 40 mins saved x 4 weeks = 2.67 hrs/month>` |
| Error and rework reduction | `<e.g., 2 dropped zero rows per export>` | `<e.g., 0 silent drops verified by assert>` | `<e.g., Edge-test suite in EV-M01-WBA-01>` |
| Decision quality and speed | `<e.g., Delayed sign-off due to mismatched totals>` | `<e.g., Reconciled Python vs SQLite totals>` | `<e.g., Stakeholder sign-off in EV-M01-WBA-03>` |
| Data parsimony & sustainability (`FSS`) | `<e.g., Full 15-column export emailed & copied>` | `<e.g., Dropped 4 unused PII columns; local Python vs LLM>` | `<e.g., .gitignore active; 0 raw data commits>` |

### Structured reflection (`B3`, `S8`)

1. **Technical and AI habit shift:** `<Describe one reproducible habit—such as Conda isolation, Git diffs, try/except, assert edge-testing, or schema-only prompting—that prevented a real or likely error>`
2. **Governance, bias, and risk mitigation:** `<Explain how you protected personal/Confidential data under UK GDPR or mitigated an AI hallucination, silent logic bug, or bias risk>`
3. **Continuous learning (`B3`) and bridge to `M02: Data Manipulation`:** `<Name one specific Python, Git, or SQL skill you will practise next and how your LSC can verify impact at your next review>`

### LSC sign-off

| Field | LSC entry |
| --- | --- |
| LSC outcome | `<Pass / Distinction / Resubmission required>` |
| Verified OTJ hours | `8.0 hours` |
| LSC feedback summary | `<Enter strengths, KSB verification notes, and next actions>` |
| LSC signature and date | `<Enter LSC name and YYYY-MM-DD>` |
