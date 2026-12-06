# M07: Machine Learning — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M07` |
| Module title | Machine Learning |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | H01 Hackathon 1 |
| Post-module | M08 Data Architecture |
| Mapped KSBs | K11, K15, K16, K19, S12, S13, B3 |

By the end of this module, you will be able to:

- Distinguish supervised (classification, regression) and unsupervised (clustering) learning and select models appropriate to the business problem.
- Prepare features with scikit-learn pipelines and prevent data leakage using train-test splits and k-fold / stratified k-fold cross-validation.
- Diagnose overfitting and underfitting (bias-variance trade-off) and evaluate models using accuracy, precision, recall, F1, adjusted R-squared, RMSE, and MAE.
- Use rapid-prototyping AutoML tools (PyCaret, Optuna) and SHAP values to interpret model decisions and spot spurious correlations.
- Explain the benefits of data parsimony, dimensionality reduction, ensemble methods, and pre-trained vs custom models.

## Why this module matters

[SME to complete: 2–3 sentences explaining why Machine Learning is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Shift from building algorithms from scratch to rapid prototyping (AutoML: PyCaret/Optuna), interpretation (SHAP), and validation (K-fold/Stratified K-fold).
- Emphasise data parsimony and dimensionality reduction to reduce compute and energy.

## Module KSBs

- **K11:** Foundational concepts and principles of generative AI, including algorithms, bias, explainability and large language models their capabilities and limitations.
- **K15:** The differences between classification, regression, clustering, time series and validation of data models such as accuracy and precision.
- **K16:** Principles of statistical, mathematical and machine learning models to extract insight from datasets.
- **K19:** Techniques to evaluate and deploy data models.
- **S12:** Select and apply data modelling techniques to identify or predict trends or patterns in data for example linear regression, logistic regression, time series, supervised, unsupervised or other computational techniques.
- **S13:** Test and validate data models to ensure accuracy, consistency and reliability.
- **B3:** Takes responsibility for own learning and development, ensuring work and knowledge keeps pace with technological advances.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: distinguish supervised (classification, regression) and unsupervised (clustering) learning and select models appropriate to the business problem. | Distinguish supervised (classification, regression) and unsupervised (clustering) learning and select models appropriate to the business problem. | K11, K15, K16 |
| Develop and evidence: prepare features with scikit-learn pipelines and prevent data leakage using train-test splits and k-fold / stratified k-fold cross-validation. | Prepare features with scikit-learn pipelines and prevent data leakage using train-test splits and k-fold / stratified k-fold cross-validation. | K11, K15, K16 |
| Develop and evidence: diagnose overfitting and underfitting (bias-variance trade-off) and evaluate models using accuracy, precision, recall, F1, adjusted R-squared, RMSE, and MAE. | Diagnose overfitting and underfitting (bias-variance trade-off) and evaluate models using accuracy, precision, recall, F1, adjusted R-squared, RMSE, and MAE. | K11, K15, K16 |
| Develop and evidence: use rapid-prototyping AutoML tools (PyCaret, Optuna) and SHAP values to interpret model decisions and spot spurious correlations. | Use rapid-prototyping AutoML tools (PyCaret, Optuna) and SHAP values to interpret model decisions and spot spurious correlations. | K11, K15, K16 |
| Develop and evidence: explain the benefits of data parsimony, dimensionality reduction, ensemble methods, and pre-trained vs custom models. | Explain the benefits of data parsimony, dimensionality reduction, ensemble methods, and pre-trained vs custom models. | K11, K15, K16 |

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

- Rapid Prototyping & SHAP Explainability Pipeline: Train and compare classification/regression models using scikit-learn Pipelines and Stratified K-Fold CV (plus PyCaret/Optuna stretch), diagnose overfitting/underfitting, and explain predictions with SHAP values.
- Data Parsimony Experiment: Demonstrate how feature selection and dimensionality reduction achieve comparable accuracy with fewer features and lower energy/compute.

## Technical requirements

- `[Required]` Python
- `[Required]` scikit-learn
- `[Required]` pandas
- `[Required]` shap
- `[Optional]` PyCaret
- `[Optional]` Optuna
- `[Optional]` Hugging Face Transformers (pre-trained demo)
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
