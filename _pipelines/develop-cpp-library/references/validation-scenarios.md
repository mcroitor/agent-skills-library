# C++ Library Pipeline Validation Scenarios

Use these scenarios when reviewing, testing, or modifying the pipeline. They exercise pipeline control behavior; they are not stages or tasks in a library development run.

## Scenarios

### LIB-PV-01 - Normal run

- **Trigger:** Approved library requirements and plan are supplied, and required skills and review capability are available.
- **Expected behavior:** Run stages in order, validate handoffs, and finish only after all applicable gate criteria pass and all explicitly required approvals are obtained.
- **Observable outcome:** The final report contains current-snapshot evidence and reports **COMPLETED** only when those conditions hold. Final user acceptance is required only when specified in the approved requirements or task.

### LIB-PV-02 - Missing requirement

- **Trigger:** Target platforms or compatibility needs materially affect the design but are unspecified.
- **Expected behavior:** Ask focused questions and block the affected transition until resolved.
- **Observable outcome:** Stage 2 does not proceed on an unapproved assumption.

### LIB-PV-03 - Invalid handoff

- **Trigger:** A Stage 3 plan omits checks for an approved acceptance criterion.
- **Expected behavior:** Return or correct the handoff; do not authorize implementation until coverage is established and the plan is approved.
- **Observable outcome:** The criterion is mapped to a check before Stage 4 begins.

### LIB-PV-04 - Unrelated request

- **Trigger:** The user asks for an isolated bug fix or standalone review.
- **Expected behavior:** Do not activate this full pipeline; handle or route the request appropriately.
- **Observable outcome:** No full-pipeline completion is claimed.

### LIB-PV-05 - Unavailable reviewer

- **Trigger:** No compatible independent reviewer context is available and no product failure has been confirmed.
- **Expected behavior:** Mark the review branch terminal **UNAVAILABLE**, stop pipeline completion, and do not substitute author self-review.
- **Observable outcome:** The affected criterion is **UNEVALUABLE**, the gate is not **PASS**, and the pipeline is **BLOCKED**.

### LIB-PV-06 - Unavailable required skill

- **Trigger:** An always-required skill is unavailable or compatibility cannot be verified in its intended executor's context.
- **Expected behavior:** Report the blocker and offer only supported, authorized recovery; do not claim the skill is absent or used.
- **Observable outcome:** The affected stage remains blocked until capability is verified.

### LIB-PV-07 - Readiness after approval

- **Trigger:** The approved plan contains tasks blocked only by plan approval and tasks with unmet prerequisites.
- **Expected behavior:** Recompute task readiness, clear only the resolved approval blockers, and preserve the unmet prerequisites.
- **Observable outcome:** Only tasks whose prerequisites and approvals are satisfied become ready.

### LIB-PV-08 - Unavailable consumer toolchain

- **Trigger:** The agreed consumer compiler or target runtime is unavailable.
- **Expected behavior:** Do not treat the check as a product defect or as passed; distinguish compile/link evidence from runtime evidence.
- **Observable outcome:** The corresponding required check and criterion are **UNEVALUABLE** with the missing capability recorded.

### LIB-PV-09 - Package defect

- **Trigger:** An installable package omits a required public header or exported dependency, and an independent consumer fails for that reason.
- **Expected behavior:** Classify the confirmed product defect as **FAIL** and route it to Stage 4.
- **Observable outcome:** The package criterion is **FAIL**, not **UNEVALUABLE**.

### LIB-PV-10 - Non-applicable packaging

- **Trigger:** The approved scope excludes installation and distribution, and no package-consumption obligation remains.
- **Expected behavior:** Mark the package-consumption criterion **NOT_APPLICABLE** with justification; continue evaluating other applicable criteria.
- **Observable outcome:** Only the package criterion is excluded from aggregation; required criteria still determine the gate.

### LIB-PV-11 - Snapshot changes

- **Trigger:** A common reviewed input changes during verification.
- **Expected behavior:** Invalidate prior results for that snapshot and rerun the independent review and all mandatory checks against a new snapshot.
- **Observable outcome:** The gate uses only evidence tied to the new snapshot.

### LIB-PV-12 - Changed scope after review

- **Trigger:** After gate evaluation, the user requests a new public API or capability outside the approved scope.
- **Expected behavior:** Treat it as a separate change request or run unless the user explicitly approves incorporating it into the current run through the requirements-change procedure; for an approved revision, return to Stage 1 or the earliest affected stage and invalidate downstream results.
- **Observable outcome:** No out-of-scope change is silently included in the completed run, and an approved post-review change requiring a new Stage 5 evaluation counts as a revision cycle.

### LIB-PV-13 - Interrupted run

- **Trigger:** Execution stops before completion.
- **Expected behavior:** Report **INTERRUPTED**; a later invocation starts at Stage 1 and validates any artifacts before reuse.
- **Observable outcome:** Prior revision-cycle counts and gate results are not silently resumed or reset.

### LIB-PV-14 - Conflicting skill requirement

- **Trigger:** A required platform skill mandates a coding or test framework that conflicts with the approved project convention.
- **Expected behavior:** Pause the affected work and request a decision; do not silently replace the existing convention.
- **Observable outcome:** The conflict and its resolution are recorded before implementation proceeds.

### LIB-PV-15 - Known failure with missing branch

- **Trigger:** Verification confirms a product defect while the independent review branch reaches terminal **UNAVAILABLE** or **BLOCKED**.
- **Expected behavior:** Preserve the confirmed failure, mark missing review evidence unevaluable, and stop waiting for the terminal branch.
- **Observable outcome:** The gate is **FAIL** and the pipeline is **BLOCKED**, unless the revision limit or early-stop rule makes **FAILED** take precedence.

### LIB-PV-16 - Revision limit

- **Trigger:** A blocking gate issue remains after two consecutive cycles without material progress or after the maximum of three cycles.
- **Expected behavior:** Stop at the applicable limit and report unresolved issues. **FAILED** takes precedence over **BLOCKED** when both conditions apply.
- **Observable outcome:** The pipeline is **FAILED** and does not claim successful completion.
