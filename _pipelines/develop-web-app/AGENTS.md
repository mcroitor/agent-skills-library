# Web Application Development Pipeline

**Draft:** This workflow has not yet been validated through a complete application-development run.

Develop or substantially extend a web application with a frontend, PHP backend, and MariaDB or SQLite database. Deliver an implementation and verification evidence for the agreed scope; passing this pipeline is not a production release.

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
- `sqlite-db-developer` — Stages 2 and 4 when SQLite is selected: design and implement SQLite-specific schema, connections, migrations, concurrency handling, and backup and recovery as applicable to the agreed scope, in addition to `database-developer`.
- `mariadb-administrator` — Stages 2 and 4 when the agreed scope includes MariaDB administration, configuration, or operational backup and recovery work.
- `devops-engineer` — Stages 2 and 4 when local development infrastructure or CI configuration is included in the agreed scope.

These are skill names, not repository paths or proof of installation. No skill alternatives are defined; the database choices are not substitutes for unavailable skills.

## Inputs and Entry Point

Start at Stage 1. Required inputs are the user's product goal, intended users, requested capabilities, and authorization to work in the target project. For an existing application, obtain the project and the change baseline. Respect the user's choice of MariaDB or SQLite and preserve an existing application's database unless a migration is explicitly requested and authorized; another database engine is outside this pipeline's scope. If no database is specified for a new application, propose MariaDB first, with SQLite as an alternative; confirm the choice before Stage 2. Record the chosen PHP, database engine, frontend, and framework versions or identify them as undecided; do not invent them. For SQLite, verify the library and driver used by the application before version-dependent work. Skill defaults are proposals, not evidence of installed or selected versions; confirm the choice before version-dependent work. Ask for missing information that materially affects scope, acceptance, architecture, access, or safe execution. Capture constraints, integrations, target environment, and existing conventions when available.

The user must confirm the Stage 1 requirements and the Stage 3 implementation plan before implementation. Missing confirmation blocks the affected transition. A ready requirement is not necessarily approved. Do not implement rejected requirements.

This draft supports a full run from Stage 1 only. It does not define later entry points, partial execution, persistence, or resumption of interrupted runs. Structured Markdown handoffs may be exchanged in the conversation during an uninterrupted run. Preserve stable requirement, story, acceptance criterion, verification scenario, check, task, and finding IDs; identify artifact locations and the reviewed change baseline where applicable. Before advancing, verify that each handoff contains the information required by its consumers; correct it or stop and request what is missing.

## Local Build and Test Environment

Recommend Docker and Docker Compose for repeatable local builds and applicable automated tests when they fit the user's scope and environment. They are optional unless the user requires them; do not add CI/CD, registry pushes, or deployment solely because containers are used. If Docker is declined, unavailable, or unsuitable, propose an alternative that meets the agreed isolation and verification requirements. If the user requires Docker and it cannot be used, report the blocker; do not substitute another environment without the user's approval. Reconfirm any change to an approved plan.

When Docker is selected, verify Docker, an authorized usable daemon, and Compose if used before depending on them. Obtain required authorization for image pulls, builds, and starting services; do not install tools or change daemon configuration without authorization. Include environment design and setup tasks in Stages 2 and 3, and deliver the applicable Dockerfile, Compose configuration, and local build and test instructions in Stage 4. Record the actual runtime and service versions, image identifiers or digests where available, and commands and results with Stage 5 evidence. Required manual checks may use another authorized environment; report any required check that cannot be performed.

Use isolated test data and per-run containers, networks, volumes, and databases, with non-conflicting ports when needed. Do not expose services unnecessarily, embed secrets in images or build contexts, or send sensitive project data to an unauthorized daemon or service. Clean up only explicitly identified resources created for the run, when authorized; never remove shared or unrelated resources. Containers do not by themselves establish reviewer independence or replace the snapshot and test-isolation rules below.

## Stages and Handoffs

