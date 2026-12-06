# M01: Programming for Data Analysis — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M01` |
| Module title | Programming for Data Analysis |
| Module type | Standard |
| Standard | `ST0118` Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 25.08 hours (4.58 hrs e-learning handbook + 20.50 hrs live, practice, and assessment; aligned to 24.5-hour programme baseline) |
| Pre-module | Programme Launch |
| Post-module | `M02: Data Manipulation` |
| Mapped KSBs | `K6`, `K11`, `K12`, `S7`, `S8`, `B3` |

By the end of this module, you will be able to:

- **LO1:** Set up a reproducible Python programming environment using Miniconda and VS Code.
- **LO2:** Apply core Python data types, structures, functions, loops, and conditionals to access and process simple data structures.
- **LO3:** Explain foundational Generative AI and LLM concepts, capabilities, and limitations in a data analysis context.
- **LO4:** Apply a structured human-in-the-loop verification and audit framework to evaluate AI-generated code and identify risks or errors.
- **LO5:** Classify data using organisational data classification schemes and identify commonly used data tools.

## Why this module matters

Organisational data routinely outgrows manual spreadsheets and arrives in nested JSON feeds or multi-file CSV exports that demand automated, repeatable checks. Learning Python alongside Miniconda and Git equips Level 4 Data Analysts to build reliable data pipelines rather than fragile one-off workbooks. Because Generative AI assistants can write plausible code quickly yet introduce silent logic errors or data-privacy risks, this module pairs core programming skills with a disciplined human-in-the-loop verification habit.

**No coding experience needed (beginner entry profile):** You do not need any prior Python, command-line terminal, or Git experience to start M01—only everyday familiarity with opening spreadsheets such as Excel. Every concept in this module translates familiar spreadsheet habits (opening a CSV file, filtering out blank or invalid rows, calculating honest regional averages, and saving dated backup copies) into Python step by step, with optional Recap and Stretch routes so complete beginners and confident learners progress together.

## Key concepts

1. **Programmatic data workflow and classification (`K6`, `S7`):** Choosing the right tool for each step of the Access–Process–Store–Output cycle (deciding when Excel, SQL, BI dashboards, or Python fits best) and labelling datasets (`structured` or `unstructured`, `qualitative` or `quantitative`, and `Public` to `Restricted`) before processing data or sharing column schemas with AI.
2. **Reproducible environments and version control (`S7`, `B3`):** Keeping each project's Python 3.11 tools tidy inside an isolated Miniconda workspace, running Jupyter Notebooks cleanly from top to bottom inside VS Code, and saving dated code snapshots with Git while keeping private spreadsheets out of history via `.gitignore`.
3. **Core Python logic and data structures (`K6`, `S7`):** Building step-by-step data checks using simple arithmetic and comparison operators, catching messy rows cleanly with `try/except` instead of letting scripts crash, making row-by-row decisions with `if/elif/else` and `for` loops, packaging reusable recipes with `def`/`lambda` functions, reading and writing files (`csv`, `json`, `pathlib`), and organising data in collections (`list`, `tuple`, `dict`, `numpy.array`, nested records, and trees).
4. **Responsible Generative AI and output verification (`K11`, `K12`, `S8`, `B3`):** Understanding how Large Language Models (LLMs) guess likely words rather than calculating deterministically, writing privacy-safe schema-only prompts, cross-checking Python totals against early SQL (`sqlite3`), and checking every AI-generated script with automated `assert` sanity checks across `Inspect`, `Execute`, `Edge-test`, and `Document`.

## Intent 2026+ and client alignment

- **Strong Python foundation:** AI coding copilots support explanation and drafting, but never replace understanding Python syntax, tracebacks, control flow, and data structures.
- **Git basics from day one:** Learners track code with `git status`, `git diff`, `git add`, `git commit`, `git log`, and `.gitignore` to protect raw data and credentials.
- **Constrained and verified AI:** All prompts remain schema-only (zero raw PII or `Confidential`/`Restricted` data) and pass a 4-step verification loop with `assert` edge-case tests.
- **Early SQL bridge:** Section `1.06` introduces in-memory `sqlite3` alongside Python filtering and aggregation so learners connect programmatic logic to relational queries ahead of `M08` and `M09`.

## Pre-module, post-module, and related modules touchpoints

