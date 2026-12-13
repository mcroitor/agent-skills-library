# C++ Desktop Application Development Pipeline

Develop or substantially extend a C++ desktop application and deliver implementation and verification evidence for the approved scope. Passing this pipeline is an internal quality result, not a guarantee of production readiness.

## Activation and Exclusions

Use this pipeline when the user requests development of a new C++ desktop application or a substantial desktop capability, explicitly by name or by providing this file. Do not run it for a web application, an isolated bug fix, a standalone review, a library that has no desktop user interface, or maintenance of pipeline files.

Production deployment, application-store submission, release publication, production data changes, and active security testing against production are outside this pipeline. They require a separate authorized workflow. Do not sign or publish release artifacts, publish findings, or create external tracker items unless explicitly requested and authorized.

## Skill Dependencies

For a full run, use the following skills at the indicated stages. Their required capabilities are part of the corresponding handoffs.

- `requirements-analyst` — Stage 1: produce traceable requirements, acceptance criteria, approval and readiness information, and open questions.
- `architect` — Stage 2: define components, interfaces, architecture decisions, and risks from the approved requirements.
- `cpp-developer` — Stages 2 and 4: support C++ design decisions and implement approved behavior using the project's language standard and conventions.
- `implementation-planner` — Stage 3: produce traceable tasks, dependencies, verification criteria, and readiness information.
- `test-scenario-writer` — Stage 3: derive requirement-linked acceptance and boundary scenarios.
- `test-writer` — Stage 4: implement appropriate automated tests for the agreed scope.
- `cpp-code-reviewer` — Stage 5: independently review the frozen changes for C++ correctness, safety, portability, build integration, and project-rule compliance.

Conditional skills:

- `frontend-designer` — Stage 2 when its interface-design and accessibility capabilities are suitable for the agreed desktop UI. It does not establish implementation competence for a GUI framework.
- `cmake-builder` — Stages 2, 4, and 5 whenever CMake is the existing or approved build system.
- `linux-cpp-developer` or `windows-cpp-developer` — Stage 4 when the approved implementation includes Linux- or Windows-specific native functionality, respectively; use in addition to `cpp-developer`.
- `devops-engineer` — Stages 2-5 when CI/CD configuration or build automation is included in the approved scope.
- `technical-documentation-specialist` — Stage 4 when substantial standalone user or developer documentation is included in the approved scope.

These are skill names, not repository paths or proof of installation. No skill alternatives are defined. A repository copy alone does not establish that a skill is available or compatible in its intended executor's context.

## Priority and Conflict Resolution

Follow higher-priority instructions and environment permissions. For pipeline decisions, prioritize safety, authorization, and data integrity; approved requirements and compatibility obligations; existing project contracts and documented conventions; required verification; then maintainability, performance, and optional improvements. Treat skill defaults as proposals.

If a mandatory skill constraint conflicts with the approved scope, an existing project contract, or another mandatory constraint, identify the exact conflict and pause the affected work. Ask the user or authorized decision maker to resolve it; do not silently override either requirement or claim an incompatible skill was used. If the conflict cannot be resolved, report the blocker.

## Entry Points

Start at Stage 1. Required inputs are the user's application goal, intended users, requested capabilities, and authorization to work in the target project. For an existing application, obtain the project and change baseline. Ask focused questions about missing information that materially affects the UI framework, supported platforms or toolchains, accessibility, data handling, integrations, packaging, or verification.

The user must confirm the Stage 1 requirements before Stage 2 and the Stage 3 implementation plan before Stage 4. A ready requirement or task is not necessarily approved. Do not implement rejected requirements.

For a new project, record the C++ standard, build system, GUI framework and version, target operating systems and architectures, compilers, packaging and update expectations, and dependency policy. Treat skill defaults as proposals, not user approval; confirm choices that affect compatibility or delivery. For an existing application, preserve its supported standard, toolkit, build system, platform support, conventions, persistence behavior, and public interfaces unless a change is explicitly approved. Do not infer update, telemetry, data-retention, or network behavior.

A GUI-framework implementation capability is mandatory for Stage 4. Establish it through a compatible framework-specific skill, documented executor capabilities covering the selected framework and required platform integrations, or an authorized representative validation exercise. Record the framework and version, supported capabilities, verification evidence, and remaining limitations. The presence of framework libraries, a compiler, or a generic C++ or UX skill alone does not establish implementation competence. If capability cannot be verified or provided, remain blocked rather than silently selecting another framework.

