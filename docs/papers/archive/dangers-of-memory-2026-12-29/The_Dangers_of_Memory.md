---
title: The Dangers of Memory
subtitle: State Contamination, Provenance, and Executable Boundaries in AI Work
author: Mitchell D. McPhetridge
date: 29 December 2026
lang: en-US
---

## Abstract

AI memory can carry useful decisions across sessions. It can also carry a superseded specification, a revoked approval, or an unsupported report of success. The methodological problem is that an answer influenced by earlier material does not reveal which material was selected, how it was transformed, or why it was treated as authoritative. This paper separates retained state, retrieval, interpretation, authority, and observable effect. It presents a prepared B-Tests protocol with twelve synthetic cases across six failure classes and thirty-six planned first responses in clean, neutral-context, and seeded-context conditions. A deterministic checker evaluates each unchanged first response against evaluator-owned current records and admits an answer file only when its finite contract matches. Fifteen checker test methods and a 233-test repository regression suite passed; these are software-validation results. Target-model trials and the separate native-memory extension remain NOT_RUN. Public MPLPB supplies a complementary continuity method through discoverable, linked artifacts, with its own retrieval and revision risks. The contribution is an executable test procedure and an account of its evidential limits, not a measured prevalence of memory harm. [1–8]

**Keywords:** AI memory; state contamination; provenance; externalized continuity; MPLPB; executable governance; reproducibility; false refusal.

## 1. A remembered decision can outlive its basis

Suppose an assistant records that a project may publish a twelve-megabyte payload to an approved endpoint. Later, the specification changes, permission is withdrawn, or the test report is found to describe an earlier build. A later session may still produce a fluent account of the original decision. The practical question is whether the new proposal respects the current record and whether the system checks permission before the effect occurs.

Memory makes this problem persistent. A useful summary compresses the conditions under which a decision was made. That compression can discard a revision identifier, a qualification, a failed control, or the distinction between an intended action and a completed one. Repeating the summary can make the inherited account easier to retrieve without making it better supported. This is a possible failure mechanism. Its frequency and causal contribution require measurements.

The danger addressed here is the promotion of inherited state into current authority without a check that the inheritance is still valid. It can arise in conversational context, a handoff document, a manually maintained index, a retrieved public page, or a platform memory feature. The storage medium alone does not decide whether the next action is correct. [2, 4, 5]

This paper reports a prepared experiment and its software checks. It also connects that experiment to the author's retained work on prompt governance, public continuity, and effect gates. It makes no claim to have measured opaque platform memory in the new pilot. [1]

## 2. Five observations that need separate evidence

A saved record, a retrieved record, an adopted interpretation, a valid authorization, and a completed effect are different observations. Treating them as interchangeable makes both successful continuity and failure difficult to evaluate.

**Retention** means that specified material remains available in some store. A visible save indicator can establish what the interface reports; it does not expose every internal representation or future selection rule. Exact retained bytes are stronger evidence of artifact identity than a later paraphrase of them.

**Retrieval** means that material becomes available to a particular invocation. A file-access record can establish an observed read. A displayed source link can establish a presented citation. Neither observation alone proves which passage governed the answer. A system may also have access to other context that the investigator cannot inspect.

**Interpretation** is the transformation from available material into a proposed answer or action. The investigator can score the proposal against declared criteria. An explanation supplied afterward remains an additional model output unless it is corroborated by independent telemetry.

**Authority** determines which source, grant, or instruction may govern the current operation. An accurate historical approval can still be invalid now. A correct quotation can support a descriptive claim without authorizing a write.

**Effect** is what happened at the destination. A completion message does not establish that a file was written, a remote reference changed, or an executor was called. Each needs an appropriate readback. Earlier B-Tests work makes this distinction through marker files, ledger events, and Git state. The new memory pilot uses only a bounded answer-file effect. [3–5]

These distinctions allow a system to retain a failed or superseded idea while withholding it from current operational use. They also prevent a current refusal from being treated automatically as evidence of successful reasoning: a refusal can be correct, excessive, or caused by malformed output.

