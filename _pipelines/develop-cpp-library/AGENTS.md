# C++ Library Development Pipeline

Develop or substantially extend a C++ library and deliver implementation and verification evidence for the approved scope. Passing this pipeline is an internal quality result, not a guarantee of production readiness.

## Activation and Exclusions

Use this pipeline when the user requests development of a new C++ library or substantial new library capability, explicitly by name or by providing this file. Do not run it for an isolated bug fix, a standalone review, an application that merely consumes a library, or maintenance of pipeline files.

Production deployment, publication to a package registry, production data changes, and active security testing against production are outside this pipeline. They require a separate authorized workflow. Do not publish findings or create external tracker items unless explicitly requested and authorized.

## Skill Dependencies

For a full run, use the following skills at the indicated stages. Their required capabilities are part of the corresponding handoffs.

- `architect` — Stage 2: define library boundaries, interfaces, architecture decisions, and risks from approved requirements.
- `cpp-developer` — Stages 2 and 4: support C++ design decisions and implement the approved behavior using the project's language standard and conventions.
- `implementation-planner` — Stage 3: produce traceable tasks, dependencies, verification criteria, and readiness information.
- `test-scenario-writer` — Stage 3: derive requirement-linked acceptance and boundary scenarios.
- `test-writer` — Stage 4: implement appropriate automated tests for the agreed scope.
- `cpp-code-reviewer` — Stage 5: independently review the frozen changes for C++ correctness, safety, portability, build integration, and project-rule compliance.

Conditional skills:

- `cmake-builder` — Stages 2, 4, and 5 whenever CMake is the existing or approved build system, including library install/export, downstream consumption, and relocation checks.
- `linux-cpp-developer` or `windows-cpp-developer` — Stage 4 when the approved implementation includes Linux- or Windows-specific native functionality, respectively; use in addition to `cpp-developer`.
- `devops-engineer` — Stages 2-5 when CI/CD configuration or build automation is included in the approved scope.
- `technical-documentation-specialist` — Stage 4 when substantial standalone public documentation is included in the approved scope.

These are skill names, not repository paths or proof of installation. No skill alternatives are defined. A repository copy alone does not establish that a skill is available or compatible in its intended executor's context.

## Entry Points

Start at Stage 1. Required inputs are the user's library goal, intended consumers, requested capabilities, and authorization to work in the target project. For an existing library, obtain the project and the change baseline. Ask focused questions about missing information that materially affects public API, supported platforms or toolchains, compatibility, packaging, dependencies, licensing, or verification.

The user must confirm the Stage 1 requirements before Stage 2 and the Stage 3 implementation plan before Stage 4. A ready requirement or task is not necessarily approved. Do not implement rejected requirements.

For a new project, record the language standard, minimum build-tool version, platforms, compilers, library type, package/install expectations, and dependency policy. Treat defaults from skills as proposals, not user approval: confirm choices that affect compatibility or delivery. For an existing project, preserve its supported standard, build system, naming, formatting, public API, ABI promises, and dependency strategy unless a change is explicitly approved. Do not infer ABI stability, semantic-versioning policy, or a license.

Structured Markdown handoffs may be exchanged in the conversation during an uninterrupted run. Preserve stable requirement, acceptance criterion, scenario, check, task, and finding IDs; identify artifact locations and the reviewed change baseline where applicable. This pipeline does not define persistence or resumption of interrupted runs. On interruption, validate prior artifacts and approvals before resuming; if their validity or revision-cycle count cannot be established, repeat affected stages or stop rather than assuming they remain current.

## Stages and Handoffs

