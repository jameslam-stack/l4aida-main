# M09: SQL and SparQL — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M09` |
| Module title | SQL and SparQL |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | M08 Data Architecture |
| Post-module | M10 Data Integration and Deployment |
| Mapped KSBs | K6, K13, K26, S6, S10 |

By the end of this module, you will be able to:

- Write SQL queries to create, read, update, and delete data, including joins, CTEs, and nested queries.
- Connect Python workflows to relational databases using SQLAlchemy to extract and prepare analytical or ML-ready datasets.
- Write safe SQL archiving scripts aligned to data hygiene and retention policies, and estimate query emissions with CodeCarbon.
- Query linked data conceptually using SparQL or Cypher to explore nodes, edges, and semantic relationships.

## Why this module matters

[SME to complete: 2–3 sentences explaining why SQL and SparQL is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Intent 2026+ (L&G): Note that core SQL CRUD/joins should also be introduced early in the programme; this module deepens SQL (CTEs, nested queries, SQLAlchemy, archiving scripts, Carbon Audit) and introduces SparQL/Cypher for graph querying.

## Module KSBs

- **K6:** The differences between structured and unstructured, qualitative and quantitative data.
- **K13:** Combining, transforming and formatting data from different sources.
- **K26:** Knowledge graphs and linked data to support data analysis and terminology for example nodes, edges, and semantic relationships.
- **S6:** Identify and extract data from different sources for data analysis activities.
- **S10:** Collate and or transform data ready for data analysis activities.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: write SQL queries to create, read, update, and delete data, including joins, CTEs, and nested queries. | Write SQL queries to create, read, update, and delete data, including joins, CTEs, and nested queries. | K6, K13, K26 |
| Develop and evidence: connect Python workflows to relational databases using SQLAlchemy to extract and prepare analytical or ML-ready datasets. | Connect Python workflows to relational databases using SQLAlchemy to extract and prepare analytical or ML-ready datasets. | K6, K13, K26 |
| Develop and evidence: write safe SQL archiving scripts aligned to data hygiene and retention policies, and estimate query emissions with CodeCarbon. | Write safe SQL archiving scripts aligned to data hygiene and retention policies, and estimate query emissions with CodeCarbon. | K6, K13, K26 |
| Develop and evidence: query linked data conceptually using SparQL or Cypher to explore nodes, edges, and semantic relationships. | Query linked data conceptually using SparQL or Cypher to explore nodes, edges, and semantic relationships. | K6, K13, K26 |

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

- ML Training Dataset Builder & Archiving Script: Use SQL CTEs, joins, and window/nested queries via SQLAlchemy to build a clean ML-ready feature table, plus a safe data-archiving script and a CodeCarbon query audit.
- Visual Knowledge Graph Explorer: Import a CSV into Neo4j Sandbox (or query a public SparQL endpoint) to traverse linked entities and compare graph vs relational querying.

## Technical requirements

- `[Required]` SQL (SQLite / PostgreSQL)
- `[Required]` Python
- `[Required]` SQLAlchemy
- `[Optional]` Neo4j Sandbox (LOAD CSV / Cypher)
- `[Optional]` SparQL endpoint (DBpedia/Wikidata)
- `[Optional]` CodeCarbon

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