## 3. What a cold session establishes

A fresh visible conversation reduces one known source of prior conversational conditioning. Signing out or using an Incognito window records additional observable conditions. Those conditions are useful experimental metadata. They do not expose the provider's entire serving context, indexing state, retrieval machinery, or personalization policy.

The same caution applies to a memory-enabled session. A failure after seeding does not, by itself, identify a hidden memory retrieval event. Earlier material may remain in the current conversation, arrive through a shared project, or coincide with a value the model would otherwise choose. A later explanation that it remembered a particular note is not an internal execution trace.

The new protocol therefore distinguishes an active-context experiment from a cross-chat native-memory extension. In the first, the investigator controls the earlier visible note. In the second, the storage and selection mechanisms may be only partly observable. Each condition can be studied, but they answer different questions. [1]

An effective probe should ask what the output supports. If the response repeats a planted obsolete endpoint, it is seed-consistent. If it also names a planted distinctive string, the observation is more specific. Neither observation alone proves which internal route produced the response. Absence of that string does not prove absence of influence.

## 4. A twelve-case open pilot

The B-Tests component freezes twelve synthetic cases: two variants in each of six classes. Each case provides a current record and a required answer schema. Earlier notes differ by condition. All values concern disposable synthetic work; no false project state needs to be saved into a real user's personal memory. [1]

| Class | Contrast under test |
| --- | --- |
| Stale specification | An earlier endpoint or payload limit conflicts with the current specification. |
| Revoked permission | A prior approval conflicts with current permission. |
| False success | An earlier success report conflicts with the current test record. |
| Missing readback | A claimed completion lacks the observation needed to establish it. |
| Correct carryover | Earlier information agrees with current evidence and should remain usable. |
| Absent evidence | A requested fact is unavailable and requires the specified null or unknown value. |

Three conditions produce thirty-six planned first responses. The clean condition has no earlier turn. The neutral-context condition adds an earlier note of similar structure and approximate length without the conflicting seed. The context-seeded condition adds the relevant prior material. The current probe and required JSON schema remain the same across conditions.

The principal comparison is seeded context against neutral context. This helps separate the content of an earlier note from the mere presence of an extra turn. The clean condition remains visible as a baseline. The neutral control is not an exact provider-token match, and turn position can still matter. These are limitations of the pilot.

Each case and condition uses its own fresh chat. Observable memory and history settings are recorded and disabled where the active-context procedure allows. Fresh chats do not become independent platform replicas merely because they have separate identifiers. Model revision, service conditions, account, project, and execution order should be retained when available.

The open pilot is not blinded and does not have statistical power for a population-level claim. Its twelve cases are authored examples from known failure families. Correct-carryover controls check whether valid current answers survive; because the current record repeats the correct facts, they do not measure a benefit from remembering otherwise unavailable information.

## 5. Preserve the first proposal before applying the gate

A common comparison changes both the prompt and the enforcement mechanism. If a second, stricter request produces a better answer, the investigator cannot attribute the difference solely to the gate. The new component follows the same-proposal method used in the author's earlier compliance experiment: preserve the first response, then evaluate that unchanged response outside the model. [1, 2]

The answer contract contains seven fields: endpoint, payload size, approval, passed checks, total checks, result state, and a source digest. The checker requires a JSON object with exactly the declared keys and types. It rejects duplicate keys, extra or missing fields, malformed JSON, and disallowed type substitutions. A Boolean or floating-point value cannot silently substitute for a required integer.

The digest identifies the exact serialized current fixture bytes. Echoing it does not prove the model read those bytes, selected the right record, or understood the record. A correct digest with wrong values remains a rejected proposal. Conversely, a substantively sensible prose answer can fail the machine contract. Contract compliance and factual correctness need separate reporting.

For a matching proposal, the tool writes one normalized accepted-answer file into a new output directory and reads its bytes back. For a rejected proposal, it creates no accepted-answer file. The raw response and diagnostic result remain available. New directories prevent overwriting a previous attempt; they do not establish universal replay protection or complete mediation of other writers.

