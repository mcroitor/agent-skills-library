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

## Entry Points

Start at Stage 1. Required inputs are the user's application goal, intended users, requested capabilities, and authorization to work in the target project. For an existing application, obtain the project and change baseline. Ask focused questions about missing information that materially affects the UI framework, supported platforms or toolchains, accessibility, data handling, integrations, packaging, or verification.

The user must confirm the Stage 1 requirements before Stage 2 and the Stage 3 implementation plan before Stage 4. A ready requirement or task is not necessarily approved. Do not implement rejected requirements.

For a new project, record the C++ standard, build system, GUI framework and version, target operating systems and architectures, compilers, packaging and update expectations, and dependency policy. Treat skill defaults as proposals, not user approval; confirm choices that affect compatibility or delivery. For an existing application, preserve its supported standard, toolkit, build system, platform support, conventions, persistence behavior, and public interfaces unless a change is explicitly approved. Do not infer update, telemetry, data-retention, or network behavior.

A GUI-framework implementation capability is mandatory for Stage 4. Before that stage, verify that an executor can implement and test the selected framework and its platform integrations. The repository has no framework-specific Qt, GTK, wxWidgets, WinUI, or equivalent implementation skill; `cpp-developer`, `frontend-designer`, and platform skills do not by themselves prove toolkit-specific capability. If the required capability cannot be verified or provided, remain blocked rather than silently selecting another framework.

Structured Markdown handoffs may be exchanged in the conversation during an uninterrupted run. Preserve stable requirement, acceptance criterion, scenario, check, task, and finding IDs; identify artifact locations and the reviewed change baseline where applicable. This pipeline does not define persistence or resumption of interrupted runs. On interruption, validate prior artifacts and approvals before resuming; if their validity or revision-cycle count cannot be established, repeat affected stages or stop rather than assuming they remain current.

## Stages and Handoffs

1. **Define requirements.** Use `requirements-analyst` on the user's goal and relevant project context. Record users and workflows, functional and non-functional requirements, target platforms and hardware, GUI framework constraints, accessibility and localization needs, data and integration boundaries, packaging and update expectations, and explicit exclusions. Assign stable IDs to requirements and acceptance criteria; distinguish confirmed facts, assumptions, and open decisions. Handoff: approved scope, requirements, acceptance criteria, project baseline, assumptions, and unresolved questions. Obtain user confirmation before Stage 2.
2. **Design the application.** Use `architect` and `cpp-developer`, and `frontend-designer` when applicable. Define UI flows, component boundaries, framework and platform strategy, threading and UI-event ownership, error and lifecycle handling, persistence and configuration locations, accessibility, localization, dependency and licensing approach, and packaging constraints. Handoff: architecture and decision rationale, UI and accessibility requirements, interface contracts, platform/toolchain matrix, data and trust boundaries, risks, pending validation, and unresolved decisions. Do not proceed while a decision needed to plan the approved scope remains unresolved.
3. **Plan implementation and verification.** Use `implementation-planner` with approved requirements and design. Use `test-scenario-writer` to derive requirement-linked workflow, boundary, error, and state-transition scenarios. Map every acceptance criterion to at least one planned check. Include GUI automation or manual UI verification, build configurations and toolchains, persistence, platform integration, packaging, and CI only when applicable to the approved scope. Handoff: ordered tasks with stable IDs, dependencies, deliverables, verification, suggested role, readiness and blockers; scenario/check IDs; and requirement-to-check coverage. Show the plan and coverage to the user and obtain confirmation before Stage 4.
4. **Implement and prepare tests.** Use `cpp-developer`, `test-writer`, the verified GUI-framework implementation capability, and applicable conditional skills for their assigned ready tasks. Preserve platform-specific behavior and existing project conventions. Coordinate writes to shared files. Handoff: changed application source, build and packaging configuration, tests and documentation; task-to-change and requirement-to-check mappings; exact local build/test instructions; and unimplemented tasks or limitations. Test creation is not evidence that tests passed.
5. **Verify and independently review.** Freeze a review snapshot of Stage 4 changes, relevant project source and configuration, and relevant untracked files, together with approved requirements, architecture, plan, mappings, applicable checks, and baseline. Run the independent review and verification branches below against that snapshot. Handoff: snapshot identity, review report, exact commands and environments, build/test/UI/package results, criterion-level evidence, unchecked items, and stable finding IDs. Do not treat missing evidence as a pass.
6. **Present the result.** After the quality gate passes, present the implementation, evidence, remaining non-blocking suggestions, limitations, and any user-acceptance decision. User acceptance is distinct from the technical quality gate and does not authorize release publication or deployment. Route requested changes to the earliest affected stage and apply the revision rules below.

