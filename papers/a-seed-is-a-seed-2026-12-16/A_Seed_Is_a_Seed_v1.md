---
title: A Seed Is a Seed
subtitle: Possibility, Evidence, and Continuity in Human–AI Work
author: Mitchell D. McPhetridge
date: 16 December 2026 · Version 1.0
lang: en
---

## Abstract

Human–AI collaboration makes it easy to describe a complete journey before any of its steps have occurred. A proposal can become a completion claim through fluent narration, and a successful local check can acquire the language of general reliability or public release. This paper states an evidence discipline for preventing those substitutions. A notebook may contain an entire proposed path while attaching each step’s status only to the evidence available for that step. The seed metaphor separates possibility from demonstrated transition: a planting note supports a report of planting; an observation of a shoot supports that observation; neither establishes a harvest or a pie. The same distinction applies to software proposals, source revisions, executions, validation, deployment, and current availability. The paper explains how names, retained failures, provenance, and handoffs can preserve these boundaries. It offers a practical record structure and an illustrative software sequence, while distinguishing the proposed discipline from automatic implementation or measured effectiveness. No new experiment or comparative performance result is reported.

**Keywords:** human–AI collaboration; evidence; provenance; software verification; continuity; uncertainty; research notebooks; reproducibility

## 1. The notebook can contain the journey

A seed can begin a story about a tree, an apple, or a pie. Those are possible developments. They are not achievements already established by possessing the seed. Conditions, interventions, time, and additional ingredients matter. Some seeds never germinate. A pie also requires work that growing a tree does not perform.

This is a useful boundary for work conducted with AI assistants. An assistant can propose a system, describe its architecture, sketch its tests, and narrate its eventual release in a single response. The resulting account may be coherent and technically plausible. The system may nevertheless exist only as a proposal.

Planning requires that freedom to imagine. A notebook should be able to hold an ambitious destination and several possible routes to it. The evidence discipline concerns the status of those routes. The notebook must keep a proposed transition distinguishable from an observed event and a supported result.

The governing rule is:

**The notebook can hold the whole journey while claiming only the steps supported by evidence.**

This rule allows expansion without allowing imagined completion to substitute for an accomplished step. It applies equally to a human report, an AI response, a test harness, a research log, or a release note.

## 2. Three questions before changing a status

The central distinction can be made operational by asking three questions. What exactly is being claimed? What record supports it? What does that record leave unestablished?

A planting note supports the claim that someone reported planting. Depending on its origin and corroboration, it may also contribute evidence that planting occurred. A later observation may support that a shoot appeared. Neither establishes a harvest. Recording an intention to bake does not establish that a pie exists.

The same separation is needed in software. A source revision identifies retained code. An execution log may document a run of that code under specified conditions. A test result may support a stated acceptance judgment. A deployment receipt may establish a publication event. A later availability check may establish that a particular endpoint or artifact was accessible at the time of observation.

| Claim | Relevant supporting record | What that record alone does not establish |
| --- | --- | --- |
| A change was proposed | Dated proposal, issue, or design note | Implementation or execution |
| Code was retained | Identifiable source revision | That the code ran successfully |
| An execution occurred | Run output bound to inputs, source, and environment | Correctness beyond what was observed |
| Acceptance conditions passed | Results assessed against stated criteria | Coverage of untested cases |
| A release or deployment occurred | Release artifact or deployment receipt | Current availability or every possible behavior |
| A public result was accessible | Timestamped check of the relevant endpoint or download | Continued availability after that observation |

The table identifies evidential relationships, not a demand that every project use the same tools. One record may support several claims when its capture scope warrants them. A project may also build, test, and publish through different paths. The requirement is that the relationship be explicit.

## 3. Inspectable proposals remain proposals

Writing an idea down is a real action. Linking it to sources and recording its assumptions can make it a better proposal. Neither act establishes that the proposed implementation exists.

This distinction matters because documentation can otherwise become its own apparent confirmation. An assistant writes that a repair should work. A later summary treats the statement as a completed repair. A successor reads the summary as evidence that the repair passed. The assertion has traveled through several records without acquiring the missing execution evidence.

