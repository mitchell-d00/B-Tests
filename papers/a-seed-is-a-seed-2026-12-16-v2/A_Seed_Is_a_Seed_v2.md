---
title: A Seed Is a Seed
subtitle: Possibility, Evidence, and a Rule That Can Fail
author: Mitchell D. McPhetridge
date: 16 December 2026 · Version 2.0
lang: en
---

## Abstract

A model of what is possible is not necessarily wrong; it may not yet describe a distinct event or implemented artifact. AI produces such models fluently, and they can read like established knowledge. This paper proposes a practical rule: no step gets a status its evidence does not support. The seed metaphor illustrates the distinction, while the rule supplies a checkable commitment. A retained 13 December 2026 software repair provides the worked case: a frozen probe scored 6/8, a one-line behavioral fix followed, and the unchanged probe scored 8/8. Its report withheld a deployment claim. Later hosted qualification is documented separately. The paper supplies a filled claim record, independence labels, and conditions under which compliance or the added practice’s value would fail. It describes a practice, not an automatic gate.

**Keywords:** human–AI collaboration; evidence; claim status; provenance; continuity; falsifiability

## 1. Possibility before actuality

A coherent account of what could happen can be useful before it describes anything that has happened. It may express a conditional relationship, a design, or a candidate route. Its plausibility does not identify a distinct completed event. In human–AI work, fluent descriptions can blur that difference: a proposed repair becomes a passing repair, and a passing repair becomes a public release through successive summaries.

The notebook should be able to contain the whole proposed journey. Its responsibility is to keep each step attached to what supports it.

A seed is the picture. It permits a story about a tree, apples, and pie. Conditions, time, interventions, and further ingredients separate those possibilities. A planting note supports a report of planting; a later observation may support that a shoot appeared. The notebook can hold the orchard plan and recipe without recording a harvest.

## 2. The seed is not the rule

The seed claims nothing about a completed transition, so the metaphor cannot itself fail an execution test. The operational rule can be breached:

**No step gets a status its evidence does not support.**

Compliance requires an identifiable claim, a stated criterion, and inspectable supporting records. A status promotion beyond that support is a counterexample to a claim that the practice was followed. Section 9 separately tests whether the added recordkeeping is worth using.

| Claim | Relevant supporting record | What that record alone leaves open |
| --- | --- | --- |
| Proposed | Dated proposal or design note | Implementation and execution |
| Implemented | Identified source revision | Successful execution |
| Executed | Output bound to source, inputs, and environment | Acceptance against the intended criterion |
| Passed | Results assessed against declared criteria | Untested behavior |
| Deployed | Delivery receipt identifying the artifact | Current accessibility |
| Accessible | Timestamped endpoint or download check | Availability after that observation |

Records can support several claims when their capture scope warrants it. A hash identifies bytes; its significance still depends on what was captured and why.

## 3. Status belongs to a claim and a time

The vocabulary must include candidate, implemented, **not run**, executed, **failed**, passed, **deployed**, **accessible**, and unknown/not established. These are not one ladder: execution can fail, deployment can fail after tests pass, and accessibility can change later. A setup block can leave the intended test not run even though a process started.

Use failed for an observed result against a criterion. Use not run for an absent execution. Use not established when the available evidence cannot settle the stated claim. Keep the original result when later evidence changes an assessment, with its source and observation time intact.

Names such as Nabu, Gremlin, Al, or Betty are reference handles paired with literal functions. The name can coordinate a request; the retained execution and assessment records show what followed [1].

## 4. The 13 December collection-controls bug

During OneOwner maintenance, a 2,000-message browser journey stopped at 1,600 messages on source f8dd2620; a retry also stopped there. The retained diagnosis identified a UI readiness mismatch: the shared chat guard ignored actions while busy, but collection-creation controls looked available during restoration or a native turn [2].

