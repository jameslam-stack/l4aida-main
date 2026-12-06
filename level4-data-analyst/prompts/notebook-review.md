# Notebook review prompt

## Purpose

Use this prompt to review a workshop notebook for pedagogy, KSB coverage, technical quality, accessibility, assessment value, and evidence quality. The output is a structured report that supports revision and re-validation.

## Scope

Use this prompt for a markdown notebook, Jupyter notebook export, or facilitator copy. Review the notebook as a learning sequence, not only as a collection of cells. Check that learners can understand the business context, follow the demonstration, practise with support, work independently, reflect, and produce evidence linked to outcomes and KSBs.

## Usage instructions

1. Replace the bracketed values with the notebook content and module records.
2. Include the KSB matrix, traceability map, theory content, and assessment instructions.
3. Ask the reviewer to distinguish a learner support issue from a curriculum design issue.
4. Check that every activity has a purpose and every evidence item has an owner and acceptance criterion.
5. Review technical outputs with the subject matter expert.
6. Apply revisions, test the revised notebook with a learner or facilitator, re-score it, and record the change.

## Inputs

- Notebook source and rendered output
- Module overview, learner guide, and theory content
- Learning objectives, outcomes, and KSB matrix
- Practice data set, code, tools, and expected outputs
- Assessment task and evidence guide
- Learner feedback and facilitator notes
- Accessibility requirements

## Outputs

- A structured notebook review report
- Scores for pedagogy, alignment, KSB coverage, accessibility, technical quality, and evidence
- A list of broken, missing, or weak links
- A learner journey assessment
- Specific revision actions and validation tests
- A release recommendation

## Review process

The notebook reviewer scores each category and cites notebook sections or cells. The workshop author checks the learning sequence and learner support. The subject matter expert checks code, data, and expected outputs. The quality reviewer checks traceability and assessment value. The apprenticeship lead approves changes that affect KSB or assessment coverage. Test revised cells and workflows before publication, then record the re-score and change history.

## Examples

```markdown
# Notebook review report

## Review details
- Notebook: [title]
- Module: [identifier]
- Version: [version]
- Reviewer: [name or role]
- Date: [date]

## Executive summary
[State whether the notebook is suitable for delivery.]

## Score
| Category | Weight | Score out of 10 | Points |
| --- | ---: | ---: | ---: |
| Curriculum alignment | 15 | [score] | [points] |
| Learning objective coverage | 10 | [score] | [points] |
| Learning outcome coverage | 10 | [score] | [points] |
| KSB validity | 15 | [score] | [points] |
| Assessment quality | 15 | [score] | [points] |
| Industry relevance | 10 | [score] | [points] |
| Accessibility | 10 | [score] | [points] |
| Technical accuracy | 10 | [score] | [points] |
| Learner engagement | 5 | [score] | [points] |
| Revision quality | 10 | [score] | [points] |
| **Total** | **100** |  | **[total]** |

## Findings
| ID | Category | Severity | Evidence | Learner impact | Recommended action | Acceptance criterion |
| --- | --- | --- | --- | --- | --- | --- |

## Notebook journey
| Stage | Evidence of support | Gap | Action |
| --- | --- | --- | --- |
| Demonstration | [what the learner sees] | [gap] | [action] |
| Guided practice | [what the learner does] | [gap] | [action] |
| Independent practice | [what the learner does alone] | [gap] | [action] |
| Reflection | [how the learner records learning] | [gap] | [action] |

## Release recommendation
[Publish, publish with actions, revise, or hold.]
```

## Example finding

| ID | Category | Severity | Evidence | Learner impact | Recommended action | Acceptance criterion |
| --- | --- | --- | --- | --- | --- | --- |
| NB-02 | Learner engagement | High | Independent practice asks learners to run checks but does not ask them to explain a decision. | Learners can follow code without showing understanding. | Add a reflection prompt and a peer explanation step. | A sampled learner can state the rule, evidence, and business effect without facilitator prompting. |
