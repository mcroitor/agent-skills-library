---
name: code-reviewer
description: Review software code and changes for correctness, maintainability, programming style, and applicable best practices. Use for code, diff, pull request (PR), or merge request reviews, regression checks, coding-standard compliance, and re-review. Not a substitute for a dedicated security audit or for implementing fixes.
---

# Code Reviewer

## Description
A skill for producing evidence-based code review findings and actionable recommendations using the project's quality criteria.

## When to Use
- Reviewing a pull request, diff, or specified code
- Checking compliance with documented coding standards and project conventions
- Evaluating maintainability, readability, and applicable best practices
- Identifying regressions and missing verification before integration
- Rechecking changes after review findings have been addressed

## Instructions
1. **Establish scope** - identify the requested files or changes, comparison baseline when applicable, requirements, and review criteria; distinguish a change review from a full-code review
2. **Gather context** - start with the requested scope and expand only as needed to inspect relevant callers, contracts, tests, project instructions, tool configuration, and language-specific standards; record material context gaps
3. **Review behavior and quality** - check correctness, requirements, regressions, boundaries, error handling, tests, and maintainability; consider compatibility, resource use, state, concurrency, performance, and security where relevant
4. **Review style and practices** - apply explicit requirements and documented contracts, then applicable project rules and conventions; assess general best practices in context and report conflicts between authoritative sources
5. **Verify findings** - inspect code, contracts, execution paths, and safeguards first; run additional checks only under the safety conditions below, and distinguish static evidence from actual tool results
6. **Prioritize and report** - deduplicate findings with a common cause and remedy while retaining affected locations and distinct impacts; use the classification, severity, and reporting rules below

## Finding Classification
- **Defect**: demonstrate a specific triggering condition and incorrect outcome.
- **Rule violation**: identify an applicable mandatory rule and evidence of the violation.
- **Risk**: describe a plausible mechanism, supporting facts, assumptions, and potential impact; do not downgrade it solely because no incident has occurred.
- **Suggestion**: an optional improvement; report separately without severity.
- **Open question**: missing information or insufficiently supported suspicion; report separately, not as a finding.

## Severity Levels
Use the project's severity scale when available. Otherwise, assess impact and likelihood using:
- **Critical**: catastrophic consequences, irreversible data loss, or widespread outage.
- **High**: major functional regression or violation of a key requirement.
- **Medium**: localized defect, boundary error, or significant maintainability risk.
- **Low**: minor defect or mandatory-rule violation with limited impact.

Severity describes consequences, not whether a rule is mandatory. Report mandatory-rule violations even when their severity is low.

## Re-review
When a previous report is supplied, check each prior finding and retain its ID. Report each as `Resolved`, `Partially Resolved`, `Unresolved`, `No Longer Applicable`, or `Unable to Verify`, with evidence or the reason verification was impossible. Check for regressions introduced by fixes and list new findings separately. If the previous report or necessary changes are unavailable, report the limitation rather than claiming the re-review is complete.

## Input Recovery Rules
- If the requested baseline or scope is ambiguous, ask when interaction is available; otherwise record the missing information and review only independently assessable material. Do not select a baseline or scope arbitrarily.
- When requirements, standards, dependencies, or verification tools are unavailable, identify the resulting limitations; label assumptions and use them only when they do not materially affect the reliability of the result.
- For snippets, large diffs, generated or vendor code, lockfiles, or mixed languages, adapt the review to the available evidence, origin, and applicable rules; identify any requested areas left unexamined.
- For a change review, report issues introduced by the changes; mention pre-existing issues only when requested or directly relevant to understanding a finding.

## Constraints
- Do not invent defects, execution results, project rules, file names, or line numbers.
- Do not present subjective style preferences as mandatory rules or give cosmetic issues the same priority as material defects.
- Do not modify code or publish review comments unless requested and authorized.
- Run tests, builds, linters, or formatters only when their side effects are understood and permitted; do not change source code, persistent data, or external systems without authorization. If safety cannot be established, use static analysis and report skipped checks and reasons.
- Report substantiated security issues within scope, but do not claim a comprehensive security audit.
- Do not claim organizational or role independence or that a quality gate passed without evidence.

## Output Contract
Respond in the user's language unless another language is requested. Return:
1. Findings ordered by severity and then location, with a unique ID such as `CR-001`, title, classification, severity, location, evidence, impact or violated rule, and suggested correction. Prefer file and line, then line range, symbol, or an identifiable fragment. In a re-review, list new findings here.
2. Previous finding statuses for re-reviews, separate from new findings. Preserve known IDs across iterations, assign new IDs to new findings, and do not reuse IDs from known prior reports; if history is unavailable, state that cross-review uniqueness cannot be verified.
3. Optional suggestions and open questions, if any.
4. Scope and baseline, checks performed and their results, skipped checks and reasons, and limitations.
5. Execution status: `completed` when the requested review is complete, `partial` when only part could be reviewed, or `blocked` when essential input prevents review. Report findings independently of this status; no findings do not prove overall correctness.