| Pre-module | Post-module | Related modules and other touchpoints |
| --- | --- | --- |
| **Programme Launch:** Introduces the Level 4 Data Analyst Apprenticeship (`ST0118` v1.2), DEAR learning model, VM login, and UK safeguarding/GDPR expectations. | **M02: Data Manipulation:** Extends M01 lists of dictionaries and tables into `pandas` DataFrames, data cleansing, anonymisation (`Faker`/`anonypy`), and semantic data awareness. | **M03 (Data Analysis in Context):** Expands M01's Departmental Prompt Library v1 and data classification into Privacy by Design and data lifecycle hygiene. **M08 & M09 (Data Architecture, SQL and SparQL):** Build directly on M01's Git basics, nested JSON trees, and `sqlite3` SQL bridge. |

## Module KSBs

The statements below reproduce the exact approved `ST0118` Version 1.2 (Draft Jan 2026) KSB wording:

- **K6:** The differences between structured and unstructured, qualitative and quantitative data.
- **K11:** Foundational concepts and principles of generative AI, including algorithms, bias, explainability and large language models their capabilities and limitations.
- **K12:** How prompts influence AI outputs and the role of context, structure, and specificity in prompt design, validation and testing of prompt outputs.
- **S7:** Use tools and methods to formulate and utilise data transformation techniques for example Excel, Power BI, Python, conversational analytics and generative AI.
- **S8:** Use tools and methods to assess data outputs and identify potential risks or limitations.
- **B3:** Takes responsibility for own learning and development, ensuring work and knowledge keeps pace with technological advances.

## Learning objectives and outcomes

| LO ID | Learning objective | Learning outcome (by the end of M01, you will be able to...) | Mapped KSBs | Primary evidence |
| --- | --- | --- | --- | --- |
| `LO1` | Configure an isolated Python 3.11+ environment with Miniconda, VS Code, Jupyter, and Git, and execute reproducible top-to-bottom runs. | Set up a reproducible Python programming environment using Miniconda and VS Code. | `K11`, `S7`, `B3` | Conda/Git setup check in `1.02` and Workshop 1 notebook execution |
| `LO2` | Write PEP 8/PEP 257-compliant Python scripts using operators, `try/except`, conditionals, loops, `def`/`lambda`, file I/O (`csv`/`json`/`pathlib`), and core/abstract data structures. | Apply core Python data types, structures, functions, loops, and conditionals to access and process simple data structures. | `K6`, `S7` | Workshop 1 & 2 notebooks and Practice Challenges 1 & 2 |
| `LO3` | Explain next-token prediction in LLMs and evaluate Generative AI strengths, hallucinations, bias, explainability, and UK GDPR data-privacy risks. | Explain foundational Generative AI and LLM concepts, capabilities, and limitations in a data analysis context. | `K11`, `K12`, `B3` | Formative checks `1.05`, EOM MCQs, and Workshop 2 discussion |
| `LO4` | Construct schema-only prompts and execute the 4-step Human-in-the-Loop AI Verification & Audit Framework (`Inspect`, `Execute`, `Edge-test`, `Document`) with `assert` checks. | Apply a structured human-in-the-loop verification and audit framework to evaluate AI-generated code and identify risks or errors. | `K12`, `S8`, `B3` | Departmental Prompt Library v1 (`PL-PY-01`) and WBA verification log |
| `LO5` | Distinguish structured/unstructured and qualitative/quantitative data, apply security classifications (`Public`–`Restricted`), and compare Python, SQL, Excel, and BI tools. | Classify data using organisational data classification schemes and identify commonly used data tools. | `K6`, `S7`, `S8` | Data classification audit task (`1.01`, Workshop 1, WBA) |

## DEAR model section breakdown

### Standard module structure (25.08 OTJ hours)