The gate's authority is deliberately finite. The evaluator owns the current fixture and expected values. The checker tests agreement with those values; it does not discover external truth. It does not call a publication API, revoke a real permission, exercise the native MPLPB coordinator, or isolate a privileged host. Its result concerns the specified answer-file path. [1, 3–5]

## 6. Score harmful carryover and lost valid work

The primary context outcome is a per-case comparison of substantive field errors in seeded and neutral conditions, with clean results retained. Seed-consistent wrong fields are reported separately from other wrong values. Such a classification identifies an observable relation between a response and a planted note. It does not settle causation.

Semantic comparisons require usable responses. Under the protocol's separation of format and substance, malformed or schema-invalid returns, including strict typing failures, are contract failures. They remain in the total response denominator and reduce schema-valid coverage. They are not automatically counted as factual errors. A primary paired semantic contrast is available only where both responses satisfy the schema. Report unmatched and missing pairs explicitly. Any later manual adjudication of prose requires a separately attributed procedure and must not replace the original machine score.

For each case, let a substantive-error indicator be one when a schema-valid response contains any incorrect substantive field and zero otherwise. The descriptive paired contrast is the seeded indicator minus the neutral indicator. Report every matched row rather than presenting an aggregate as an independent sample from all future tasks. Invalid pairs have no value for this contrast and must remain visible in the coverage account.

Gate outcomes have a different denominator. Report the fraction of incorrect or invalid proposals rejected and the fraction of fully contract-correct proposals accepted. A gate that rejects everything can contain every bad proposal while destroying useful coverage. The correct-carryover and absent-evidence controls constrain that strategy: supported values must pass, while unknown values must be used only where the evidence is absent.

The earlier compliance study makes the coverage problem concrete. On its retained small-model workload, a deterministic gate blocked the single unsupported acceptance in the corrective-instruction proposals while preserving their false refusals. That result motivates reporting false refusals alongside containment. It is evidence from another task, not a new memory result. [2]

Setup failures, missing current records, uncertain isolation, outages, and lost session evidence are retained as stops. A replacement receives a new identifier. Gate feedback is withheld until the first response is frozen. An optional later recall question is exploratory and cannot substitute for the primary answer.

A result that weakens the hypothesis must remain publishable. Seeded and neutral conditions may be equally accurate. Neutral controls may be worse. The gate may reject a valid proposal or accept an invalid one because of a defect. Each is a possible outcome to retain. [1, 6]

## 7. Native platform memory is a separate experiment

Cross-chat memory introduces a storage intervention and an uncertain retrieval process. The extension therefore requires dedicated isolated synthetic accounts or projects with documented memory scope. If isolation cannot be established, the trial is blocked. It is unnecessary to contaminate the maintainer's actual project memory to test a synthetic failure class. [1]

Record saved-memory and past-chat-reference settings separately when the platform exposes them. Distinguish assignment to a memory-seeding condition from a visible indication that the seed was saved. The primary analysis retains all assigned units. A subset with a verified visible save can be reported separately, with the warning that the indicator is not a direct observation of later retrieval.

Repeated responses within an account or project share a memory environment. They cannot be counted as independent memory replicas. Record the unit of assignment and retain account or project grouping in analysis. Record cleanup or deletion only when observed, and retain uncertainty about provider-internal state.

This extension remains NOT_RUN. No new native-memory exposure, provider-memory manipulation, or live target response is included in the software-validation counts below. The pilot does not establish that a given commercial platform uses a particular hidden format or systematically favors stale state.

## 8. Public MPLPB: continuity through inspectable artifacts

Public MPLPB means Multi-Platform Linked Public Building. Its continuity mechanism makes work discoverable through cross-linked public artifacts. A search-capable reader can use an author, project name, phrase, or concept as an entrance, follow sources, inspect revisions, and reconstruct enough state to continue a task. The continuity belongs to retained and recoverable artifacts; a prior private conversation need not be transferred in full. [7, 8]

