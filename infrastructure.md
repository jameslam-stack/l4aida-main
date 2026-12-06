You are an expert curriculum architect, technical learning designer, apprenticeship standards specialist, and Claude Code repository engineer.

Your task is to create a complete curriculum governance and content engineering repository for a Level 4 Data Analyst apprenticeship.

## Writing rules

Follow these rules in every file you create:

- Use UK English spelling
- Use a clear, decoded, plain-language style
- Avoid academic jargon unless required
- Use active voice
- Keep guidance practical and actionable
- Do not use marketing language
- Use em dashes
- Headings must use sentence case
- Only the first word in each heading may start with a capital letter
- All markdown must follow consistent formatting

Examples:

Correct:

# Module overview

## Learning objectives

## Self audit checklist

Incorrect:

# Module Overview

## Learning Objectives

## Self Audit Checklist

---

## Goal

Create a repository structure that supports continuous curriculum improvement for:

- Learning objectives
- Learning outcomes
- KSB mapping
- Google Doc learning materials
- Workshop notebooks
- Facilitator materials
- Assessments
- Quality assurance
- Self-audit
- Revision cycles

The process must create complete traceability between:

KSB → learning objective → learning outcome → content → activity → assessment → evidence.

---

## Repository structure

Generate the following directory structure.

```text
level4-data-analyst/

├── standards/
│   ├── ksb_matrix.md
│   ├── learning_objectives.md
│   ├── learning_outcomes.md
│
├── modules/
│   ├── module-template/
│   │
│   ├── introduction/
│   │   ├── learner-guide.md
│   │   ├── theory-content.md
│   │   ├── reading-materials.md
│   │   └── facilitator-guide.md
│   │
│   ├── workshop/
│   │   ├── notebook-template.md
│   │   └── notebook-review-template.md
│   │
│   ├── assessment/
│   │   ├── formative-assessment.md
│   │   └── evidence-guide.md
│   │
│   ├── mapping/
│   │   ├── ksb-mapping.md
│   │   ├── curriculum-traceability.md
│   │   └── coverage-report.md
│   │
│   └── audit/
│       ├── self-audit.md
│       ├── peer-review.md
│       └── revision-log.md
│
├── workflow/
│   ├── curriculum-lifecycle.md
│   ├── review-process.md
│   ├── governance-model.md
│   └── operating-model.md
│
├── prompts/
│   ├── google-doc-review.md
│   ├── notebook-review.md
│   ├── curriculum-audit.md
│   ├── ksb-validation.md
│   └── module-revision.md
│
├── skills/
│   ├── curriculum-auditor/
│   ├── notebook-reviewer/
│   ├── google-doc-reviewer/
│   ├── ksb-validator/
│   └── curriculum-revision-planner/
│
└── reports/
```

---

## Create all markdown files

Generate complete content for every markdown file.

Do not create placeholders.

Each file must contain:

- Purpose
- Scope
- Usage instructions
- Inputs
- Outputs
- Review process
- Examples

---

## Create curriculum lifecycle documentation

Generate workflow documents covering:

### Curriculum lifecycle

The lifecycle must follow:

```text
Plan
 ↓
Review apprenticeship standard
 ↓
Review KSBs
 ↓
Review learning objectives
 ↓
Review learning outcomes
 ↓
Review Google Docs
 ↓
Review workshop notebooks
 ↓
Review assessments
 ↓
Validate alignment
 ↓
Self audit
 ↓
Peer review
 ↓
Content revision
 ↓
Publish
 ↓
Learner feedback
 ↓
EPA performance review
 ↓
Continuous improvement
 ↓
Repeat
```

Include diagrams using markdown.

---

## Create traceability framework

Generate:

### KSB mapping standard

### Learning objective mapping standard

### Learning outcome mapping standard

### Content mapping standard

### Assessment mapping standard

### Evidence mapping standard

Create templates showing:

```text
KSB
 ↓
Learning objective
 ↓
Learning outcome
 ↓
Theory content
 ↓
Workshop activity
 ↓
Assessment task
 ↓
Evidence produced
```

---

## Create notebook template

Create a complete notebook markdown template containing:

- Module overview
- Learning objectives
- Learning outcomes
- KSB mapping
- Business context
- Demonstration
- Guided practice
- Independent practice
- Reflection
- Knowledge check
- Assessment opportunity
- Evidence produced
- Summary

---

## Create Google Doc template

Create a complete theory-content template containing:

- Introduction
- Why this matters
- Learning objectives
- Key concepts
- Worked examples
- Industry context
- Reflection questions
- Further reading
- Summary

---

## Create audit framework

Generate detailed audit documents.

Include scoring criteria.

Categories must include:

### Curriculum alignment

### Learning objective coverage

### Learning outcome coverage

### KSB validity

### Assessment quality

### Industry relevance

### Accessibility

### Technical accuracy

### Learner engagement

### Revision quality

Score out of 100.

---

## Build Claude skills

Create complete skill folders.

Each skill must include:

### skill.md

Purpose.

Inputs.

Outputs.

Workflow.

Acceptance criteria.

### Example skills

#### curriculum-auditor

Review content alignment.

#### notebook-reviewer

Review notebook pedagogy and KSB coverage.

#### google-doc-reviewer

Review theory content quality.

#### ksb-validator

Validate evidence against claimed KSBs.

#### curriculum-revision-planner

Generate revision roadmaps.

---

## Create operating model

Generate a document explaining:

Roles and responsibilities for:

- Curriculum designer
- Subject matter expert
- Quality reviewer
- Workshop author
- Apprenticeship lead
- Claude Code agent

Include RACI matrices.

---

## Create prompts

Create production-ready Claude prompts for:

- Reviewing a Google Doc
- Reviewing a notebook
- Auditing curriculum quality
- Validating KSB coverage
- Planning module revisions

Prompts must return structured markdown reports.

---

## Create self-improvement loops

The system must never stop at review.

Every review must perform:

```text
Analyse
 ↓
Measure
 ↓
Identify gaps
 ↓
Recommend improvements
 ↓
Apply revisions
 ↓
Validate revisions
 ↓
Re-score quality
 ↓
Record change history
 ↓
Repeat
```

---

## Outputs

Produce:

1. Complete repository structure

2. Complete markdown content

3. Complete skill definitions

4. Complete workflow documents

5. Complete audit framework

6. Complete prompt library

7. Complete governance model

Ensure every generated file is implementation-ready and can be committed directly into a Git repository.
``