Structured Markdown handoffs may be exchanged in the conversation during an uninterrupted run. Preserve stable requirement, acceptance criterion, scenario, check, task, and finding IDs; identify artifact locations and the reviewed change baseline where applicable. This pipeline supports uninterrupted runs only; it does not define persistent execution state or resumption of interrupted runs. After an interruption, report **INTERRUPTED** and identify completed work, available artifacts, unresolved issues, and the last known gate state. A subsequent invocation starts a new run at Stage 1. Previously produced artifacts may be reused only after validation against the current requirements and applicable prerequisites; do not claim skipped stages were completed in the new run.

## Stages and Handoffs

1. **Define requirements.** Use `requirements-analyst` on the user's goal and relevant project context. Record users and workflows, functional and non-functional requirements, target platforms and hardware, GUI framework constraints, accessibility and localization needs, data and integration boundaries, packaging and update expectations, and explicit exclusions. Assign stable IDs to requirements and acceptance criteria; distinguish confirmed facts, assumptions, and open decisions. Handoff: approved scope, requirements, acceptance criteria, project baseline, assumptions, and unresolved questions. Obtain user confirmation before Stage 2.
2. **Design the application.** Use `architect` and `cpp-developer`, and `frontend-designer` when applicable. Define UI flows, component boundaries, framework and platform strategy, threading and UI-event ownership, error and lifecycle handling, persistence and configuration locations, accessibility, localization, dependency and licensing approach, and packaging constraints. Handoff: architecture and decision rationale, UI and accessibility requirements, interface contracts, platform/toolchain matrix, data and trust boundaries, verified GUI-framework capability evidence or its validation plan, supported framework capabilities and limitations, risks, pending validation, and unresolved decisions. Do not proceed while a decision needed to plan the approved scope remains unresolved.
3. **Plan implementation and verification.** Use `implementation-planner` with approved requirements and design. Use `test-scenario-writer` to derive requirement-linked workflow, boundary, error, and state-transition scenarios. Map every acceptance criterion to at least one planned check. Include GUI automation or manual UI verification, build configurations and toolchains, persistence, platform integration, packaging, and CI only when applicable to the approved scope. Handoff: ordered tasks with stable IDs, dependencies, deliverables, verification, suggested role, readiness and blockers; scenario/check IDs; and requirement-to-check coverage. Show the plan and coverage to the user and obtain confirmation before Stage 4.
4. **Implement and prepare tests.** After each plan approval, recompute task readiness before selecting work: clear only approval blockers resolved by that approval, preserve unmet prerequisites and other blockers, and update readiness as prerequisites are completed. Use `cpp-developer`, `test-writer`, the verified GUI-framework implementation capability, and applicable conditional skills for their assigned ready tasks. Preserve platform-specific behavior and existing project conventions. If unfinished tasks remain but none is ready or in progress, stop and report remaining blockers, missing task details, or a verified dependency cycle. Coordinate writes to shared files. Handoff: changed application source, build and packaging configuration, tests and documentation; task-to-change and requirement-to-check mappings; exact local build/test instructions; and unimplemented tasks or limitations. Test creation is not evidence that tests passed.
5. **Verify and independently review.** Freeze a review snapshot of Stage 4 changes, relevant project source and configuration, and relevant untracked files, together with approved requirements, architecture, plan, mappings, applicable checks, and baseline. Run the independent review and verification branches below against that snapshot. Handoff: snapshot identity, review report, exact commands and environments, build/test/UI/package results, criterion-level evidence, unchecked items, and stable finding IDs. Do not treat missing evidence as a pass.
6. **Present the result.** After the quality gate passes, present the implementation, evidence, remaining non-blocking suggestions, limitations, and any user-acceptance decision. User acceptance is distinct from the technical quality gate and does not authorize release publication or deployment. If the implementation fails an approved requirement, route it through a revision cycle to the earliest affected stage. If the user changes an approved requirement and wants that change included in the current run, return to Stage 1 or the earliest affected stage, obtain approval for the revised scope, invalidate downstream artifacts, and repeat affected work and checks. Treat a new capability outside the approved scope as a separate change request or run. If acceptance is withheld without actionable changes, report the approval blocker.

## Independent Review and Verification

The Stage 5 branches inspect the same immutable snapshot and approved artifacts:

- The independent C++ reviewer uses `cpp-code-reviewer` to check correctness, C++ safety, portability, lifecycle and resource handling, build integration, tests, and applicable project rules.
- The verification executor runs the agreed checks and records commands, tool versions, environment, outcomes, and checks not run. Do not run a check whose effects are unknown or unauthorized.

