# Digital document review prompt

## Purpose

Use this prompt to review a theory content Google Doc for alignment, accuracy, accessibility, and usefulness to Level 4 Data Analyst learners. The review must produce a structured report that can be passed to the curriculum owner for revision.

## Scope

Use this prompt for a theory document, reading resource, or digital learning material. Review the document against the approved learning objectives, learning outcomes, KSB matrix, assessment requirements, and module context. Do not rewrite the whole document in the first pass. Identify evidence-based findings and propose actionable changes.

## Usage instructions

1. Replace the bracketed values with the document text, module details, and approved references.
2. Give the agent the current KSB matrix and traceability map as inputs.
3. Ask the agent to cite the section or paragraph for every finding.
4. Review the report with a subject matter expert before changing technical content.
5. Apply approved changes, validate them, re-score the document, and record the revision.
6. Do not publish a change that affects KSB wording, assessment demand, or evidence requirements without the required human approval.

## Inputs

- Google Doc text or exported markdown
- Module identifier and title
- Learning objectives and outcomes
- Approved KSB matrix
- Assessment task and criteria
- Reading list and source references
- Accessibility requirements
- Previous review findings and revision log

## Outputs

- A structured review report
- A category score out of 10 for each quality area
- Findings ranked by severity
- Evidence-based recommendations
- A revision list with owners and acceptance criteria
- A release recommendation and re-score plan

## Review process

The reviewer checks the document against the standards, then records findings and scores. The subject matter expert checks technical accuracy and current practice. The accessibility reviewer checks language, structure, links, images, and alternative text. The quality reviewer checks alignment and traceability. The curriculum owner applies approved changes and records validation in the revision log. Repeat the review until the release threshold is met or the remaining actions are formally accepted.

## Examples

```markdown
## Digital document review report

## Review details
- Document: [title]
- Version: [version]
- Reviewer: [name or role]
- Date: [date]
- Scope: [module and sections reviewed]

## Executive summary
[State the overall result in plain language.]

## Quality score
| Category | Weight | Score out of 10 | Points |
| --- | ---: | ---: | ---: |
| Curriculum alignment | 15 | [score] | [points] |
...
| **Total** | **100** |  | **[total]** |

## Critical findings
| ID | Severity | Evidence | Impact | Recommended action | Acceptance criterion |
| --- | --- | --- | --- | --- | --- |
| GD-01 | Critical | [section and quote] | [impact] | [action] | [testable result] |

## Findings by category
### Curriculum alignment
[Explain what is aligned and what is missing.]

## Revision plan
| Priority | File or section | Change | Owner | Due date | Validation |
| --- | --- | --- | --- | --- | --- |

## Release recommendation
[Publish, publish with actions, revise, or hold.]

## Change history
| Revision | Trigger | Change | Validation | Status |
```

## Example finding

| ID | Severity | Evidence | Impact | Recommended action | Acceptance criterion |
| --- | --- | --- | --- | --- | --- |
| GD-01 | High | The worked example explains validation steps but does not link to KSB-B01 or an audience-focused output. | Learners may complete the technical task without practising the communication outcome. | Add an audience analysis and a short stakeholder finding. | The revised example requires the learner to explain one issue and its impact to a non-technical manager. |