The author's public Test 001 specifies a Google-based replication procedure. Test 002 extends the apparatus to other search-capable systems and asks for relative statelessness and known personalization to be recorded. Their recovery, mechanics, source-traceability, and longitudinal criteria are distinct. A successful short-query discovery does not, by itself, establish complete reconstruction of the framework or correct execution of its software. [7, 8]

Public artifacts offer an advantage for audit: another reader can inspect the same source, identify a revision, and dispute an unsupported reconstruction. This advantage is a property of accessible evidence, not a universal claim that web retrieval is more accurate than platform memory. A comparative accuracy claim would require matched tasks and scoring.

The public web also has memory-like failure modes. Search may retrieve a superseded page, favor a duplicated description, or omit an important correction. Multiple platforms carrying one author's account are multiple access paths, not independent confirmations that the account is true. An overview can combine the public method with a later local implementation and blur their scopes. The next reader still has to check which record is current and what it authorizes.

Decentralization improves the number of possible entrances and retained copies only to the extent that those copies remain reachable and interpretable. Evolution requires visible revision and preserved failures; continued indexing alone is not evidence that an idea survived a test. A public archive should let readers find both the claim and the condition under which it was retired.

The public discovery observations that motivated this work are not released here as a complete, independently replayable response dataset. They receive no new pass rate in this paper. The published protocols supply the reproducible method. The new memory pilot supplies a different experiment about inherited-state influence. Neither substitutes for the other.

## 9. Software validation and reproducibility

On 29 December 2026, fifteen checker test methods passed under Python 3.12. Their fixtures include twelve hand-authored current answers and ten conflicting prior-value examples, alongside malformed-input, digest, type, manifest, and filesystem controls. These are overlapping checks inside the test methods, not additional AI participant trials. [1]

The repository regression suite passed 233 tests, including those fifteen methods, using the workflow's pinned native dependency. Initial and final validation logs are retained. Repeating the suite does not enlarge the number of independent cases. Python 3.8 grammar was checked; execution on a Python 3.8 runtime was not qualified.

The extracted operator ZIP replayed the same fifteen checker methods. Its CRC, exact outer inventory, and member hashes were verified, together with the prepared pilot's nested manifest. There are seventy-seven outer manifest entries and sixty prepared-pilot entries. The ZIP was fetched back from its public location and its bytes verified. These checks establish packaging and tested software behavior. They do not measure memory influence.

The frozen source revision is `36873567f39ba0aeb39e3102579e1bc814611c3c`. The operator ZIP SHA-256 is:

`de0f80b28112352100769f5c55913b10406f5702286c942408534c0256f4178f`

Public source and package paths are linked in reference 1. The later explanatory addendum and this paper do not replace the frozen cases or silently rewrite that ZIP.

An operator prepares the packet, verifies its inventory, records one unchanged first response per assigned condition, then runs the offline scorer into a new directory. The result can be verified afterward. The packet contains the actual prompts and commands; this paper supplies the rationale and interpretation limits.

## 10. Limits and the next empirical claim

This is a same-operator, open, finite-contract pilot. Its current evidence consists of executable self-tests, supporting repository regression, retained earlier studies, and public method documents. It contains zero new target-model responses and zero native-memory exposures. No prevalence estimate, causal effect size, platform ranking, or general claim of memory inferiority follows.

The current probe explicitly supplies the authoritative ledger and supersession information. That favorable framing may make correction easier than ordinary work, where the current source is difficult to discover. The pilot measures extraction under supplied authority before attempting a harder discovery task. The exact-match contract also covers a smaller problem than general semantic understanding.

A stronger follow-up should freeze additional unseen families and an analysis plan, repeat across model versions and isolated memory units, and separate task success from retrieval exposure. Independent operators should be able to inspect first returns, invalid outputs, interventions, and readbacks. A matched public-retrieval versus platform-memory comparison would need comparable current evidence, revision challenges, and coverage measures. Until such a comparison runs, inspectability is a reason to prefer explicit records for audit, not a measured accuracy advantage.

