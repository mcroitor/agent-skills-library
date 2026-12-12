# AGENTS.md Pipeline Specification

This document defines repository conventions for describing multi-stage pipelines in `AGENTS.md` files. It does not define requirements for all `AGENTS.md` files.

The [AGENTS.md format](https://agents.md/) is general-purpose Markdown for agent instructions. Its use does not by itself provide pipeline discovery, skill invocation, stage tracking, or isolated execution; those capabilities depend on the agent environment.

---

## Scope and Terminology

- **Pipeline**: a workflow coordinating stages to produce a defined result.
- **Stage**: a unit of work with a purpose, inputs, and an output or handoff.
- **Executor**: an agent, person, or software component that performs a stage, potentially using a skill.
- **Activation scope**: the requests for which a pipeline is intended, including explicit exclusions.
- **Handoff**: the information or artifact a stage passes to dependent stages or quality gates.
- **Quality gate**: a check that determines whether work may proceed or be considered complete.
- **Revision cycle**: a return to one or more stages to address identified issues, followed by the required checks.
- **Independent execution**: work performed without access to the information that the pipeline explicitly requires to be isolated.
- **Stale**: a result or gate decision whose validity may have been affected by an upstream change and has not yet been revalidated.
- **Resumption**: continuing an interrupted run using previously recorded state and artifacts after checking that they are still valid.
- **Skill**: a reusable set of task-specific instructions described by [skill.spec.md](./skill.spec.md).

A pipeline coordinates work across stages; a skill describes how to perform a particular kind of work. When a pipeline uses a skill, it MUST reference the skill rather than duplicate its detailed methods.

## Requirement Levels

The uppercase terms **MUST**, **SHOULD**, and **MAY** mean respectively: mandatory; recommended but deviations are allowed when justified; and permitted but optional. **MUST NOT** expresses a prohibition. Normative requirements use these terms; descriptive text and template placeholders do not impose additional requirements.

In the status matrix, **Required** means every pipeline MUST provide the information, **Conditional** means it MUST do so when the stated condition applies, and **Optional** means it MAY do so.

## Standards and Repository Conventions

| Requirement | Source |
| --- | --- |
| `AGENTS.md` uses Markdown and has no universally required fields or headings | General AGENTS.md format |
| Pipeline files provide the information described in the status matrix below | This repository |
| A referenced skill follows the skill conventions applicable to it | [skill.spec.md](./skill.spec.md) |

Pipeline files MAY use metadata when needed by a consumer, but YAML frontmatter is not required. Metadata alone does not enable discovery or execution.

## Directory Structure

Each pipeline MUST have its own descriptive directory under `_pipelines/` and its instructions MUST be in a file named `AGENTS.md`:

```text
_pipelines/
└── pipeline-name/
    ├── AGENTS.md       # Pipeline instructions
    └── ...             # Optional supporting resources
```

A pipeline directory MUST have a short, descriptive, lowercase name with hyphens between words. Supporting files MAY be added when useful and MUST be linked using paths relative to `AGENTS.md`.

An agent may automatically load an `AGENTS.md` as instructions for work in its directory or descendants, depending on the environment. Its activation scope MUST distinguish pipeline work from ordinary maintenance of pipeline files.

## Discovery and Invocation

The repository's [pipeline catalog](./README.md#pipelines) links to the available pipeline files; it is an index, not an automatic dispatcher. A user can explicitly request a listed pipeline and provide its file or catalog link to an agent. The agent MUST have access to and read the pipeline instructions before executing them.

Each pipeline MUST describe its activation scope and how it can be invoked in its intended environment. Automatic discovery or execution MUST NOT be assumed; loading and invocation behavior depend on the agent environment and higher-priority instructions. A matching request alone does not grant capabilities or permissions.

## Template

The following is a starting point, not a mandatory set of literal headings:

```markdown
# [Pipeline Name]

[Purpose.]

## Activation and Exclusions

[Applicable requests, exclusions, and invocation.]

## Skill Dependencies

[Names, roles, and applicability of required and conditional skills, if any.]

## Entry Points

- [Required inputs and handling of missing inputs.]
- [Starting point and any supported partial execution.]

## Stages and Handoffs

1. **[Stage name]** - [Action, inputs, executor, skill or method, and handoff format and transfer.]
2. **[Stage name]** - [Action, inputs, executor, skill or method, and output.]

## Parallel Execution

[Required branches, synchronization, merge authority, shared-artifact ownership, and failure handling, if applicable.]

## Dependencies and Failure Handling

[Required dependencies, permitted alternatives, and handling of unavailable dependencies or invalid handoffs.]

## Quality Gates and Revision

[Checks, failure handling, routing, and repeat limits, when applicable.]

## Resumption

[State and handoff storage, validation, and repeated work, if supported.]

## Termination

[Conditions for success, partial completion, or stopping.]

## Final Report

[Results, completed scope, unresolved issues, and blockers.]
```

Sections MAY be combined or renamed, provided all required information remains easy to find. Conditional sections apply only when the corresponding feature is supported.

## Section Status Matrix

These are repository requirements for pipeline files, not general AGENTS.md requirements.

| Information | Status | Purpose |
| --- | --- | --- |
| Title and purpose | Required | Identify the pipeline and its intended result |
| Activation and exclusions | Required | Distinguish pipeline requests from unrelated work |
| Skill dependencies | Conditional | List used skills near the beginning, before the stages, with their roles and applicability |
| Inputs and entry points | Required | Explain prerequisites, missing inputs, and where execution starts |
| Stages and handoffs | Required | Define execution order, responsibilities, inputs, and outputs |
| Failure and dependency handling | Required | Explain what to do when a required stage, input, skill, or capability is unavailable |
| Completion and termination | Required | Distinguish successful completion from partial or blocked outcomes |
| Final report | Required | Specify what the user receives and how limitations are disclosed |
| Quality gates | Conditional | Required when progression or success depends on a check |
| Revision and repeat limits | Conditional | Required when the pipeline supports a revision loop |
| Independent execution or review | Conditional | Specify isolation and fallback when independence is necessary |
| Parallel execution and merging | Conditional | Define synchronization, aggregation, and failure handling when stages run in parallel |
| Resumption | Conditional | Define state, validity checks, and repeated work when resuming an interrupted run is supported |
| Examples and supporting resources | Optional | Include when they improve understanding or reuse |

## Section Explanations

### Purpose and Activation

A pipeline MUST describe its intended outcome, applicable requests, exclusions, and invocation as described in [Discovery and Invocation](#discovery-and-invocation).

### Inputs and Entry Points

A pipeline MUST identify necessary inputs and safe defaults, state when missing information requires asking the user, and define the starting stage. If it supports a later entry point or partial execution, it MUST define the conditions for using it. When user-provided or reused artifacts replace outputs of skipped stages, execution MUST validate them against applicable acceptance criteria and relevant prerequisites; if validation fails or cannot be completed, execution MUST obtain the missing information or stop.

### Stages and Handoffs

For each stage, a pipeline MUST define:

1. Its purpose and action.
2. Required inputs and prerequisites.
3. The responsible executor and the skill or method to use, when applicable.
4. The output or handoff needed for subsequent work.

Each handoff MUST provide the information or artifacts required by all dependent stages and quality gates, including identifiers and evidence needed for traceability. The pipeline MUST define acceptance criteria when completeness or validity is not self-evident and MUST identify the format and location or transfer method of each required handoff. A handoff MAY be passed in conversation during an uninterrupted run; persistent storage is required only when resumption is supported.

The pipeline MUST state the default order and any supported branching or skipping conditions. For parallel stages, it MUST define required branches, synchronization, result aggregation, decision authority, ownership of shared artifacts, and handling of branch failures and conflicting results.

### Failure and Dependency Handling

A pipeline MUST identify mandatory dependencies, permitted alternatives, and what happens if a dependency is unavailable or a stage cannot produce a valid handoff. Execution MUST follow [Pipeline Execution Semantics](#pipeline-execution-semantics).

### Quality Gates and Revision

When a gate is needed, a pipeline MUST specify what is checked, its pass criteria, and who or what performs it. It MUST distinguish a failed gate from an unevaluable gate caused by missing, incomplete, or conflicting evidence and define how to handle each outcome. When a gate combines multiple criteria, it MUST define how their results are aggregated, including the precedence of failed and unevaluable criteria; a gate MUST NOT pass while a mandatory criterion remains unevaluated. For a failed gate, it MUST specify whether execution stops, returns to an earlier stage, or follows a defined alternative branch. When revision is required, it MUST identify the target stage or routing rule and the downstream stages and checks to repeat.

For revision loops, it MUST define a maximum number of cycles, what counts as a cycle, observable indicators of material progress, and a condition for early stopping when progress is blocked. It SHOULD use stable issue identifiers and specify the number of consecutive cycles without material progress that triggers an early stop. Examples of material progress include resolving a blocking issue, reducing its severity with evidence, satisfying an unmet requirement, or obtaining evidence needed for a blocked check; cosmetic changes alone MUST NOT count as progress. Unresolved issues MUST be reported if the limit is reached.

### Resumption

If resumption is supported, the pipeline MUST define a persistent, accessible storage location or service and a readable format for run state and handoffs, including artifact references where applicable. The recorded state MUST identify the pipeline, completed stages, required handoffs, gate outcomes, outstanding issues, and the next step. For revision loops, it MUST include the number of completed cycles and applicable limits; resumption MUST NOT reset those counters or bypass the limits. It MUST retain enough information to check whether the inputs and upstream results used by saved artifacts have changed.

The pipeline MUST define how to validate saved state and artifacts before reuse, including their compatibility with the current pipeline instructions and dependencies, which stages or checks must be repeated when they are missing, stale, or incompatible, and how to proceed if storage is unavailable. For pipelines with revision loops, if the cycle count or applicable limits cannot be established, execution MUST stop rather than reset them. It MUST NOT assume that the environment persists state automatically. Storage choices MUST respect applicable permissions and data handling requirements; a pipeline MUST NOT disclose sensitive content through an unsafe storage location.

### Termination and Final Report

A pipeline MUST define conditions for success, partial completion, failure, and interruption or blocking. It MUST specify the final output, including applicable limitations, unresolved issues, and blockers.

### Handoff Example

The following excerpt illustrates a handoff, not a complete pipeline:

```markdown
1. **Collect requirements** - The agent lists user-approved requirements in
   the conversation as a numbered list. Handoff: that list, including stable
   requirement numbers.
2. **Draft** - The agent uses the list to prepare a draft. If the list is
   missing or unapproved, ask the user before drafting.
```

For an uninterrupted run the conversation carries this handoff. A pipeline that supports resumption also needs the persistent state described in [Resumption](#resumption).

## Pipeline Execution Semantics

- Execution MUST follow the defined stage order, dependencies, and applicable entry point.
- Execution MUST NOT proceed with an incomplete or invalid required handoff or assume an output exists if its stage was not run.
- When an upstream result changes, affected downstream artifacts and gate decisions MUST be treated as stale until revalidated or regenerated; affected stages and checks MUST be repeated as specified by the pipeline.
- Required gates MUST be evaluated before the transitions or completion decisions they govern; an unevaluable gate MUST NOT be treated as passed.
- For parallel stages, execution MUST follow the synchronization and merge rules, validate required branch results before dependent work proceeds, and coordinate shared-artifact writes to prevent lost updates. It MUST NOT silently discard unresolved material conflicts or treat them as agreement; it MUST follow the declared resolution or escalation path.
- Execution MUST wait for any required user confirmation.
- When a required capability, input, or valid result is unavailable and no permitted alternative applies, execution MUST stop and report the blocker or ask the user to resolve it. It MUST NOT silently substitute an incompatible capability or claim an unperformed stage was completed.
- The final report MUST describe the actual execution scope and outcome; a partial run MUST NOT be reported as a full run.

When available, execution environments SHOULD use programmatic mechanisms for deterministic control, such as dependency checks, revision counters, state tracking, structural validation, and transition enforcement. A pipeline MUST NOT assume these mechanisms are available unless its execution environment explicitly requires them.

## Skills and Agents

A pipeline that uses skills MUST list them near the beginning, before the stages, using unambiguous names and identifying each skill's role and whether it is always required or conditionally required. It MUST identify any stage-specific capability, output contract, or version requirements needed for compatibility, and describe skill handoffs in the stages. If alternatives are permitted, it MUST identify them and their selection order. The pipeline defines integration and gating; the skill defines its own detailed methods and criteria.

Execution SHOULD check always-required dependencies and critical capabilities before substantial or costly work when the environment permits early verification. Before a stage uses a required skill, execution MUST check its availability and compatibility with the pipeline's stated requirements through the execution environment's skill discovery or loading mechanism, including the intended executor's context. A repository file or relative link alone MUST NOT be treated as proof that the skill is installed or available to that executor. Conditional skills need to be checked only when their stage is applicable.

Execution MUST distinguish a confirmed unavailable or incompatible skill from one whose availability or compatibility cannot be verified. An unverified skill MUST NOT be treated as available and compatible or reported as absent without evidence.

### Skill Compatibility

A skill is compatible with a stage only when all mandatory capabilities, input and output contracts, and applicable version constraints are supported by evidence. Execution MUST assess those requirements against explicit skill declarations, documented behavior, supported capability metadata, or authorized representative validation tests. A matching name or section heading alone is insufficient; an optional capabilities list is not proof of actual performance.

An explicit contradiction of a mandatory requirement makes the skill incompatible. If evidence is insufficient, compatibility is unverified; an undocumented capability MUST NOT be assumed either present or absent. Execution MUST respect environment trust and permission requirements when accessing declarations or running validation tests.

### Dependency Recovery

If a skill is unavailable, incompatible, or unverified, execution MUST first consider explicitly permitted alternatives in the pipeline's stated order and use one only after verifying its availability and compatibility in the intended executor's context. If no permitted alternative is verified, execution MUST identify the blocker and offer supported recovery options, such as searching for or installing a compatible skill, or ask the user to provide the missing capability when the environment cannot perform those actions. It MUST NOT present an unsupported action as available.

Execution MUST obtain any required consent for searching and the user's approval of the source and installation scope before installation. After authorized recovery, it MUST verify availability and compatibility in the intended executor's context before continuing. If recovery or verification fails, is unavailable, or is declined, execution MUST report the blocker and remain stopped; it MUST NOT claim the skill was used. A pipeline MUST NOT assume a particular skill directory, installer, or automatic reload behavior.

If a stage requires an independent agent or a clean context, the pipeline MUST specify what must be isolated and how to proceed if the environment cannot provide it. Independence MUST NOT be claimed based only on a role name.

## Instruction Priority and Conflicts

The pipeline MUST operate within applicable higher-priority instructions and the capabilities and permissions of the execution environment. It MUST NOT grant itself access, override user authorization, or claim that an unavailable tool or skill is available.

The pipeline MUST state pipeline-specific priority rules when its requirements may conflict. If an instruction conflicts with a required skill's method or a gate cannot be evaluated consistently, execution MUST NOT silently reinterpret the result; it MUST report the conflict and request direction when it prevents valid execution.

## Validation

A pipeline MUST be reviewed semantically and, where tooling is available, mechanically. Mechanical checks alone cannot establish that the workflow is executable or correct.

### Mechanical Checks

- The file name and intended pipeline directory MUST be checked.
- Markdown structure, relative links, and the existence of linked supporting files MUST be checked. These checks do not establish runtime skill availability.
- Mechanically identifiable required and applicable conditional information MUST be checked where possible; remaining requirements MUST be flagged for semantic review.

Section names may differ from the template, so a heading-only check cannot establish content completeness. Checks that cannot be automated MUST be reported as manual checks.

### Manual Review

The manual review MUST check activation, exclusions, inputs, entry points, the skill dependency list, stage prerequisites and handoffs, failure paths, applicable gates and revision limits, termination, required capabilities, and independence guarantees. It MUST also check that the pipeline does not duplicate or contradict skill methods.

### Scenario Checks

The minimum scenario review MUST cover four distinct cases: a normal run, a missing required input, an invalid handoff, and an unrelated request. Each scenario MUST identify its trigger, expected behavior, and observable outcome.

Additional scenarios SHOULD cover applicable risks, such as a missing skill and failed or declined installation, partial execution, failed or unevaluable gates, revision limits, unavailable independent execution, parallel branch failure, and resumption with stale state. Scenarios are not automatically executable tests unless accompanied by an actual test runner.

## Naming and Maintenance

A pipeline title MUST be descriptive and aligned with its purpose.

When normative requirements in this specification change, affected pipelines MUST be reviewed and compatibility implications identified. When stages or skill dependencies change, affected references, handoffs, and validation scenarios MUST be updated.

## References

- [AGENTS.md](https://agents.md/) — general format and usage
- [SKILL.md Specification](./skill.spec.md) — repository skill conventions
- [Scientific Article Preparation Pipeline](./_pipelines/write-an-article/AGENTS.md) — example pipeline
