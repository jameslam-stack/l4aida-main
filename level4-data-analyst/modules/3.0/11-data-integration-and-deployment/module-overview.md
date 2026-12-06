# M10: Data Integration and Deployment — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M10` |
| Module title | Data Integration and Deployment |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | M09 SQL and SparQL |
| Post-module | H02 Hackathon 2 |
| Mapped KSBs | K19, K21, S18 |

By the end of this module, you will be able to:

- Explain modern data engineering and ELT patterns, comparing file formats (CSV, JSON, Parquet) and automated ingestion tools.
- Read and write clean, modular Python using light object-oriented programming (classes, objects, methods) for data pipelines.
- Package a trained model and expose predictions via a lightweight validated API (FastAPI and Pydantic) at awareness/guided level.
- Monitor data and model performance over time, distinguishing data drift from concept drift and evaluating monitoring false alarms.

## Why this module matters

[SME to complete: 2–3 sentences explaining why Data Integration and Deployment is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Intent 2026+ (L&G): Awareness of deployment is essential; keep MLOps/API deployment lightweight and conceptual/guided.
- Cover ELT tools (Fivetran/Airbyte concepts), file formats (CSV, Parquet, JSON), light OOP, FastAPI+Pydantic demo, and data/concept drift monitoring.

## Module KSBs

- **K19:** Techniques to evaluate and deploy data models.
- **K21:** Advantages and disadvantages of monitoring data performance.
- **S18:** Monitor the performance of data to understand how this meets organisational objectives.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: explain modern data engineering and ELT patterns, comparing file formats (CSV, JSON, Parquet) and automated ingestion tools. | Explain modern data engineering and ELT patterns, comparing file formats (CSV, JSON, Parquet) and automated ingestion tools. | K19, K21, S18 |
| Develop and evidence: read and write clean, modular Python using light object-oriented programming (classes, objects, methods) for data pipelines. | Read and write clean, modular Python using light object-oriented programming (classes, objects, methods) for data pipelines. | K19, K21, S18 |
| Develop and evidence: package a trained model and expose predictions via a lightweight validated API (FastAPI and Pydantic) at awareness/guided level. | Package a trained model and expose predictions via a lightweight validated API (FastAPI and Pydantic) at awareness/guided level. | K19, K21, S18 |
| Develop and evidence: monitor data and model performance over time, distinguishing data drift from concept drift and evaluating monitoring false alarms. | Monitor data and model performance over time, distinguishing data drift from concept drift and evaluating monitoring false alarms. | K19, K21, S18 |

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

- Lightweight Model API & Drift Monitor: Save a trained model with joblib, wrap it in a minimal FastAPI endpoint with Pydantic input validation, and simulate data drift vs concept drift to evaluate monitoring trade-offs (including false alarms).

## Technical requirements

- `[Required]` Python
- `[Required]` joblib
- `[Required]` FastAPI
- `[Required]` Pydantic
- `[Required]` pandas / pyarrow (Parquet)
- `[Optional]` MLflow (tracking demo)
- `[Optional]` Airbyte / Fivetran (conceptual)
- `[Optional]` Evidently / drift simulation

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