1. **Analyze requirements.** The analyst uses `requirements-analyst` on the user inputs and relevant existing project context. Handoff: scope and constraints; functional and non-functional requirements with IDs and sources; stories, acceptance criteria with IDs, priorities and approval states; assumptions, dependencies, and unresolved questions. Obtain user confirmation of the scope and requirements before Stage 2; retain any rejected or unresolved items separately.
2. **Design the solution.** The architect uses `architect`, with `frontend-designer` and `database-developer`, on the approved requirements and existing system context. Use `sqlite-db-developer` when SQLite is selected and the relevant conditional MariaDB administration or DevOps skills when their conditions apply. Handoff: architecture and decision rationale; frontend flows and accessibility requirements; PHP interfaces; the selected database's data model, migration approach, backup and recovery planning, and relevant concurrency and storage constraints; security boundaries; relevant deployment or environment constraints; pending validation; and unresolved decisions. Do not proceed with unresolved decisions needed to plan the agreed scope.
3. **Plan implementation and verification.** The planner uses `implementation-planner` with the Stage 1 and 2 handoffs. The test designer uses `test-scenario-writer` on approved requirements and acceptance criteria. Consult the architect and relevant developer roles when available. Turn pending Stage 2 validation into tasks and checks, including backup and recovery validation when applicable; do not report it as passed without evidence. Map every approved acceptance criterion to at least one planned check, identify verification scenarios and checks by stable IDs, and record unmapped criteria as blockers to implementation. Handoff: ordered tasks with IDs, linked requirements, deliverables, verification, prerequisites, role, readiness and blockers; criterion-linked acceptance and boundary scenarios; and a plan for applicable non-functional checks. Show the plan and coverage to the user and obtain confirmation before implementation.
4. **Implement and prepare tests.** The implementation executor uses `web-developer`, `php-developer`, `database-developer`, and applicable conditional skills, including `sqlite-db-developer` when SQLite is selected, for their assigned ready tasks. After each plan approval, recompute readiness before selecting work: clear only approval blockers resolved by that approval, and retain other blockers and unmet prerequisites. Update readiness as prerequisites are completed. If unfinished tasks remain but none is ready or in progress, stop and report the remaining blockers, missing task details, or verified dependency cycle. The test executor uses `test-writer` to implement the agreed tests. Coordinate writes to shared files; do not overwrite concurrent work. Handoff: changed application, migrations and test files; task-to-change, requirement-to-check, and criterion-to-check mappings; instructions for local setup and test execution; and explicit unimplemented tasks or limitations. Do not treat test creation as proof of passing tests.
5. **Verify and review.** Freeze a review snapshot of the Stage 4 changes, tests, and relevant surrounding project source and configuration, including relevant untracked files, together with the approved requirements, architecture, task mappings, applicable criteria, change baseline, and artifact identifiers. Run the required code review, security review, and test execution branches described below. Link each agreed check, including manual checks, to its current evidence or record the missing evidence. Handoff: separate review reports, test commands and results, criterion-level evidence, snapshot identity, unchecked items, and findings with stable IDs. The coordinator consolidates these into the quality gate without silently dropping disagreements.
6. **Accept the result.** After the quality gate passes, present the implementation, verification evidence, remaining non-blocking suggestions, and limitations to the user. Record the user's acceptance or requested changes. Route requested changes to the earliest affected stage and apply the revision rules below; if acceptance is withheld without actionable changes, report the approval blocker. User acceptance is separate from the technical quality gate and does not authorize production deployment.

## Parallel Review and Isolation

The three Stage 5 branches inspect the same immutable snapshot and approved requirements, architecture, task mappings, and applicable criteria:

- The code reviewer uses `code-reviewer` for correctness, maintainability, and project rules.
- The security reviewer uses `web-security-reviewer` for security controls and trust boundaries.
- The test executor runs the agreed test and non-functional checks, recording commands, environment, outcomes, and any checks not run. Do not run a check whose effects are unknown or unauthorized.

The reviewers must be separate from the implementation author and from each other, using separate agents or clean contexts without access to the author's private reasoning or the other reviewer's findings. Give both the same approved artifacts and snapshot. On re-review, also give each reviewer only their own previous reports and finding history; keep the coordinator's consolidated issue log private during review. Confirm the required skill is available and compatible in each reviewer's context. Do not claim independence based only on role names.

Run the branches in parallel when the environment supports isolation; otherwise run them sequentially against the same snapshot with the same reviewer isolation. Tests must use an isolated copy or environment so they cannot modify the shared review snapshot or another branch's data. For SQLite, isolate each test run's database and any journal or WAL files from the snapshot and other runs; connections participating in the same concurrency test may share that run's database. Use consistent fixtures; do not copy only the main file of a live database without a verified consistent procedure. The coordinator owns the consolidated report; branches must not write shared review artifacts or change the snapshot. If the snapshot cannot be made or its identity cannot be verified, or an independent reviewer is unavailable, stop and report the blocker rather than substitute self-review.

