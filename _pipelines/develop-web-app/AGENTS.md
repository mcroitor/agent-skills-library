# Web Application Development Pipeline

**Draft:** This workflow has not yet been validated through a complete application-development run.

Develop or substantially extend a web application with a frontend, PHP backend, and MariaDB database. Deliver an implementation and verification evidence for the agreed scope; passing this pipeline is not a production release.

## Activation and Exclusions

Use this pipeline when the user requests this workflow by name or provides this file for development using the stated stack. Do not run it for a standalone review, a small isolated change, or maintenance of pipeline files. Start only with the user's authorization to perform the requested development work; loading this file grants no permissions.

Production deployment, production data changes, and active security tests against production are outside this pipeline. A request for those actions requires a separate authorized workflow. Do not publish findings or create external tracker issues unless explicitly requested and authorized.

## Skill Dependencies

For a full run, the following skills are required in the indicated stages. The listed capabilities are mandatory for the respective handoffs.

- `requirements-analyst` — Stage 1: produce traceable requirements, acceptance criteria, approval and readiness information, and open questions.
- `architect` — Stage 2: define components, interfaces, architecture decisions, and risks from the approved requirements.
- `frontend-designer` — Stage 2: define an accessible, responsive interface design.
- `database-developer` — Stages 2 and 4: define and implement a relational schema and migrations.
- `implementation-planner` — Stage 3: produce traceable tasks, dependencies, verification criteria, and readiness information.
- `test-scenario-writer` — Stage 3: derive requirement-linked acceptance and boundary scenarios.
- `web-developer` — Stage 4: implement the frontend and integrate it with the backend.
- `php-developer` — Stage 4: implement the PHP backend and database integration.
- `test-writer` — Stage 4: implement appropriate automated tests for the agreed scope.
- `code-reviewer` — Stage 5: independently review the frozen changes and report evidence-backed findings and limitations.
- `web-security-reviewer` — Stage 5: independently assess the frozen application changes, security controls, findings, and limitations.

Conditional skills:

- `bootstrap-designer`, `tailwind-designer`, or `skeleton-designer` — Stage 4 only when the corresponding frontend approach is selected; use the matching skill in addition to the Stage 2 `frontend-designer` handoff.
- `mariadb-administrator` — Stages 2 and 4 when the agreed scope includes MariaDB administration, configuration, or operational backup and recovery work.
- `devops-engineer` — Stages 2 and 4 when local development infrastructure or CI configuration is included in the agreed scope.

These are skill names, not repository paths or proof of installation. No skill alternatives are defined.

## Inputs and Entry Point

Start at Stage 1. Required inputs are the user's product goal, intended users, requested capabilities, and authorization to work in the target project. For an existing application, obtain the project and the change baseline. Record the chosen PHP, MariaDB, frontend, and framework versions or identify them as undecided; do not invent them. Skill defaults are proposals, not evidence of installed or selected versions; confirm the choice before version-dependent work. Ask for missing information that materially affects scope, acceptance, architecture, access, or safe execution. Capture constraints, integrations, target environment, and existing conventions when available.

The user must confirm the Stage 1 requirements and the Stage 3 implementation plan before implementation. Missing confirmation blocks the affected transition. A ready requirement is not necessarily approved. Do not implement rejected requirements.

This draft supports a full run from Stage 1 only. It does not define later entry points, partial execution, persistence, or resumption of interrupted runs. Structured Markdown handoffs may be exchanged in the conversation during an uninterrupted run. Preserve stable requirement, story, task, and finding IDs; identify artifact locations and the reviewed change baseline where applicable. Before advancing, verify that each handoff contains the information required by its consumers; correct it or stop and request what is missing.

## Stages and Handoffs

