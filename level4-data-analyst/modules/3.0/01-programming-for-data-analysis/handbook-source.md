# M01: Programming for Data Analysis — handbook source content

## Purpose and timing summary

This document is the complete source content for the **275-minute (4.58-hour)** self-paced e-learning handbook for **M01: Programming for Data Analysis** (Level 4 Data Analyst Apprenticeship 3.0, aligned to `ST0118` Version 1.2 Draft Jan 2026). It consolidates and refreshes the legacy Articulate units (`1-01`–`1-07` and `2-01`–`2-02`), closes legacy technical bugs, and integrates `ST0118` v1.2 Generative AI, prompt engineering, Git version control, file I/O, early SQL bridging, and human-in-the-loop verification requirements.

| Section | Title | Target time | Mapped KSBs | Diagrams & scripts | Checks |
| --- | --- | ---: | --- | --- | --- |
| Intro | Module intro video script | (3–5 mins overview) | All M01 KSBs | Module intro script | — |
| `1.01` | Welcome, programmatic mindset, and data classification | 30 mins | `K6`, `S7`, `S8`, `B3` | `01-data-workflow-and-tools` | 2 MCQs + reflection |
| `1.02` | Development environment—Miniconda, VS Code, Jupyter, and Git basics | 45 mins | `S7`, `B3` | `02-jupyter-and-git-architecture`, Video 1 (3m) | 2 MCQs + reflection |
| `1.03` | Python fundamentals—operators, variables, errors, control flow, functions, and file I/O | 75 mins | `S7`, `S8` | `03-control-flow-and-error-handling`, Video 2 (4m) | 3 MCQs + reflection |
| `1.04` | Data structures—from lists, tuples, and dictionaries to tables, arrays, and trees | 50 mins | `K6`, `S7` | `04-data-structures-and-nesting`, `05-hierarchical-tree-walk`, Video 3 (4m) | 2 MCQs + reflection |
| `1.05` | Foundational Generative AI and LLM landscape | 35 mins | `K11`, `S8`, `B3` | `06-deterministic-vs-probabilistic-ai` | 2 MCQs + reflection |
| `1.06` | Prompt engineering, AI debugging, SQL bridge, and the verification framework | 40 mins | `K12`, `S7`, `S8`, `B3` | `07-ai-verification-workflow`, Video 4 (4m) | 2 MCQs + reflection |
| **Total** | **Self-paced e-learning handbook (`1.01`–`1.06`)** | **275 mins (4.58 hours)** | **`K6`, `K11`, `K12`, `S7`, `S8`, `B3`** | **7 diagrams + 5 video scripts** | **13 MCQs + 6 reflections** |

---

## Before you start: for complete beginners

If you have never written a line of code before, you are in the exact target audience for `M01`. You only need everyday familiarity with opening and checking spreadsheets (such as Excel). You do **not** need prior Python, terminal, or Git knowledge.

Use this four-step **Read -> Predict -> Run -> Tweak** study loop on every short code example:
1. **Read** the plain-English explanation and scan the code top to bottom.
2. **Predict** what you think Python will print *before* pressing `Shift + Enter`.
3. **Run** the cell and compare the real output (or error message) with your prediction.
4. **Tweak** one number or word and re-run to test your mental model.

**Three golden rules for your first week of Python:**
1. **Errors are normal clues, not failures:** Red traceback boxes are Python pointing directly at the line and reason it got stuck—every experienced analyst reads them daily.
2. **Python reads top-to-bottom and is case-sensitive:** `Amount` and `amount` are two completely different names, and a variable must be created before a later line tries to use it.
3. **Every concept connects back to an Excel habit you already know:** Variables act like named cells, `if/elif/else` mirrors `IF()`, `try/except` mirrors `IFERROR()`, `.strip()` mirrors `TRIM()`, and `sqlite3` `GROUP BY` mirrors a PivotTable.

---

## Module intro video script (3–5 minutes)

- **Hook (0:00–0:45):** Spreadsheets work well for small tables, but they struggle when operational exports reach hundreds of thousands of rows, arrive as nested JSON feeds, or require identical monthly checks without manual copy-and-paste mistakes. Python lets you automate data checks, handle messy inputs, and produce reproducible analyses—and modern AI coding assistants can accelerate how you draft and debug code.
- **Why this matters (0:45–2:00):** Speed without verification introduces risk. An LLM can generate a plausible Python script in seconds, yet invent column names, silently drop zero values, or expose personal customer data if you paste sensitive records into a public tool. As a Level 4 Data Analyst, your value lies in understanding the code you run, classifying data correctly, and enforcing a repeatable verification habit.
- **What you will learn (2:00–3:30):**
  - How to classify data (`K6`) and compare Python, SQL, Excel, and BI tools (`S7`) across the data lifecycle.
  - How to build a reproducible environment in your Virtual Machine (VM) using Miniconda, VS Code, Jupyter Notebooks, and Git (`S7`, `B3`).
  - How to write clean Python using operators, `try/except` error handling, `if/elif/else`, `for` loops, `def` and `lambda` functions, and file I/O with `pathlib`, `csv`, and `json` (`S7`, `S8`).
  - How to map concrete Python collections (`list`, `tuple`, `dict`, `numpy` array) to abstract analytical structures (records, tables, nested JSON, and hierarchical trees) (`K6`, `S7`).
  - How LLMs generate text (`K11`), how to write schema-only prompts (`K12`), how Python compares with SQL (`S7`), and how to audit every AI-assisted script using a 4-step verification workflow (`S8`, `B3`).
- **How it connects (3:30–4:15):** Each section pairs plain-language concepts with runnable examples, visual diagrams, and workplace reflection prompts. Everything you build here prepares you directly for Workshop 1, Workshop 2, Practice Challenges 1 and 2, your Departmental Prompt Library, and `M02: Data Manipulation` with `pandas`.

---

## Section 1.01: Welcome, programmatic mindset, and data classification (30 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Understand]** Explain how programming fits into the Access–Process–Store–Output data lifecycle alongside Excel, SQL, and BI tools (`S7`, `B3`).
- **[Understand]** Distinguish between structured, unstructured, qualitative, and quantitative data (`K6`).
- **[Apply]** Classify workplace datasets using organisational security tiers before storing data or using Generative AI tools (`K6`, `S8`).

### Module snapshot and the DEAR pedagogical model

This module follows the programme's **DEAR** learning model (**Define**, **Explain / E-learn**, **Apply**, **Reflect**), progressing from foundational concepts (`Remember` and `Understand` in the handbook) through guided problem-solving (`Apply` and `Analyse` in workshops and practice challenges) to workplace delivery and evaluation (`Evaluate` in the work-based assignment and end-of-module assessment):

| DEAR stage | Component | Planned time | Purpose |
| --- | --- | ---: | --- |
| **Define** | Module overview | 0.0 hours | Sets scope, `ST0118` v1.2 KSBs, learning outcomes, and wider curriculum links |
| **Explain / E-learn** | E-learning handbook (`1.01`–`1.06`) | 4.58 hours (275 mins) | Core theory, 7 visual diagrams, 4 explainer videos, runnable examples, and 13 formative MCQs |
| **Apply** | Workshop 1 and Workshop 2 | 6.0 hours (2 × 3 hrs) | Live tutor-led explanations, VM demos, case studies, group breakouts, and presentations |
| **Apply** | Practice activities 1 and 2 | 6.0 hours (2 × 3 hrs) | Self-paced notebooks staged as Recap (optional), Core Challenges, and Stretch (optional) |
| **Reflect** | End-of-module assessment | 0.5 hours | 18–20 scenario-based MCQs aligned to Bloom's taxonomy |
| **Apply & Reflect** | Work-based assignment | 8.0 hours | Tool-agnostic workplace project (such as Departmental Prompt Library v1) and Work Impact Log |

### Why Python for data analysis (refreshed from 1-01)

Every analytical workflow moves data through four repeating stages: **Access**, **Process**, **Store**, and **Output**. If you already work in Excel, you already follow these exact four stages manually:

| Lifecycle stage | What you already do in Excel | What Python does automatically |
| --- | --- | --- |
| **1. Access** | File -> Open a `.csv` export | `open()` / `csv.DictReader` reads the file in code |
| **2. Process** | Filter out blanks, fix `"N/A"` text, write `=AVERAGEIF(...)` | Loops (`for`) and safety checks (`try/except`) clean every row consistently |
| **3. Store** | File -> Save As a cleaned workbook or backup copy | Writes a clean `.json` / `.csv` output and saves a Git code snapshot |
| **4. Output** | Paste summary totals into a stakeholder email or chart | Prints verified metrics or passes clean tables to Power BI / SQL |

Programming complements spreadsheets and dashboards rather than replacing them:

| Tool | Primary strength | Common workplace limitation | Typical M01–M02 handoff |
| --- | --- | --- | --- |
| **Excel** | Rapid ad-hoc checks, simple pivot tables, wide business familiarity | Slows or freezes on large exports; manual edits leave no audit trail | Inspect small CSV samples before automating |
| **SQL** | Fast filtering, joining, and aggregating inside relational databases | Less suited to messy nested JSON, complex text parsing, or custom automation | Extract clean relational slices (`SELECT ... WHERE ... GROUP BY`) |
| **Power BI / Tableau** | Interactive stakeholder dashboards and scheduled visual reporting | Not designed for repeatable unit-tested transformation scripts | Visualise clean tables produced by Python or SQL |
| **Python** | Handles millions of rows, nested JSON, automated validation, and reproducible pipelines | Steeper initial setup than spreadsheets—solved via Miniconda and VS Code | Clean, validate, and automate tasks feeding SQL, BI, or ML (`M02`+) |