Each branch reports the snapshot identity it used; the coordinator verifies the content identity of all reviewed inputs in the snapshot and test copy before and after the checks. Test-generated outputs outside those inputs do not change that identity. If reviewed inputs in a branch's test copy change, invalidate that branch's affected results; if common reviewed inputs change, invalidate all results and follow the revision rules below. Wait for all three required branch results before passing the gate. If a branch fails, is unavailable, or returns an invalid or incomplete handoff, preserve the other results and report the affected criteria; do not treat the missing branch as successful. The coordinator records duplicate or conflicting findings with their original IDs and evidence, obtains reviewer clarification where needed without disclosing another reviewer's findings, and does not silently discard unresolved material conflicts. Redact sensitive information in handoffs.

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

For each criterion record **PASS**, **FAIL**, or **UNEVALUABLE**, with evidence and any unchecked items. A confirmed violation is **FAIL**, even when a review is incomplete; otherwise missing, incomplete, conflicting, or insufficient evidence that could change the result is **UNEVALUABLE**. A completed review can still fail its criterion; a partial or blocked required review cannot pass it. Aggregate in this order:

- **FAIL** if any mandatory criterion fails, even if another is unevaluable.
- **UNEVALUABLE** if none fails and at least one is unevaluable.
- **PASS** only when every mandatory criterion passes.

Keep known failures and missing evidence visible regardless of the aggregate. For a failed gate, route each issue to the earliest affected stage: requirements to Stage 1, design or security boundaries to Stage 2, task or verification planning to Stage 3, implementation or tests to Stage 4, and review or execution defects to Stage 5. For an unevaluable criterion, obtain the missing evidence or clarification; if it is unavailable, stop as blocked. Reconfirm changed requirements or plans with the user.

Keep a consolidated issue log with original reviewer IDs, affected artifacts, evidence, and resolution status; namespace IDs by reviewer if they collide. A newly identified finding is not necessarily newly introduced; record its origin as unknown when the baseline is insufficient. Retain links to all original IDs when findings are merged or split. Mark findings resolved only after the appropriate reviewer verifies the correction; for a merged issue, require each originating reviewer to verify the disposition of their own findings.

Changes invalidate affected downstream handoffs and gate decisions. Revalidate or regenerate affected artifacts. Whenever the common reviewed inputs change, create a new snapshot and rerun both independent reviews and all agreed checks against it before evaluating the gate again. If only missing evidence is collected and the common reviewed inputs remain identical, retain verified results for that snapshot only when their relevant execution conditions are verified to remain valid; repeat incomplete reviews or checks and any whose evidence is invalid or cannot be verified. Reviewer-specific histories and branch outputs are not themselves changes to the common reviewed inputs. Do not reuse stale gate results.

## Termination

Allow at most three revision cycles after the initial Stage 5 review. A cycle starts with changes or evidence collection addressing a gate issue or user-requested change and ends with a new Stage 5 evaluation after the required follow-up reviews and checks; evidence-only follow-ups count. Track the cycle number and issue log during the run. Material progress is reviewer-verified resolution, evidence-backed reduction in severity, satisfaction of an unmet criterion, or obtaining evidence needed to evaluate a blocked criterion; cosmetic changes alone are not progress. Stop early if a blocking issue remains and two consecutive cycles show no material progress.

- **COMPLETED:** the quality gate passed and the user accepted the result.
- **FAILED:** the early-stop condition was met, or another revision cycle is needed but the cycle limit has been reached.
- **BLOCKED:** required input, approval, skill, independent reviewer, safe execution capability, or evidence is unavailable, unless the failure condition above already applies.
- **INTERRUPTED:** the run stopped for another reason before completion.

Report the latest gate separately as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_RUN** before any current-snapshot review results exist. If some current results exist but a required branch is missing, evaluate known failures and mark affected criteria unevaluable. Never report success after an interrupted, blocked, or failed run.

## Final Report

Report the pipeline and gate states, stages actually run, agreed scope, implementation and test artifact locations, snapshot identity, criteria and evidence, reviewer findings and issue statuses, user acceptance, unresolved risks, unchecked items, and blockers. State that production deployment was not performed. Passing the gate is an internal review result, not a guarantee of security or fitness for production.
