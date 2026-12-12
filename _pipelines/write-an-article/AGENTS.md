# Scientific Article Preparation Pipeline

Use this pipeline only when preparing or substantially revising a scientific article. Do not run it for standalone requests such as finding or analyzing sources.

## Skill Dependencies

For a full pipeline run all four skills are required. For a partial run, only skills for stages actually run are required.

- `research-source-finder` — Stage 2; must find relevant scholarly sources and report verified bibliographic details, search strategy, and access limitations.
- `scientific-paper-analyst` — Stage 3; must produce source-traceable analysis of findings, contradictions, limitations, and research gaps.
- `scientific-writing-editor` — Stage 4; must prepare or revise scientific writing with claim-evidence alignment and citation consistency.
- `scientific-paper-reviewer` — Stage 5; must provide independent scholarly review, final scoring and recommendations for a full review, and critical-issue findings.

## Entry Points

- The user may request this pipeline by name or by providing this file. Do not run it when maintaining pipeline files.
- For a new article, start at Stage 1.
- For a supplied manuscript that needs substantive revision, start at the earliest stage implicated by the request or identified by the reviewer; do not repeat unaffected upstream stages.
- For a review-only request, run Stage 5 only and report that the full pipeline was not run.
- When available, record the target venue, language, and citation style in the research definition. Ask the user to provide missing inputs that materially affect the requested work.

When supplied or reused artifacts replace outputs of skipped stages, check the inputs required by the chosen stage against the corresponding handoff requirements below. For example, Stage 4 needs a research definition, source-traceable analysis, and verified bibliography; Stage 5 needs the manuscript and other materials required by the selected review profile. If necessary inputs are incomplete or cannot be verified, ask the user or run the affected earlier stage with the user's agreement. Do not claim that skipped stages were completed or their outputs verified without evidence.

## Stages and Handoffs

Run the stages in order from the selected entry point. Exchange handoffs as structured Markdown or supplied artifacts in the conversation, preserving source identifiers and traceability of claims to evidence. Before advancing, check that each handoff contains the information required by dependent stages and gates; correct an incomplete or invalid handoff or stop and request the missing information. This pipeline does not define persistence or resumption of interrupted runs.

1. **Define the research.** Record the research question, scope, and research type or methodology; state a hypothesis when appropriate. A hypothesis is not required for every theoretical or conceptual article. Handoff: a concise research definition. For a new article, obtain the user's confirmation of this definition before proceeding.
2. **Find sources.** Use the `research-source-finder` skill to identify relevant scholarly sources and verify their bibliographic details, identifiers, and lawful full-text availability. Handoff: bibliography with source identifiers, verification status, access limitations, and search strategy.
3. **Analyze sources.** Use the `scientific-paper-analyst` skill to analyze the collected sources. Handoff: an evidence matrix or equivalent traceable analysis covering relevant findings, contradictions, limitations, and research gaps.
4. **Prepare the article.** Use the `scientific-writing-editor` skill to produce a coherent article based on the analysis. Handoff: the manuscript, references, and a clear account of evidence limitations. Verify that every citation in the manuscript corresponds to the verified bibliography and that no unverified references were introduced.
5. **Review the article.** Use the `scientific-paper-reviewer` skill to assess the manuscript independently. Handoff: the review type, recommendation, assessment of applicable critical criteria and rejection triggers, critical issues, numbered comments, and the stage or stages requiring revision; for a full review, include the final overall score on the skill's prescribed scale. Identify missing or unevaluable review information.

Do not duplicate the detailed methods or criteria defined by these skills. When the environment permits, check the skills needed for the selected run and independent review capability before substantial work. Before each applicable skill-dependent stage, verify that its named skill is available and meets the listed requirements in its intended executor's context through the environment's discovery or loading mechanism; a repository file alone is not proof of availability. The reviewer must work in a separate agent or clean context, without access to the author's private reasoning or draft deliberations; verify the reviewer skill in that context.

No alternative skills are defined. If a required skill is confirmed unavailable or incompatible, or its availability or compatibility cannot be verified, identify the blocker without calling an unverified skill absent. Offer supported recovery options, such as searching for or installing a compatible skill; if the environment cannot perform these actions, ask the user to provide the missing capability. Obtain any required consent for searching and the user's approval of the source and installation scope before installing. After recovery, verify availability and compatibility in the intended executor's context before continuing. If the user declines, or recovery or verification is unavailable or fails, report the blocker and remain stopped. If an independent reviewer is unavailable, stop and ask the user to provide the missing capability. Do not claim that an unperformed stage or the pipeline was completed.