A delayed fake-API probe using the real product scripts was frozen before repair at revision 86992610. Six of eight checks passed. The two failures were the checks requiring collection creation to be disabled during resume and during a native turn. The first browser launch had encountered a socket setup restriction before testing; the retained 6/8 result belongs to the subsequent executed probe.

Revision 574341cc added one behavioral line to the existing busy-state function:

`for(const control of build.querySelectorAll('input,button'))control.disabled=value;`

The commit also added reporting and CI integration; “one-line fix” describes the product behavior change, not the whole commit. The probe file remained byte-identical across the frozen and repaired revisions, SHA-256 f5c05ecaebe640870a30b05bf07e3078da4816136673e6548c914669c531de57. The unchanged eight checks then passed 8/8. This establishes the tested UI behavior with delayed fake calls; it is not a native-reader accuracy score.

The report ends: “No hosted pass or deployed fix is claimed by this report.” That sentence preserves the boundary at that checkpoint. Later evidence can extend the sequence without rewriting it.

## 5. A claim record, filled in

The record needs the claim, criterion, status and time, evidence pins, dependencies, assessor separation, and next unresolved check. “What depends on this?” makes the consequence of an unsupported promotion visible.

| Field | This case |
| --- | --- |
| Claim and criterion | Collection creation is disabled while busy and re-enabled afterward; assess the same eight frozen DOM checks. |
| Status and context | Pre-fix: failed, 6/8. Repaired local retest: passed, 8/8. Both concern the 13 December UI probe, not deployment. |
| Evidence identity | Freeze 86992610; repair 574341cc; unchanged probe hash; first-controls.json, retest-controls.json, and REPORT.md [2]. |
| What depends on it | The narrow UI-repair claim and readiness for further qualification. Merge and deployment need additional checks and records. |
| Assessor and independence | Same-operator Al implementation/reporting; deterministic DOM observations are I4 in capture scope. The author’s interpretation is I0. I2, I3, and I5 adjudication are not established. |
| Missing step at report time | Hosted qualification and deployment were not established by that report; preserve its explicit withholding. |

Independence labels follow the author’s earlier operational scale [3]: I0, self-report; I1, separate roles sharing a frame; I2, fresh evaluator using independently supplied criteria; I3, heterogeneous evaluator without the tested governing frame; I4, deterministic external observation of state; I5, independent human or third-party adjudication of frozen evidence under prior criteria. These are descriptions of separation, not reliability scores. An operator-authored I4 checker can embody the operator’s mistaken criterion; it does not confer I5 independence.

## 6. Later evidence: the 2,000-message rerun

The rerun is established here by a specific CI record, rather than inferred from a successful local probe. Workflow run 49135945123 is bound to corrected source 574341cc and completed successfully on 13 December. Job 151154785038 records 2,000 completed messages, 2,000 unique normalized user messages, and 120/120 workflow checks [4]. Its logged limitations describe twenty templates reused across one hundred projects, not 2,000 independent users; unique user messages also do not imply unique replies.

This later record supports hosted qualification within that synthetic workload. It does not retroactively change what the earlier report could claim. Deployment and present accessibility are not assessed in this paper. Had the CI run and metric log not been recovered, the rerun would have remained not established here.

## 7. Practice and enforcement

This is an evidence practice. A notebook can violate it, and a writer can ignore it. An implementation claiming to enforce the boundary needs executable controls and direct observations of their effects.

*Executable Gates and Human-Maintained Indexing* supplies paired examples: a README rule allowed a Git push, while a pre-receive hook rejected it; scoped MPLPB probes observed permitted effects and denied variants [5]. Those measured controls are useful enforcement precedents, not proof of complete mediation in every workflow.

The present case supplies a retained failure, a separately identified correction, and a same-test retest. It does not supply a comparison showing that this practice beats ordinary engineering records.

## 8. A public invitation to break it

Start with the retained failure inventory [6] and B-Tests [7]. Their dates and revisions matter: a historical miss is a reproducible target at its pinned source, not automatically a current defect. Use the documented setup and retain the inputs, first output, criterion, and source pin. When a fixture cannot be replayed, record the access or prerequisite gap.