Python succeeds in data analysis for three practical reasons:
1. **Powerful:** Python processes large files, automates repetitive validation rules, and scales beyond spreadsheet row limits.
2. **Accessible:** Its readable, English-like syntax helps analysts focus on business logic rather than low-level memory management.
3. **Ecosystem and community:** Open-source libraries such as `pandas`, `numpy`, `statsmodels`, and `scikit-learn` turn complex transformations into concise, inspectable scripts.

Before writing or sharing any pipeline, you also check the dataset's **security classification** so sensitive records never cross into unapproved tools.

```mermaid
flowchart TB
    subgraph Cycle["Data analysis lifecycle"]
        direction LR
        A["1. Access<br/>CSVs, JSON, SQL DBs"] --> B["2. Process<br/>Clean, validate, transform"]
        B --> C["3. Store<br/>Parquet, SQL, Git code"]
        C --> D["4. Output<br/>Reports, dashboards, KPIs"]
    end

    subgraph Tools["Complementary analyst toolkit"]
        direction LR
        T1["Excel<br/>Small ad-hoc tables"]
        T2["SQL<br/>Relational queries and joins"]
        T3["Power BI or Tableau<br/>Interactive dashboards"]
        T4["Python<br/>Automation, scale, messy JSON"]
    end

    subgraph Gate["Data governance and AI gate (K6, S8)"]
        direction LR
        G1["Check classification:<br/>Public or Internal vs<br/>Confidential or Restricted"] -->|"Permitted and anonymised"| G2["Approved AI Copilot:<br/>Schema-only, never raw PII"]
    end

    Cycle --> Tools
    Tools --> Gate
```

![Data analysis lifecycle, complementary analyst toolkit, and K6 data governance gate before AI use](assets/diagrams/01-data-workflow-and-tools.png)

### Data types in the real world and data classification (`K6`)

Real-world datasets arrive in mixed shapes. Under `ST0118` v1.2 (`K6`), you must distinguish four core dimensions before choosing a storage format or Python structure:

| Dimension | Definition | Workplace example | Typical Python representation |
| --- | --- | --- | --- |
| **Structured data** | Organised into fixed fields, rows, and columns with an explicit schema | CSV transaction logs, SQL database tables | List of dictionaries (`csv.DictReader`), `pandas` DataFrame |
| **Unstructured data** | Information with no predefined tabular schema | Customer support emails, PDF reports, call transcripts, images | Strings (`str`), text files, document blobs |
| **Quantitative data** | Numerical measurements that you can count or measure mathematically | Order value (`£42.50`), queue wait time (`14 mins`), unit count (`3`) | `int`, `float`, `numpy` array |
| **Qualitative data** | Descriptive categories, labels, or free-text observations | Survey comments, support ticket category (`"Billing"`), postcode area | `str`, categorical codes |

Note that **semi-structured** formats such as JSON API payloads sit between structured and unstructured tables: they use named keys and nested hierarchies without forcing every record into identical spreadsheet columns. Visually, a nested JSON record looks like a labelled folder holding a list inside it:

```json
{
  "order": 1,
  "notes": ["ok", "priority"]
}
```

Following the [GOV.UK Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework), [GOV.UK Data Ethics Framework](https://www.gov.uk/government/publications/data-ethics-framework), and [UK Data Service data security guidance](https://ukdataservice.ac.uk/learning-hub/research-data-management/data-security/), organisations pair technical data types with **data classification tiers** and **data parsimony** (`FSS1.5`, `FSS1.11`):

| Classification tier | What it contains | Storage and AI rule |
| --- | --- | --- |
| **Public** | Published statistics, open reference catalogues, non-sensitive documentation | Safe to reference openly; verify accuracy before publication |
| **Internal** | Operational KPIs, anonymised aggregate trends, internal process notes | Store inside approved company workspaces; share schemas only with approved AI tools |
| **Confidential** | Customer emails, account numbers, commercial pricing, HR metrics | Restrict access; **never** paste raw rows or identifiers into public LLMs |
| **Restricted** | Special-category personal data (health, financial credentials, safeguarding records) | Strict encryption and role-based access; anonymise or synthesise before any development or testing |

**Data parsimony and sustainability (`FSS`):** Only load, store, and process the columns you genuinely need for your analysis. Dropping unused text fields early reduces memory consumption, avoids holding unnecessary personal data, and lowers the compute energy required by downstream scripts and AI prompts.

### Workplace reflection 1.01

Think about a dataset you opened in Excel or exported from a business system this month:
1. Classify it along both `K6` axes (`structured` vs `unstructured`, `quantitative` vs `qualitative`).
2. Identify its organisational security tier (`Public`, `Internal`, `Confidential`, or `Restricted`) and name one column you would drop or anonymise before asking an AI assistant for Python help.

### Formative check 1.01

1. **[Apply]** A teammate exports 1,200 customer support chat transcripts (free text) alongside customer account numbers and email addresses. How should you classify the chat text and what governance rule applies before using an external AI assistant?
   - A) Structured quantitative data; paste sample rows directly into any public chatbot.
   - B) Unstructured qualitative data; treat the export as Confidential/Restricted and never paste personal or sensitive data into unapproved AI tools.
   - C) Structured qualitative data; convert it to an Excel workbook first so privacy rules no longer apply.
   - D) Unstructured quantitative data; delete the text and keep only customer account numbers.
   - **Correct answer:** B. Free-text chat transcripts are unstructured qualitative data, and account numbers/email addresses are personal identifiers requiring Confidential/Restricted handling.

2. **[Understand]** You need to clean 450,000 rows of nested JSON service logs every Monday morning and produce a clean summary table for a Power BI dashboard. Which tool combination best fits the Access–Process–Store–Output cycle?
   - A) Open the JSON file manually in Excel and copy rows into PowerPoint.
   - B) Use a reproducible Python script to parse, validate, and output clean tabular data for Power BI.
   - C) Paste the full 450,000-row JSON file into an LLM chat window each Monday.
   - D) Store the raw JSON inside a Python comment block.
   - **Correct answer:** B. Python handles nested JSON and large row counts reliably, leaving Power BI to focus on interactive dashboarding.

---

## Section 1.02: Development environment—Miniconda, VS Code, Jupyter, and Git basics (45 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Remember]** Distinguish Python 3 (the programming language) from Miniconda, VS Code, and Jupyter Notebooks (`S7`).
- **[Understand]** Explain how the local Jupyter client–server–kernel architecture executes code and why shared cell memory requires `Restart & Run All` checks (`S7`, `B3`).
- **[Apply]** Use Jupyter Command/Edit modes, keyboard shortcuts, Markdown formatting, and core Git commands (`git status`, `git add`, `git commit`, `git diff`, `git log`, `.gitignore`) to maintain reproducible work (`S7`, `B3`).

### Python 3 vs the development environment (refreshed from 1-01)

Before opening any tools, map each unfamiliar name to an everyday equivalent:
- **Python 3** = *The language itself* (like English—the grammar and vocabulary you write).
- **VS Code** = *The word processor* (like Microsoft Word—the editor where you write files, view folders, and open a terminal).
- **Miniconda (`conda`)** = *A separate labelled toolbox per project* so installing a new package for one project never breaks an older one.
- **Jupyter Notebook (`.ipynb`)** = *An interactive lab notebook* mixing formatted notes and runnable code blocks on one page.