## Quality Gates and Revision

- Apply the `scientific-paper-reviewer` skill's review profile, scoring rules, critical criteria, and rejection gates. Do not override or reinterpret its classification of critical issues.
- The reviewer must assess the manuscript independently and must not raise its score merely to meet the acceptance threshold.
- Apply the final-review gate only to a full peer review. A desk review's purpose is to recommend whether the manuscript proceeds to full review; it does not satisfy the final-review gate, and no percentage may be inferred from its output.
- Clear the internal pipeline review gate only when the full review's final overall score is **at least 85%**, the reviewer's recommendation is **Accept** or **Minor Revision**, and no applicable critical criterion, absolute rejection trigger, or scientific fatal flaw blocks that recommendation. A score of 85% or higher alone is not sufficient.
- Use only the reviewer's final overall score and recommendation; never substitute an average, selected criterion, or recalculated score. If the reviewer's score and recommendation conflict, or a comparable full-review percentage is missing, report the mismatch and ask the user how to proceed rather than resolving it yourself.
- Describe the result as clearing or not clearing this pipeline's internal review gate, not as journal acceptance or publication acceptance; only the journal or responsible editor can make that decision.
- Route problems to the earliest applicable stage:

| Problem | Revision stage |
|---|---|
| Invalid or unclear research question, hypothesis (if applicable), scope, or research design | 1 — Research definition |
| Sources are insufficient, irrelevant, unreliable, or have unverified bibliographic details | 2 — Source search |
| Sources are misinterpreted, findings or limitations are omitted, or conclusions do not follow from evidence | 3 — Source analysis |
| The reasoning, structure, clarity, formatting, or presentation is deficient despite an adequate evidence base | 4 — Article preparation |

Aggregate the gate criteria as follows:

- **UNEVALUABLE** if the full-review score, recommendation, or applicable blocking-criteria assessment is missing or cannot be compared, or if the score and recommendation conflict. Report any known blocking findings as well and ask the user how to proceed.
- **FAIL** if all required gate evidence is available and consistent, but any condition for clearing the gate is not met.
- **PASS** only when all required gate evidence is available and consistent and every condition for clearing the gate is met.

Record missing or unevaluable criteria independently of the result. A desk review cannot clear the final-review gate. For a review-only request, report the review scope and any gate result separately from full-pipeline completion.

Route other remediable manuscript issues, including language, venue requirements, citation formatting, and ethical disclosures, to Stage 4. Escalate issues that cannot be resolved through the defined stages to the user rather than silently treating them as resolved. If issues affect multiple stages, list them and start at the earliest affected stage. Use targeted checks for localized revisions, while preserving traceability and rerunning all affected downstream stages; always perform a full final review.

If a claim requires empirical validation that is unavailable, do not fabricate or simulate evidence: narrow the claim to what the evidence supports, identify it as a hypothesis, limitation, or future research direction, or report that additional empirical work is required.

## Termination

Perform at most **three revision cycles** by default; the initial review does not count as a revision cycle, so there may be at most four reviews. A cycle includes revisions at the earliest affected stage, rerunning affected downstream stages and checks, and a new full review. Keep a revision log with cycle numbers and stable IDs for reviewer issues, their status, affected stage, and the changes made; give any blocking gate criterion without a reviewer issue a stable ID. Material progress means reviewer-verified resolution or evidence-backed reduction in severity of a blocking issue, satisfaction of a previously unmet gate criterion, or obtaining missing evidence that enables a blocked check; cosmetic changes alone do not count. Compare each completed cycle with the preceding review. Stop early if a blocking issue remains unresolved and two consecutive cycles show no material progress on blocking issues. If the internal review gate is not cleared within the limit or an early stop occurs, stop and report the latest score and recommendation, unresolved issues, and blockers. Distinguish this outcome from successful completion; never report the gate as cleared unless all its criteria are satisfied.

## Final Report

Report the stages actually run and whether the full pipeline completed, ran only partially, was blocked, or stopped without clearing the gate. Include the gate result when applicable, the final review score and recommendation when available, unresolved issues, and any material evidence limitations or blockers. Do not present this pipeline outcome as an editorial or publication decision.
