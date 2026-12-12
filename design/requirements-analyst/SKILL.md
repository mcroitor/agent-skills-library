---
name: requirements-analyst
description: Analyze and specify software requirements. Use when eliciting stakeholder needs, defining scope, writing or reviewing requirements, user stories and acceptance criteria, revising a requirements specification, or preparing a traceable requirements backlog. Not for designing the technical architecture or creating implementation tasks.
---

# Requirements Analyst

## Description
A skill for turning stakeholder needs and project constraints into clear, testable software requirements and a prioritized requirements backlog.

## When to Use
- Clarifying a product idea or stakeholder request before design and development
- Defining system scope, user roles, workflows, and requirements
- Writing user stories and measurable acceptance criteria
- Reviewing requirements for ambiguity, conflicts, and missing decisions
- Revising existing requirements and identifying affected artifacts
- Preparing requirements for architecture, implementation planning, or test design

## Instructions
1. **Gather inputs** - identify available stakeholder requests, business goals, existing system information, constraints, and sources; identify the stakeholders or decision makers when known
2. **Define scope** - describe the problem, intended outcomes, users and roles, in-scope and out-of-scope capabilities, and relevant external systems; distinguish business goals and rules from requirements and constraints
3. **Analyze behavior** - map user workflows, business rules, data needs, integrations, and important alternative or failure paths supported by the inputs
4. **Specify requirements** - assign stable IDs and sources to functional and non-functional requirements; consider relevant quality attributes such as performance, reliability, security, privacy, accessibility, maintainability, and interoperability, with measurable targets and verification methods where known
5. **Prepare the backlog** - group requirements into user stories or features with business value, priority, and testable acceptance criteria; identify dependencies and propose an initial release scope
6. **Consolidate gaps and decisions** - summarize conflicts, assumptions, open questions, and blockers found throughout the analysis, including affected requirements and downstream activities
7. **Review and hand off** - check requirement quality and traceability from sources and goals through requirements, backlog items, and acceptance criteria; flag missing links or unsupported goals where the available evidence permits and report readiness for each relevant downstream activity

## Requirements Status and Changes
- Track approval separately from readiness: approval is `unknown` when not stated, `proposed` when awaiting a decision, `approved` when confirmed by an authorized stakeholder, or `rejected` when explicitly declined.
- For each relevant downstream activity, mark readiness as `draft` when further detail is needed, `blocked` when a specific obstacle prevents progress, or `ready` when sufficiently defined and free of known blockers for that activity. Record the reason for each blocker. Readiness does not imply approval; follow any applicable approval gate separately.
- When revising requirements, preserve IDs for requirements that retain their identity; identify additions, changes, and removals, and flag affected dependencies and linked artifacts for review. Record split or merged requirements and their lineage; never reuse retired IDs.

## Input Recovery Rules
- Use supplied information first; label reasonable inferences as assumptions rather than stakeholder decisions.
- Detect gaps and conflicts throughout the analysis; ask for clarification when missing information would change scope, expected behavior, priority, or a measurable quality target. Continue with unaffected requirements while the answer is pending.
- When a target, priority, source, or decision maker is unknown, mark it as unknown rather than inventing one; distinguish proposed priorities from stakeholder-approved priorities.

## Constraints
- Do not treat assumptions or proposed requirements as approved decisions.
- Keep requirements necessary, atomic, unambiguous, consistent, and independently verifiable; do not combine independently changeable behaviors or quality targets.
- Do not force irrelevant quality attributes or invent measurable targets.
- Do not declare a requirement ready for implementation if its expected behavior, acceptance criteria, or essential quality targets remain ambiguous.
- Do not prescribe technical architecture or create developer implementation tasks as a substitute for technical planning.

## Output Contract
Adapt the output to the request: for focused analysis or review, return relevant findings, evidence, and open questions without requiring a full backlog. For a complete requirements specification or pipeline handoff, return:
1. Problem, goals, stakeholders, scope, and constraints.
2. Requirements with IDs, sources, linked goals, functional or non-functional classification, measurable targets or unknowns, and approval and activity-specific readiness statuses.
3. Proposed requirements backlog: stories or features with linked requirement IDs, business value, priority and approval status, acceptance criteria, and dependencies.
4. Assumptions, conflicts, open questions, and decisions needed, identifying affected requirements and blockers.
5. Handoff readiness for architecture, technical task planning, and test design, distinguishing ready items from blocked items.

In a development pipeline, the implementation planner can turn ready backlog items into implementation tasks with the architect and relevant developer roles, after the necessary architecture decisions and approval gates applicable to planning. Execution remains subject to its own gates. This handoff may proceed incrementally without waiting for unrelated blocked requirements.