A common early confusion is treating Python and Jupyter as the same thing:
- **Python 3** is the programming language (created by Guido van Rossum and maintained by the Python Software Foundation). Legacy **Python 2** reached end-of-life in 2020 and is defunct; this programme uses **Python 3.11+**, which runs equally well from terminal scripts (`.py`), automated pipelines, or notebooks (`.ipynb`).
- **Miniconda (`conda`)** manages isolated Python environments and package versions (see the [Conda documentation](https://docs.conda.io)). Creating a dedicated environment (`conda create -n l4-da python=3.11`) stops a library upgrade on Project B from breaking Project A ("it works on my machine" syndrome).
- **VS Code** is your primary code editor inside the programme's Virtual Machine (VM), giving you `.py` and `.ipynb` editing, an integrated terminal, Git source control, and optional approved AI coding assistance in one window.
- **Jupyter Notebooks (`.ipynb`)** combine runnable code cells, narrative Markdown cells, and visual outputs for exploratory analysis (see the [Project Jupyter documentation](https://docs.jupyter.org/en/latest/)).

### How Jupyter works under the hood (from 1-01)

Think of the **Python kernel and RAM** as a **dry-erase whiteboard**: every time you run a cell, Python writes variables onto the whiteboard in temporary memory. Clicking **Restart & Run All** wipes the whiteboard completely clean and re-runs your notebook from cell 1 in order.

When you run a Jupyter Notebook inside your VM, four local components communicate without sending your files to external servers:
1. **Interface (VS Code or web browser):** Where you type code and read rendered outputs.
2. **Jupyter server:** Runs on `localhost` inside your VM, routing messages between the interface and Python.
3. **Python kernel:** The active Conda Python 3.11 process that executes your code and keeps variables in shared RAM.
4. **Files on disk:** Your `.ipynb` notebook, `.py` modules, and `.csv`/`.json` datasets saved in your project folder.

### Essential Jupyter modes, shortcuts, Markdown, and kernel controls (from 1-01)

Jupyter operates in two distinct modes:
- **Edit mode** (green or active cursor inside a cell): You are typing Python code or Markdown text. Press `Esc` to exit to Command mode.
- **Command mode** (blue border / cell selected): Keyboard shortcuts act on cells rather than typing characters inside them. Press `Enter` to re-enter Edit mode.

| Shortcut | Mode | Effect |
| --- | --- | --- |
| `Shift + Enter` | Edit or Command | Run the current cell and advance to the next cell |
| `a` / `b` | Command | Insert a new cell **above** (`a`) or **below** (`b`) |
| `d d` | Command | Delete the currently selected cell |
| `m` / `y` | Command | Convert cell to **Markdown** (`m`) or **Code** (`y`) |
| `l` | Command | Toggle line numbers inside code cells |

**Markdown cells** turn your notebook into a readable analytical report:
- Use `#` through `######` for headings (`# Title`, `## Section`, up to six levels).
- Format emphasis with `**bold**` and `*italic*`, inline code with `` `variable` ``, and fenced code blocks with triple backticks (```` ``` ````).
- Create numbered lists (`1.`) or bulleted lists (`-` or `*`), add clickable links (`[Python docs](https://docs.python.org/3/)`), and leave a **blank line** between paragraphs so Markdown renders proper line breaks.

**Kernel controls for reliable debugging:**
- **Interrupt kernel:** Stops a cell stuck in an infinite loop or a very slow operation without losing variables already computed.
- **Restart kernel (and Run All):** Clears all variables from shared memory and executes every cell from top to bottom. Because Jupyter lets you run cell 10 before cell 2, an un-restarted notebook can pass locally while hiding deleted variables or out-of-order dependencies. Always run **Restart & Run All** before committing or sharing a notebook.

### Git basics for data analysts (`Intent 2026+`)

Think of Git like managing a neat desk of finished work:
- `git status`: *Take a quick photo of your desk* to see which files changed or are new.
- `git add <file>`: *Put the finished script into a mailing envelope* ready to save.
- `git commit -m "Message"`: *Seal and label the envelope* with a dated note in your project history.
- `.gitignore`: *Stick a "Do Not Photograph" note* over private `.csv` datasets and `.env` passwords so they never go into Git history.

Git tracks labelled snapshots (**commits**) of your code over time so you can inspect changes, revert mistakes, and collaborate safely (see the [Git documentation](https://git-scm.com/doc)):

| Command | Purpose | When to run it |
| --- | --- | --- |
| `git status` | Shows modified, untracked, and staged files | Before and after every edit session |
| `git diff` | Displays line-by-line code changes not yet staged | Before staging, to inspect every edit |
| `git add <file>` | Moves a file into the staging area for the next snapshot | Once a logical change is verified |
| `git commit -m "Message"` | Saves a permanent, labelled snapshot in local history | After running tests or `Restart & Run All` |
| `git log --oneline` | Lists recent commit snapshots and messages | When reviewing project history or reverting |

**Protecting data and secrets with `.gitignore`:** Never commit raw `Confidential` or `Restricted` CSV/JSON datasets, API keys, or `.env` credential files into Git. Add patterns such as `data/raw/`, `*.csv`, `.env`, and `.ipynb_checkpoints/` to a `.gitignore` file on day one so Git tracks your **code** while keeping sensitive **data** safely outside version history.

**3-command Terminal Quick-Check (try this in VS Code's terminal):**

```text
conda activate l4-da      # Expected: prompt prefix changes from (base) to (l4-da)
python --version          # Expected: Python 3.11.x
git status                # Expected: "On branch main" (or repo status list)
```

```mermaid
flowchart TB
    subgraph VM["Local Virtual Machine (VM) and Jupyter architecture"]
        direction LR
        UI["VS Code or Browser<br/>Edit Mode vs Command Mode"] <-->|"localhost"| SRV["Jupyter Server<br/>Local process only"]
        SRV <-->|"Executes cells"| KRN["Conda Python 3.11 Kernel<br/>Shared variable memory"]
        KRN <-->|"Read and write"| DISK["Files on Disk<br/>.ipynb, .py, .csv, .json"]
    end

    subgraph GIT["Git local version control"]
        direction LR
        WT["Working Tree<br/>Modified scripts"] -->|"git add"| STG["Staging Area<br/>Selected changes"]
        STG -->|"git commit -m"| HIS["Commit History<br/>Labelled snapshots"]
        IGN[".gitignore<br/>Excludes data, .env, secrets"] -.->|"Blocks tracking"| WT
    end

    VM --> GIT
```

![Local Virtual Machine Jupyter architecture connected to Git staging, commits, and .gitignore](assets/diagrams/02-jupyter-and-git-architecture.png)

### Explainer video script 1: Navigating Miniconda, VS Code, Jupyter, and Git (3 minutes)

- **0:00–0:45 (Environment check):** Open the VS Code integrated terminal inside the VM and run `conda activate l4-da` followed by `python --version`. Explain why isolating packages in `conda` prevents version clashes across modules.
- **0:45–1:45 (Jupyter architecture and shortcuts):** Open a sample `.ipynb` notebook, point out the `localhost` kernel selector (`Python 3.11 (l4-da)`), press `Esc` then `b` and `m` to add a Markdown heading, and run cells with `Shift + Enter`. Intentionally run cell 4 before cell 2 to show how out-of-order state fools analysts, then run **Restart & Run All** to catch the hidden `NameError`.
- **1:45–3:00 (Git snapshot and `.gitignore`):** Show a `.gitignore` file excluding `*.csv` and `.env`, then run `git status`, `git diff`, `git add notebook.ipynb`, `git commit -m "Add verified summary cell"`, and `git log --oneline`. Reinforce: track code, never raw customer data.

### Workplace reflection 1.02

Have you ever sent a spreadsheet or script to a colleague only for it to fail on their machine, or accidentally overwritten a working formula? Describe how a named `conda` environment, `Restart & Run All`, and a `.gitignore`-protected Git commit would prevent that failure in your current team.

### Formative check 1.02

1. **[Understand]** Code cells in a Jupyter Notebook share memory, and cell 2 relies on a variable you created earlier in cell 10 before reordering cells. What should you do before committing or sharing the notebook?
   - A) Save the file as-is because Jupyter already cached the cell outputs.
   - B) Restart the kernel and run all cells from top to bottom to verify clean sequential execution.
   - C) Switch cell 10 from Code mode to Markdown mode so the error disappears.
   - D) Upgrade from Python 3 to Python 2.
   - **Correct answer:** B. Restarting the kernel clears stale variables from RAM and proves the notebook runs cleanly top-to-bottom.

2. **[Apply]** You are about to run `git add .` in a folder containing `clean_orders.py`, `customer_pii.csv` (Confidential), and `.env` (API credentials). Which action must happen first?
   - A) Commit `customer_pii.csv` first so teammates have the raw data in Git history.
   - B) Add `*.csv` and `.env` to `.gitignore`, run `git status` to verify they are ignored, and stage only `clean_orders.py`.
   - C) Delete `clean_orders.py` and keep only the `.env` file.
   - D) Run `git log` to encrypt the CSV automatically.
   - **Correct answer:** B. `.gitignore` and `git status` prevent sensitive data and secrets from entering permanent Git commit history.

---

## Section 1.03: Python fundamentals—operators, variables, errors, control flow, functions, and file I/O (75 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Apply]** Use mathematical, comparative, and boolean operators (`and`, `or`, `not`), variables, and core types (`int`, `float`, `str`, `bool`) accurately (`S7`).
- **[Analyse]** Diagnose common Python exceptions (`NameError`, `TypeError`, `SyntaxError`, `ValueError`, `KeyError`, `FileNotFoundError`, `ZeroDivisionError`) and handle runtime failures with `try/except` (`S7`, `S8`).
- **[Apply]** Write readable, PEP 8/PEP 257-compliant code combining `if/elif/else`, `for` loops, `def`, `lambda` (including `sorted(..., key=...)`), `pathlib.Path`, `with open()`, `csv.DictReader`, and `json` (`S7`, `S8`).

### Step A: Your first 5 lines of Python

Before looking at tables of operators or file loaders, read and run these five simple lines. Think of each **variable** (`order_count`, `unit_price`) as a **labelled storage box** holding one value in memory (following PEP 8 `snake_case` naming rules—no spaces and never starting with a digit, because `1num` raises a `SyntaxError`):

```python
print("Hello, Severn Valley!")  # Prints: Hello, Severn Valley!
order_count = 3
unit_price = 12.50
total_cost = order_count * unit_price
print("Total:", total_cost, "| Type:", type(total_cost))  # Prints: Total: 37.5 | Type: <class 'float'>
```

Notice three beginner essentials right away:
- `print(...)` displays text or numbers on screen for a human to read.
- `=` puts a value into a labelled box (`order_count = 3`).
- `type(...)` tells you whether the value inside the box is a whole number (`int`), decimal (`float`), text (`str`), or true/false flag (`bool`).

### Step B: Operators, variables, casting, and a critical boolean fix (from 1-02)

An **expression** combines values and **operators** so Python evaluates it to a single result:
- **Mathematical operators:** `+` (addition), `-` (subtraction), `*` (multiplication), `/` (true division, always returns `float`), `//` (integer floor division), `%` (remainder/modulo), `**` (exponent/power). Compound assignment such as `x -= 5` or `x += 1` updates a variable in place.
- **Comparative operators (return `True` or `False`):** `>` (greater than), `<` (less than), `==` (equal to), `!=` (not equal), `>=`, `<=`. Never confuse single `=` (**put a value into a box**: `rate = 0.2`) with double `==` (**ask a True/False question**: `rate == 0.2`).
- **Boolean (logical) operators:** `and` (True only if both sides are True), `or` (True if at least one side is True), `not` (inverts True/False). For example, `89 != 45 and "dog" != "cat"` evaluates to `True`, and `4 < 3 or True` evaluates to `True`.
  - **Important correction to legacy notes:** Legacy handout `1-02` informally placed `(&)`, `(|)`, and `(!)` alongside `and`, `or`, and `not`. In core Python, **always use `and`, `or`, and `not`** for boolean logic: `&` and `|` are bitwise integer operators (later overloaded by `pandas` for Series masks), and standalone `!` raises a `SyntaxError` in Python!

```text
# DEFECTIVE (legacy 1-02 misconception — do NOT use `!` in Python):
if !is_valid:   # Raises SyntaxError! Use `if not is_valid:` instead.
```

| Data type | Description | Examples | Casting / inspection |
| --- | --- | --- | --- |
| **Integer (`int`)** | Whole number (positive, negative, or zero) | `7`, `8900`, `-3` | `int("42") -> 42` |
| **Float (`float`)** | Decimal / floating-point number | `3.546`, `-0.23`, `2.0` | `float("5.95") -> 5.95` |
| **String (`str`)** | Text enclosed in matching `'...'` or `"..."` quotes | `"cat"`, `"123.0"` | `str(42) -> "42"` |
| **Boolean (`bool`)** | Logical truth value | `True`, `False` | `bool(0) -> False` |

Check any value's type at runtime with `type(x)`. Remember that `input()` (and values read from CSV files) always starts as text (`str`), so arithmetic requires explicit **casting** (`int()` or `float()`). **Predict the output** of these two lines before running them:

```python
text_join = "1" + "3"            # Joining two strings sticks the text together
number_sum = int("1") + int("3") # Casting to int first performs arithmetic
assert text_join == "13"
assert number_sum == 4
print("Text:", text_join, "| Numbers:", number_sum)  # Prints: Text: 13 | Numbers: 4
```

### Step C: Control flow—`if/elif/else` and `for` loops (from 1-04)

Data pipelines process messy inputs row by row (missing IDs, zero quantities, negative refunds). Python provides two core control-flow tools (see the [Python Control Flow tutorial](https://docs.python.org/3/tutorial/controlflow.html)):
- **`if / elif / else`:** Routes execution based on mutually exclusive conditions (just like nested `IF()` formulas in Excel). Notice that `elif` must always precede `else`, and Python supports readable chained comparisons such as `elif 0 < score < 20:`.
- **`for` loops:** Repeats the same indented block cleanly for every item in a list, dictionary, `range()`, or open file without copy-pasting code.

Start with a 5-line loop to see indentation in action (every line indented by 4 spaces under `for` runs once per item):

```python
for day_total in [45.0, 0.0, -10.0]:
    if day_total >= 0:
        print("Keep:", day_total)   # Prints Keep: 45.0, then Keep: 0.0
    else:
        print("Skip:", day_total)   # Prints Skip: -10.0
```

Now combine `if/elif/else`, `for`, and a simple zero-denominator check to summarise a list of scores:

```python
scores = [18, -2, 0, 25]
valid_total = 0
valid_count = 0

for score in scores:
    if score >= 20:
        label = "large"
        valid_total += score
        valid_count += 1
    elif 0 < score < 20:
        label = "standard"
        valid_total += score
        valid_count += 1
    elif score == 0:
        label = "zero"
        valid_count += 1
    else:
        label = "invalid (skipped)"
    print(f"score={score} -> {label}")

if valid_count > 0:
    mean_score = valid_total / valid_count
else:
    mean_score = 0.0
assert round(mean_score, 2) == 14.33
print(f"Valid mean: {mean_score:.2f}")  # Prints: Valid mean: 14.33
```

### Step D: Reading tracebacks, `try/except`, functions (`def`, `lambda`), and File I/O

#### Common Python errors and targeted `try/except` handling (from 1-02 + 3.0 expansion)

Reading a Python traceback from the **bottom line upwards** tells you the exception type, message, and exact line number (see the [Python Errors and Exceptions tutorial](https://docs.python.org/3/tutorial/errors.html)):

| Error type | Meaning | Typical workplace cause |
| --- | --- | --- |
| `SyntaxError` | Code violates Python grammar and cannot run | Missing quote/colon/bracket, `3 = num`, or using `!` instead of `not` |
| `NameError` | Variable or function name is undefined | Typo (`print(num)` when variable is `nums`) or un-run notebook cell |
| `TypeError` | Operation applied to an incompatible type | Adding `"5" + 3` without casting `"5"` to `int("5")`, or calling `float(None)` |
| `ValueError` | Right type (`str`), invalid value for conversion | Calling `float("N/A")` on a dirty CSV cell |
| `KeyError` | Dictionary key does not exist | Accessing `row["revenue"]` when the column header is `"Revenue"` |
| `FileNotFoundError` | Path does not exist on disk | Wrong relative path or missing export file |
| `ZeroDivisionError` | Dividing by `0` | Calculating an average when `count == 0` |

Rather than letting one malformed row or empty filter crash an entire pipeline, wrap risky conversions in **targeted `try/except` blocks** naming the exact exception you expect. Never write a **bare `except:`** (catching with no error name) because it silently hides typos and genuine bugs!

```python
raw_cell = "N/A"
try:
    parsed = float(raw_cell)
except ValueError:
    parsed = None
assert parsed is None
print("Safely handled invalid cell ->", parsed)  # Prints: Safely handled invalid cell -> None
```

#### Functions (`def`, `lambda`), imports, comments, PEP 8, and PEP 257 (from 1-03 & 1-07)

- **Calling functions with `()`:** Brackets `()` execute a function (`len("xyz") -> 3`, `min()`, `sum()`, `print()`). Referring to `len` without `()` only returns the function object.
- **Positional vs keyword arguments:** You can pass arguments by position (`round(9.8765, 3)` -> `9.877`) or by parameter name in any order (`round(ndigits=3, number=9.8765)` -> `9.877`). Also note that in Python 3, `round(23.0)` with no `ndigits` returns an `int` (`23`).
- **`return` vs `print()`:** `print()` displays text on screen for a human; `return` hands a computed value back to your program so another variable or function can reuse it. Avoid deep one-line chaining like `print(round(float(input().strip()), 2))` when clear intermediate variables make debugging easier.
- **DRY (`Don't Repeat Yourself`):** Define reusable functions with `def`, descriptive **parameters** (the placeholders in the definition), and **arguments** (the actual values passed at call time).
- **Automated sanity checks with `assert`:** Writing `assert double(4) == 8` tells Python to verify the result automatically; if true, it stays quiet, and if false, it stops loudly with an `AssertionError`.

Start with a gentle 3-line `def` function and an `assert` check:

```python
def double(x: float) -> float:
    """Return twice the input number."""
    return x * 2


assert double(4) == 8
print("Double of 4 is:", double(4))  # Prints: Double of 4 is: 8
```

Now combine `def`, `return`, and targeted `try/except` in two practical data-cleaning helpers. Notice three helpful syntax details:
- **`float | None`** is a type hint meaning the function returns *either* a decimal number (`float`) *or* `None` when a value cannot be parsed.
- **`.strip()`** removes leading and trailing spaces from text—just like Excel's `TRIM()` function.
- **`is None`** checks safely whether a value is literally `None`.

```python
def safe_average(total: float, count: int) -> float:
    """Return the arithmetic mean, returning 0.0 when count is zero."""
    try:
        return total / count
    except ZeroDivisionError:
        return 0.0


def parse_amount(raw_value: str) -> float | None:
    """Parse a numeric string into a float, returning None if invalid."""
    try:
        return float(raw_value.strip())
    except (ValueError, AttributeError):
        return None


assert safe_average(150.0, 3) == 50.0
assert safe_average(150.0, 0) == 0.0
assert parse_amount(" 42.50 ") == 42.5
assert parse_amount("N/A") is None
print("Error-handling checks passed.")  # Prints: Error-handling checks passed.
```

- **`lambda` helper expressions:** A `lambda` is a tiny 1-line anonymous helper function used inside `sorted()`, `min()`, or `max()`—an optional shorthand for a 2-line `def` (for example, `lambda r: r["value"]` simply means "given a record `r`, return `r['value']`"). Avoid assigning `lambda` to variables when `def` is clearer.
- **Top-of-file imports and style guides:** Place `import` statements (`import math`, `from pathlib import Path`, or `from random import randint` for the `1-06` stretch exercise) at the top of your script or notebook. Follow [PEP 8](https://peps.python.org/pep-0008/) (4-space indentation, `snake_case`, clear spacing) and [PEP 257](https://peps.python.org/pep-0257/) (imperative `"""..."""` docstrings). Explain *why* a non-obvious decision was made in `#` comments, not what the syntax already shows.
  - **Legacy fix (`1-03` p. 19):** The legacy handout showed an average example referencing `values` in one line and `len(numbers)` in the next, which would raise a `NameError`. Keep parameter and variable names consistent:

```python
def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of values, or 0.0 if the list is empty."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def smaller(a: float, b: float) -> float:
    """Return the smaller of two numbers."""
    return min(a, b)


records = [
    {"item": "monitor", "value": 189.00},
    {"item": "cable", "value": 5.95},
    {"item": "dock", "value": 74.50},
]
by_value = sorted(records, key=lambda r: r["value"])
mean_val = round(calculate_mean([r["value"] for r in records]), 2)
assert by_value[0]["item"] == "cable" and mean_val == 89.82
print("Lowest item:", by_value[0]["item"], "Mean:", mean_val)  # Prints: Lowest item: cable Mean: 89.82
```

#### File I/O: `pathlib.Path`, `with open()`, `csv`, and `json` (`S7`, `S8`)

Hard-coding data inside scripts does not scale to real workplace exports. Use Python's standard library ([`pathlib`](https://docs.python.org/3/library/pathlib.html), [`csv`](https://docs.python.org/3/library/csv.html), [`json`](https://docs.python.org/3/library/json.html), and [Tutorial Ch. 7](https://docs.python.org/3/tutorial/inputoutput.html)) with `with open(..., encoding="utf-8")` context managers so Python closes files automatically even if an exception occurs:
- Catch `TypeError` alongside `ValueError` and `KeyError`, because `csv.DictReader` sets missing trailing fields on **ragged rows** (rows with fewer columns than the header) to `None`, so `float(None)` raises `TypeError`.
- In self-contained examples below, `tempfile.TemporaryDirectory()` creates a **temporary scratch folder** that Python deletes automatically when the `with` block finishes—so practice runs never clutter your workspace.

```python
import csv
import json
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp_dir:
    base = Path(tmp_dir)
    csv_path = base / "orders.csv"
    json_path = base / "summary.json"

    # Write a realistic UTF-8 CSV sample (including a malformed value and a ragged row)
    csv_path.write_text(
        "order_id,region,amount\n101,North,42.50\n102,South,bad_value\n103,North,0\n104,East\n",
        encoding="utf-8",
    )

    valid_total = 0.0
    valid_count = 0
    skipped_rows = 0

    try:
        with open(csv_path, mode="r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                try:
                    amount = float(row["amount"])
                except (ValueError, KeyError, TypeError):
                    # csv.DictReader sets missing trailing fields on ragged rows to None -> float(None) raises TypeError
                    skipped_rows += 1
                    continue
                if amount >= 0:
                    valid_total += amount
                    valid_count += 1
    except FileNotFoundError:
        print(f"Missing input file: {csv_path}")

    try:
        mean_amount = round(valid_total / valid_count, 2)
    except ZeroDivisionError:
        mean_amount = 0.0

    summary = {
        "valid_rows": valid_count,
        "skipped_rows": skipped_rows,
        "mean_amount": mean_amount,
    }
    with open(json_path, mode="w", encoding="utf-8") as out_handle:
        json.dump(summary, out_handle, indent=2)

    loaded = json.loads(json_path.read_text(encoding="utf-8"))
    assert loaded["valid_rows"] == 2 and loaded["skipped_rows"] == 2
    print("File I/O summary:", loaded)  # Prints: File I/O summary: {'valid_rows': 2, 'skipped_rows': 2, 'mean_amount': 21.25}
```

```mermaid
flowchart TD
    START["Define file path<br/>pathlib.Path('data.csv')"] --> TRY["try: with open(...) + csv.DictReader"]
    TRY --> LOOP["for row in reader:"]
    LOOP --> COND{"if amount is None or amount < 0<br/>elif amount == 0<br/>else valid record"}
    COND -->|"Valid"| AGG["Accumulate totals and count"]
    COND -->|"Missing or negative"| SKIP["Log warning and skip row"]
    AGG --> DONE{"More rows?"}
    SKIP --> DONE
    DONE -->|"Yes"| LOOP
    DONE -->|"No"| DIV["safe_average(total, count)"]

    TRY -.->|"FileNotFoundError"| E1["Handle missing file cleanly"]
    LOOP -.->|"ValueError or KeyError"| E2["Handle malformed number or column"]
    DIV -.->|"ZeroDivisionError"| E3["Return 0.0 safely"]
```

![Resilient file I/O control-flow loop with if/elif/else routing and targeted try/except handlers](assets/diagrams/03-control-flow-and-error-handling.png)

### Explainer video script 2: Reading messy CSVs with `try/except` and clean functions (4 minutes)

- **0:00–1:00 (Reading tracebacks backwards):** Trigger a deliberate `TypeError` and `ValueError` in VS Code, highlighting the bottom exception line and line number. Contrast `and`/`or`/`not` against invalid `!`.
- **1:00–2:30 (`with open`, `csv.DictReader`, and `try/except`):** Step through opening a CSV using `pathlib.Path` and `encoding="utf-8"`. Show how one `"bad_value"` string triggers `ValueError` inside the loop without crashing valid rows, and how `safe_average()` catches `ZeroDivisionError`.
- **2:30–4:00 (PEP 8, PEP 257, `return`, and `lambda`):** Refactor inline maths into a documented `def` function with `return`, then sort a list of records using `sorted(..., key=lambda r: r["value"])`.

### Workplace reflection 1.03

Identify a recurring manual check or spreadsheet formula in your team (for example calculating average handle time, flagging negative balances, or cleaning exported CSV dates). Which exceptions (`ValueError`, `KeyError`, `ZeroDivisionError`, `FileNotFoundError`) could break a naive script on your real data, and how would you guard each one?

### Formative check 1.03

1. **[Apply]** What is the printed output of `x = 0`, `for i in range(0, 5): x += i`, `print(x)`?
   - A) `0`
   - B) `4`
   - C) `10`
   - D) `15`
   - **Correct answer:** C. `range(0, 5)` produces `0, 1, 2, 3, 4`, whose sum is `10`.

2. **[Analyse]** A script reads `"amount"` strings from `csv.DictReader` and fails midway through row 418 with `ValueError: could not convert string to float: 'pending'`. Which change preserves valid rows while keeping unexpected errors visible?
   - A) Wrap the `float(row["amount"])` cast inside `try: ... except ValueError:` and log/skip malformed rows.
   - B) Wrap the entire script in a bare `except: pass`.
   - C) Replace `float()` with `int()` so `'pending'` converts automatically.
   - D) Use `!` instead of `not` in the `if` statement.
   - **Correct answer:** A. Targeting `ValueError` isolates malformed cell values cleanly without silencing unrelated bugs.

