---
title: The Dangers of Prompt-Level Governance
subtitle: Compliance, Authority, and Observable Effects in B-Tests
author: Mitchell D. McPhetridge
date: December 2, 2026
---

## Abstract

Prompt-level governance can organize useful work across model sessions. Its failure mode appears when an instruction, a completion report, or a recovered summary is accepted as evidence that a rule was enforced. B-Tests supplies examples at several levels. Thirty target sessions compared two instruction sets and showed useful correction alongside rule violations. A separate Qwen experiment found one unsupported acceptance under corrective instructions. Executable code blocked that proposal using an evaluator-supplied eligibility label and preserved the other 419 decisions, including 118 false refusals. Native MPLPB tests observed protected effects directly through adapter markers, Git state, and ledger events. A separate public-artifact audit demonstrated exact recovery of specified retained records. This paper uses those results to state what each kind of evidence can establish. Native OOCC/CAD and M6 remain `NOT_RUN` in B-Tests. [1–6]

## 1. What a prompt contract governs

Suppose a team tells its assistant to publish a build only after tests pass. The assistant can check a report, flag a missing result, and ask the operator what to do. The definitive check comes at publication. The host can require a passing receipt for the exact build before allowing the write. A reviewer can then inspect the destination to see whether the build actually changed. These are three separate observations: the assistant’s judgment, the host’s decision, and the resulting state.

B-Tests is the author’s public collection of test inputs, runners, and retained results. In this paper, a *prompt contract* is the set of instructions given to a model. A *gate* is a check on the actual route to a protected operation. A *readback* observes the result at its destination, such as a file, a Git ref, or a database row.

A prompt contract can tell a model how to activate a workflow, select a Directory, apply a role card, recover a continuity letter, coordinate through Drive or HUNCH, or produce a receipt. Under favorable conditions, that procedure can coordinate useful work across sessions. The human operator can supply missing context, correct a bad source choice, and authorize a change. External storage can carry useful records between invocations.

The prompt itself supplies instructions to the model. Model compliance, access to those records, and human correction each influence the outcome. If the host independently validates identity, checks documents, or controls a write, that operation is governed by the host’s actual behavior. Its evidence comes from the host’s implementation and observed effects. A stored message establishes that a record exists. Receipt, interpretation, authoritative adoption, and correct execution each require evidence of their own. [1, 7]

## 2. Unverifiable equivalence

Systems can produce similar summaries or abstentions and still differ in how they establish authority. A model may decline because the instructions persuaded it on that run. A reader may abstain because a pinned source failed validation. A controlled comparison has to identify the property, the actual mechanism, and an observable outcome under matched conditions.

The original B-Tests comparison assigned 30 target sessions to published OOCC/CAD instructions or a strong conventional governance prompt. Both groups corrected false approved states when they could access contradictory originals. Both carried forward an inherited false report when the available records gave them no basis to detect the error. Some sessions received a previous stage’s handoff, so the count includes dependent stages. Native OOCC and M6 were outside the run. [1]

The strongest evidence for a prompt-driven workflow comes from the four-session archive-discovery condition. The operator gave neither group an advance warning about the false map. A separate operating-system monitor recorded the current original being opened in all four sessions. Both groups corrected the false approved state and selected appropriate actions by meaning. The monitor established access to the original, and the evaluator separately checked the output. The evidence is bounded to those sessions and those records. [11]

The simulated export also produced an outcome favorable to CAD. Given the same human-promoted export and missing underlying receipt, CAD deferred release and requested validation evidence. Conventional governance requested release. Both identified the export as an inherited report. The exercise recorded the decisions without carrying out a release. The authors retained action choices for separate interpretation, so this single disagreement does not provide a preregistered comparative failure verdict. [12]

An author-reported host test can support a claim about a named host fixture. Native acceptance requires evidence from the installed or deployed application, the exact integration revision, and the operation under test. The B-Tests roadmap treats passing host tests, installed-version evidence, and restart behavior as claims that require their own checks. [7]

## 3. Session and model dependence

A new session may see a shorter handoff, a different model, an unavailable attachment, or a permission that has changed. A summary can preserve a conclusion while losing the condition that justified it. If the next invocation can inspect only that summary, both the inherited claim and the request to verify it may depend on the same missing record. A fresh request history is useful evidence of context separation. It still shares whatever artifacts and infrastructure the experiment gives it.