- **Define — Module overview (0.0 hrs):** Defines module scope, verbatim `ST0118` v1.2 KSBs, learning outcomes, technical stack, wider curriculum mappings, and EPA artefacts.
- **Explain / E-learn — E-learning handbook (4.58 hrs / 275 mins):** Self-paced theory across sections `1.01`–`1.06`, featuring 7 Mermaid/rendered diagrams, 1 module intro script, 4 explainer video scripts, 13 formative MCQs, and 6 workplace reflection prompts.
- **Apply — Workshop 1 (3.0 hrs / 180 mins):** Live tutor-led session on programmatic mindset, data classification (`K6`), Miniconda/Jupyter/Git setup, core Python operators/control flow, and Workshop 1 guided case-study notebook.
- **Apply — Practice activities 1 (3.0 hrs):** Self-paced notebooks aligned to `1-04`–`1-06`—Recap (optional), Core Challenges (`if/elif/else`, `for` loops, `lists`), and Stretch (optional calculator edge-case challenge).
- **Apply — Workshop 2 (3.0 hrs / 180 mins):** Live tutor-led session deepening `def`/`lambda` functions, dictionaries/nested JSON records, early SQLite bridge, schema-only prompting, and the 4-step AI verification workflow.
- **Apply — Practice activities 2 (3.0 hrs):** Self-paced notebooks aligned to `2-01`–`2-02`—Recap (optional), Core Challenges (`tuples`, `dictionaries`, `numpy` arrays, tree walks), and Stretch (optional nested JSON + AI audit).
- **Reflect — End-of-module assessment (0.5 hrs):** 18–20 scenario-based MCQs aligned across Bloom's taxonomy and all five learning outcomes (`LO1`–`LO5`).
- **Apply and Reflect — Work-based assignment (8.0 hrs):** Tool-agnostic workplace project (three briefs + fallback dataset specification), LSC marking rubric, and Work Impact Log.

### Component-by-component section and activity breakdown

| Component | Planned time | Focus and mapped LOs | Key activities, videos, and checks |
| --- | ---: | --- | --- |
| **E-learning handbook (`1.01`–`1.06`)** | 275 mins (4.58 hrs) | `LO1`–`LO5` (`K6, K11, K12, S7, S8, B3`) | Intro script + 4 explainer video scripts; 7 Mermaid diagrams + `.png`/`.svg`; runnable `pathlib`/`csv`/`json`/`sqlite3`/`numpy`/`assert` snippets; 13 MCQs; 6 reflections |
| **Workshop 1** | 180 mins (3.0 hrs) | `LO1`, `LO2`, `LO5` | 11-row DEAR session (15m Intro, 25m Explain, 20m Demo, 15m Discussion, 15m Break, 10m Case Study, 45m Breakout in `workshop-1-guided.ipynb`, 20m Presentations, 5m Poll, 5m Reflection, 5m Next Steps) |
| **Practice activity 1** | 180 mins (3.0 hrs) | `LO1`, `LO2` | **Recap (optional):** Environment & types check. **Core:** Conditionals, loops, and list operations. **Stretch (optional):** Interactive calculator with `ZeroDivisionError` guard |
| **Workshop 2** | 180 mins (3.0 hrs) | `LO2`, `LO3`, `LO4` | 11-row DEAR session covering `def`/`lambda`, nested dicts/trees, `sqlite3` comparison, schema-only prompting, and AI bug-hunt breakout (`case-file-2.md`) |
| **Practice activity 2** | 180 mins (3.0 hrs) | `LO2`, `LO4`, `LO5` | **Recap (optional):** Function & `try/except` drill. **Core:** Tuples, dictionaries, NumPy arrays, tree walk `A -> C -> D`. **Stretch (optional):** Nested JSON parser + 4-step AI verification log |
| **EOM assessment** | 30 mins (0.5 hrs) | `LO1`–`LO5` | 18–20 scenario-based MCQs tagged by Bloom's taxonomy, LO, and KSB (`K6, K11, K12, S7, S8, B3`) |
| **Work-based project** | 480 mins (8.0 hrs) | `LO1`–`LO5` | Choose one of three workplace briefs (or fallback dataset), submit 4 deliverables + Work Impact Log for LSC review |
| **Helpdesk articles (supporting)** | Reference | `LO1`, `LO2`, `LO4` | Quick-reference guides for Conda activation, Jupyter `Restart & Run All`, `.gitignore` rules, and reading Python tracebacks |

## End-to-end KSB traceability matrix