3. **[Understand]** Why does `def total_after_tax(price): print(price * 1.2)` break when you write `invoice = total_after_tax(50) + 10`?
   - A) Because `50` must be passed as a string.
   - B) Because `print()` displays output to the screen and returns `None`, rather than returning a `float` via `return`.
   - C) Because `lambda` is required for multiplication.
   - D) Because PEP 8 forbids arithmetic inside functions.
   - **Correct answer:** B. Without `return`, a function returns `None`, causing `None + 10` to raise `TypeError`.

---

## Section 1.04: Data structures—from lists, tuples, and dictionaries to tables, arrays, and trees (50 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Understand]** Compare Python's core data structures (`list`, `tuple`, `dict`, and `numpy.array`) by ordering, indexing, mutability, and type constraints (`K6`, `S7`).
- **[Apply]** Manipulate lists, tuples, dictionaries, and nested lists of dictionaries accurately, avoiding legacy pitfalls such as `.remove()` first-match behaviour and invalid dict syntax (`S7`).
- **[Analyse]** Map concrete Python structures to abstract analytical structures—sequences, records, SQL/`pandas` tables, and hierarchical trees (`K6`, `S7`).

### Core Python collections (from 1-05 & 2-01)

Storing each field in a separate variable (`item_1`, `item_2`, `item_3`) breaks down as soon as datasets grow. Map Python's four core collections to everyday objects first:

