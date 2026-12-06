# M08: Data Architecture — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M08` |
| Module title | Data Architecture |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | M07 Machine Learning |
| Post-module | M09 SQL and SparQL |
| Mapped KSBs | K5, K24, K25, K26, S4, S6 |

By the end of this module, you will be able to:

- Design and normalise relational data models using entity-relationship diagrams (ERDs) and primary/foreign keys.
- Build a basic ETL pipeline that extracts data from REST APIs, validates quality, and loads it into structured storage.
- Apply Git version control basics (commits, branching) to collaborate safely on data pipelines.
- Explain semantic data structures (ontologies, taxonomies, metadata enrichment) and how knowledge graphs and vector databases support AI systems.
- Map business concepts to semantic entities to break down organisational data silos.

## Why this module matters

[SME to complete: 2–3 sentences explaining why Data Architecture is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Emphasise how well-structured data pipelines feed AI systems.
- Semantic Data Modelling (awareness/light application): ontologies, taxonomies, Neo4j Sandbox knowledge graphs, and conceptual vector DBs (Pinecone).
- Include Git basics (branching, commits) and API ETL.

## Module KSBs

- **K5:** Organisations data architecture for storing and managing data.
- **K24:** The principles of semantic data structures, for example ontologies, taxonomies, entity relationships, and metadata enrichment.
- **K25:** How semantic structures support natural language understanding in AI systems.
- **K26:** Knowledge graphs and linked data to support data analysis and terminology for example nodes, edges, and semantic relationships.
- **S4:** Map concepts to semantic entities to improve data management, modelling and analysis for example relationships, hierarchies or linguistics for AI or non-AI use.
- **S6:** Identify and extract data from different sources for data analysis activities.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: design and normalise relational data models using entity-relationship diagrams (ERDs) and primary/foreign keys. | Design and normalise relational data models using entity-relationship diagrams (ERDs) and primary/foreign keys. | K5, K24, K25 |
| Develop and evidence: build a basic ETL pipeline that extracts data from REST APIs, validates quality, and loads it into structured storage. | Build a basic ETL pipeline that extracts data from REST APIs, validates quality, and loads it into structured storage. | K5, K24, K25 |
| Develop and evidence: apply Git version control basics (commits, branching) to collaborate safely on data pipelines. | Apply Git version control basics (commits, branching) to collaborate safely on data pipelines. | K5, K24, K25 |
| Develop and evidence: explain semantic data structures (ontologies, taxonomies, metadata enrichment) and how knowledge graphs and vector databases support AI systems. | Explain semantic data structures (ontologies, taxonomies, metadata enrichment) and how knowledge graphs and vector databases support AI systems. | K5, K24, K25 |
| Develop and evidence: map business concepts to semantic entities to break down organisational data silos. | Map business concepts to semantic entities to break down organisational data silos. | K5, K24, K25 |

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

- API-to-Relational ETL Pipeline: Fetch JSON data from a REST API, validate schemas and duplicates (record linkage / Great Expectations), normalise into 3NF tables with ERDs, and load into a relational database under Git version control.
- Ontology, Taxonomy & Knowledge Graph Prototype: Convert a set of relational tables into a simple taxonomy/ontology and visualise entity relationships in Neo4j Sandbox.

## Technical requirements

- `[Required]` Python (requests, pandas)
- `[Required]` SQLite / PostgreSQL
- `[Required]` Git
- `[Required]` Mermaid / ERD tool
- `[Optional]` Neo4j Sandbox
- `[Optional]` Great Expectations
- `[Optional]` Pinecone (conceptual)
- `[Optional]` LangGraph (stretch demo)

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
