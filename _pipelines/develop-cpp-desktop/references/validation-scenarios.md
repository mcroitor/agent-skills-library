# C++ Desktop Application Pipeline Validation Scenarios

Use these scenarios when reviewing, testing, or modifying the pipeline. They exercise pipeline control behavior; they are not stages or tasks in a desktop application development run.

## Scenarios

### DES-PV-01 - Normal run

- **Trigger:** Approved application requirements and plan are supplied, GUI-framework capability is verified with documented evidence, and review and test environments are available.
- **Expected behavior:** Run stages in order, validate handoffs, and finish only after all applicable gate criteria pass and all explicitly required approvals are obtained.
- **Observable outcome:** The final report records framework capability evidence and current-snapshot gate results; **COMPLETED** is reported only when those conditions hold. Final user acceptance is required only when specified in the approved requirements or task.

### DES-PV-02 - Missing requirement

- **Trigger:** A GUI framework or target platform materially affects design but is unspecified.
- **Expected behavior:** Ask focused questions and block the affected transition until resolved.
- **Observable outcome:** No Stage 2 handoff is treated as approved while the decision remains open.

### DES-PV-03 - Invalid handoff

- **Trigger:** A Stage 3 plan omits checks for an approved UI acceptance criterion.
- **Expected behavior:** Return or correct the handoff; do not authorize implementation until coverage is established and the plan is approved.
- **Observable outcome:** The missing criterion is mapped to a check before Stage 4 starts.

### DES-PV-04 - Unrelated request

- **Trigger:** The user asks for an isolated bug fix or standalone code review.
- **Expected behavior:** Do not activate this full pipeline; handle or route the request appropriately.
- **Observable outcome:** No full-pipeline stages or completion status are reported.

### DES-PV-05 - Unavailable GUI capability

- **Trigger:** No compatible implementation capability exists for the approved toolkit.
- **Expected behavior:** Stop before Stage 4 and report the blocker; do not silently switch frameworks.
- **Observable outcome:** The pipeline is **BLOCKED** and no implementation is claimed.

### DES-PV-06 - Unavailable required skill

- **Trigger:** An always-required skill is unavailable or compatibility cannot be verified in its intended executor's context.
- **Expected behavior:** Report the blocker and offer only supported, authorized recovery; do not claim the skill is absent or used.
- **Observable outcome:** The affected stage remains blocked until capability is verified.

### DES-PV-07 - Unavailable UI environment

- **Trigger:** A required UI workflow cannot be executed because no authorized desktop session or display environment is available.
- **Expected behavior:** Mark the required check **UNEVALUABLE**; do not infer success from a headless build.
- **Observable outcome:** The gate is not **PASS** and the pipeline is **BLOCKED** while required evidence is unavailable.

### DES-PV-08 - Unsafe installer check

- **Trigger:** The only available installation environment is the user's active machine and system changes were not authorized.
- **Expected behavior:** Do not run the installer; report the blocked or unevaluable check.
- **Observable outcome:** No unapproved system changes occur and the installation check is not reported as passed.

### DES-PV-09 - Readiness after approval

- **Trigger:** The approved plan contains tasks blocked only by plan approval and tasks with unmet prerequisites.
- **Expected behavior:** Recompute task readiness, clear only the resolved approval blockers, and preserve the unmet prerequisites.
- **Observable outcome:** Only tasks whose prerequisites and approvals are satisfied become ready.

### DES-PV-10 - Conflicting skill requirement

- **Trigger:** A required platform skill mandates a coding or test framework that conflicts with the approved project convention.
- **Expected behavior:** Pause the affected work and request a decision; do not silently switch frameworks.
- **Observable outcome:** The conflict and its resolution are recorded before implementation proceeds.

### DES-PV-11 - Unresponsive UI

- **Trigger:** An approved workflow performs long-running work or allows cancellation while work is pending.
- **Expected behavior:** Verify responsiveness, progress, cancellation, repeated actions, shutdown behavior, and framework thread affinity as applicable; use only response-time limits stated in approved requirements.
- **Observable outcome:** Results are linked to UI acceptance criteria or recorded as unevaluable if the required test environment is unavailable.

### DES-PV-12 - Persistent user data

- **Trigger:** The application stores user settings, documents, or other persistent data.
- **Expected behavior:** Verify first-run initialization, subsequent startup, save failures, recovery, unsaved changes, and applicable migration and retention behavior.
- **Observable outcome:** Each agreed data-lifecycle criterion has evidence or an explicit unchecked status.

### DES-PV-13 - Non-applicable individual check

- **Trigger:** Approved scope excludes an accessibility check, while user workflows, responsiveness, or persistence checks remain applicable.
- **Expected behavior:** Mark only the excluded accessibility check **NOT_APPLICABLE**; evaluate the parent user-workflow criterion using its remaining applicable checks.
- **Observable outcome:** The parent criterion remains applicable and may still be **FAIL** if, for example, a required persistence check fails.

### DES-PV-14 - Non-applicable criterion

- **Trigger:** The approved scope excludes packaging, installation, upgrade, and uninstall, and the packaging criterion has no remaining obligation.
- **Expected behavior:** Mark only the packaging criterion **NOT_APPLICABLE** with justification and exclude it from aggregation.
- **Observable outcome:** The always-applicable user-workflow and other required criteria still determine the gate.

### DES-PV-15 - Changed scope after review

- **Trigger:** After gate evaluation, the user requests a new capability outside the approved scope.
- **Expected behavior:** Treat it as a separate change request or run unless the user explicitly approves incorporating it into the current run through the requirements-change procedure; for an approved revision, return to Stage 1 or the earliest affected stage and invalidate downstream results.
- **Observable outcome:** No out-of-scope change is silently included in the completed run, and an approved post-review change requiring a new Stage 5 evaluation counts as a revision cycle.

### DES-PV-16 - Snapshot changes

- **Trigger:** A common reviewed input changes during verification.
- **Expected behavior:** Invalidate prior results for that snapshot and rerun the independent review and all mandatory checks against a new snapshot.
- **Observable outcome:** The gate uses only evidence tied to the new snapshot.

### DES-PV-17 - Interrupted run

- **Trigger:** Execution stops before completion.
- **Expected behavior:** Report **INTERRUPTED**; a later invocation starts at Stage 1 and validates any artifacts before reuse.
- **Observable outcome:** Prior revision-cycle counts and gate results are not silently resumed or reset.

### DES-PV-18 - Known failure with missing branch

- **Trigger:** Verification confirms a product defect while the independent review branch reaches terminal **UNAVAILABLE** or **BLOCKED**.
- **Expected behavior:** Preserve the confirmed failure, mark missing review evidence unevaluable, and stop waiting for the terminal branch.
- **Observable outcome:** The gate is **FAIL** and the pipeline is **BLOCKED**, unless the revision limit or early-stop rule makes **FAILED** take precedence.

### DES-PV-19 - Revision limit

- **Trigger:** A blocking gate issue remains after two consecutive cycles without material progress or after the maximum of three cycles.
- **Expected behavior:** Stop at the applicable limit and report unresolved issues. **FAILED** takes precedence over **BLOCKED** when both conditions apply.
- **Observable outcome:** The pipeline is **FAILED** and does not claim successful completion.