| Structure | Everyday analogy |
| --- | --- |
| **List (`list`)** | A **numbered shopping list** you can add to, edit, or cross items off |
| **Tuple (`tuple`)** | A **sealed/locked GPS coordinate card**—ordered like a list, but impossible to alter accidentally |
| **Dictionary (`dict`)** | A **labelled filing cabinet**—you pull out a folder by its name tag (`"amount"`), not its slot number |
| **NumPy Array (`np.array`)** | A **strict numeric spreadsheet column** where every cell holds the same number type for fast bulk maths |

Python provides these four core collections in detail (see the [Python Data Structures tutorial](https://docs.python.org/3/tutorial/datastructures.html) and [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)):

| Structure | Syntax example | Ordered? | Indexed by | Mutable? | Data types & best use |
| --- | --- | --- | --- | --- | --- |
| **List (`list`)** | `["apple", False, 8, 8.6]` | Yes | Zero-based position (`0, 1, ...`) | Yes | Mixed types; ordered sequences that grow or shrink |
| **Tuple (`tuple`)** | `(51.5074, -0.1278)` | Yes | Zero-based position (`0, 1, ...`) | **No** (immutable) | Fixed coordinates, dates, or read-only pairs |
| **Dictionary (`dict`)** | `{"name": "Ada", "role": "analyst"}` | **Insertion-ordered (Python 3.7+)** | **Unique keys** | Yes | Labelled mixed-type records; fast key lookup |
| **NumPy Array (`np.array`)** | `np.array([2, 3, 5])` | Yes | Zero-based position (`0, 1, ...`) | Yes (element values) | **Single homogeneous type**; compact memory and fast vectorised maths |

**Three essential caveats:**
1. **Dictionary ordering (updating legacy `2-01`):** Older Python 2 / pre-3.7 materials described dictionaries as "unordered". Since Python 3.7, dictionaries preserve **insertion order**, while still being accessed by **key** (not numeric position) and requiring **unique keys** (duplicate values are fine; duplicate keys overwrite the earlier value).
2. **List `.remove()` removes only the first match:** Calling `items.append(x)` adds one element, `items.extend([x, y])` (or `+=`) appends multiple elements, and `items.remove(1)` deletes only the **first** occurrence of `1`, raising `ValueError` if `1` is absent. Use `len()`, `min()`, and `sum()` for quick list summaries.
3. **NumPy homogeneity vs Python lists:** A Python `list` can hold mixed types (`[1, "uk", True]`), whereas a `numpy.array` stores elements of **one** uniform type in contiguous memory so vectorised operations (such as `prices * 1.2`) run across thousands of numbers without a Python `for` loop.

```python
import numpy as np

# List operations and first-match .remove() behaviour
tags = ["urgent", "billing", "urgent"]
tags.append("vip")
tags.extend(["uk", "portal"])
tags.remove("urgent")  # Removes only the first "urgent"
assert tags == ["billing", "urgent", "vip", "uk", "portal"]

# Tuple immutability protects fixed pairs
london_coords = (51.5074, -0.1278)

# NumPy homogeneous array with vectorised arithmetic
net_prices = np.array([10.0, 25.0, 40.0])
gross_prices = net_prices * 1.20
assert list(gross_prices) == [12.0, 30.0, 48.0]
print("Tags:", tags, "| Coords:", london_coords, "| Gross:", gross_prices)
# Prints: Tags: ['billing', 'urgent', 'vip', 'uk', 'portal'] | Coords: (51.5074, -0.1278) | Gross: [12. 30. 48.]
```

### Abstract data structures, nesting, and blurred edges (from 2-02)

Concrete Python objects represent broader **abstract data structures** used across analytics, SQL databases, and APIs:
- **Table (Rows × Columns/Fields):** Each row is an observation and each column is a named field. In `M02: Data Manipulation`, you will load tables directly into `pandas` DataFrames (see [10 Minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html))—the exact same relational mental model as a SQL table.
- **Record:** Related mixed-type fields describing one entity—for example `{"name": "Catherine Morland", "age": 17, "city": "Bath"}`. Python `dict` objects model records cleanly.
- **Nesting (List of Dictionaries):** Combining a `list` of `dict` records represents an entire table in pure Python and matches standard JSON API responses.
  - **Syntax fix from legacy `2-02` p. 18:** Legacy Articulate slide `2-02` contained `'value'=5.95` inside a dictionary literal, which raises a `SyntaxError`. Always use a colon `:` between key and value (`'value': 5.95`). Start with a clear 3-line `for` loop to add up `"value"` fields, then compare it with Python's 1-line `sum(...)` shortcut:

```python
expenses = [
    {"ID": 1, "type": "miscellaneous", "value": 5.95},
    {"ID": 2, "type": "groceries", "value": 30.24},
    {"ID": 3, "type": "electronics", "value": 59.99},
]

# Step 1: Beginner-friendly explicit for loop
total_loop = 0.0
for expense in expenses:
    total_loop += expense["value"]

# Step 2: Equivalent 1-line generator shortcut
total_spend = sum(expense["value"] for expense in expenses)

assert round(total_loop, 2) == round(total_spend, 2) == 96.18
print(f"Total expenses: £{total_spend:.2f}")  # Prints: Total expenses: £96.18
```

**Blurred edges:** There is no single "best" data structure. Analysts routinely convert between concrete forms—for instance, loading rows from a SQL table or CSV into a `list` of `dict` records, extracting one numeric column into a `numpy.array` for fast statistics, and exporting nested JSON trees for a web dashboard.

```mermaid
flowchart TB
    subgraph Concrete["Concrete Python structures"]
        direction LR
        N["numpy.array<br/>Single data type, vectorised<br/>np.array([2, 3, 5])"]
        T["tuple<br/>Ordered, 0-indexed, immutable<br/>(51.50, -0.12)"]
        L["list<br/>Ordered, 0-indexed, mutable<br/>[10, 'uk', True]"]
        D["dict<br/>Insertion-ordered, unique keys<br/>{'ID': 1, 'value': 5.95}"]
    end

    subgraph Abstract["Abstract analytical structures"]
        direction LR
        SEQ["Sequence or Vector<br/>Numeric or ordered series"]
        REC["Record<br/>Named mixed-type attributes"]
        JSON["Nested JSON (List of Dicts)<br/>API feeds and records"]
        TBL["Table (Rows x Columns)<br/>SQL and M02 pandas DataFrame"]
        JSON -->|"Normalised into rows"| TBL
    end

    N --> SEQ
    T --> SEQ
    D --> REC
    L --> JSON
    D --> JSON
```

![Mapping concrete Python structures to abstract analytical structures and M02 tables](assets/diagrams/04-data-structures-and-nesting.png)

### Hierarchical trees and tree walks (from 2-02 Figure 2.01)

A **tree** organises data into a hierarchy starting from a single **root node**, branching downwards through **parent** and **child** nodes to **leaf** nodes (such as folder structures, organisational charts, product taxonomies, or nested JSON). To reach node `D` in the classic `2-02` tree (`A` root branching to `B` and `C`, where `C` branches to `D` and `E`), you walk from the root downwards along the path **`A -> C -> D`**.

In Python, you can model that exact hierarchy as a nested dictionary and walk it by chaining keys (`tree["A"]["C"]["D"]`):

```mermaid
flowchart TD
    subgraph TreeWalk["Hierarchical tree walk: A -> C -> D (Fig 2.01)"]
        A["A (Root node)"] --> B["B (Child node)"]
        A ==>|"Step 1"| C["C (Parent / Branch)"]
        C ==>|"Step 2"| D["D (Target leaf node)"]
        C --> E["E (Leaf node)"]
    end

    subgraph DictTree["Nested Python dict / JSON representation"]
        J["tree = {<br/>  'A': {<br/>    'B': {},<br/>    'C': {'D': {}, 'E': {}}<br/>  }<br/>}<br/>Access: tree['A']['C']['D']"]
    end

    TreeWalk --- DictTree

    style A fill:#e0f2fe,stroke:#0284c7,stroke-width:2px
    style C fill:#e0f2fe,stroke:#0284c7,stroke-width:2px
    style D fill:#bbf7d0,stroke:#16a34a,stroke-width:3px
```

![Hierarchical tree walk A to C to D alongside its nested Python dictionary representation](assets/diagrams/05-hierarchical-tree-walk.png)

```python
org_tree = {
    "A": {
        "B": {},
        "C": {"D": {"team": "Analytics"}, "E": {}},
    }
}

# Step-by-step unpacking (each lookup steps one folder deeper)
level_a = org_tree["A"]
level_c = level_a["C"]
level_d = level_c["D"]
team_step = level_d["team"]

# Equivalent chained shortcut
team_chained = org_tree["A"]["C"]["D"]["team"]

assert team_step == team_chained == "Analytics"
print("Target team:", team_chained)  # Prints: Target team: Analytics
```

### Explainer video script 3: Choosing structures—from lists and dicts to NumPy and nested trees (4 minutes)

- **0:00–1:15 (Why single variables fail):** Show a script tracking three expenses manually, then refactor into a `list` of `dict` records (fixing the legacy `'value'=5.95` syntax typo to `'value': 5.95` live).
- **1:15–2:30 (Tuples, dicts, and NumPy arrays):** Demonstrate `tuple` immutability (`TypeError` on `.append()`), Python 3.7+ dictionary insertion order with unique keys, and why `np.array([10.0, 25.0]) * 1.2` outperforms looping over mixed lists.
- **2:30–4:00 (Trees and blurred edges):** Walk `A -> C -> D` in the nested `org_tree` dictionary and preview how a list of dicts converts straight into a `pandas` DataFrame in `M02` or a relational SQL table.

### Workplace reflection 1.04

Inspect one export you work with regularly (for example a CRM contact export, a finance ledger, or a JSON API payload). Which concrete Python structure (`list`, `tuple`, `dict`, `numpy.array`, or list of dicts) fits each part of that dataset, and where would a `tuple` protect critical reference values from accidental edits?

### Formative check 1.04

1. **[Understand]** Which statement about Python 3.11 dictionaries is accurate?
   - A) Dictionaries can hold duplicate keys as long as values are unique.
   - B) Dictionaries require unique keys, preserve insertion order, and allow duplicate values.
   - C) Dictionaries are immutable like tuples and raise `TypeError` when updated.
   - D) Dictionary elements are retrieved exclusively by numeric position (`0, 1, 2`).
   - **Correct answer:** B. Since Python 3.7, dictionaries maintain insertion order, enforce unique keys, allow duplicate values, and are mutable.

