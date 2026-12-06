# M06: Time Series — module overview

## Module summary

| Field | Value |
| --- | --- |
| Module ID | `M06` |
| Module title | Time Series |
| Module type | Standard |
| Standard | ST0118 Version 1.2 (Draft Jan 2026) |
| Target OTJ hours | 24.5 hours |
| Pre-module | M05 Data Visualisation and Storytelling |
| Post-module | H01 Hackathon 1 |
| Mapped KSBs | K15, K18, K19, S12, S13 |

By the end of this module, you will be able to:

- Perform core time-series operations including datetime indexing, slicing, resampling, and classical seasonal decomposition.
- Assess stationarity, trend, seasonality, and residual behaviour (autocorrelation, homoscedasticity/heteroscedasticity).
- Explain why standard linear regression and shuffled train-test splits fail on temporal data, and apply chronological splits (TimeSeriesSplit).
- Build and evaluate time-series forecasts (such as Theta models) using RMSE, MAE, and MASE, and audit compute emissions with CodeCarbon.
- Communicate forecast results, assumptions, and uncertainty intervals clearly to business stakeholders.

## Why this module matters

[SME to complete: 2–3 sentences explaining why Time Series is essential for a Level 4 Data Analyst in 2026+, linking to workplace impact and responsible AI practice.]

## Key concepts

1. **[Concept 1]:** [1–2 sentence plain-language explanation for intro video and handbook.]
2. **[Concept 2]:** [1–2 sentence plain-language explanation.]
3. **[Concept 3]:** [1–2 sentence plain-language explanation.]
4. **[Concept 4 — optional]:** [1–2 sentence plain-language explanation.]

## Intent 2026+ and client alignment

- Emphasise temporal train-test split (no shuffling, TimeSeriesSplit) and stationarity/heteroscedasticity.
- Include a Carbon Audit using CodeCarbon on forecasting training loops.
- Stretch: Prophet, AutoGluon, conceptual intro to embeddings, encoder-decoder, and why transformers solved RNN/LSTM limits.

## Module KSBs

- **K15:** The differences between classification, regression, clustering, time series and validation of data models such as accuracy and precision.
- **K18:** The principles of descriptive, predictive and prescriptive data analytics.
- **K19:** Techniques to evaluate and deploy data models.
- **S12:** Select and apply data modelling techniques to identify or predict trends or patterns in data for example linear regression, logistic regression, time series, supervised, unsupervised or other computational techniques.
- **S13:** Test and validate data models to ensure accuracy, consistency and reliability.

## Learning objectives and outcomes

| Learning objective | Learning outcome | KSBs |
| --- | --- | --- |
| Develop and evidence: perform core time-series operations including datetime indexing, slicing, resampling, and classical seasonal decomposition. | Perform core time-series operations including datetime indexing, slicing, resampling, and classical seasonal decomposition. | K15, K18, K19 |
| Develop and evidence: assess stationarity, trend, seasonality, and residual behaviour (autocorrelation, homoscedasticity/heteroscedasticity). | Assess stationarity, trend, seasonality, and residual behaviour (autocorrelation, homoscedasticity/heteroscedasticity). | K15, K18, K19 |
| Develop and evidence: explain why standard linear regression and shuffled train-test splits fail on temporal data, and apply chronological splits (TimeSeriesSplit). | Explain why standard linear regression and shuffled train-test splits fail on temporal data, and apply chronological splits (TimeSeriesSplit). | K15, K18, K19 |
| Develop and evidence: build and evaluate time-series forecasts (such as Theta models) using RMSE, MAE, and MASE, and audit compute emissions with CodeCarbon. | Build and evaluate time-series forecasts (such as Theta models) using RMSE, MAE, and MASE, and audit compute emissions with CodeCarbon. | K15, K18, K19 |
| Develop and evidence: communicate forecast results, assumptions, and uncertainty intervals clearly to business stakeholders. | Communicate forecast results, assumptions, and uncertainty intervals clearly to business stakeholders. | K15, K18, K19 |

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

- Operational Demand Forecast & Carbon Audit: Perform slicing, resampling, additive/multiplicative decomposition, and Theta forecasting on a business time series using temporal train-test splits, evaluating with RMSE, MAE, and MASE, and logging compute emissions with CodeCarbon.
- Static vs Rolling-Window Forecast Comparison: Compare static and dynamic rolling-window forecasts and communicate forecast uncertainty to planners.

## Technical requirements

- `[Required]` Python
- `[Required]` pandas
- `[Required]` statsmodels (seasonal_decompose, ThetaModel)
- `[Required]` scikit-learn (TimeSeriesSplit, metrics)
- `[Optional]` CodeCarbon
- `[Optional]` Prophet
- `[Optional]` AutoGluon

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