1. **Analyze requirements.** The analyst uses `requirements-analyst` on the user inputs and relevant existing project context. Handoff: scope and constraints; functional and non-functional requirements with IDs and sources; stories, acceptance criteria, priorities and approval states; assumptions, dependencies, and unresolved questions. Obtain user confirmation of the scope and requirements before Stage 2; retain any rejected or unresolved items separately.
2. **Design the solution.** The architect uses `architect`, with `frontend-designer` and `database-developer`, on the approved requirements and existing system context. Use the relevant conditional database administration or DevOps skills when their conditions apply. Handoff: architecture and decision rationale; frontend flows and accessibility requirements; PHP interfaces; MariaDB data model, migration approach, and backup and recovery planning; security boundaries; relevant deployment or environment constraints; pending validation; and unresolved decisions. Do not proceed with unresolved decisions needed to plan the agreed scope.
3. **Plan implementation and verification.** The planner uses `implementation-planner` with the Stage 1 and 2 handoffs. The test designer uses `test-scenario-writer` on approved requirements and acceptance criteria. Consult the architect and relevant developer roles when available. Turn pending Stage 2 validation into tasks and checks, including backup and recovery validation when applicable; do not report it as passed without evidence. Handoff: ordered tasks with IDs, linked requirements, deliverables, verification, prerequisites, role, readiness and blockers; requirement-linked acceptance and boundary scenarios; and a plan for applicable non-functional checks. Show the plan and coverage to the user and obtain confirmation before implementation.
4. **Implement and prepare tests.** The implementation executor uses `web-developer`, `php-developer`, `database-developer`, and applicable conditional skills for their assigned ready tasks. Update task readiness as prerequisites are completed. The test executor uses `test-writer` to implement the agreed tests. Coordinate writes to shared files; do not overwrite concurrent work. Handoff: changed application, migrations and test files; task-to-change and requirement-to-test mappings; instructions for local setup and test execution; and explicit unimplemented tasks or limitations. Do not treat test creation as proof of passing tests.
5. **Verify and review.** Freeze a review snapshot of the Stage 4 changes, tests, and relevant surrounding project source and configuration, including relevant untracked files, together with the change baseline and artifact identifiers. Run the required code review, security review, and test execution branches described below. Handoff: separate review reports, test commands and results, criterion-level evidence, snapshot identity, unchecked items, and findings with stable IDs. The coordinator consolidates these into the quality gate without silently dropping disagreements.
6. **Accept the result.** After the quality gate passes, present the implementation, verification evidence, remaining non-blocking suggestions, and limitations to the user. Record the user's acceptance or requested changes. Route requested changes to the earliest affected stage and apply the revision rules below; if acceptance is withheld without actionable changes, report the approval blocker. User acceptance is separate from the technical quality gate and does not authorize production deployment.

## Parallel Review and Isolation

The three Stage 5 branches inspect the same immutable snapshot and approved requirements, architecture, task mappings, and applicable criteria:

- The code reviewer uses `code-reviewer` for correctness, maintainability, and project rules.
- The security reviewer uses `web-security-reviewer` for security controls and trust boundaries.
- The test executor runs the agreed test and non-functional checks, recording commands, environment, outcomes, and any checks not run. Do not run a check whose effects are unknown or unauthorized.

The reviewers must be separate from the implementation author and from each other, using separate agents or clean contexts without access to the author's private reasoning or the other reviewer's findings. Give both the same approved artifacts and snapshot. Confirm the required skill is available and compatible in each reviewer's context. Do not claim independence based only on role names.

Run the branches in parallel when the environment supports isolation; otherwise run them sequentially against the same snapshot with the same reviewer isolation. Tests must use an isolated copy or environment so they cannot modify the shared review snapshot or another branch's data. The coordinator owns the consolidated report; branches must not write shared review artifacts or change the snapshot. If the snapshot cannot be made or its identity cannot be verified, or an independent reviewer is unavailable, stop and report the blocker rather than substitute self-review.

Each branch reports the snapshot identity it used; the coordinator verifies the content identity of all reviewed inputs in the snapshot and test copy before and after the checks. Test-generated outputs outside those inputs do not change that identity. If reviewed inputs changed, invalidate the affected results. Wait for all three required branch results before passing the gate. If a branch fails, is unavailable, or returns an invalid or incomplete handoff, preserve the other results and report the affected criteria; do not treat the missing branch as successful. The coordinator records duplicate or conflicting findings with their original IDs and evidence, obtains reviewer clarification where needed, and does not silently discard unresolved material conflicts. Redact sensitive information in handoffs.

## Dependency and Failure Handling

When possible, verify always-required skills and the independent review capability before substantial work. Before each applicable skill-dependent stage, verify availability and compatibility with the capabilities listed above through the intended executor's discovery or loading mechanism; a repository copy alone is insufficient. Verify conditional skills only when applicable.

If a required skill is confirmed unavailable or incompatible, or its availability or compatibility is unverified, identify the blocker without calling an unverified skill absent. Offer supported recovery options, such as searching for or installing a compatible skill; if the environment cannot perform them, ask the user to provide the capability. Obtain any required consent for searching and the user's approval of source and installation scope before installation. Verify the recovered skill in the intended executor's context. If recovery is declined, unavailable, or unsuccessful, remain blocked. Never claim an unperformed stage completed.