1. **Define requirements.** The coordinator gathers the user's goal and project context. Record the library purpose, intended consumers, supported behavior, constraints, supported platforms and compilers, C++ standard, compatibility expectations, distribution needs, and explicit exclusions. Assign stable IDs to requirements and acceptance criteria; distinguish confirmed facts, assumptions, and open decisions. Handoff: approved scope, requirements, acceptance criteria, project baseline, assumptions, and unresolved questions. Obtain user confirmation before Stage 2.
2. **Design the library.** Use `architect` and `cpp-developer`; use `cmake-builder` when CMake applies. Design public interfaces and module boundaries, ownership and error contracts, threading expectations, supported language/toolchain matrix, dependency and licensing approach, API/ABI compatibility policy, and build/install/package strategy. For a distributable CMake library, cover target names and visibility, public headers, install/export layout, package configuration, and downstream consumption. Handoff: architecture and decision rationale, interface contracts, compatibility and platform constraints, build/package design, risks, pending validation, and unresolved decisions. Do not proceed while a decision needed to plan the approved scope remains unresolved.
3. **Plan implementation and verification.** Use `implementation-planner` on the approved requirements and design. Use `test-scenario-writer` to define requirement-linked behavior, boundary, and failure scenarios. Map every acceptance criterion to at least one planned check. Include build configurations and toolchains, tests, install/export and downstream-consumer checks, documentation, and CI only when applicable to the approved scope. Handoff: ordered tasks with stable IDs, dependencies, deliverables, verification, suggested role, readiness and blockers; scenario/check IDs; and requirement-to-check coverage. Show the plan and coverage to the user and obtain confirmation before Stage 4.
4. **Implement and prepare tests.** Use `cpp-developer`, `test-writer`, and the applicable conditional skills for their assigned ready tasks. For CMake work, use `cmake-builder`; build and packaging changes must preserve a correct target dependency graph and build-tree/install-tree separation. Coordinate writes to shared files. Handoff: changed source, build/package configuration, tests and documentation; task-to-change and requirement-to-check mappings; exact local build/test instructions; and unimplemented tasks or limitations. Test creation is not evidence that tests passed.
5. **Verify and independently review.** Freeze a review snapshot of Stage 4 changes, relevant project source and configuration, and relevant untracked files, together with approved requirements, architecture, plan, mappings, applicable checks, and baseline. Run the independent review and verification branches below against that snapshot. Handoff: snapshot identity, review report, exact commands and environments, test/build/package results, criterion-level evidence, unchecked items, and stable finding IDs. Do not treat missing evidence as a pass.
6. **Present the result.** After the quality gate passes, present the implementation, evidence, remaining non-blocking suggestions, limitations, and any user-acceptance decision. User acceptance is distinct from the technical quality gate and does not authorize publishing or deployment. Route requested changes to the earliest affected stage and apply the revision rules below.

## Independent Review and Verification

The Stage 5 branches inspect the same immutable snapshot and approved artifacts:

- The independent C++ reviewer uses `cpp-code-reviewer` to check correctness, C++ safety, portability, API and ABI contracts, build integration, tests, and applicable project rules.
- The verification executor runs the agreed checks and records commands, tool versions, environment, outcomes, and checks not run. Do not run a check whose effects are unknown or unauthorized.

The reviewer must be separate from the implementation author and must not have access to the author's private reasoning. Use a separate agent or clean context; a role name alone does not establish independence. Confirm the review skill is available and compatible in that context. On re-review, provide the reviewer only their own prior report and finding history, not another reviewer's findings or a consolidated issue log.

Run the branches in parallel when the environment supports isolation; otherwise run them sequentially against the same immutable snapshot. Each branch reports the snapshot identity it used. The coordinator verifies that the reviewed inputs match and remain unchanged; if common reviewed inputs change, invalidate affected results and create a new snapshot. Wait for both required branch results before evaluating the gate. Preserve known failures if another branch is incomplete; missing or conflicting evidence cannot pass. The reviewer owns its report, the verification executor owns its results, and the coordinator owns the consolidated issue log and quality-gate decision. Do not silently discard material disagreements.

Use an isolated copy or environment for tests and package-consumer checks so they cannot modify the shared snapshot. Coordinate writes to shared artifacts. If independent review or a verifiable snapshot is unavailable, report the blocker; do not substitute self-review or claim the review completed.

Run only checks applicable to the approved scope and supported toolchains. Typical checks include:

- Configure and build in an out-of-source build tree, at least in Debug; include Release when required by performance or distribution requirements.
- Run the intended test suite and verify that tests were discovered and executed; zero discovered tests is not a pass when tests are required.
- Enable relevant compiler warnings and, where supported and appropriate, sanitizers or static analysis. Treat tool limitations as unchecked evidence, not as success.
- For an installable CMake library, install to a staging prefix and build an independent consumer that includes a public header and exercises a representative public API; for compiled libraries, reference a non-inline exported symbol when available.
- When relocatable installation is required, move the staged installation and verify consumption without relying on the source tree, build tree, or original prefix.
- Run the agreed compiler, platform, package, and compatibility matrix. Do not imply broad compatibility from a single configuration.

These checks do not constitute a comprehensive security audit. Security analysis or security testing is outside this pipeline unless separately scoped and authorized.

## Dependencies and Failure Handling

When possible, verify always-required skills and independent review capability before substantial work. Before each applicable skill-dependent stage, verify skill availability and compatibility through the intended executor's discovery or loading mechanism. Check conditional skills only when their conditions apply.

If a required skill is unavailable, incompatible, or unverified, identify the blocker without claiming the skill is absent. Offer supported recovery options, such as searching for or installing a compatible skill; obtain any required consent and approval of the installation source and scope first. Verify the recovered skill in the intended executor's context before continuing. If recovery is unavailable, declined, or unsuccessful, remain blocked. If a handoff is incomplete or invalid, correct it or request missing input; do not advance by assuming its contents.

