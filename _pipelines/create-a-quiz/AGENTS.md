# Quiz Creation Pipeline

## Activation and Exclusions

Use this pipeline when asked to create a quiz or question set from a lecture or other course materials. The user may request it explicitly by name or by providing this file. Do not run it for a standalone review of existing questions, a rubric-only request, or maintenance of pipeline files.

## Skill Dependencies

- `quiz-developer` — required in Stage 3; must generate the requested question types, competency mappings, and applicable answer keys and rationales.
- `rubric-designer` — required in Stage 4 when essays are requested; must produce and calibrate analytic rubrics with scoring.
- `educational-content-reviewer` — required for independent review in Stage 5; must assess accuracy, clarity, pedagogy, and readiness and report actionable findings.

## Entry Points

Start at Stage 1 with the lecture or course materials. A topic alone is insufficient: ask the user for the materials before identifying competencies. Ask for clarification if the materials do not support identifying assessable competencies or resolving a material ambiguity.

Handoffs are structured Markdown lists or tables in the conversation, with stable competency and question IDs. Pass the approved competencies, question specifications, materials, and relevant prior outputs to the stages that need them. Do not advance with an incomplete or invalid required handoff; correct it or stop and request the missing information. This pipeline does not define persistence or resumption of interrupted runs.

## Stages and Handoffs

1. **Identify competencies.** Analyze the supplied materials and express the competencies they support as observable learning outcomes. Mark any inferred outcomes as assumptions; do not present them as officially approved course competencies. Handoff: a numbered list of competencies with IDs and supporting references to the materials. Show it to the user and obtain confirmation before proceeding; incorporate requested changes and confirm the revised list.
2. **Specify questions.** Ask the user for question types and counts if they are missing or unclear. Counts must be non-negative integers; zero excludes a type, and the total must be positive. Record the target audience, language, competency coverage, difficulty, number of options for choice questions, and output format. When unspecified, use mixed learner ability, the language of the materials, a balanced mix of difficulty levels when feasible, four options per single- or multiple-choice question unless its format implies otherwise, and Markdown; state these assumptions. Ask when a language, audience, or other missing detail cannot be inferred safely. By default, plan to assess every approved competency. Before generation, check that the requested counts and types can cover them with valid questions; if not, obtain the user's agreement to change the specification or explicitly approve specific coverage gaps. Handoff: the approved competencies and question specification, including exact counts, defaults, coverage plan, and any user-approved gaps.
3. **Create questions.** Use the `quiz-developer` skill with the materials, approved competencies, and question specification. Create exactly the requested number of each type, give each question a stable ID and competency mapping, and provide answer keys and rationales where applicable. Link each question to its supporting slide, page, section, or excerpt when available; identify the source limitation when a precise reference is unavailable. For essay questions, provide the expected answer elements. Handoff: the complete question set, mappings, source references, answer keys, rationales, expected essay elements, and any material assumptions or approved coverage gaps.
4. **Create essay rubrics.** If the set contains essay questions, use the `rubric-designer` skill to create a rubric for each essay, linked by question ID and aligned with its assessed competencies. Follow the skill's calibration requirements and identify whether calibration uses real student work or constructed examples; do not present constructed examples as empirical validation. Handoff: the rubrics and their question and competency mappings, scoring information, and calibration evidence and its provenance. If there are no essays, record that this stage was not applicable.
5. **Review materials.** Use the `educational-content-reviewer` skill in a separate agent or clean context, without the author's private reasoning or draft deliberations. Provide the source materials, approved competencies, full question specification, complete Stage 3 and Stage 4 handoffs, and any previous review and issue log. These include mappings, source references, answer keys and rationales, expected essay elements, assumptions, approved coverage gaps, rubrics, scoring, and calibration evidence. The reviewer checks each applicable gate criterion and returns its evidence and result, the overall gate result, all unchecked criteria and reasons, and issues with stable IDs, affected competency, question or rubric IDs where applicable, and required corrections.

Do not duplicate the detailed methods of the skills. When the environment permits, check the always-required skills and independent review capability before substantial work. Before each applicable skill-dependent stage, verify that the named skill is available and meets the listed requirements in its intended executor's context through the environment's discovery or loading mechanism; a repository file alone is not proof of availability. Check `rubric-designer` only when essays are requested, and check `educational-content-reviewer` in the independent reviewer's context.

No alternative skills are defined. If a required skill is confirmed unavailable or incompatible, or its availability or compatibility cannot be verified, identify the blocker without calling an unverified skill absent. Offer supported recovery options, such as searching for or installing a compatible skill; if the environment cannot perform these actions, ask the user to provide the missing capability. Obtain any required consent for searching and the user's approval of the source and installation scope before installing. After recovery, verify availability and compatibility in the intended executor's context before continuing. If the user declines, or recovery or verification is unavailable or fails, report the blocker and remain stopped. If an independent reviewer is unavailable, stop and ask the user to provide the missing capability. Do not claim that an unperformed stage or the pipeline was completed.