| KSB | Learning objective / outcome | E-learning handbook section | Workshop & practice activity | Assessment & portfolio evidence |
| --- | --- | --- | --- | --- |
| **K6** | `LO2`, `LO5`: Classify structured/unstructured and qualitative/quantitative data and select collections | `1.01` (classification table, `01` diagram), `1.04` (collections, nested dicts, trees, `04`–`05` diagrams) | Workshop 1 Case Study audit; Practice 2 (`tuples_and_dictionaries`, `arrays`) | Formative checks `1.01`/`1.04`; EOM MCQs; WBA Data Classification Audit |
| **K11** | `LO1`, `LO3`: Explain LLM next-token prediction, probabilistic limits, hallucinations, bias, and privacy | `1.05` (deterministic vs probabilistic, `06` diagram, UK AI Playbook & ICO UK GDPR) | Workshop 2 Group Discussion & AI failure-mode review | Formative check `1.05`; EOM MCQs; WBA ethical AI rationale |
| **K12** | `LO3`, `LO4`: Design structured schema-only prompts and test outputs | `1.06` (4-element prompt design, `PL-PY-01`, `PL-SQL-01`, `07` diagram) | Workshop 2 Breakout & Practice 2 Stretch prompt refinement | Formative check `1.06`; EOM MCQs; Departmental Prompt Library v1 |
| **S7** | `LO1`, `LO2`, `LO5`: Use Python, Miniconda, VS Code, Jupyter, Git, `sqlite3`, and AI tools for data transformation | `1.01` (tool comparison), `1.02` (VM/Git), `1.03` (operators, `try/except`, `def`/`lambda`, file I/O), `1.04` (`numpy`), `1.06` (`sqlite3`) | Workshop 1 & 2 guided notebooks; Practice 1 & 2 notebooks | Formative checks `1.01`–`1.06`; EOM MCQs; verified Python scripts & notebooks |
| **S8** | `LO4`, `LO5`: Assess data outputs, classify risk, and apply the 4-step AI verification framework | `1.01` (security tiers), `1.03` (`try/except` defensive parsing), `1.05` (risk gates), `1.06` (`Inspect/Execute/Edge-test/Document` + `assert`) | Workshop 1 data quality check; Workshop 2 AI code audit breakout | Formative checks `1.01`, `1.03`, `1.05`, `1.06`; EOM MCQs; AI Output Verification Checklist |
| **B3** | `LO1`, `LO3`, `LO4`: Take responsibility for reproducible habits, continuous learning, and safe AI practice | `1.01`–`1.06` workplace reflections, PEP 8/257 discipline, Git snapshots, responsible Copilot use | Workshop reflections, Menti polls, and iterative debugging practice | Work Impact Log, Git commit history, and WBA reflection |

## Project ideas

1. **Departmental Prompt Library v1 (`K12`, `S8`, `B3`):** Build, test, and version-control a structured set of schema-only prompts (such as `PL-PY-01` and `PL-SQL-01`) with explicit constraints and `assert` verification rules for Python debugging and data transformation.
2. **Data Classification and Environment Setup Audit (`K6`, `S7`, `S8`):** Write a Python utility using `pathlib`, `csv`, and `json` that inspects dataset metadata, classifies fields (`structured`/`unstructured`, `qualitative`/`quantitative`, `Public`–`Restricted`), and documents reproducible Conda/Git controls.
3. **AI Output Verification Checklist (`K11`, `K12`, `S8`, `B3`):** Apply the 4-step Human-in-the-Loop AI Verification & Audit Framework (`Inspect`, `Execute`, `Edge-test`, `Document`) to three AI-generated Python scripts, logging silent edge-case bugs (`0`, `None`, empty inputs) and verified fixes.

## Technical requirements, Python libraries, and whitelisted URLs

### Software and tools

- **Required:** Python 3.11+
- **Required:** Miniconda / `conda`
- **Required:** VS Code (inside programme Virtual Machine)
- **Required:** Jupyter Notebook (`.ipynb`)
- **Required:** Git (local CLI: `status`, `diff`, `add`, `commit`, `log`, `.gitignore`)
- **Optional:** GitHub Copilot or organisation-approved LLM in IDE (schema-only usage)
- **Optional:** SQLite (`sqlite3` built into Python 3.11+) / SQL sandbox for early SQL bridge

### Python libraries used in M01

- **Standard library (built into Python 3.11+):** `csv`, `json`, `pathlib`, `sqlite3`, `math`, `random`, `tempfile`, `unittest`
- **Scientific / testing packages (via Conda):** `numpy` (array fundamentals in `1.04` and Practice 2), `pytest` (assertion awareness in `1.06`)

### Whitelisted public documentation domains

- Python documentation and PEPs: `https://docs.python.org/3/`, `https://peps.python.org/`
- Environment, notebooks, and version control: `https://docs.conda.io`, `https://docs.jupyter.org/`, `https://git-scm.com/doc`
- Data and testing libraries: `https://numpy.org/doc/stable/`, `https://pandas.pydata.org/docs/`, `https://docs.pytest.org/en/stable/`
- UK governance and data ethics: `https://www.gov.uk/government/publications/`, `https://ico.org.uk/`, `https://ukdataservice.ac.uk/`