A practical discipline keeps the proposal’s identity and its intended test together. The record can state what would count as success, which inputs are relevant, and which prerequisites remain absent. The candidate becomes easier to evaluate while retaining its status as a candidate.

Labels should follow the claim being assessed. “Not run” concerns execution. “Unknown” concerns what can presently be established. “Failed” needs a criterion and an observed result. These labels should not be collapsed into one another. A missing test does not establish a failed implementation; an unavailable log does not establish a successful run.

## 4. Names help people move

Compact names can reduce the effort of coordinating complicated work. In the author’s public catalog, names such as Nabu and Gremlin serve as memorable handles. The catalog pairs a name with a plain-English purpose and a technical description, while retaining links to fuller contracts and evidence [1, 2].

These are three descriptions of an entry. The handle helps someone find or refer to it. The simple description explains its use. The technical description summarizes its mechanism or specification. None, by itself, demonstrates that a requested operation occurred.

A documented interface may resolve a handle to an operation. Execution still depends on that interface, its inputs, its prerequisites, and its permissions. A role label similarly identifies a responsibility. Calling a session a reviewer does not establish that it examined the intended revision or applied the required criteria. A retained review can make those facts inspectable.

Changing or ignoring a mnemonic does not change the underlying function, prerequisites, retained evidence, or version pins. This permits familiar shorthand while leaving a literal route for readers who have never learned the names.

## 5. Records have scope and provenance

A retained record is evidence to interpret. Its existence does not settle every question about its contents. A self-report, a runner-generated log, a human observation, and a separate replication have different origins and support different inferences.

Hashes can help establish that bytes match an identified artifact. They do not establish that the artifact’s statements are true, that a test measures the intended property, or that an interpretation is correct. A receipt can document an event within its capture scope. It cannot establish unobserved activity outside that scope.

The record should therefore preserve relevant provenance: who or what produced it, what was observed, which inputs and source revision were involved, and which criterion was applied. When independent assessment matters, its presence or absence should remain visible.

Missing evidence also needs careful treatment. It may justify withholding a readiness judgment under a declared contract. It does not necessarily establish that the underlying event never occurred. The supported statement may be narrower: completion cannot be established from the available record.

Historical evidence and current readiness also answer different questions. A retained passing result can establish what passed then. Changed dependencies, altered inputs, missing artifacts, or a different revision may require a fresh check before that result supports a present decision.

## 6. Failure stays in the sequence

A failed attempt can explain why a repair was needed. Replacing its record with a later successful outcome removes part of that explanation.

The discipline retains the initial attempt and gives the correction its own identity. A later reader can inspect what was attempted, where it stopped, what changed, and what the subsequent check found. A same-input retest can show whether the observed failure was addressed under the repeated conditions. Regression checks can examine whether the repair disturbed other declared behavior.

Those checks retain their own limits. A later pass does not erase the original failure. An original failure does not establish that the repaired version still fails. Neither result establishes every adjacent case.

This approach lets the current description improve with the software. Historical failure remains available as history; a supported repair can be described as a repair. The record need not remain fixed on an obsolete defect to preserve it honestly.

## 7. A small record that can survive a handoff

A successor should be able to recover what is supported without depending on the original operator’s memory. The following structure is a practical proposal for a claim record, rather than a claim that all existing components already implement one universal schema.

| Field | Purpose |
| --- | --- |
| Claim | State the specific event, property, or decision being assessed. |
| Status | Distinguish a candidate, reported event, observed execution, assessed result, or unresolved state. |
| Identity and context | Identify the artifact, source revision, inputs, environment, and relevant date roles. |
| Supporting records | Link retained outputs, observations, receipts, or other evidence. |
| Assessment | State the criterion, judgment, assessor, and assessment scope. |
| Limits and prerequisites | Preserve missing evidence, uncertainty, dependencies, and access constraints. |
| Lineage and next action | Link prior attempts and corrections; identify the next justified check. |

The fields can be maintained in plain text, structured data, or a small database. They do not require a particular model or device. Their value depends on whether a later reader can recover the distinctions they express.