## Quality Gate and Revision

The independent review passes only when all of the following are satisfied:

- The question set conforms to the approved question specification, including requested types, exact counts, option counts, language, and specified difficulty constraints; each question maps to an approved competency and is supported by the materials, and every approved competency is assessed except for gaps explicitly approved by the user.
- Questions are clear, appropriate for the intended learners, and free of material factual errors or ambiguity. Check for semantic duplicates and questions that disclose answers to other questions; reassessing a concept is acceptable when it serves a distinct educational objective.
- For questions with answer options, distractors are plausible and option length does not unintentionally identify the correct answer. Check individual questions and the set as a whole for a systematic tendency for correct options to be the longest or shortest. Answer-position shuffling is outside this pipeline and may be handled by the LMS.
- Applicable answer keys and rationales are correct and consistent with the questions.
- Every essay has a corresponding calibrated rubric aligned with the question and its competencies, with observable, distinguishable criteria and a usable scoring method.
- There are no unresolved material issues, and approved coverage gaps are disclosed.

Determine the overall gate result in this order:

- **FAIL** if at least one confirmed violation of a mandatory gate criterion exists, even if other criteria remain unchecked.
- **UNEVALUABLE** if no violation is confirmed but at least one applicable criterion cannot be checked.
- **PASS** only if every applicable criterion was checked and satisfied.

Record unchecked criteria and their reasons independently of the overall result. For missing evidence or clarification, ask the user and pause until it is provided; do not treat an unevaluable criterion as passed.

Route confirmed issues to the earliest affected stage:

| Issue | Return to |
| --- | --- |
| Incorrect competencies | Stage 1 |
| Conflicting question requirements or infeasible coverage plan | Stage 2 |
| Incorrect questions, answers, distractors, or question mappings | Stage 3 |
| Incorrect rubrics, scoring, or calibration | Stage 4 |
| Incomplete review | Stage 5 |

When multiple stages are affected, start at the earliest one. Obtain user approval again when competencies, question requirements, or coverage gaps change. Preserve unaffected work where valid, recheck affected handoffs and downstream artifacts, and rerun affected stages and checks before a fresh independent Stage 5 review of the full set. Revalidate or regenerate affected rubrics after changes to their questions or competencies. Do not reuse a stale gate decision.

Keep an issue log in the conversation with stable reviewer issue IDs, affected artifacts, evidence, and statuses: **OPEN**, **RESOLVED**, or **REOPENED**. Retain IDs across reviews, assign new IDs to new issues, mark an issue resolved only after reviewer verification, and reopen it if it recurs.

## Termination

Allow at most three revision cycles after the initial review. A cycle starts with work or evidence collection needed to address the review and ends with a new Stage 5 review; count a follow-up review even when the only issue is an incomplete review. Track cycle counts and the issue log during the run, including a stable ID for any blocking gate criterion without a reviewer issue. Material progress means reviewer-verified resolution or evidence-backed reduction in severity of a blocking issue, satisfaction of a previously unmet gate criterion, or obtaining missing evidence that enables a blocked check; cosmetic changes alone do not count. Compare each completed cycle with the preceding review. Stop early if a blocking issue remains unresolved and two consecutive cycles show no material progress on blocking issues. If the gate is not passed at the limit or an early stop occurs, report the latest materials, unchecked criteria, unresolved issues, and blockers without claiming success.

Report pipeline and gate states separately:

- Pipeline **COMPLETED**: all required work is done and the gate passed.
- Pipeline **FAILED**: the gate did not pass within the cycle limit, or the run stopped early without material progress.
- Pipeline **BLOCKED**: a required input, capability, approval, or evidence is unavailable; report what is needed.
- Pipeline **INTERRUPTED**: the run was stopped before completion for another reason.
- Gate **PASS**, **FAIL**, or **UNEVALUABLE**: the latest independent review result for the current materials; **NOT_RUN** if they have no current independent review, including after changes invalidate an earlier review.

## Final Report

Provide the pipeline and gate states, approved competencies, questions grouped by type with IDs and mappings, applicable answer keys and rationales, essay rubrics, assumptions, approved coverage gaps, unchecked criteria, unresolved issues, and blockers as applicable. When separate materials are needed, provide a **Student version** containing only questions and instructions, and an **Instructor version** containing the questions, keys, rationales, rubrics, competency and source mappings, and review results. Do not reveal answers in the student version.