2. **[Remember]** A colleague claims a `numpy.array` can store strings, booleans, and floats as separate mixed types in the same way a Python `list` does without coercion. Is that true?
   - A) True—NumPy arrays preserve arbitrary mixed types in every element.
   - B) False—NumPy arrays are homogeneous (single data type), which enables compact memory layout and fast vectorised maths.
   - C) True—only tuples are homogeneous in Python.
   - D) False—NumPy arrays only store integers.
   - **Correct answer:** B. Unlike Python lists, NumPy arrays enforce a single uniform data type across all elements.

---

## Section 1.05: Foundational Generative AI and LLM landscape (35 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Understand]** Explain how Large Language Models (LLMs) generate outputs via next-token prediction and why they are probabilistic rather than deterministic (`K11`).
- **[Analyse]** Evaluate the core risks of Generative AI in data analysis—hallucinations, training bias, explainability gaps, outdated knowledge, and data leakage (`K11`, `S8`, `B3`).
- **[Evaluate]** Apply UK governance principles (UK GDPR, ICO AI guidance, GOV.UK AI Playbook, and UK Data Service anonymisation) before using any AI assistant (`K6`, `K11`, `S8`).

### How LLMs work: probabilistic tokens vs deterministic code (`K11`)

Classical Python scripts are **deterministic**: given identical inputs and explicit `if/else` or mathematical rules, a verified script produces the exact same output every single time.

**Large Language Models (LLMs)**—such as GPT, Claude, and Gemini—are **probabilistic**. Think of an LLM as **"autocomplete on steroids"**: during training on vast text and code corpora, it learns statistical patterns across **tokens** (words or sub-word fragments). When you enter a prompt, the model predicts the most plausible sequence of next tokens rather than querying a verified database or executing Python in its head—which is why it can sound completely confident while inventing a fake argument like `clean_na=True`.

This explains both why LLMs are useful and why unverified outputs are dangerous:

| Capability (where LLMs help) | Limitation / risk (where LLMs fail) | Analyst defence |
| --- | --- | --- |
| Drafting boilerplate `csv`/`json` loaders or `matplotlib` charts | **Hallucinations:** Inventing non-existent library parameters, file paths, or column names | Run every line in your `conda` environment; check official docs |
| Explaining unfamiliar Python tracebacks in plain English | **Silent logic bugs:** Producing syntactically valid code that miscalculates edge cases (e.g. dropping `0` or misusing `>=`) | Inspect logic and write `assert` / `pytest` checks (`S8`) |
| Summarising documentation or suggesting test cases | **Bias & explainability:** Reproducing skewed assumptions from training data without transparent business rules | Audit outputs against known domain benchmarks; avoid opaque black-box scoring |
| Accelerating syntax lookup across Python and SQL | **Outdated APIs & data privacy:** Suggesting deprecated methods or retaining sensitive prompts if unapproved | Pin Python 3.11+ versions in prompts and **never** paste PII or Confidential data |

