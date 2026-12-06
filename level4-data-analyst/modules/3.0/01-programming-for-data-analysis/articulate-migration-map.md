# M01 Articulate migration map—all PDFs reviewed (recycle, condense, move, add)

## Purpose

This document maps all previous Articulate PDF modules in `01 Programming for Data Analysis 2/` (`1.01`–`1.07` Introduction and `2.01`–`2.02` Online Practice, ~18 hours total) against the Level 4 Data Analyst 3.0 `M01: Programming for Data Analysis` outcomes, KSBs (`ST0118` v1.2: `K6, K11, K12, S7, S8, B3`), the original 4-hour (`240-minute`) handbook design budget, and the final `275-minute` (`4.58-hour`) implemented handbook in `handbook-source.md` and `module-overview.md`.

## PDF-by-PDF audit

| Previous Articulate PDF | Old time | Key topics covered | 3.0 disposition | Target 3.0 location |
| --- | --- | --- | --- | --- |
| `1-01` An Introduction to Programming for Data Analysis | 1.5h | Why Python, tools landscape, Jupyter architecture, shortcuts, Markdown, kernel | **Recycle & Refresh** | Handbook Section 1.01 & 1.02 (update to VM, Miniconda, VS Code, Git) |
| `1-02` Operators, Variables, and Errors | 2.0h | Math/comparative/boolean operators, expressions, `int/float/str/bool`, `NameError/TypeError/SyntaxError/ZeroDivisionError` | **Recycle & Condense** | Handbook Section 1.03 (add `try/except` & AI traceback debugging) |
| `1-03` Functions, Imports, and Comments | 1.0h | Calling functions, positional vs named args, `return` vs `print()`, chaining, built-ins, imports, `#` comments, PEP8 readability | **Recycle & Condense** | Handbook Section 1.03 |
| `1-04` Control Flow | 2.0h | `if/elif/else` conditionals and `for` loops | **Recycle & Condense** | Handbook Section 1.03 (move `if_statements_guided` & `loops_guided` to Challenges 1) |
| `1-05` Data Structures | 2.0h | Python `list` (ordered, indexed, mutable), `.append()`, `.extend()`, `.remove()`, `min()`, `sum()`, `len()` | **Recycle & Condense** | Handbook Section 1.04 (move `lists_guided` to Challenges 1) |
| `1-06` Optional Stretch: Calculations Challenge | 1.25h | `input()`, `int()` casting, `from random import randint` | **Move to Challenges** | `challenges.md` (Practice Activity 1 Stretch) |
| `1-07` Review and Workshop Prep | 1.0h | DRY principle, defining functions (`def`), `return`, parameters vs arguments, flipped classroom prep | **Recycle & Refresh** | Handbook Section 1.03 (`def` & `lambda`) + Workshop 1 prep |
| `2-01` Dictionaries and Tuples | 3.0h | Tuples (immutable) vs Dictionaries (`key:value`, unique keys, mutable) | **Recycle & Condense** | Handbook Section 1.04 (move `tuples_and_dictionaries_guided` to Challenges 2) |
| `2-02` Abstract Data Structures | 5.0h | Tables (rows/columns/fields), Records (dicts), `numpy` Arrays vs Lists, Trees (root/nodes/branches), Nesting (list of dicts), Blurred edges | **Recycle & Condense** | Handbook Section 1.04 (move `arrays_guided` to Challenges 2; link trees/nesting to `K6` & JSON) |

## What to add for 3.0 (`ST0118 v1.2` + `Intent 2026+`)

| New topic | KSB / Source | Target Handbook section | Why it is needed |
| --- | --- | --- | --- |
| Miniconda (`conda`), VS Code, and Git basics (`status/add/commit`) | `S7`, `B3`, `Intent 2026+` | Section 1.02 | Reproducible environments, package control, and code collaboration |
| Data types (`structured/unstructured`, `qualitative/quantitative`) & Data Classification | `K6`, `S8` | Section 1.01 | Standard `K6` requirement; governs what data can be shared with AI tools |
| `lambda` functions and `try/except` error handling | `L4 3.0 Ideas.xlsx` | Section 1.03 | Resilient pipelines and concise helper functions |
| Foundational GenAI & LLM landscape (tokens, hallucinations, bias, privacy) | `K11`, `B3` | Section 1.05 | New `ST0118 v1.2` core knowledge |
| Prompt design (context, structure, specificity) & AI traceback debugging | `K12`, `S7` | Section 1.06 | Replaces "Google it / Stack Overflow" with structured AI prompting |
| 4-step Human-in-the-Loop AI Verification & Audit Framework + Prompt Library v1 | `S8`, `K12` | Section 1.06 | Prevents blind trust and over-automation in AI-assisted coding |

## Handbook pacing reconciliation (240-minute baseline to 275-minute implemented handbook)

