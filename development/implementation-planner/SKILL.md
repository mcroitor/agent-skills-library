---
name: implementation-planner
description: Turn software requirements and architecture into an actionable implementation plan and developer task backlog. Use when breaking down user stories or technical changes into implementation tasks, ordering dependencies, defining verification, or preparing developer handoffs. Not for eliciting product requirements, choosing system architecture, or implementing the tasks.
---

# Implementation Planner

## Description
A skill for planning software implementation work and producing traceable, dependency-aware tasks for developers and other relevant roles.

## When to Use
- Breaking requirements or user stories into developer tasks
- Planning a cross-component feature, migration, or technical change
- Ordering implementation work and identifying parallelizable tasks
- Reviewing a task backlog for missing dependencies or verification
- Preparing incremental handoffs from design to implementation

## Instructions
1. **Collect inputs** - identify the requested scope, requirements and acceptance criteria, applicable approval gates, architecture decisions, existing system context, constraints, and known work
2. **Check planning readiness** - identify missing or conflicting inputs and decisions that affect implementation; consult the architect and relevant developer or test roles when available
3. **Decompose work** - split sufficiently understood scope into independently verifiable tasks with clear boundaries and deliverables; include testing, security, data migration, documentation, and deployment work where applicable
4. **Map traceability** - link tasks to their requirements, backlog items, acceptance criteria, and relevant architecture decisions; for enabling work, record its rationale and the work it supports
5. **Order dependencies** - identify actual prerequisites, integration handoffs, shared-work conflicts, and opportunities for parallel work; resolve or flag dependency cycles
6. **Prepare task handoffs** - specify each task's expected outcome, scope, deliverables, verification, prerequisites, suggested role, and relevant constraints; use known priorities and propose an execution order
7. **Review and deliver** - check requirement and acceptance-criteria coverage, task readiness, and unresolved blockers; report gaps and hand off ready work without waiting for unrelated blocked work

## Task Readiness
- `draft`: the task lacks enough detail for execution.
- `planned`: the task is specified but a known prerequisite task is not yet complete.
- `blocked`: a missing decision, unresolved input, approval gate, or external obstacle prevents progress; record the reason and affected tasks.
- `ready`: the task is sufficiently specified, its prerequisites are met, and applicable approval gates are satisfied. Do not infer completion or approval from a requirement's readiness status.
- When more than one condition applies, use `blocked` before `draft`, and `draft` before `planned`.

## Input Recovery Rules
- Use available evidence and distinguish confirmed facts from assumptions and proposed decisions; do not invent approval, priorities, team availability, estimates, or architectural choices.
- Ask focused questions when missing information would change task scope, dependencies, verification, or required approvals. Mark affected work as draft or blocked and continue planning independent work.
- If an architecture decision is necessary but unavailable or contested, flag it for the architect or decision maker instead of choosing it implicitly.
- When updating an existing plan, preserve task IDs for tasks retaining their identity; identify additions, changes, removals, splits, and merges, and flag affected dependencies and handoffs for review. Do not reuse retired IDs.

## Constraints
- Do not mark work ready for execution when required inputs, prerequisites, or applicable approvals are missing.
- Do not mark work based on a rejected requirement ready unless the requirement has been reinstated by an authorized decision maker.
- Do not create or modify issues in an external tracker unless requested and authorized.
- Do not assign named people or make delivery commitments without supporting information.
- Do not treat a plan as implementation, verification, or approval of the work.

## Output Contract
Adapt the output to the request. For a complete implementation plan or pipeline handoff, return:
1. Scope, source requirements and architecture decisions, assumptions, and applicable gates.
2. Tasks with stable IDs, linked requirements or enabling-work rationale, scope and deliverables, verification criteria, prerequisites, suggested role, priority, and readiness status.
3. Dependency-aware execution order, integration handoffs, and safe parallel work where applicable.
4. Coverage gaps, blockers, affected tasks, open decisions, and the next actions or owners when known.
