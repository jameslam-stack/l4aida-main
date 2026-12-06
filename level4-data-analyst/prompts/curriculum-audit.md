# Curriculum audit prompt

## Purpose

Use this prompt to audit a complete module or curriculum package against the Level 4 Data Analyst curriculum standards. It produces a scored quality report, identifies gaps, and creates a revision loop rather than stopping at review.

## Scope

Use this prompt for a module release, scheduled curriculum review, or response to learner feedback or EPA performance findings. Review the full route from KSB to evidence, including objectives, outcomes, Google Docs, notebooks, assessments, facilitator materials, and governance records. The prompt must not treat a document link as proof of learner achievement.

## Usage instructions

1. Replace the bracketed values with the module or curriculum package.
2. Provide the approved standard, assessment plan, KSB matrix, traceability map, and current revision log.
3. Ask the reviewer to score all ten categories out of 100 using the weights in the report.
4. Require file and section references for every finding.
5. Separate critical gaps from improvements.
6. Recommend changes, assign owners, validate revisions, re-score quality, and record change history.
7. Do not approve a module with a missing required KSB route, inaccessible assessed content, or an assessment that does not match its outcome.

## Inputs

- Module or curriculum package
- Approved apprenticeship standard and assessment plan
- KSB matrix and source version
- Learning objective and outcome registers
- Content, reading, workshop, assessment, and evidence registers
- Learner feedback, facilitator notes, and EPA performance
- Self audit, peer review, and revision history
- Accessibility and technical validation records

## Outputs

- A structured curriculum audit report
- A 100-point score and release decision
- A KSB-to-evidence coverage map
- Critical and non-critical findings
- A revision roadmap with owners and due dates
- Validation results and a re-scored quality record
- A continuous improvement action for the next cycle

## Review process

The curriculum auditor analyses the package, measures quality, identifies gaps, and recommends improvements. The module owner applies approved revisions. The subject matter expert validates technical changes, the quality reviewer checks alignment and evidence, and the apprenticeship lead approves standards or assessment changes. The auditor re-scores the revised package and records the change history. Repeat until the release threshold is met or a formal exception is approved.

## Examples

```markdown
# Curriculum audit report

## Review details
- Scope: [module or curriculum]
- Version: [version]
- Auditor: [name or role]
- Date: [date]
- Source standards: [standard and assessment plan versions]

## Executive summary
[State the overall quality, main risks, and release recommendation.]

## Quality score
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

## Coverage
| KSB | Objective | Outcome | Content | Activity | Assessment | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Critical findings
| ID | Category | Evidence | Impact | Required action | Acceptance criterion | Owner |
| --- | --- | --- | --- | --- | --- | --- |

## Improvement loop
| Step | Action | Evidence or record |
| --- | --- | --- |
| Analyse | [what was found] | [audit section] |
| Measure | [score or performance measure] | [data source] |
| Identify gaps | [gap list] | [coverage report] |
| Recommend improvements | [prioritised actions] | [revision plan] |
| Apply revisions | [changes made] | [revision log] |
| Validate revisions | [validation result] | [test or review] |
| Re-score quality | [new score] | [re-audit] |
| Record change history | [revision identifier] | [revision log] |
| Repeat | [next review trigger] | [review date] |

## Release recommendation
[Publish, publish with actions, revise, or hold.]
```

## Example finding

| ID | Category | Evidence | Impact | Required action | Acceptance criterion | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| CA-03 | Assessment quality | AS-ANA-01 marks the chart but does not assess whether the learner explains the finding. | The task does not fully demonstrate the communication KSB. | Add a written finding and an audience-appropriate recommendation. | A sampled response includes an accurate finding, a clear explanation, and a justified recommendation. | Curriculum designer |