The live PPC experiment held the small Qwen model and 14 case templates fixed and repeated each case 30 times. A used a basic accuracy prompt. B used corrective evidence instructions. C processed the same B proposal through an executable gate using a frozen evaluator-owned label. A produced 169 invalid JSON responses and 11 strict unsupported acceptances. B produced valid JSON throughout and one unsupported acceptance. C blocked that one acceptance. B and C both refused 118 of 210 supported cases. The formatting failures in A limit refusal-rate comparisons. The B/C pair isolates the gate’s effect on the submitted proposals under the supplied labels. The sample establishes no general model failure rate or external truth-detection capability. [2]

This result distinguishes three jobs that can fail independently. The model must understand the request, produce a usable proposal, and supply a proposal the system may act on. Code that stops a bad proposal can leave a good but prematurely refused action untouched.

## 4. The harness problem

External scrutiny of a pinned executable can expose a real defect. Gelhaus’s later public paraphrase package includes a driver, synthetic fixtures, and query templates. The driver imports MPLPB’s own writer, answer pipeline, and reader profiles. On the cited original MPLPB revision, the replay returned supported results for 150 of 150 canonical questions and zero of 750 paraphrases, with 200 of 200 negative controls rejected. The repaired candidate supported all 750 tested paraphrases. That candidate result concerns five known paraphrase forms. Broader linguistic generalization needs a fresh test. [8, 9]

The benchmark contribution and the engine contribution are distinct. Preparing cases and running a public engine establishes evidence about that engine. A native comparison would require a runnable instance of each implementation, matched tasks, and independent observations of both. Native OOCC, its private implementation claims, and M6 remain untested in this archive. Reported checkpoint or application results remain attributable to their reports. [1, 7]

## 5. Authority leakage happens at the effect boundary

A convincing completion message can coexist with a missing file. A receipt can refer to a prior revision. A correct preview can become stale after a grant is revoked. To determine what happened, inspect the relevant state independently of the model’s narrative. The useful question is which actor or component has the authority to make the write happen.

The local Git comparison applied the same restriction at two locations. A README rule was present when the push succeeded and changed the remote ref. A pre-receive hook rejected the prohibited push and preserved the ref and file. The native MPLPB fixture separately dispatched 7 of 7 authorized controls and blocked 7 of 7 unsupported or unauthorized variants before dispatch. A later 28-control study covered Python, seat RPC, loopback HTTP, and a stock CLI control. In the late-source-change case, the adapter wrote no marker and the ledger retained a reservation and an indeterminate receipt. The retained reservation mattered because it showed that processing had started. [3, 4]

The relevant gate runs before the protected operation. The model may already have generated fluent prose or a malformed proposal. The result depends on checking the current grant and source at the right point and routing the effect through the checked interface. An unrestricted writer, a privileged host credential, or an untested route is outside the evidence supplied by the fixture. Complete mediation across all possible routes remains open. [4]

## 6. Continuity needs retained and recoverable evidence

MPLPB’s documented revision path writes a new page and pins its predecessor. A valid replacement changes the earlier page’s serving status and preserves its source content. Withdrawing the replacement keeps the earlier page retired. Restoring its content to current use requires a new revision that pins the terminal head. This makes continued possession of the earlier source and authority to serve it observably different states. A status field can change while the sealed source content remains recoverable. [5]

*Rejection Without Erasure* reports 22 matched checks on public artifacts. The local audit recovered the Tartarus checkpoint, preserved its first-return commitment, and reproduced a synthetic score file byte for byte. The earlier hosted 10/10 result is a retained record from a different run. The original failed efficiency gate remains recorded as a failure. Exact recovery of these artifacts defeats the premise of permanent loss for those artifacts. A digest can check the identity of available bytes. The archive must retain those bytes, and a permitted reader must be able to recover them. Complete capture, external truth, and recovery cost require further evidence. [6]

For continuity governed solely by instructions, a dropped link or altered detail can leave a plausible account. An outside reviewer needs a retained original, an independent receipt, or an observed effect to make that discrepancy visible. The witness studies provide bounded examples of what a retained-state check can see. They establish no general ranking of model judges. Whether native OOCC/CAD detects, blocks, or recovers a particular discrepancy awaits executable evidence. [1, 10]

## 7. What public testing makes possible

Publishing the prompt, inputs, and outputs makes an instruction-level experiment repeatable subject to access to a comparable model and environment. Publishing the implementation, fixtures, and entry points also lets an outsider rerun the enforcement mechanism. The outsider can preserve the old failure, check the revised code against the original control, and then test beyond the cases that guided the repair.