The initial 3.0 outline budgeted `240 mins (4.0 hrs)` for the self-paced handbook. During authoring and beginner-accessibility refinement, **`+35 minutes`** were added across sections `1.01`–`1.06` to match `module-overview.md` and `handbook-source.md` (**`275 mins / 4.58 hrs`** total). That extra time funds beginner-friendly Excel-to-Python bridges, step-by-step `1.03` progression (from `print()` and variables before `def`/`try/except`), worked `csv`/`json`/`pathlib` file I/O, visual diagrams (`01`–`07`), and the early `sqlite3` SQL bridge:

| Section | Title | Initial 3.0 baseline | Implemented handbook (`handbook-source.md`) | Change & rationale | KSBs |
| --- | --- | ---: | ---: | --- | --- |
| `1.01` | Welcome, programmatic mindset, and data classification | 25 mins | **30 mins** | `+5 mins`: Excel-to-Python lifecycle bridge, visual JSON snippet, and `K6` security tiers | `K6`, `S7`, `S8`, `B3` |
| `1.02` | Development environment—Miniconda, VS Code, Jupyter, and Git basics | 40 mins | **45 mins** | `+5 mins`: Tool/RAM/Git analogies, terminal quick-check, and `.gitignore` hygiene | `S7`, `B3` |
| `1.03` | Python fundamentals—operators, variables, errors, control flow, functions, and file I/O | 65 mins | **75 mins** | `+10 mins`: 4-step novice progression (`Steps A–D`), traceback reading, and `pathlib`/`csv`/`json` I/O | `S7`, `S8` |
| `1.04` | Data structures—from lists, tuples, and dictionaries to tables, arrays, and trees | 45 mins | **50 mins** | `+5 mins`: Collection analogies, loop-first aggregation before comprehensions, and step-by-step `A -> C -> D` unpacking | `K6`, `S7` |
| `1.05` | Foundational Generative AI and LLM landscape | 30 mins | **35 mins** | `+5 mins`: Next-token prediction analogy, UK GDPR/ICO/Playbook rules, and `FSS1.9` compute sustainability | `K11`, `S8`, `B3` |
| `1.06` | Prompt engineering, AI debugging, SQL bridge, and the verification framework | 35 mins | **40 mins** | `+5 mins`: Excel-to-`sqlite3` `:memory:` bridge, `0.0` truthiness trace, and Prompt Library `PL-PY-01`/`PL-SQL-01` | `K12`, `S7`, `S8`, `B3` |
| **Total** | **M01 3.0 Handbook (`1.01`–`1.06`)** | **240 mins (4.0 hrs)** | **275 mins (4.58 hrs)** | **`+35 mins` for novice scaffolding, file I/O, and SQL bridge** | **`K6, K11, K12, S7, S8, B3`** |

## Beginner-accessibility migration decisions

1. **Tiered offloading to `challenges.md` (`Recap -> Core -> Stretch`):** Heavy syntax drills from legacy PDFs `1-04` (`if_statements_guided`, `loops_guided`), `1-05` (`lists_guided`), `1-06` (`Calculations Challenge`), `2-01` (`tuples_and_dictionaries_guided`), and `2-02` (`arrays_guided`) were deliberately moved out of the theory handbook into three-tier practice notebooks (`Recap` optional safety net -> `Core` starter hints -> `Stretch` optional) so complete beginners build fluency gradually without cognitive overload in `1.03`–`1.04`.
2. **Explicit legacy trap callouts:** Four bugs and confusing patterns in the legacy Articulate PDFs are explicitly flagged and corrected for beginners across `handbook-source.md` and `challenges.md`:
   - **`1-02` boolean symbol confusion (`&`, `\|`, `!`):** Legacy notes listed `&`, `\|`, and `!` alongside `and`, `or`, `not`. `1.03` explains plainly that standalone `!` causes a `SyntaxError` and `&`/`\|` are bitwise operators (with `and`/`or`/`not` required in core Python).
   - **`1-03` variable mismatch (`values` vs `numbers`):** Legacy slide 19 switched variable names mid-function, causing a `NameError`; `1.03` fixes the parameter naming and teaches learners to check names carefully.
   - **`2-02` dictionary literal typo (`'value'=5.95`):** Legacy slide 18 used `=` instead of `:` inside a `dict` literal (`SyntaxError`), which `1.04` and Workshop 2 Draft A turn into a guided spot-the-bug exercise.
   - **`1-06` `input()` casting & `ZeroDivisionError`:** Legacy `Calculations Challenge` relied on unguarded `input()` string arithmetic and division; this moves to `Practice 1 Stretch` with explicit `int()`/`float()` casting, `ZeroDivisionError` handling, and `if __name__ == "__main__":` protection so `Restart & Run All` never hangs.
3. **Conceptual folding (`educates-course-design` alignment):** Abstract standard requirements (`K6` data classification, `K11` probabilistic LLM risk/UK GDPR, `K12` structured prompting) are folded directly into concrete workplace stories (**Severn Valley Supply Co.** in Workshop 1 and **Northgate Civic Services** in Workshop 2) and anchored to familiar Excel habits (PivotTables -> `sqlite3` `GROUP BY`, `TRIM()` -> `.strip()`, `IFERROR` -> `try/except`) instead of standing alone as dry theory blocks.