A notebook can record observed events out of chronological discovery order. It can also revise an assessment when new evidence arrives. Earlier entries should remain traceable, with the reason for the revision made visible. A newer interpretation should not silently overwrite the record on which an earlier decision depended.

## 8. Worked example: a repair is not yet a release

Consider an illustrative software task. This sequence is a constructed example, not a newly executed experiment.

A user reports that a reader misses an ordinary phrase. The report is retained with the supplied wording. A maintainer proposes a matching-rule change and identifies a small contrast set. At this stage, the repair is a candidate.

The maintainer commits the change. The revision establishes retained implementation work. The contrast set has not yet been run, so the record cannot claim a passing result. A runner then executes the tests against the identified revision and preserves the output. An assessor checks the output against the stated acceptance conditions.

Suppose the contrast set passes. The supported result is that the identified cases passed under the recorded conditions. The result does not establish unrestricted language coverage. Suppose additional regression checks also pass. Those checks add support within their declared scope.

The change is then merged and deployed. A publication receipt records that event. A subsequent check retrieves the public artifact and compares it with the intended output. That check supports the delivery claim at its observation time.

The original report, candidate repair, source revision, executions, assessment, and publication now form a recoverable sequence. If publication had failed after testing passed, the record could accurately retain both facts. The repaired source could have passed its checks while the public release remained incomplete.

## 9. What would establish that the discipline helps?

The discipline is usable as a rule before its effectiveness has been measured. Its usefulness across operators, tools, and workloads remains an empirical question.

A prospective evaluation could compare handoffs with and without explicit claim-to-evidence records. Tasks could include a passing test on an obsolete revision, a successful build followed by failed deployment, a missing execution receipt, and a proposed repair that was never run. Assessors could then measure mistaken completion claims, correct recovery of the stopping point, time needed to find supporting records, and unnecessary refusal when adequate evidence is present.

Such an evaluation should declare its criteria before scoring, retain the task inputs and first returns, and separate same-operator qualification from independent assessment. Shared sources should be identified when several reviewers consult the same underlying record; agreement among them is not automatically independent replication.

This paper reports no such comparison. It introduces no reliability percentage, productivity multiplier, or claim of universal automatic enforcement. Particular implementations must be inspected and tested against their own contracts.

## 10. The boundary

The notebook can contain the seed, the orchard plan, the imagined harvest, and the recipe. It can preserve ambition without assigning those possibilities the status of completed events.

Each transition needs evidence appropriate to the claim. A note may establish a report. A run may establish an execution. An assessment may establish that defined conditions passed. A publication record may establish a delivery event. Later observations determine what can be said about the present.

The public method requires this boundary. Whether a particular implementation enforces it automatically remains a separate, testable claim.

**Possibility can guide the next action without becoming a claim about what already happened.**

A seed is a seed. The notebook can contain the journey; it keeps each step’s status attached to the evidence available for that step.

## Author’s note and scope

This conceptual paper was developed through Mitchell D. McPhetridge’s author-directed dialogue with an AI assistant in December 2026. The seed metaphor and the rule developed here arose in that dialogue. AI assistance was used to structure and edit this manuscript. The software sequence in Section 8 is illustrative. No new experiment, external certification, or comparative system result is reported.

The cited Nabu pages document the author’s public terminology and stated method. They are primary project sources, not independent validation of the paper’s effectiveness claims. Version 1.0 is a conceptual statement, not a systematic literature review or an assertion that evidence tracking originates with this paper.

## Public source notes

[1] McPhetridge, M. D. (2026). *One identity, three forms: A seed is a seed*. Nabu public guide. https://nabu-observation-index.games-inc-5395.chatgpt.site/names/#possibility-boundary

[2] McPhetridge, M. D. (2026). *Nabu naming model*, schema nabu-name-forms-v1. https://nabu-observation-index.games-inc-5395.chatgpt.site/api/v1/name-forms.json

Source context for these notes: Nabu saved version 71, source revision fc95881f45e559967fd434fd95065cd082d4ff64, published 16 December 2026. These are live URLs and may change. The accompanying paper package includes dated copies of the local publication source’s naming record and generated guide; those copies preserve the explanatory text, not evidence that every project implements it automatically.