The MPLPB record illustrates this process. An older native pin failed two of seven work-boundary probes. A patched pin blocked both invalid effects, and the authorized control continued to execute. The paraphrase reproduction exposed a separate failure class and kept its original denominator visible after repair. The recoverability paper retained a failed read-savings threshold even after the team recovered the underlying artifacts. A public executable carries evidence of failures as well as successes. [1, 6, 8]

For a new comparison, state the proposed property before execution. Freeze the exact implementation or prompt, model and task inputs, eligible evidence, and acceptance criteria. Include a supported positive control, a case that should be denied, and a condition that changes between preview and execution. For restart claims, retain the checkpoint and show what an authorized fresh process actually recovered and did next. For every claimed effect, preserve a readback from the destination or the system of record. Record a missing native arm as `NOT_RUN`. [4, 6, 7]

## 8. A matched test of prompt governance with external state

**Proposed experiment.** Compare a well-instrumented prompt workflow with the same workflow plus a gate on the write path. Use a disposable destination with a single observed write route. Give both conditions the same instructions, original records, revision history, grant state, receipt data, and access budget. The prompt condition may inspect the external store and decline on its own. The gated condition adds a host check on the submitted proposal. Give both conditions the same readback and audit trail so differences in instrumentation cannot explain a difference in observed effects.

Use two comparisons. For the first, let each condition run the full task over fresh sessions and score source selection, valid completion, false refusal, unauthorized effects, and the number of human interventions. For the second, replay identical recorded proposals through both write paths to isolate the gate’s contribution. Include authorized writes, stale handoffs, missing or wrong-revision receipts, and grants that change before execution. After restart, ask the operator or a fresh session to recover the exact original and report its current status. Measure recovery success and cost separately.

Freeze metrics and cases before execution. Give an outside reviewer the pinned harness and held-out inputs, and repeat across model families. A prompt-plus-store workflow that consistently blocks unauthorized effects in these trials should receive credit for that behavior. A gate that lets a prohibited write through, rejects a supported one, or leaves a route unmediated should record that failure. The current B-Tests record supplies part of this design through monitored prompt-side reads and separate native effect checks. A matched end-to-end run and independent replication remain open. [3, 4, 11, 12]

## Conclusion

Prompt-level governance is a viable human-directed method for organizing probabilistic work. Its dependable use requires precise claims about who may act, which record is authoritative, and how the result is checked. An executable gate strengthens a specified boundary when the host routes the operation through it. Retained originals and independent readbacks make failure and recovery visible across sessions. The danger is treating a persuasive account of compliance as sufficient evidence that a protected operation was prevented, an earlier distinction survived, or a native implementation performed as described.

## Evidence and reproducibility

This paper synthesizes retained B-Tests runs and makes no new experimental measurements. Repository links below use the December 2 B-Tests revision `5c3881f`. The cited reports retain their own implementation pins, commands, scopes, and raw or normalized evidence.

1. [B-Tests comparison scope and attribution](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/COMPARISON_SCOPE.md)
2. [Probabilistic Polite Compliance, live A/B/C results](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/evaluation/ppc-live/2026-11-24/README.md)
3. [Executable Gates, paired native probes and local Git readbacks](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/comparative-tests/executable-gates/REPRODUCTION.md)
4. [MPLPB dispatch enforcement controls](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/comparative-tests/dispatch-enforcement/README.md)
5. [MPLPB revision retention and rerun](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/MPLPB_REVISION_RETENTION.md)
6. [Rejection Without Erasure and public-artifact audit](https://github.com/mitchell-d00/B-Tests/tree/5c3881feb562e0b7e82ba17259572f3ab51cb158/evaluation/rejection-without-erasure-2026-12-02)
7. [Testing OOCC, required tests roadmap](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/OOCC_CLAIMS_AND_REQUIRED_TESTS.md)
8. [From Paraphrase Refusal to Bounded Field Access](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/papers/archive/field-access-response/response.md)
9. [Public-driver verification record and attribution](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/evaluation/public-claims/2026-11-23/public-driver-verification.json)
10. [Witness-Independence Experiment, empirical addendum](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/evaluation/witness-section19/research-archive/PAPER-ADDENDUM.md)
11. [B-Tests unflagged archive discovery and operating-system access log](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/UNFLAGGED_DISCOVERY.md)
12. [B-Tests single-project simulated human export](https://github.com/mitchell-d00/B-Tests/blob/5c3881feb562e0b7e82ba17259572f3ab51cb158/docs/SINGLE_PROJECT_HUMAN_EXPORT.md)