The reviewer must be separate from the implementation author and must not have access to the author's private reasoning. Use a separate agent or clean context; a role name alone does not establish independence. Confirm the review skill is available and compatible in that context. On re-review, provide the reviewer only their own prior report and finding history, not another reviewer's findings or a consolidated issue log.

Run the branches in parallel when the environment supports isolation; otherwise run them sequentially against the same immutable snapshot. Each branch reports the snapshot identity it used. The coordinator verifies that the reviewed inputs match and remain unchanged; if common reviewed inputs change, create a new snapshot and rerun the independent review and all mandatory verification checks. If only missing evidence is collected and reviewed inputs remain unchanged, retain verified results for that snapshot only when their execution conditions remain valid; repeat incomplete checks and any checks whose evidence or execution conditions are invalid or cannot be verified. Wait for both required branch results before evaluating the gate. Preserve known failures if another branch is incomplete; missing or conflicting evidence cannot pass. The reviewer owns its report, the verification executor owns its results, and the coordinator owns the consolidated issue log and quality-gate decision. Do not silently discard material disagreements.

Use an isolated copy or environment for tests and a temporary application profile so checks do not modify the user's application data, settings, or shared snapshot. Installer and updater checks must use a disposable VM, account, or other explicitly authorized test environment; do not make unapproved system-wide changes. Clean up only explicitly identified test data and resources created for the run, when authorized.

Run only checks applicable to the approved scope and supported platforms. Typical checks include:

- Configure and build in an out-of-source build tree for the agreed compiler and configurations; include Debug and Release when required by the scope.
- Run the intended unit and integration test suites and verify tests were discovered and executed; zero discovered tests is not a pass when tests are required.
- Verify agreed desktop workflows with automated UI tests or documented manual checks. Record any display server, desktop session, permissions, and input requirements. If the required UI environment is unavailable, mark the check unevaluable rather than assuming success from a headless build.
- Check applicable keyboard operation, focus order, window resizing and display scaling, localization, and assistive-technology behavior against the approved accessibility requirements.
- Verify UI responsiveness during applicable long-running operations, cancellation, progress reporting, repeated user actions, and shutdown with background work pending. Check UI thread-affinity requirements; response-time limits must come from approved project requirements.
- Verify startup, normal shutdown, error handling, and persistence or recovery behavior when those are in scope. For persistent user data, check first-run initialization, subsequent startup, save failures, recovery, unsaved changes, and applicable data migration and retention requirements.
- Verify packaging and clean install, launch, upgrade, or uninstall only when included in the approved scope and only in the authorized isolated environment.
- Enable relevant compiler warnings and, where supported and appropriate, sanitizers or static analysis. Run the agreed platform and toolchain matrix; do not imply broad compatibility from one configuration.

These checks do not constitute a comprehensive security audit. Security analysis or security testing is outside this pipeline unless separately scoped and authorized.

## Dependencies and Failure Handling

When possible, verify always-required skills, GUI-framework implementation capability, and independent review capability before substantial work. Before each applicable skill-dependent stage, verify skill availability and compatibility through the intended executor's discovery or loading mechanism. Check conditional skills only when their conditions apply.

If a required skill or GUI-framework capability is unavailable, incompatible, or unverified, identify the blocker without claiming the skill is absent. Offer supported recovery options, such as searching for or installing a compatible skill; obtain any required consent and approval of the installation source and scope first. Verify the recovered capability in the intended executor's context before continuing. If recovery is unavailable, declined, or unsuccessful, remain blocked. If a handoff is incomplete or invalid, correct it or request missing input; do not advance by assuming its contents.

If the approved framework, platform, or toolchain is not supported by an available compatible capability, do not silently substitute another framework or platform. Ask for approval to adjust scope or obtain the missing capability. Follow higher-priority instructions and environment permissions. Do not send project code, credentials, personal application data, or other sensitive data to an unauthorized service.

## Quality Gate and Revision

Evaluate the current snapshot against these mandatory criteria:

1. **Scope and traceability:** all approved requirements and implementation tasks are mapped to changes and verification; no acceptance criterion is omitted.
2. **Build and tests:** all agreed supported configurations build and all applicable automated and manual checks pass. An inability to execute a required check is not a pass.
3. **User workflows and UI requirements:** approved user workflows work as specified, and applicable responsiveness, accessibility, localization, lifecycle, persistence, and platform-integration checks have evidence.
4. **Packaging and installation:** when packaging, installation, upgrade, or uninstall is in scope, the agreed checks pass in an authorized isolated environment. Do not report untested package formats or platforms as verified.
5. **Independent code review:** review is complete and has no unresolved confirmed defect or violation of an applicable mandatory project rule. A materially consequential, unverified risk makes the criterion unevaluable until resolved. Optional suggestions do not block the gate.
6. **Consistency:** required evidence refers to the same snapshot; no material contradiction or incomplete handoff remains unresolved.