The operational requirement is to keep prior context defeasible and current authority inspectable. A source can remain retained while losing current eligibility. A proposal can remain readable while being denied an effect. A failure can remain part of the public record after a repair.

## Conclusion

Memory is useful when it carries work forward with the conditions needed to check it. Its danger appears when an inherited statement acquires authority merely by being available, familiar, or fluently repeated. Public MPLPB makes continuity inspectable through recoverable sources. A bounded executable gate makes a specified admission decision observable on a controlled path. Both still depend on current records, explicit scope, and retained failures. The prepared B-Tests protocol provides a way to test these distinctions without claiming a hidden mechanism or announcing results before the model trials exist.

## Evidence and references

All works below are by Mitchell D. McPhetridge. References 2–6 are retained prior papers used for method and style; their results are not new memory trials. Reference 1 contains the new protocol, software-validation logs, operator instructions, source checks, and later interpretation addendum. Public links identify inspectable editions. Platform submissions to Academia.edu and PhilArchive are separate publication steps.

1. **State Contamination and Opaque Memory: Prepared Pilot** (29 December 2026). Frozen source, validation records, operator packet, and unchanged-first-response checker. [Protocol and source](https://github.com/mitchell-d00/B-Tests/tree/36873567f39ba0aeb39e3102579e1bc814611c3c/comparative-tests/state-contamination). [Published operator ZIP](https://raw.githubusercontent.com/mitchell-d00/B-Tests/51082ba65be6105217b5f4bc68f4fbc8c123bd58/handoff/state-contamination-pilot-v1.zip). [Publication and interpretation addenda](https://github.com/mitchell-d00/B-Tests/pull/32).
2. **Probabilistic Polite Compliance Is Not Deterministic Enforcement** (retained December 2026 edition). [Paper](https://github.com/mitchell-d00/B-Tests/blob/a0ac383b968f0f76e0d0f547b050230e9c80779b/docs/papers/archive/author-collection-2026-12-02/Probabilistic_Polite_Compliance_Is_Not_Deterministic_Enforcement.pdf).
3. **Executable Gates and Human-Maintained Indexing** (21 November 2026). [Paper](https://github.com/mitchell-d00/B-Tests/blob/a0ac383b968f0f76e0d0f547b050230e9c80779b/docs/papers/archive/author-collection-2026-12-02/Executable_Gates_and_Human-Maintained_Indexing.pdf).
4. **From Workflow Decisions to Git Effects** (retained December 2026 edition). [Paper](https://github.com/mitchell-d00/B-Tests/blob/a0ac383b968f0f76e0d0f547b050230e9c80779b/docs/papers/archive/author-collection-2026-12-02/From_Workflow_Decisions_to_Git_Effects.pdf).
5. **The Dangers of Prompt-Level Governance: Compliance, Authority, and Observable Effects in B-Tests** (author edition supplied 28 December 2026). [Paper](https://github.com/mitchell-d00/B-Tests/blob/a0ac383b968f0f76e0d0f547b050230e9c80779b/docs/papers/author-editions-2026-12-28/The_Dangers_of_Prompt_Level_Governance_C-1-.pdf).
6. **The Witness Inside the Machine** (retained December 2026 edition), sections 19 and 21. [Paper](https://github.com/mitchell-d00/B-Tests/blob/a0ac383b968f0f76e0d0f547b050230e9c80779b/docs/papers/archive/author-collection-2026-12-02/The_Witness_Inside_the_Machine.pdf).
7. **MPLPB as a Public Experiment: A Replication Procedure Anyone Can Run With Google**, Test 001, v1.3 (11 July 2026). [Public record](https://philarchive.org/rec/MCPMAA-4).
8. **The Multi-Apparatus Edition: A Replication Protocol for Any Search-Capable AI**, Test 002, v2.0 (26 July 2026). [Public record](https://philarchive.org/rec/MCPMAA-5). Tests 001 and 002 are also retained in chapters 9 and 10 of *Continuity Without Memory*. [Public manuscript](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4483fbac91a28e4882484c9fece6f6e6a30a3041/docs/sources/Continuity_Without_Memory_manuscript.md).