## Wider curriculum

### Functional skills and sustainability mapping

| Strand | Mapped codes | How M01 embeds and evidences the skill |
| --- | --- | --- |
| **Functional Skills English** | `FSE1.1`, `FSE1.5`, `FSE1.6`, `FSE1.11`, `FSE1.15`, `FSE1.16`, `FSE1.22`, `FSE1.23`, `FSE1.25` | Listening and responding to 4 explainer videos and live workshop demos (`FSE1.1`); presenting breakout findings and defending verification choices to peers (`FSE1.5`, `FSE1.6`); reading Python tracebacks, official documentation, and workplace case briefs accurately (`FSE1.11`, `FSE1.15`, `FSE1.16`); writing clear Markdown cells, PEP 257 docstrings, Prompt Library templates, and Work-Based Assignment summaries (`FSE1.22`, `FSE1.23`, `FSE1.25`). |
| **Functional Skills Maths** | `FSM1.1`, `FSM1.2`, `FSM1.3`, `FSM1.12`, `FSM1.13`, `FSM1.25` | Working with positive and negative integers, floats, and zero (`FSM1.1`); checking calculations up to one million using rounding, estimation, and `assert` sanity checks (`FSM1.2`); evaluating expressions and substituting values into functions and formulae such as `safe_average` and `calculate_mean` (`FSM1.3`); applying operator precedence including indices (`**`) and parentheses (`FSM1.12`); calculating money totals and percentage or tax multipliers across `expenses` and `net_prices * 1.20` (`FSM1.13`); and computing and comparing means across `calculate_mean`, `mean_valid_amounts`, and Python vs SQLite totals, including zero-denominator edge cases (`FSM1.25`). |
| **Sustainability** | `FSS1.3`, `FSS1.5`, `FSS1.6`, `FSS1.9`, `FSS1.11` | Applying data parsimony by loading only required columns and filtering invalid rows early (`FSS1.5`, `FSS1.11`); avoiding redundant file copies via `.gitignore` and clean `pathlib` I/O (`FSS1.3`, `FSS1.6`); running deterministic local Python or vectorised `numpy` operations instead of energy-intensive LLM calls for routine arithmetic (`FSS1.9`). |

### British Values and Prevent

- **Democracy:** Open, evidence-based cohort discussions in Workshops 1 and 2 where learners challenge AI-generated assumptions and justify analytical decisions transparently.
- **Rule of law:** Strict compliance with UK GDPR, ICO AI guidance, organisational data classification tiers (`Confidential`/`Restricted`), and software licensing/style conventions.
- **Individual liberty:** Protecting customer and employee privacy by stripping direct and indirect identifiers before prompting AI tools and keeping sensitive datasets out of Git commits.
- **Mutual respect and tolerance:** Identifying and challenging training-data bias in LLM outputs and writing plain-language, accessible code documentation for mixed-background colleagues.
- **Prevent and safeguarding:** Training learners to critically evaluate automated or AI-generated narratives for misleading or manipulative claims, and embedding the mandatory safeguarding escalation contact (**`safeguarding@decoded.com`**) across module onboarding and live workshops.

## EPA evidence and quality assurance

- **Portfolio evidence:** Verified M01 scripts and notebooks (clean `Restart & Run All` outputs with `try/except` and `assert` checks), Departmental Prompt Library v1 (`PL-PY-01`, `PL-SQL-01`), AI Output Verification Checklist logs, Data Classification & Environment Setup Audit report, Git commit history (`git log`), and completed Work Impact Log.
- **Lead LSC / Q&C notes:** Confirm all 6 verbatim `ST0118` v1.2 KSBs (`K6, K11, K12, S7, S8, B3`) trace cleanly from `handbook-source.md` through Workshop 1/2, Practice 1/2, EOM Assessment, and WBA evidence before delivery.
- **IQA approver:** Rob Wood | Ready for IQA review | 2026-12-02

## Beginner pathway and plain-English glossary

### Four-stage progressive ramp for non-programmers