Follow higher-priority instructions and the environment's permissions. For trade-offs, prioritize safety and authorization, then correctness and data integrity, then approved scope, then delivery speed or optional polish. Do not resolve a conflict with a required skill's method by silently ignoring it; report a material conflict and ask for direction. Do not send project code, credentials, or other sensitive data to third-party services.

## Quality Gate and Revision

The coordinator evaluates the following mandatory criteria for the current snapshot:

1. **Scope and traceability:** all agreed requirements and tasks are implemented and mapped to changes and verification; no required acceptance criterion is omitted.
2. **Tests:** every agreed acceptance and non-functional check has evidence, and all applicable automated and manual checks pass. An inability to execute a required check is not a passing result.
3. **Code review:** the independent review is complete and has no unresolved confirmed defect or violation of an applicable mandatory project rule. A substantiated risk with unverified conditions that could materially affect this criterion makes it unevaluable until resolved. Optional style suggestions do not block the gate.
4. **Security review:** the independent review is complete and has no unresolved confirmed security finding within scope. A conditional risk or provisional rating that could change the criterion's outcome makes it unevaluable until resolved; do not treat insufficient evidence as a pass.
5. **Consistency:** required branch results refer to the same snapshot, and no material contradiction or incomplete handoff remains unresolved.

For each criterion record **PASS**, **FAIL**, or **UNEVALUABLE**, with evidence and any unchecked items. A confirmed violation is **FAIL**; missing, incomplete, conflicting, or insufficient evidence that could change the result is **UNEVALUABLE**. Aggregate in this order:

- **FAIL** if any mandatory criterion fails, even if another is unevaluable.
- **UNEVALUABLE** if none fails and at least one is unevaluable.
- **PASS** only when every mandatory criterion passes.

Keep known failures and missing evidence visible regardless of the aggregate. For a failed gate, route each issue to the earliest affected stage: requirements to Stage 1, design or security boundaries to Stage 2, task or verification planning to Stage 3, implementation or tests to Stage 4, and review or execution defects to Stage 5. For an unevaluable criterion, obtain the missing evidence or clarification; if it is unavailable, stop as blocked. Reconfirm changed requirements or plans with the user.

Keep a consolidated issue log with original reviewer IDs, affected artifacts, evidence, and resolution status; namespace IDs by reviewer if they collide. A newly identified finding is not necessarily newly introduced; record its origin as unknown when the baseline is insufficient. Retain links to all original IDs when findings are merged or split. Mark findings resolved only after the appropriate reviewer verifies the correction.

Changes invalidate affected downstream handoffs and gate decisions. Revalidate or regenerate affected artifacts, create a new snapshot, and rerun affected tests and both independent reviews against it before evaluating the gate again. Do not reuse stale gate results.

## Termination

Allow at most three revision cycles after the initial Stage 5 review. A cycle starts with changes or evidence collection addressing a gate issue or user-requested change and ends with a new Stage 5 review; evidence-only follow-up reviews count. Track the cycle number and issue log during the run. Material progress is reviewer-verified resolution, evidence-backed reduction in severity, satisfaction of an unmet criterion, or obtaining evidence needed to evaluate a blocked criterion; cosmetic changes alone are not progress. Stop early if a blocking issue remains and two consecutive cycles show no material progress.

- **COMPLETED:** the quality gate passed and the user accepted the result.
- **FAILED:** the early-stop condition was met, or another revision cycle is needed but the cycle limit has been reached.
- **BLOCKED:** required input, approval, skill, independent reviewer, safe execution capability, or evidence is unavailable, unless the failure condition above already applies.
- **INTERRUPTED:** the run stopped for another reason before completion.

Report the latest gate separately as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_RUN** before any current-snapshot review results exist. If some current results exist but a required branch is missing, evaluate known failures and mark affected criteria unevaluable. Never report success after an interrupted, blocked, or failed run.

## Final Report

Report the pipeline and gate states, stages actually run, agreed scope, implementation and test artifact locations, snapshot identity, criteria and evidence, reviewer findings and issue statuses, user acceptance, unresolved risks, unchecked items, and blockers. State that production deployment was not performed. Passing the gate is an internal review result, not a guarantee of security or fitness for production.