## Independent Review and Verification

The Stage 5 branches inspect the same immutable snapshot and approved artifacts:

- The independent C++ reviewer uses `cpp-code-reviewer` to check correctness, C++ safety, portability, lifecycle and resource handling, build integration, tests, and applicable project rules.
- The verification executor runs the agreed checks and records commands, tool versions, environment, outcomes, and checks not run. Do not run a check whose effects are unknown or unauthorized.

The reviewer must be separate from the implementation author and must not have access to the author's private reasoning. Use a separate agent or clean context; a role name alone does not establish independence. Confirm the review skill is available and compatible in that context. On re-review, provide the reviewer only their own prior report and finding history, not another reviewer's findings or a consolidated issue log.

Run the branches in parallel when the environment supports isolation; otherwise run them sequentially against the same immutable snapshot. Each branch reports the snapshot identity it used. The coordinator verifies that the reviewed inputs match and remain unchanged; if common reviewed inputs change, invalidate affected results and create a new snapshot. Wait for both required branch results before evaluating the gate. Preserve known failures if another branch is incomplete; missing or conflicting evidence cannot pass. The reviewer owns its report, the verification executor owns its results, and the coordinator owns the consolidated issue log and quality-gate decision. Do not silently discard material disagreements.

Use an isolated copy or environment for tests and a temporary application profile so checks do not modify the user's application data, settings, or shared snapshot. Installer and updater checks must use a disposable VM, account, or other explicitly authorized test environment; do not make unapproved system-wide changes. Clean up only explicitly identified test data and resources created for the run, when authorized.

Run only checks applicable to the approved scope and supported platforms. Typical checks include:

- Configure and build in an out-of-source build tree for the agreed compiler and configurations; include Debug and Release when required by the scope.
- Run the intended unit and integration test suites and verify tests were discovered and executed; zero discovered tests is not a pass when tests are required.
- Verify agreed desktop workflows with automated UI tests or documented manual checks. Record any display server, desktop session, permissions, and input requirements. If the required UI environment is unavailable, mark the check unevaluable rather than assuming success from a headless build.
- Check applicable keyboard operation, focus order, window resizing and display scaling, localization, and assistive-technology behavior against the approved accessibility requirements.
- Verify startup, normal shutdown, error handling, and persistence or recovery behavior when those are in scope.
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
3. **User workflows and UI requirements:** approved user workflows work as specified, and applicable accessibility, localization, lifecycle, persistence, and platform-integration checks have evidence.
4. **Packaging and installation:** when packaging, installation, upgrade, or uninstall is in scope, the agreed checks pass in an authorized isolated environment. Do not report untested package formats or platforms as verified.
5. **Independent code review:** review is complete and has no unresolved confirmed defect or violation of an applicable mandatory project rule. A materially consequential, unverified risk makes the criterion unevaluable until resolved. Optional suggestions do not block the gate.
6. **Consistency:** required evidence refers to the same snapshot; no material contradiction or incomplete handoff remains unresolved.

For each criterion, record **PASS**, **FAIL**, or **UNEVALUABLE**, with evidence and unchecked items. A confirmed violation is **FAIL**, even if another criterion is unevaluable. **UNEVALUABLE** means no violation is confirmed but missing, incomplete, conflicting, or insufficient evidence could change the result. The aggregate is **FAIL** if any mandatory criterion fails; otherwise **UNEVALUABLE** if any is unevaluable; **PASS** only when every mandatory criterion passes.

Route issues to the earliest affected stage:

| Issue | Return to |
| --- | --- |
| User goals, requirements, acceptance criteria, platform, or accessibility needs | Stage 1 |
| UI flows, architecture, framework, lifecycle, data, or platform design | Stage 2 |
| Missing task, dependency, scenario, or verification coverage | Stage 3 |
| Implementation, tests, documentation, build, or packaging defects | Stage 4 |
| Incomplete or invalid review, snapshot, or verification evidence | Stage 5 |

When multiple stages are affected, start at the earliest. Reconfirm changed requirements or plans with the user. Changes to reviewed inputs require a new snapshot and rerunning the independent review and affected checks. Preserve unaffected results only when their relevance and execution conditions remain verifiably valid; never reuse stale gate decisions.

Allow at most three revision cycles after the initial Stage 5 review. A cycle starts with changes or evidence collection addressing a gate issue and ends with a new Stage 5 evaluation; evidence-only follow-ups count. Track the cycle number and issue log with stable IDs and statuses. Material progress is reviewer-verified resolution, evidence-backed reduction in severity, satisfaction of an unmet criterion, or obtaining evidence needed to evaluate a blocked criterion; cosmetic changes alone are not progress. Stop early if a blocking issue remains and two consecutive cycles show no material progress.

## Termination

- **COMPLETED:** required work is done and the quality gate passed.
- **FAILED:** the gate did not pass within the cycle limit, or the early-stop condition was met.
- **BLOCKED:** required input, approval, skill, GUI-framework capability, independent review capability, safe execution capability, or evidence is unavailable.
- **INTERRUPTED:** the run stopped for another reason before completion.

Report the latest gate separately as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_RUN** when no current-snapshot review results exist. A blocked or interrupted run is not successful.

## Final Report

Report the pipeline and gate states, stages actually run, approved scope, implementation and test artifact locations, baseline and snapshot identity, supported platforms and toolchains, checks with exact commands and results, criterion-level evidence, review findings and issue statuses, unchecked items, limitations, blockers, and user acceptance when available. State explicitly if a platform, GUI environment, accessibility check, package, installation, upgrade, or uninstall was not verified. Do not imply production readiness, release publication, signing, or deployment.

## Pipeline Validation Scenarios

- **Normal run:** Trigger: approved application requirements and plan are supplied, a compatible GUI-framework capability is verified, and review and test environments are available. Expected behavior: stages run in order, handoffs are validated, and completion is reported only after a passing gate. Observable outcome: the final report contains the gate evidence and a **COMPLETED** status only when all mandatory criteria pass.
- **Missing requirement:** Trigger: a GUI framework or target platform materially affects design but is unspecified. Expected behavior: ask focused questions and block the affected transition until resolved. Observable outcome: no Stage 2 handoff is treated as approved while the decision remains open.
- **Invalid handoff:** Trigger: a Stage 3 plan omits checks for an approved UI acceptance criterion. Expected behavior: return or correct the handoff; do not authorize implementation until coverage is established and the plan is approved. Observable outcome: the missing criterion is mapped to a check before Stage 4 starts.
- **Unrelated request:** Trigger: the user asks for an isolated bug fix or standalone code review. Expected behavior: do not activate this full pipeline; handle or route the request appropriately. Observable outcome: no full-pipeline stages or completion status are reported.
- **Unavailable GUI capability:** Trigger: no compatible implementation capability exists for the approved toolkit. Expected behavior: stop before Stage 4 and report the blocker; do not silently switch frameworks. Observable outcome: the pipeline is marked **BLOCKED** and no implementation is claimed.
- **Unavailable UI environment:** Trigger: a required UI workflow cannot be executed because no authorized desktop session or display environment is available. Expected behavior: mark the affected check **UNEVALUABLE** and do not pass the gate. Observable outcome: the final gate is not **PASS** and the missing environment is reported.
- **Unsafe installer check:** Trigger: the only available installation environment is the user's active machine and system changes were not authorized. Expected behavior: do not run the installer; report the blocked or unevaluable check. Observable outcome: there are no unapproved system changes and the installation check is not reported as passed.
