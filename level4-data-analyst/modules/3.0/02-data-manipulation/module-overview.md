# M02: Data Manipulation — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M02` |
| Module title | Data Manipulation |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | M01 Programming for Data Analysis |
| Post-module | M03 Data Analysis in Context |
| Mapped KSBs | K6, K13, K14, S5, S6, S7, S9, S10, S11 |

By the end of this module, you will be able to:

- Load, explore, clean, and reshape structured and semi-structured data (CSV and JSON) using pandas.
- Enforce data type diligence and mitigate data quality risks including missing values, duplicates, formatting errors, and bias.
- Use AI coding copilots responsibly with self-critique prompt loops to accelerate and verify data transformation tasks.
- Apply basic data anonymisation techniques to protect sensitive records during preparation.
- Distinguish between structured, unstructured, qualitative, quantitative, and semantic data structures.

## Why this module matters

[SME to complete: 2–3 sentences explaining why Data Manipulation is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Keep AI coding copilots tool-agnostic with guidance on ethics, constraints, and self-critique prompt loops.
- Introduce semantic data structures at awareness level (meaningful JSON keys, taxonomy paths, relationships).

## Module KSBs

- **K6:** The differences between structured and unstructured, qualitative and quantitative data.
- **K13:** Combining, transforming and formatting data from different sources.
- **K14:** Quality risks and methods to mitigate these in data cleansing - handling missing values, duplicates, spelling errors, formulas or code, bias, including when to escalate.
- **S5:** Clarify and validate data sources to be used for accuracy, completeness and consistency.
- **S6:** Identify and extract data from different sources for data analysis activities.
- **S7:** Use tools and methods to formulate and utilise data transformation techniques for example Excel, Power BI, Python, conversational analytics and generative AI.
- **S9:** Apply techniques to cleanse data such as handling of missing values, duplicates, spelling or formatting errors date and time.
- **S10:** Collate and or transform data ready for data analysis activities.
- **S11:** Identify and mitigate quality risks in data sources escalating where required.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: load, explore, clean, and reshape structured and semi-structured data (CSV and JSON) using pandas. | Load, explore, clean, and reshape structured and semi-structured data (CSV and JSON) using pandas. | K6, K13, K14 |
| Develop and evidence: enforce data type diligence and mitigate data quality risks including missing values, duplicates, formatting errors, and bias. | Enforce data type diligence and mitigate data quality risks including missing values, duplicates, formatting errors, and bias. | K6, K13, K14 |
| Develop and evidence: use AI coding copilots responsibly with self-critique prompt loops to accelerate and verify data transformation tasks. | Use AI coding copilots responsibly with self-critique prompt loops to accelerate and verify data transformation tasks. | K6, K13, K14 |
| Develop and evidence: apply basic data anonymisation techniques to protect sensitive records during preparation. | Apply basic data anonymisation techniques to protect sensitive records during preparation. | K6, K13, K14 |
| Develop and evidence: distinguish between structured, unstructured, qualitative, quantitative, and semantic data structures. | Distinguish between structured, unstructured, qualitative, quantitative, and semantic data structures. | K6, K13, K14 |

## DEAR model section breakdown

### Standard module structure (24.5 OTJ hours)


- **E-learning handbook (4.0 hrs):** Core theory, 3–4 explainer videos, and formative knowledge checks.
- **Workshop 1 (3.0 hrs):** Live tutor-led session introducing core concepts, worked demo, case study, and breakout practice.
- **Practice activities 1 (3.0 hrs):** Guided notebook challenges—Recap (optional), Core, and Stretch (optional).
- **Workshop 2 (3.0 hrs):** Live tutor-led session deepening application, stakeholder framing, and AI verification.
- **Practice activities 2 (3.0 hrs):** Guided notebook challenges—Recap (optional), Core, and Stretch (optional).
- **End-of-module assessment (0.5 hrs):** 15–20 scenario-based MCQs aligned to Bloom's taxonomy.
- **Work-based assignment (8.0 hrs):** Tool-agnostic workplace project and Work Impact Log.

## Project ideas

- Messy Multi-Source Cleansing Pipeline: Load, inspect, clean, and reshape a messy CSV + JSON operational dataset (handling missing values, duplicates, spelling/date errors, and data type diligence) with a documented escalation log.
- Privacy-Safe Dataset Anonymiser: Use Faker or Anonypy to anonymise PII fields in a workplace-style dataset before sharing or using with AI tools.
- Self-Critique Copilot Loop: Use a coding copilot with a two-stage self-critique prompt to refactor a data-cleaning script and verify every transformation against raw counts.

## Technical requirements

- `[Required]` Python
- `[Required]` pandas
- `[Required]` json
- `[Required]` Jupyter Notebook
- `[Optional]` Faker
- `[Optional]` anonypy
- `[Optional]` AI Coding Copilot

## Wider curriculum

- **Functional skills (English and maths):** Map `FSE1.1`–`FSE1.28` (reading briefs, writing stakeholder summaries, presenting findings) and `FSM1.1`–`FSM1.27` (calculations, ratios, distributions, data handling) to specific workshop and assignment tasks.
- **Sustainability (`FSS1.1`–`FSS1.12`):** Identify opportunities to measure or reduce compute, storage, and data waste (for example data parsimony, archiving, or `CodeCarbon` audits).
- **British values:** Signpost democracy (open stakeholder questioning), rule of law (data protection and governance), individual liberty (privacy and ethical AI), and mutual respect (inclusive design and bias mitigation).
- **Prevent:** Signpost critical evaluation of automated/AI outputs, guarding against manipulative narratives, and safeguarding escalation (`safeguarding@decoded.com`).

## EPA evidence and quality assurance

- **Portfolio evidence:** [Specify artefacts from this module suitable for EPA portfolio, such as cleansed datasets, validation logs, visualisations, model evaluation reports, or Prompt Library entries.]
- **IQA approver:** [Name, Status, Date]

## Version control

| Date | Author | Description | Version |
| --- | --- | --- | --- |
| 2026-12-02 | Courseware Builder | Initial 3.0 template generated from `builder.toml` | 1.0 |