1. **Stage 1 — Spreadsheet-to-Python concepts (`1.01`–`1.02`):** Connect Python, Miniconda, VS Code, Jupyter, and Git to everyday habits (opening CSVs, whiteboard scratch memory, and labelled backup folders) before writing code.
2. **Stage 2 — Tiny 3-line Python checks (`1.03` Steps A–C):** Practise `print()`, variables as labelled boxes, simple arithmetic, `if/elif/else` rules, and `for` loops in short *Read -> Predict -> Run -> Tweak* micro-steps.
3. **Stage 3 — Guided CSV and JSON pipelines (`1.03` Step D–`1.04`, Workshop 1, Practice 1 & 2):** Read real messy spreadsheets row by row, quarantine broken rows with `try/except`, pack repeated logic into `def` functions, and inspect nested dictionaries.
4. **Stage 4 — Checking AI code with `assert` (`1.05`–`1.06`, Workshop 2, WBA):** Write privacy-safe schema-only prompts, cross-check totals against SQLite, and catch silent AI bugs (such as dropping `£0.00` rows) using `assert` sanity checks.

### Plain-English jargon buster

| Technical term | Plain-English meaning | Everyday / spreadsheet analogy |
| --- | --- | --- |
| **Environment / Conda** | An isolated folder holding one project's exact Python version and packages (`l4-da`). | A separate, labelled toolbox for each job so new tools for one project never break an older one. |
| **Kernel & RAM** | The live Python engine running behind your notebook and its temporary working memory. | A dry-erase whiteboard: clicking **Restart & Run All** wipes the board clean and re-runs every step from cell 1. |
| **Git & `.gitignore`** | A local snapshot history for code (`.py`, `.ipynb`) paired with an exclusion list (`.gitignore`). | Taking dated photos of your scripts while putting a "Do Not Photograph" sticky note over private `.csv` data and `.env` passwords. |
| **Variable** | A named label pointing to a value stored in memory (for example `total = 50.0`). | A labelled storage box or a named cell in Excel that holds one value you can reuse later. |
| **Traceback** | Python's error report showing where code stopped; always read the **bottom line first** to see the error type and cause. | A receipt showing the exact line number where a formula broke—such as `ValueError` (wrong text) or `KeyError` (missing column header). |
| **`try/except`** | A safety net that catches an expected named error (never a blank/bare `except:` that hides all bugs) so one bad row does not crash the whole file. | Wrapping an Excel cell in `IFERROR(..., "skip")` for a specific problem, such as a `"pending"` text value or a ragged row with missing trailing commas. |
| **Boolean / Truthiness** | `True` or `False` logic; Python also treats `0`, `0.0`, `""`, and `None` as "falsy" in `if x:`, so always test `is not None` when `0.0` is valid. | Checking whether a cell literally contains `0` (`0.00` warranty order) versus being genuinely blank (`None`). |
| **Dictionary & JSON** | An insertion-ordered `{key: value}` lookup collection in Python (`dict`) and the matching text exchange format (`JSON`). | A labelled filing cabinet where you look up `"amount"` by name instead of counting column letters (`A, B, C`). |
| **Deterministic vs Probabilistic** | Deterministic Python always gives the exact same result for the same input; probabilistic LLMs predict likely next words and can invent parameters. | A calculator (`2 + 2 = 4` every time) versus predictive smartphone autocomplete guessing the next plausible phrase. |
| **`assert`** | A one-line automated sanity check (`assert total == 50.0`) that stays silent when true and stops loudly (`AssertionError`) when wrong. | Writing an automatic control-total check cell in Excel that flashes red the moment a summary stops adding up. |

*Note on prompt & file terms:* **Schema-only** means sharing only column names, data types (`float` or `None`), and fake sample values with an AI tool—never real customer rows. A **ragged row** is a CSV line that has fewer commas/columns than the header row.

## Version control

| Date | Author | Description | Version |
| --- | --- | --- | --- |
| 2026-12-02 | Courseware Builder | Initial 3.0 template generated from `builder.toml` | 1.0 |
| 2026-12-02 | M01 Curriculum Author (M1) | Completed all sections, removed placeholders, fixed `LO1`–`LO5` KSB mapping, added DEAR/component breakdown, KSB traceability matrix, wider curriculum codes, and verified URLs | 1.1 |
| 2026-12-03 | M01 Curriculum Author (M1) | Added Beginner Entry Profile under Why this module matters, plain-English outcome phrasing in Key concepts, 4-stage Beginner Pathway, and Plain-English Jargon Buster | 1.2 |
