# Theory content template

## Purpose

This template provides a consistent structure for a Google Doc or other theory learning resource. It helps authors explain a topic, connect it to workplace practice, and guide learners towards the knowledge and skills they must demonstrate.

## Scope

Use this template for theory content in a module. It covers the introduction, relevance, objectives, concepts, worked examples, industry context, reflection, further reading, and summary. It can be adapted for a short topic or a longer learning sequence, but the links to objectives, outcomes, KSBs, and assessments must remain visible.

## Usage instructions

1. Name the topic and state the audience and level.
2. Complete every section with accurate, plain-language content.
3. Link each learning objective to a KSB and module outcome.
4. Use a worked example that reflects a realistic business situation.
5. Explain the method and reasoning, not only the final answer.
6. Add reflection questions that require learners to apply the topic.
7. Check sources, accessibility, terminology, and technical accuracy before publication.

## Inputs

- Approved learning objectives and outcomes
- KSB matrix and assessment requirements
- Subject matter expert notes
- Realistic business examples and source data
- Reading list and accessibility requirements
- Review findings from previous learners

## Outputs

- A publishable theory content document
- Clear links between concepts, objectives, KSBs, and assessments
- Worked examples and reflection questions
- A source and version record
- A review and approval decision

## Review process

The curriculum designer drafts the content. The subject matter expert checks accuracy and relevance. The accessibility reviewer checks headings, reading order, language, images, and alternative text. The quality reviewer checks traceability and consistency. The apprenticeship lead approves the resource before publication. Review the content after a standards change, learner feedback, or a significant industry change.

## Examples

### Introduction

Data quality checks help analysts decide whether a data set is suitable for a question. A check can identify missing values, inconsistent formats, duplicate records, and values outside an expected range. The analyst must explain both the issue and its possible effect on a decision.

### Why this matters

A small error in a data set can lead to an inaccurate trend, an unfair comparison, or a costly business decision. In customer operations, an incorrect region field may hide a service problem in one location. Analysts must make the limits of the data clear before recommending action.

### Learning objectives

| Objective | KSB link | Success indicator |
| --- | --- | --- |
| Explain why data quality checks affect analysis. | KSB-K01 | The learner identifies at least two effects of poor data quality. |
| Apply validation rules to a structured data set. | KSB-S01 | The learner records checks and corrects supported issues. |
| Communicate a data quality finding to a stakeholder. | KSB-B01 | The learner gives a clear explanation and recommended next step. |

### Key concepts

- **Completeness:** The expected fields contain values.
- **Consistency:** Values follow the same format and meaning across the data set.
- **Validity:** Values fall within an agreed range or allowed list.
- **Uniqueness:** Records are not duplicated in a way that distorts analysis.
- **Fitness for purpose:** The data is suitable for the question, audience, and decision.

### Worked example

A customer operations team receives a data set with 500 records. The analyst checks the `region` field and finds 18 blank values, three values written as `N/A`, and two values outside the approved region list. The analyst records each issue, checks the source system, corrects records where the approved lookup table confirms the answer, and leaves uncertain records for review. The analyst then reports the number of affected records and explains that the regional comparison should wait until the uncertain records are resolved.

### Industry context

Organisations use data quality checks before reporting, forecasting, customer analysis, and operational decisions. The tools may differ, but the reasoning remains the same. Analysts must document their checks so another person can understand and repeat the work.

### Reflection questions

1. Which data quality issue would have the greatest effect on the business question?
2. What evidence would you need before correcting a record?
3. How would you explain an unresolved data issue to a non-technical stakeholder?
4. Which check would you repeat if the source data changed?

### Further reading

- The organisation's data quality policy and approved data definitions.
- The current apprenticeship standard and assessment plan.
- A recognised guide to data quality management.
- The module's data dictionary and validation checklist.

### Summary

Good analysis starts with data that is fit for purpose. Analysts identify issues, check their source, record decisions, correct supported issues, and explain the effect on the analysis. The evidence should show both the result and the reasoning behind it.