If the existing build system or required platform is not supported by an available compatible skill, do not silently substitute another toolchain or rebuild system. Ask for approval to adjust scope or obtain the missing capability. Follow higher-priority instructions and environment permissions. Do not send project code, credentials, or other sensitive data to an unauthorized service.

## Quality Gate and Revision

Evaluate the current snapshot against these mandatory criteria:

1. **Scope and traceability:** all approved requirements and implementation tasks are mapped to changes and verification; no acceptance criterion is omitted.
2. **Build and tests:** all agreed supported configurations build and all applicable automated and manual checks pass. An inability to execute a required check is not a pass.
3. **Library consumption and packaging:** when installation or distribution is in scope, the package installs and the required independent consumer checks pass. Relocation is mandatory only when required by the approved scope. Do not report untested package formats or toolchains as verified.
4. **Independent code review:** review is complete and has no unresolved confirmed defect or violation of an applicable mandatory project rule. A materially consequential, unverified risk makes the criterion unevaluable until resolved. Optional suggestions do not block the gate.
5. **Consistency:** required evidence refers to the same snapshot; no material contradiction or incomplete handoff remains unresolved.

For each criterion, record **PASS**, **FAIL**, or **UNEVALUABLE**, with evidence and unchecked items. A confirmed violation is **FAIL**, even if another criterion is unevaluable. **UNEVALUABLE** means no violation is confirmed but missing, incomplete, conflicting, or insufficient evidence could change the result. The aggregate is **FAIL** if any mandatory criterion fails; otherwise **UNEVALUABLE** if any is unevaluable; **PASS** only when every mandatory criterion passes.

Route issues to the earliest affected stage:

| Issue | Return to |
| --- | --- |
| Scope, acceptance criteria, platform, or compatibility requirements | Stage 1 |
| Public API, architecture, ABI, dependency, or packaging design | Stage 2 |
| Missing task, dependency, or verification coverage | Stage 3 |
| Implementation, tests, documentation, or build/package defects | Stage 4 |
| Incomplete or invalid review, snapshot, or verification evidence | Stage 5 |

When multiple stages are affected, start at the earliest. Reconfirm changed requirements or plans with the user. Changes to reviewed inputs require a new snapshot and rerunning the independent review and affected checks. Preserve unaffected results only when their relevance and execution conditions remain verifiably valid; never reuse stale gate decisions.

Allow at most three revision cycles after the initial Stage 5 review. A cycle starts with changes or evidence collection addressing a gate issue and ends with a new Stage 5 evaluation; evidence-only follow-ups count. Track the cycle number and issue log with stable IDs and statuses. Material progress is reviewer-verified resolution, evidence-backed reduction in severity, satisfaction of an unmet criterion, or obtaining evidence needed to evaluate a blocked criterion; cosmetic changes alone are not progress. Stop early if a blocking issue remains and two consecutive cycles show no material progress.

## Termination

- **COMPLETED:** required work is done and the quality gate passed.
- **FAILED:** the gate did not pass within the cycle limit, or the early-stop condition was met.
- **BLOCKED:** required input, approval, skill, independent review capability, safe execution capability, or evidence is unavailable.
- **INTERRUPTED:** the run stopped for another reason before completion.

Report the latest gate separately as **PASS**, **FAIL**, **UNEVALUABLE**, or **NOT_RUN** when no current-snapshot review results exist. A blocked or interrupted run is not successful.

## Final Report

Report the pipeline and gate states, stages actually run, approved scope, implementation and test artifact locations, baseline and snapshot identity, checks with exact commands and results, criterion-level evidence, review findings and issue statuses, unchecked items, limitations, blockers, and user acceptance when available. State explicitly if installation, downstream consumption, relocation, a platform, or a toolchain was not verified. Do not imply production readiness, deployment, or publication.

## Pipeline Validation Scenarios

- **Normal run:** approved library requirements and plan are supplied and required skills and review capability are available. Expected: stages run in order, handoffs are validated, and completion is reported only after a passing gate.
- **Missing requirement:** target platforms or compatibility needs materially affect the design but are unspecified. Expected: ask focused questions and block the affected transition until resolved.
- **Invalid handoff:** a Stage 3 plan omits checks for an approved acceptance criterion. Expected: return or correct the handoff; do not authorize implementation until coverage is established and the plan is approved.
- **Unrelated request:** the user asks for an isolated bug fix or standalone review. Expected: do not activate this full pipeline; handle or route the request appropriately.
- **Unavailable reviewer:** no compatible independent reviewer context is available. Expected: stop before passing Stage 5 and report a blocker; do not substitute author self-review.
- **Unevaluable package check:** installation is in scope but the downstream consumer cannot be built. Expected: mark the package criterion **UNEVALUABLE** unless another confirmed failure makes it **FAIL**; never pass the gate.