Determine applicability from the approved scope before evaluating each criterion. Record each criterion as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_APPLICABLE**, with evidence and unchecked items. Use **NOT_APPLICABLE** only when the approved scope excludes the criterion; provide a justification and exclude it from gate aggregation. A required check that was not run is **UNEVALUABLE**, not **NOT_APPLICABLE**. Map a skill's **PASS** to criterion **PASS** only when evidence is sufficient; a confirmed violation is **FAIL**; **NOT_RUN**, incomplete, conflicting, or insufficient evidence for a required check is **UNEVALUABLE**. A skill's **NOT_APPLICABLE** may map to criterion **NOT_APPLICABLE** only when supported by the approved scope. A test or tool execution failure is **FAIL** only when it confirms a product or requirement violation; an unavailable or invalid test environment is **UNEVALUABLE**. Core scope, build/test, review, and consistency criteria remain applicable. Aggregate applicable criteria as **FAIL** if any fails; otherwise **UNEVALUABLE** if any is unevaluable; **PASS** only when all applicable mandatory criteria pass.

Route issues to the earliest affected stage:

| Issue | Return to |
| --- | --- |
| User goals, requirements, acceptance criteria, platform, or accessibility needs | Stage 1 |
| UI flows, architecture, framework, lifecycle, data, or platform design | Stage 2 |
| Missing task, dependency, scenario, or verification coverage | Stage 3 |
| Implementation, tests, documentation, build, or packaging defects | Stage 4 |
| Incomplete or invalid review, snapshot, or verification evidence | Stage 5 |

When multiple stages are affected, start at the earliest. Reconfirm changed requirements or plans with the user. Whenever common reviewed inputs change, create a new snapshot and rerun the independent review and all mandatory verification checks. If only missing evidence is collected and reviewed inputs remain unchanged, retain verified results for that snapshot only when their execution conditions remain valid; repeat incomplete checks and any checks whose evidence or execution conditions are invalid or cannot be verified. Never reuse stale gate decisions.

Allow at most three revision cycles after the initial Stage 5 review. A cycle starts with changes or evidence collection addressing a gate issue and ends with a new Stage 5 evaluation; evidence-only follow-ups count. An approved user-requested scope change folded into the current run after the initial review also counts when it requires a new Stage 5 evaluation. Track the cycle number and issue log with stable IDs and statuses. Material progress is reviewer-verified resolution, evidence-backed reduction in severity, satisfaction of an unmet criterion, or obtaining evidence needed to evaluate a blocked criterion; cosmetic changes alone are not progress. Stop early if a blocking issue remains and two consecutive cycles show no material progress.

## Termination

- **COMPLETED:** required work is done and the quality gate passed.
- **FAILED:** the gate did not pass within the cycle limit, or the early-stop condition was met.
- **BLOCKED:** required input, approval, skill, GUI-framework capability, independent review capability, safe execution capability, or evidence is unavailable.
- **INTERRUPTED:** the run stopped for another reason before completion.

Report the latest gate separately as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_RUN** when no current-snapshot review results exist. A blocked or interrupted run is not successful.

## Final Report

Report the pipeline and gate states, stages actually run, approved scope, implementation and test artifact locations, baseline and snapshot identity, supported platforms and toolchains, checks with exact commands and results, criterion-level evidence, review findings and issue statuses, unchecked items, limitations, blockers, and user acceptance when available. State explicitly if a platform, GUI environment, accessibility check, package, installation, upgrade, or uninstall was not verified. Do not imply production readiness, release publication, signing, or deployment.

## Pipeline Validation Scenarios