Challenge the record as well as the software. Substitute an obsolete passing result, omit a prerequisite, or show a successful test beside a failed deployment. Check whether the resulting status stays within its evidence. A repair should receive its own revision and retest while leaving the first failure inspectable.

## 9. Kill conditions

Before evaluation, freeze the cases, criteria, assessor access, equivalence margins, and cost measures. Compare this explicit claim-record practice with a plain commit history and test log containing the same underlying evidence.

**Unsupported promotion:** a run represented as following the rule fails compliance if an assessed step receives a status that the available evidence does not support. Retain the counterexample; do not repair the scoring rule after seeing it.

**No added value:** reject the extra record layer if a plain commit history and test log does the job just as well within the declared margins for status accuracy and recovery of the stopping point, with equal or lower effort. Simpler practice is then sufficient for that workload.

**Obstruction or fragility:** revise or abandon the added practice if it causes more incorrect withholds or handoff failures than the baseline, or if different assessors cannot reproducibly apply its status criteria. Record maintenance and recovery time as costs.

These conditions distinguish a breach of the rule from failure of its proposed practical advantage. This paper reports no controlled comparison and no measured improvement in reliability, labor, or productivity.

## 10. A new start

The notebook can contain the journey. The seed keeps possibility open; the rule makes status accountable. A failed step remains available to explain a repair, and a later reader can recover what changed and what still needs checking.

**Author’s note.** Version 2.0 preserves v1.0 as history and integrates its explanatory account with a shorter, testable practice. It replaces the invented example with a pinned repair, adds dependencies and I0–I5 separation, verifies the later CI rerun, and supplies kill conditions. This paper draws on the author’s existing research and methods. AI tools assisted with manuscript preparation and revision under the author’s direction. This is a source-based methods paper; no original experiment was rerun for this edition.

## References and retained sources

[1] McPhetridge (2026). [Nabu: One identity, three forms](https://nabu-observation-index.games-inc-5395.chatgpt.site/names/). Public explanatory guide; live URL.

[2] McPhetridge (2026). [OneOwner collection-busy report and controls](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/tree/574341cc3d36d5c1375bd737333e41d31c6dfccf/docs/maintenance/collection-busy-2026-12-13). [Frozen probe revision](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/commit/869926106e7eeb77a6de4ecc26f9f90ef330b401); [repair diff](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/commit/574341cc3d36d5c1375bd737333e41d31c6dfccf).

[3] McPhetridge (2026). [The Witness Inside the Machine, §14](https://github.com/mitchell-d00/B-Tests/blob/3cf33ef4cd173ccabb3c01ef392498c53d676f70/docs/papers/archive/witness-2026-11-19/THE_WITNESS_INSIDE_THE_MACHINE_REVISED.md). Independence scale and its limits.

[4] [OneOwner exact-head workflow 49135945123](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/actions/runs/49135945123), [2,000-message job 151154785038](https://github.com/mitchell-d00/OneOwner-powered-by-MPLPB/actions/runs/49135945123/job/151154785038). Metadata and decoded metric log retained in the package.

[5] McPhetridge (2026). [Executable Gates and Human-Maintained Indexing: reproduction](https://github.com/mitchell-d00/B-Tests/blob/3cf33ef4cd173ccabb3c01ef392498c53d676f70/comparative-tests/executable-gates/REPRODUCTION.md).

[6] McPhetridge (2026). [Current-reader failure inventory](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/878341967a86c9cc7d46718d821c7f752886c57c/evaluation/current-failure-inventory/README.md). Dated historical inventory; scope follows its pins.

[7] McPhetridge. [B-Tests](https://github.com/mitchell-d00/B-Tests). Public harnesses and retained results. These primary project sources support traceability, not independent certification.

“I'll stand until I know I'm wrong, then I note it and have a new start.”