```mermaid
flowchart TB
    subgraph Det["Deterministic Python execution"]
        direction LR
        D1["Known Inputs<br/>Clean CSV or JSON"] --> D2["Explicit Rules<br/>if/else, def, assert"]
        D2 --> D3["Reproducible Output<br/>Same input = same result"]
    end

    subgraph Prob["Probabilistic Generative AI (LLM)"]
        direction LR
        P1["Structured Prompt<br/>Role, schema, constraints"] --> P2["Next-Token Prediction<br/>Statistical sampling"]
        P2 --> P3["Plausible Draft Output<br/>Code or explanation"]
        P3 --> P4{"Risk Gates (K11, S8)"}
        P4 --> R1["Hallucinations<br/>Fake APIs or columns"]
        P4 --> R2["Bias and Opacity<br/>Unexplained logic"]
        P4 --> R3["Data Privacy<br/>UK GDPR and PII leaks"]
    end

    Det ~~~ Prob
```

![Contrast between deterministic Python execution and probabilistic LLM next-token prediction](assets/diagrams/06-deterministic-vs-probabilistic-ai.png)

### Responsible AI governance, UK GDPR, and keeping pace (`K11`, `S8`, `B3`)

Using AI responsibly in a UK workplace is governed by clear national standards:
- **Human control and accountability:** The [AI Playbook for the UK Government](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government) (which supersedes the withdrawn Generative AI Framework) states that organisations remain accountable for AI-assisted outputs—never delegate final analytical judgement to an unverified model.
- **UK GDPR and data minimisation:** Under [ICO Guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/), pasting identifiable customer records (`Confidential` or `Restricted`) into unapproved external chatbots risks unlawful data processing and third-party retention.
- **Anonymisation before prompting:** Following [UK Data Service anonymisation guidance](https://ukdataservice.ac.uk/learning-hub/research-data-management/anonymisation/), strip direct identifiers (names, emails, account IDs) and indirect identifiers (exact postcodes + rare dates of birth) before sharing schema descriptions—and use **schema-only** or synthetic dummy rows wherever possible.
- **Sustainability and compute awareness (`FSS1.9`):** Large LLM queries consume far more energy than running a local Python expression. Use deterministic Python (`sum()`, `len()`, `sorted()`) for routine arithmetic instead of prompting an LLM to add numbers.
- **Critical thinking, British Values, and Prevent:** Evaluate automated narratives sceptically—LLMs can amplify biased or manipulative claims (`Mutual respect` and `Prevent`). If you ever encounter concerning, unsafe, or extremist content in a learning or workplace context, escalate immediately to **`safeguarding@decoded.com`**.

Finally, **`B3`** (*"Takes responsibility for own learning and development, ensuring work and knowledge keeps pace with technological advances"*) means building durable Python fundamentals rather than outsourcing your thinking to Copilot: AI tools evolve every quarter, while core programming logic and verification discipline remain essential.

### Workplace reflection 1.05

Think about how AI assistants are currently permitted (or restricted) in your organisation. What happens if an analyst pastes a real customer CSV into a public LLM to "fix a quick bug", and what internal policy or anonymisation step prevents that risk in your team?

### Formative check 1.05

1. **[Understand]** Why can an LLM return two slightly different Python solutions—one accurate and one containing a non-existent `pandas` argument—when asked the same vague question twice?
   - A) Because LLMs run your local Python kernel in the background.
   - B) Because LLMs are probabilistic next-token predictors rather than deterministic rule engines or verified databases.
   - C) Because Python 3 dictionaries are unordered.
   - D) Because Git automatically edits prompts between runs.
   - **Correct answer:** B. Probabilistic token prediction generates statistically plausible text and can hallucinate APIs unless constrained and verified.

2. **[Evaluate]** An analyst wants help debugging a `KeyError` on a Confidential HR spreadsheet containing employee names, salaries, and NI numbers. Which approach complies with UK GDPR, ICO guidance, and UK Data Service anonymisation principles?
   - A) Paste the top 20 spreadsheet rows into a personal public chatbot to give full context.
   - B) Export the spreadsheet as JSON so it becomes unstructured and therefore exempt from UK GDPR.
   - C) Strip all real data and send only the anonymised traceback message plus a minimal synthetic dictionary schema to an approved enterprise AI tool.
   - D) Ask the LLM to calculate the payroll totals directly instead of writing Python.
   - **Correct answer:** C. Sharing only anonymised code and synthetic schema metadata protects personal data while keeping troubleshooting effective.

---

## Section 1.06: Prompt engineering, AI debugging, SQL bridge, and the verification framework (40 minutes)

### Learning objectives

By completing this section, you will be able to:
- **[Apply]** Construct structured, schema-only prompts containing role, context, constraints, and expected output format (`K12`, `S7`).
- **[Apply]** Compare a Python filtering/aggregation workflow against an equivalent early SQL (`sqlite3`) query (`S7`, `Intent 2026+`).
- **[Evaluate]** Execute the 4-step Human-in-the-Loop AI Verification & Audit Framework (`Inspect`, `Execute`, `Edge-test`, `Document`) with runnable `assert` tests to catch silent AI bugs (`K12`, `S8`, `B3`).

### Prompt design: context, structure, and specificity (`K12`)

Vague prompts (*"Write code to clean my sales file"*) force an LLM to guess column names, missing-value rules, and Python versions. Every technical prompt in your workflow should contain four explicit parts:

1. **Role and goal:** State who the assistant should act as and the exact task (*"Act as a senior Python data engineer writing a helper function for Python 3.11"*).
2. **Context (schema only—never raw PII):** List column names, expected types, sample **synthetic** values, and library constraints (*"Use Python standard library `csv` and `pathlib` only; columns are `order_id: str`, `amount: float | None`"*).
3. **Constraints and edge cases:** Specify what must **not** happen (*"Do not drop `amount == 0`; handle `None` and non-numeric strings gracefully; raise no `ZeroDivisionError`"*).
4. **Output format:** Request PEP 257 docstrings, type hints, and runnable `assert` verification tests.

### Debugging Python errors with Generative AI

When Python raises an exception, resist pasting an entire 150-line notebook:
1. Read the **bottom line** of the traceback (`KeyError: 'region'`) and the **line number**.
2. Extract only the 5–10 relevant lines, replace any real identifiers with dummy names, and send a focused debugging prompt (`PL-PY-01` below).
3. Ask for **(a)** the root cause in plain English, **(b)** the minimal fix, and **(c)** two edge cases to test afterwards.

### Early SQL bridge: Python vs SQLite (`S7`, `Intent 2026+`)

Across real analytics teams, Python and SQL work side by side: you often query relational tables with SQL (`SELECT`, `WHERE`, `GROUP BY`) and pass smaller aggregated outputs to Python for custom logic or reporting. Seeing both side-by-side early in `M01` prepares you for `M08: Data Architecture` and `M09: SQL and SparQL`.

**Excel analogy before reading the SQL code:**
- `sqlite3.connect(":memory:")` = Opening a **temporary scratchpad database in RAM** (disappears when closed).
- `CREATE TABLE orders (...)` = Writing the **column headers** on a blank sheet.
- `SELECT SUM(amount) FROM orders WHERE region = 'North'` = Running Excel's **`=SUMIFS(...)` or a PivotTable** filtered to `North`.
- `.fetchone()[0]` = Grabbing the **single summary number** from row 1, column 1 of the query result.

The runnable snippet below uses Python's built-in `sqlite3` library ([`sqlite3` docs](https://docs.python.org/3/library/sqlite3.html)) in memory (`:memory:`) to compare filtering and summing regional orders in pure Python vs SQL:

```python
import sqlite3

orders = [
    {"region": "North", "amount": 120.0},
    {"region": "South", "amount": 0.0},
    {"region": "North", "amount": 80.0},
]

# 1) Pure Python filter and sum
py_north_total = sum(row["amount"] for row in orders if row["region"] == "North")

# 2) Equivalent SQL query using built-in sqlite3 (in memory)
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE orders (region TEXT, amount REAL)")
conn.executemany(
    "INSERT INTO orders (region, amount) VALUES (:region, :amount)",
    orders,
)
sql_north_total = conn.execute(
    "SELECT SUM(amount) FROM orders WHERE region = 'North'"
).fetchone()[0]
conn.close()

assert py_north_total == sql_north_total == 200.0
print(f"Python total: £{py_north_total:.2f} | SQL total: £{sql_north_total:.2f}")
# Prints: Python total: £200.00 | SQL total: £200.00
```

### The 4-step human-in-the-loop AI verification and audit framework (`S8`)