- **Normal run:** Trigger: approved application requirements and plan are supplied, GUI-framework capability is verified with documented evidence, and review and test environments are available. Expected behavior: stages run in order, handoffs are validated, and completion is reported only after a passing gate. Observable outcome: the final report records the framework capability evidence and current-snapshot gate results; **COMPLETED** is reported only when all applicable criteria pass.
- **Missing requirement:** Trigger: a GUI framework or target platform materially affects design but is unspecified. Expected behavior: ask focused questions and block the affected transition until resolved. Observable outcome: no Stage 2 handoff is treated as approved while the decision remains open.
- **Invalid handoff:** Trigger: a Stage 3 plan omits checks for an approved UI acceptance criterion. Expected behavior: return or correct the handoff; do not authorize implementation until coverage is established and the plan is approved. Observable outcome: the missing criterion is mapped to a check before Stage 4 starts.
- **Unrelated request:** Trigger: the user asks for an isolated bug fix or standalone code review. Expected behavior: do not activate this full pipeline; handle or route the request appropriately. Observable outcome: no full-pipeline stages or completion status are reported.
- **Unavailable GUI capability:** Trigger: no compatible implementation capability exists for the approved toolkit. Expected behavior: stop before Stage 4 and report the blocker; do not silently switch frameworks. Observable outcome: the pipeline is marked **BLOCKED** and no implementation is claimed.
- **Unavailable required skill:** Trigger: an always-required skill is unavailable or compatibility cannot be verified in its intended executor's context. Expected behavior: report the blocker and offer only supported, authorized recovery; do not claim the skill is absent or used. Observable outcome: the affected stage remains blocked until capability is verified.
- **Unavailable UI environment:** Trigger: a required UI workflow cannot be executed because no authorized desktop session or display environment is available. Expected behavior: mark the affected check **UNEVALUABLE** and do not pass the gate. Observable outcome: the final gate is not **PASS** and the missing environment is reported.
- **Unsafe installer check:** Trigger: the only available installation environment is the user's active machine and system changes were not authorized. Expected behavior: do not run the installer; report the blocked or unevaluable check. Observable outcome: there are no unapproved system changes and the installation check is not reported as passed.
- **Readiness after approval:** Trigger: the approved plan contains tasks blocked only by plan approval and tasks with unmet prerequisites. Expected behavior: recompute task readiness, clear only the resolved approval blockers, and preserve the unmet prerequisites. Observable outcome: only tasks whose prerequisites and approvals are satisfied become ready.
- **Conflicting skill requirement:** Trigger: a required platform skill mandates a coding or test framework that conflicts with the approved project convention. Expected behavior: pause the affected work and request a decision; do not silently switch frameworks. Observable outcome: the conflict and resolution are recorded before implementation proceeds.
- **Unresponsive UI:** Trigger: an approved workflow performs long-running work or allows cancellation while work is pending. Expected behavior: verify responsiveness, progress, cancellation, repeated actions, shutdown behavior, and framework thread affinity as applicable; use only response-time limits stated in approved requirements. Observable outcome: results are linked to the UI acceptance criteria or recorded as unevaluable if the test environment is unavailable.
- **Persistent user data:** Trigger: the application stores user settings, documents, or other persistent data. Expected behavior: verify first-run initialization, subsequent startup, save failures, recovery, unsaved changes, and applicable migration and retention behavior. Observable outcome: each agreed data-lifecycle criterion has evidence or an explicit unchecked status.
- **Non-applicable check:** Trigger: an installation or accessibility check is excluded by approved scope. Expected behavior: mark the criterion **NOT_APPLICABLE** with justification and exclude it from aggregation. Observable outcome: required applicable criteria still determine the gate.
- **Changed scope after review:** Trigger: after gate evaluation, the user requests a new capability outside the approved scope. Expected behavior: treat it as a separate change request/run unless the user approves revising the current scope; for an approved revision, return to Stage 1 or the earliest affected stage and invalidate downstream results. Observable outcome: no out-of-scope change is silently included in the completed run.
- **Snapshot changes:** Trigger: a common reviewed input changes during verification. Expected behavior: invalidate prior results for that snapshot and rerun the independent review and all mandatory checks against a new snapshot. Observable outcome: the gate uses only evidence tied to the new snapshot.
- **Interrupted run:** Trigger: execution stops before completion. Expected behavior: report **INTERRUPTED**; a later invocation starts at Stage 1 and validates any artifacts before reuse. Observable outcome: prior revision-cycle counts and gate results are not silently resumed or reset.
- **Known failure with missing branch:** Trigger: verification confirms a product defect while the independent review branch is unavailable. Expected behavior: retain the known failure and mark missing review evidence unevaluable. Observable outcome: the aggregate gate is **FAIL**, not **UNEVALUABLE** or **PASS**.
- **Revision limit:** Trigger: a blocking gate issue remains after two consecutive cycles without material progress or after the maximum of three cycles. Expected behavior: stop at the applicable limit and report unresolved issues. Observable outcome: the pipeline is **FAILED** and does not claim successful completion.
