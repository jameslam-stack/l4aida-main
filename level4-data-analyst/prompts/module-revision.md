# Module revision prompt

## Purpose

Use this prompt to turn review findings, learner feedback, or EPA performance data into a controlled revision roadmap. It produces an implementation plan with priorities, owners, acceptance criteria, validation tests, and re-score requirements.

## Scope

Use this prompt for a new module revision or a response to a material review finding. It covers content, activities, assessments, evidence, accessibility, technical accuracy, learner support, and governance. It does not give the agent authority to approve standards, KSB wording, assessment changes, or publication.

## Usage instructions

1. Replace the bracketed values with the review report, current module version, and approved standards.
2. Ask the agent to prioritise learner and assessment risk before editorial improvements.
3. Require every recommendation to include an owner, due date, acceptance criterion, and validation method.
4. Keep the approved KSB wording unchanged unless the apprenticeship lead approves a source change.
5. Apply revisions in a controlled branch or version, test the changes, and re-score the module.
6. Record each material change in the revision log and repeat the review loop.

## Inputs

- Current module package and traceability map
- Self audit, peer review, learner feedback, or EPA performance report
- Approved standard, assessment plan, and KSB matrix
- Affected content, notebook, assessment, and evidence files
- Accessibility and technical requirements
- Existing revision log and release decision

## Outputs

- A structured revision roadmap
- Prioritised findings and rationale
- Specific file and section changes
- Owners, due dates, and acceptance criteria
- Validation and re-score plan
- A publication recommendation and open-risk record

## Review process

The curriculum designer coordinates the roadmap. The subject matter expert checks technical changes. The workshop author checks learner activities. The quality reviewer checks alignment, accessibility, assessment quality, and evidence. The apprenticeship lead approves KSB, assessment, and release decisions. Apply the approved revisions, test the changes, re-score quality, record the change history, and repeat the review until the acceptance criteria are met.

## Examples

```markdown
# Module revision roadmap

## Revision details
- Module: [identifier and title]
- Current version: [version]
- Trigger: [review, feedback, EPA performance, or standards change]
- Planner: [name or role]
- Date: [date]

## Executive summary
[State the main risks and the proposed release route.]

## Prioritised revision plan
| Priority | Finding ID | Affected area | Current state | Proposed change | Owner | Due date | Acceptance criterion | Validation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Traceability impact
| KSB | Objective | Outcome | Content | Activity | Assessment | Evidence | Impact |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Validation plan
| Change | Test or review | Expected result | Evidence location | Owner | Status |
| --- | --- | --- | --- | --- | --- |

## Quality re-score
| Category | Previous score | Revised score | Evidence |
| --- | ---: | ---: | --- |

## Publication decision
[Publish, publish with actions, revise, or hold.]

## Change history
| Revision | Trigger | Files changed | Validation result | Approver | Status |
| --- | --- | --- | --- | --- | --- |
```

## Example roadmap entry

| Priority | Finding ID | Affected area | Current state | Proposed change | Owner | Due date | Acceptance criterion | Validation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CA-03 | Assessment | The task assesses chart creation but not explanation of findings. | Add a three-sentence stakeholder finding and a recommendation criterion. | Curriculum designer | 2026-09-30 | A learner response includes an accurate finding, clear explanation, and justified recommendation. | Quality reviewer samples three responses and confirms the criterion is observable. |