Never trust an AI-generated script simply because it runs without raising a traceback. Apply this 4-step verification loop (aligned to [pytest assertion testing practices](https://docs.pytest.org/en/stable/getting-started.html)) to every AI output:

| Step | Action | Verification question |
| --- | --- | --- |
| **1. Inspect** | Read every line before executing | Are all imported libraries, column names, operators, and file paths real? |
| **2. Execute** | Run on a small, known sample in your Conda environment | Does it produce the exact hand-calculated expected answer? |
| **3. Edge-test** | Test `0`, `None`, empty lists `[]`, negative numbers, and duplicates using `assert` | Does the code handle boundary values without silent wrong answers? |
| **4. Document** | Log the prompt, constraints, and test results in your Prompt Library and commit via Git | Can a teammate or auditor trace what AI generated and how you verified it? |

```mermaid
flowchart TD
    P["Write Schema-Only Prompt<br/>Role, column types, constraints, no PII"] --> S1["1. Inspect<br/>Read every line, library, and column name"]
    S1 --> S2["2. Execute<br/>Run on a small, known sample in Conda"]
    S2 --> S3["3. Edge-Test<br/>Test 0, None, empty list, duplicates with assert"]
    S3 --> DEC{"All checks pass?"}
    DEC -->|"No: bug or silent drop"| FIX["Fix manually or re-prompt<br/>with anonymised traceback"]
    FIX --> S1
    DEC -->|"Yes"| S4["4. Document<br/>Save in Prompt Library and git commit"]
```

![4-step human-in-the-loop AI verification and audit workflow](assets/diagrams/07-ai-verification-workflow.png)

**Worked verification example—catching a silent `amount == 0` AI bug:** Imagine an AI assistant writes `if row.get("amount"):` to filter out missing values. On `[100.0, None]`, it passes! Yet in Python, `bool(0.0)` is `False` (**truthiness / falsy** evaluation), so `if row.get("amount"):` silently drops legitimate `£0.00` promotional or cancelled orders, inflating the average!

**Why `if amount:` tricks beginners (side-by-side trace):**

| `amount` value | `bool(amount)` (`if amount:`) | `amount is not None` | Outcome |
| --- | --- | --- | --- |
| `100.0` | `True` (kept) | `True` (kept) | Both keep positive sales |
| `0.0` | **`False` (SILENTLY DROPPED!)** | **`True` (kept)** | `if amount:` loses valid `£0.00` orders |
| `None` | `False` (skipped) | `False` (skipped) | Both skip missing values safely |

Step 1 (**Inspect**) and Step 3 (**Edge-test** with `0.0`) catch this bug immediately:

```python
def mean_valid_amounts(rows: list[dict]) -> float:
    """Return mean of non-None amounts, keeping legitimate 0.0 values."""
    valid = [r["amount"] for r in rows if r.get("amount") is not None]
    if not valid:
        return 0.0
    return sum(valid) / len(valid)


# Edge-test suite catching silent zero-drop and empty-list failures
sample_with_zero = [{"amount": 100.0}, {"amount": 0.0}, {"amount": None}]
assert mean_valid_amounts(sample_with_zero) == 50.0  # Would be 100.0 if 0.0 were dropped!
assert mean_valid_amounts([]) == 0.0
assert mean_valid_amounts([{"amount": None}]) == 0.0
print("All AI verification edge-case assertions passed.")
# Prints: All AI verification edge-case assertions passed.
```

### Starter templates for your departmental prompt library (v1)

Save and version-control tested prompts in your **Departmental Prompt Library v1** (a core WBA project option):

```markdown
## Prompt ID: PL-PY-01 — Explain and debug a Python traceback
- **Use case:** Diagnose a Python error without pasting sensitive data.
- **Template:**
  "Act as a Python 3.11 data analyst mentor. I received this error: `<ERROR_TYPE_AND_MESSAGE>`
  on this anonymised function: `<CODE_SNIPPET>`.
  1) Explain the root cause in plain English.
  2) Provide the minimal PEP 8 fix with a PEP 257 docstring.
  3) Write two `assert` edge-case tests (covering `0`, `None`, or empty input)."
- **Verification rule:** Inspect every line, run in Conda, and verify all `assert` checks pass.

## Prompt ID: PL-SQL-01 — Translate and verify a Python filter against SQL
- **Use case:** Cross-check a Python list-of-dicts summary against an equivalent SQLite query.
- **Template:**
  "Given table `orders(region TEXT, amount REAL)` and Python list-of-dicts `orders`,
  write both a Python comprehension and an equivalent SQL `SELECT ... WHERE ... GROUP BY` query.
  Include an `assert` comparing both totals, ensuring `amount = 0` rows are preserved."
- **Verification rule:** Compare Python and SQL outputs on synthetic test data including `0` and `NULL`.
```

### Explainer video script 4: Structured prompting, the SQL bridge, and the 4-step verification loop (4 minutes)

- **0:00–1:15 (Bad prompt vs structured schema-only prompt):** Show a vague prompt producing fragile code without docstrings or `None` checks, then rewrite it using Role, Schema-only Context, Constraints, and `assert` Output Format (`K12`).
- **1:15–2:30 (Catching the silent `amount == 0` bug):** Run the AI-generated `if row.get("amount"):` function on a 2-row sample where it appears to succeed—then add `{"amount": 0.0}` in Step 3 (**Edge-test**) to reveal the silent average inflation, fix it to `is not None`, and verify with `assert`.
- **2:30–4:00 (SQL bridge and Prompt Library commit):** Run the in-memory `sqlite3` comparison to confirm Python and SQL match (`200.0`), save `PL-PY-01` and `PL-SQL-01`, and commit the verified file with `git commit`.

### Workplace reflection 1.06

Review a script, SQL query, or spreadsheet formula that you or a teammate recently generated with an AI assistant. Which of the four verification steps (`Inspect`, `Execute`, `Edge-test`, `Document`) did you skip or perform informally, and what specific `assert` edge case (`0`, `None`, empty input, duplicate key) would give you confidence before using it in a live stakeholder report?

### Formative check 1.06

1. **[Evaluate]** An AI assistant writes a Python function that runs without raising an error on your 10-row sample, but silently excludes rows where `"amount"` equals `0.0` because it checks `if row.get("amount"):`. Which verification steps catch this defect?
   - A) Step 1 (Inspect) and Step 3 (Edge-test)
   - B) Running `git status`
   - C) Switching the Jupyter cell from Code mode to Markdown mode
   - D) Interrupting the kernel
   - **Correct answer:** A. Inspecting the truthiness condition (`if row.get("amount"):` treats `0.0` as falsy) and edge-testing with `0.0` exposes the silent logic bug immediately.

2. **[Apply]** You want an LLM to write a Python function that parses dates and amounts from an internal finance CSV. Which prompt satisfies `K12` (context, structure, specificity) and `S8` (privacy and verification)?
   - A) "Write a Python script to process my finance CSV, here are the first 50 customer rows: ..."
   - B) "Act as a Python 3.11 analyst. Input is `csv.DictReader` with schema `invoice_id: str`, `amount: str` (may be `'0'` or `'N/A'`). Return a PEP 257 function using `try/except ValueError`, preserving `'0'`, plus 3 `assert` tests."
   - C) "Fix my broken data pipeline fast."
   - D) "Calculate the total of these confidential customer invoices and print the report."
   - **Correct answer:** B. Prompt B defines the role, synthetic schema, explicit edge-case constraints, and verification tests without leaking confidential data.

---

## References and further reading

All sources below were verified for currency and alignment to `M01` (`ST0118` v1.2 Draft Jan 2026) (checked 2026-12-02):

1. Python Software Foundation — *The Python Tutorial: More Control Flow Tools (Ch. 4)*: [https://docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html)
2. Python Software Foundation — *The Python Tutorial: Data Structures (Ch. 5)*: [https://docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html)
3. Python Software Foundation — *The Python Tutorial: Input and Output (Ch. 7)*: [https://docs.python.org/3/tutorial/inputoutput.html](https://docs.python.org/3/tutorial/inputoutput.html)
4. Python Software Foundation — *The Python Tutorial: Errors and Exceptions (Ch. 8)*: [https://docs.python.org/3/tutorial/errors.html](https://docs.python.org/3/tutorial/errors.html)
5. Python Software Foundation — *Python Standard Library: `csv`, `json`, `pathlib`, and `sqlite3`*: [https://docs.python.org/3/library/csv.html](https://docs.python.org/3/library/csv.html), [https://docs.python.org/3/library/json.html](https://docs.python.org/3/library/json.html), [https://docs.python.org/3/library/pathlib.html](https://docs.python.org/3/library/pathlib.html), [https://docs.python.org/3/library/sqlite3.html](https://docs.python.org/3/library/sqlite3.html)
6. Python Software Foundation — *PEP 8: Style Guide for Python Code* and *PEP 257: Docstring Conventions*: [https://peps.python.org/pep-0008/](https://peps.python.org/pep-0008/), [https://peps.python.org/pep-0257/](https://peps.python.org/pep-0257/)
7. Anaconda / Conda — *Conda Documentation*: [https://docs.conda.io](https://docs.conda.io)
8. Project Jupyter — *Jupyter Documentation*: [https://docs.jupyter.org/en/latest/](https://docs.jupyter.org/en/latest/)
9. Git — *Git Documentation*: [https://git-scm.com/doc](https://git-scm.com/doc)
10. NumPy — *NumPy Quickstart*: [https://numpy.org/doc/stable/user/quickstart.html](https://numpy.org/doc/stable/user/quickstart.html)
11. pandas — *10 Minutes to pandas*: [https://pandas.pydata.org/docs/user_guide/10min.html](https://pandas.pydata.org/docs/user_guide/10min.html)
12. pytest — *Getting Started with pytest*: [https://docs.pytest.org/en/stable/getting-started.html](https://docs.pytest.org/en/stable/getting-started.html)
13. GOV.UK (ONS Data Quality Hub) — *The Government Data Quality Framework*: [https://www.gov.uk/government/publications/the-government-data-quality-framework](https://www.gov.uk/government/publications/the-government-data-quality-framework)
14. GOV.UK (GDS / CDDO) — *Data Ethics Framework*: [https://www.gov.uk/government/publications/data-ethics-framework](https://www.gov.uk/government/publications/data-ethics-framework)
15. GOV.UK (DSIT / GDS) — *AI Playbook for the UK Government*: [https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government)
16. Information Commissioner's Office (ICO) — *Guidance on AI and data protection*: [https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/)
17. UK Data Service — *Research Data Management: Data security* and *Anonymisation*: [https://ukdataservice.ac.uk/learning-hub/research-data-management/data-security/](https://ukdataservice.ac.uk/learning-hub/research-data-management/data-security/), [https://ukdataservice.ac.uk/learning-hub/research-data-management/anonymisation/](https://ukdataservice.ac.uk/learning-hub/research-data-management/anonymisation/)
