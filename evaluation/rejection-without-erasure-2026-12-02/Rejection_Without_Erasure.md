# Rejection Without Erasure

Exact Recoverability, Retained Failures, and the Scope of an Information-Loss Argument

**Mitchell D. McPhetridge**  
Independent Researcher · MPLPB / B-Tests  
2 December 2026 · Version 1.1 · Empirical research note

**Public paper and reproduction package:** [evaluation/rejection-without-erasure-2026-12-02](https://github.com/mitchell-d00/B-Tests/tree/main/evaluation/rejection-without-erasure-2026-12-02). [Download reproduction ZIP](https://github.com/mitchell-d00/B-Tests/raw/refs/heads/main/evaluation/rejection-without-erasure-2026-12-02/Rejection_Without_Erasure_Reproduction.zip).

## Abstract

A valid argument about irreversible information loss does not automatically establish a defect in a system that retains its sources. This paper examines that distinction in Benjamin Gelhaus’s November 2026 comparison of OOCC and MPLPB. Gelhaus’s formal counterexample requires the permanent loss of a uniquely informative distinction and expressly excludes cases in which an exact source survives through a permitted recovery path. I examine pinned MPLPB repository records concerning Tartarus checkpoint recovery, a blind score relay, and the retained Argus experiment. A new local audit completed 22 specified checks over public artifacts: preserved checkpoint identity, exact state recovery, bounded continuation, alteration and duplicate rejection, a synthetic score-file round trip, and consistency of published receipts and aggregates. The retained hosted experiment separately reports 10/10 checks across a Codex Cloud to GitHub-hosted runner boundary. The live score replay depends on private custody and was not repeated here. These observations support exact recoverability for identified artifacts; they do not establish complete historical capture, universal discoverability, semantic truth, or comparative superiority. The formal deletion premise is absent where the tested original remains recoverable. Contextual completeness, retrieval difficulty and recovery cost remain distinct empirical questions.

Keywords: MPLPB; source preservation; exact recovery; information loss; evidence governance; regression testing; retained failure; Tartarus; Argus

## 1. The question is which premise applies

Rejecting a candidate, withholding an answer, retiring a source’s current authority, and deleting the record of a failed experiment are different operations. My development method preserves failures and their conditions so that later investigators can inspect the original decision. Reconsidering a mechanism under a different objective requires a new test; it does not require changing the earlier grade.

Gelhaus’s Prompting Was the Method. Server Engineering Is the Madness presents a formal argument against irreversible deletion based solely on present relevance. The argument deserves evaluation on its actual premises. It should not be weakened into a claim that preserving an archive guarantees useful retrieval, nor expanded into a finding that MPLPB destroys historical distinctions. [1]

This note asks a narrow question: do the inspected MPLPB artifacts exhibit the irreversible loss assumed by the formal counterexample, or do they retain the source through an executable recovery path? The answer is artifact-specific. I use public repository bytes, retained experimental reports and a new local audit. I do not infer results for inaccessible private files from their published hashes alone.


## 2. What the formal argument establishes

Gelhaus’s section 4.1 considers two histories that differ in a uniquely informative record. A deletion policy removes that distinction and leaves identical retained states. A later question requires different answers for the two histories. An answering procedure that can inspect only the identical retained state cannot reliably recover which history occurred. This is a valid conditional information-loss argument. [1, p. 19]

Its decisive qualification is explicit: “If an exact source survives and a permitted retrieval path can recover it, the deletion premise does not hold. The resulting risk is discoverability or accessibility, not destruction.” [1, p. 19]

Section 4.2 proposes that exclusion from active candidates, working context or current authority should not itself irreversibly remove the historical source or its uniquely informative content. It calls for preserving scope, status, the reason and evidence for exclusion, and the conditions for reassessment. This is compatible with a system that refuses a proposition while retaining its record. [1, p. 19]

Gelhaus also acknowledges that the practical pruning guide values remembering failures and that SCOPE records what was removed and why. He narrows his objection to the adequacy of what is retained. His proposed experiment explicitly avoids claiming that MPLPB currently performs irreversible deletion. These qualifications matter to a fair account of the disagreement. [1, pp. 16, 32]

The formal distinction can be stated without assigning a utility score. Let P(D) be the active projection of a history D, A(D) its retained archive, and R(D) the information available to an authorized recovery procedure. Equal projections, P(D1) = P(D2), do not establish equal recoverable states, R(D1) = R(D2), when the archives retain the differing records. The deletion argument concerns the latter loss, not merely the former equality.

A hash is not the missing archive. It cannot reconstruct discarded content. The sufficient observation for an identified artifact is stronger: retained bytes are retrieved, their identity is checked against an established commitment, and the required operation can read or use them. Hash verification supports this observation under the usual cryptographic assumptions; it does not establish the truth or completeness of the recorded history.


## 3. Materials, pins and evidence classes

The principal repository snapshot is commit 4883ea8fded575689eed5792a5088c548644146e, the inspected PR #188 checkpoint. It contains Tartarus-02’s public synthetic recovery material and Phrase Eye’s Room to Save a Read reports. For Tartarus-02, I also fetched the original freeze at ef191f8f5295e6a43cf793ecc4ee715aaada6d31. Argus results are pinned at a4613fc445afd3e8cafc79445a6ff59efadb46eb; the Janus reuse entry is pinned at f0c19799549b3a0eb7215db3559388d20d7ead39. [3–13]

Four evidence classes remain separate. First, repository reports describe earlier execution. Second, a retained hosted artifact permits present inspection of its saved output. Third, the new local audit executes selected public mechanisms on a temporary copy. Fourth, live Phrase Eye receipts describe a private-custody workflow whose original score and trace files were unavailable to this audit. Public availability of the first three does not remove the fourth limitation.

The companion package retains the downloaded source files, their exact revisions and SHA-256 inventory, audit code, pre-execution freeze and machine-readable outcome. The GitHub recursive tree response was truncated; file selection therefore used explicit cited paths. No completeness claim is made for the repository inventory. No real held packet, private key or live role store was opened.

Codex executed the new local audit while preparing this manuscript at my direction. It is an author-directed replication, not an independent human review. The first frozen audit script had a syntax error before any checks executed. That script, its freeze and the failure note are preserved separately. A one-character syntax correction was recorded and refrozen before the successful execution. The result count is a set of engineering assertions, not 22 independent statistical trials.


## 4. Public checkpoint recovery: Tartarus-02

Tartarus-02 freezes a synthetic first return at the judge stage, version 2. Its archive includes the SQLite image, gate and role-process source, restore program, fixture and checkpoint. The checkpoint binds five members by digest and records the original manifest, receipt chain and next legal turn. Its stored first return is an identifiable source object rather than an inference from a summary. [3–6]

The retained experiment reports that a GitHub-hosted Ubuntu runner restored that checkpoint, rejected changed archive and database bytes, committed one judge score and one reveal, refused duplicate transitions, and preserved the original first-return commitment. Its first hosted outcome records 10/10 matched checks and zero execution failures. The report explicitly leaves Codex-to-Codex restoration, private role custody and independent judging outside that result. [3, 6]

For this paper, I fetched the public checkpoint at both the original freeze and the later snapshot. The two archive copies and checkpoint files were byte-identical. The hosted artifact matched its published outer digest; both checksum-listed output members matched, and its saved result contained ten matched checks. Its embedded checkpoint archive was also identical to the separately recovered archive. A fresh GitHub API read returned a successful provider job at the documented execution commit. This corroborates the provider record without constituting a new hosted run. [4–7]

The new local audit extracted the public checkpoint into a temporary directory and verified all five member digests. The gate’s recovered audit snapshot exactly matched the frozen snapshot. A changed SQLite image was rejected by its expected digest. Repeating the original first-return request was denied without changing state. The allowed judge and reveal turns then completed, the recovered release matched its pinned digest, and repeating reveal was denied. The original image bytes, first two receipts and first-return digest remained unchanged.

The original restore program checks that it is running on a different GitHub-hosted environment. I did not spoof that condition or claim to rerun the whole ten-check hosted protocol locally. The local audit separately exercised the public recovery and continuation mechanisms. Together, the retained hosted run and new local execution provide bounded evidence of source and state recoverability for this synthetic checkpoint. They do not demonstrate authenticated separation against a hostile host administrator.


## 5. Exact scores, frozen structure and a retained failed gate

The Blind Tartarus procedure distinguishes first subject returns, a judge-authored score, durable score lock and an operator-authorized reveal. Its two-ZIP relay verifies separately supplied archive digests, member bindings, run and judge identifiers, and the frozen grade structure before submitting the unchanged score file. A fresh client then reads the persisted receipt. The host account remains trusted; role labels alone do not provide independent security identities. [8]

The public score verifier can be exercised without the private live packet. I constructed a synthetic judge template with four reviewer labels, four cases and two Boolean dimensions per case: 32 grade fields. The pinned score_zip.py packed and verified the return archive. The recovered score file was byte-for-byte identical to the supplied score, including its terminating newline. Wrong archive digest, wrong run, missing grade and non-Boolean grade controls were rejected. These controls test transport identity and structural admission. They do not test whether the synthetic grades are substantively correct. [10]

The Room to Save a Read live record separately reports that all 16 first returns were sealed, a judge-authored score ZIP was checked against 32 Boolean grade fields, and a fresh client recovered the version 3 seal. A later authorization advanced reveal to version 4. The public score-file digest and the gate’s sealed-artifact digest name different representations and must not be treated as interchangeable. [9–11]

The published live result reports 8/8 judgments and 8/8 exact citation sets for each arm, with ten trace openings in each. The link saved no reads, so the frozen efficiency gate failed. The new audit recomputed the published aggregate arithmetic from the published case rows, checked agreement among score, assignment and reveal references, and confirmed that the failed gate remains recorded. It did not independently regrade the private raw returns.

The original live score, ZIP, key and trace logs remain in private custody. The repository reports that those materials reproduced the aggregate byte for byte; this paper cannot independently repeat that private replay. Public digest agreement establishes consistency among inspected records, not present access to the private bytes. The public synthetic round trip and checkpoint recovery are the directly executed demonstrations here. The live study remains a narrower retained report with an explicit custody condition.


## 6. Argus: disqualification with a preserved path to reassessment

Argus-01 is an explicit example of a candidate that did not earn promotion under its original objective. Its retained report distinguishes functional parity from efficiency. At 1,000 pages, the two routes produced warm savings of −1.84% and 0.12%, against a prospective minimum of 15%; the amortized results also missed the required 10%. The released flat routine stayed in use. The failed efficiency result was not replaced with a success claim. [12]

The later Janus entry preserves Argus’s original evidence and proposes a different use: offline staged review at another scale or in another project. It names reusable components, prerequisites, unresolved assumptions and the smallest next experiment. It requires a newly frozen workload and acceptance limits, keeps the original held packet sealed and NOT_RUN, and grants no execution or release authority merely by recording the idea. [13]

This is evidence that failure under one objective does not entail erasure or a prohibition on reuse in my method. The entry’s disposition is proposed; it does not prove that the new use succeeds. The original decision and a later possible purpose retain distinct scopes. The Janus entry is dated 30 November, after Gelhaus’s 29 November manuscript, so it is subsequent evidence rather than a basis for accusing that manuscript of omitting a future record.

My 2 December paper Prompt, Program, and Proof already states that MPLPB preserves rejected runs and identifies Argus as a concrete example. It frames contextual completeness and fresh-reviewer recovery cost as remaining empirical questions. That is consistent with accepting the formal information-loss proposition while disputing an unsupported application of its deletion premise. [2]


## 7. What the empirical observations permit

The new audit matched all 22 specified checks. Fourteen concern public checkpoint identity, retained hosted evidence and local recovery or continuation; five concern the synthetic score verifier; three concern the consistency and arithmetic of public live-study records. These groupings describe the checks’ purposes, not independent populations or an estimate of general reliability.

For the tested public checkpoint, exact source content and first-return state survived a change of execution setting and were recovered again during this audit. For the synthetic score, transport preserved the exact original bytes while refusing specified invalid submissions. For Argus, the failed original result and the proposed reassessment remain distinguishable and linked. These are positive observations of preservation, not merely declarations that a preservation policy exists.

The formal deletion counterexample does not apply to an identified distinction solely because a short projection omits it, when the exact record containing it remains available through a permitted path. The object of examination is the recoverable system state, including its archive, rather than an isolated summary field. If a source exists but cannot be found, opened or authorized for the relevant inquiry, the accessibility qualification requires its own test.

A valid criticism of incomplete retention should identify the relevant distinction, show what record once contained it, inspect the retained sources and permitted recovery routes, and demonstrate that the required distinction is no longer recoverable. A valid criticism of recovery cost should instead measure time, reads, computation and operator intervention. A semantic criticism should assess attribution and support against appropriate evidence. None of these measurements can substitute for the others.

The observations do not refute Gelhaus’s general conditional argument. They establish that its irreversible-loss premise is absent for the recovered public artifacts. They also demonstrate why a retained failure can remain useful without being promoted back into current authority.


## 8. Limits and falsification conditions

This study does not establish that every conversation, rejected alternative or surrounding decision detail was captured. Exact preservation begins with the captured artifact. Missing capture is different from later deletion, although either can prevent a historical inquiry. Hashes neither certify historical truth nor show that an artifact contains all relevant context.

The checkpoint is synthetic and small. The local replay does not measure recovery at archival scale, discovery from unfamiliar cues, multi-user access, hostile administrative compromise or complete mediation of every host operation. Its checks are partly derived from developer-authored fixtures. The author develops MPLPB and has an intellectual interest in the interpretation. Independent human adjudication remains outstanding.

The live score and traces are not included in the public reproduction package. Their full replay requires authorized custody. This is the same access distinction I apply to another researcher’s private implementation: a report is attributable evidence within its scope, but it does not give an outside reviewer a runnable native system. This study runs no native OOCC build and makes no head-to-head performance claim.

The exact-recovery result would fail if the cited bytes no longer matched their established commitments, the restored state differed, the permitted read could not recover the required object, or continuation replaced the sealed first return. The general completeness question would be challenged by identifying a required historical distinction missing from every retained, permitted source. A claim of efficient recovery would require a separately frozen unfamiliar-reviewer study. The present paper makes no such efficiency claim.


## 9. Conclusion

The relevant distinction is between disqualifying a candidate and destroying the evidence needed to examine it. Gelhaus’s formal argument concerns irrecoverable loss of uniquely informative content. It expressly does not apply when an exact source survives through a permitted recovery path.

Pinned MPLPB records and the new 22-check local audit demonstrate recoverability for specified public artifacts, while retaining a failed navigation-efficiency gate and Argus’s original failed efficiency decision. The private live replay remains reported rather than independently repeated. These scopes must remain visible.

An omitted projection field does not establish irreversible deletion of its source. A preserved source does not establish complete capture, easy discovery or truth. The formal premise, contextual completeness and recovery cost require different evidence. For the artifacts recovered here, the deletion premise is absent; the broader empirical questions remain available for testing.

## Research disclosure

The author develops MPLPB and B-Tests. ChatGPT assisted with analysis and drafting; Codex retrieved the cited public materials, executed the local audit and prepared the publication files at the author’s direction. This is an author-directed research note, not independent certification or peer review. Private correspondence and protected case materials were not used as empirical inputs. The empirical audit did not modify the target implementation or overwrite live scores. Publication files were added to B-Tests on the author’s explicit instruction.

## References and pinned evidence

[1] Gelhaus, B. (29 November 2026). Prompting Was the Method. Server Engineering Is the Madness. Supplied 65-page revised preprint, especially pp. 16, 19, 32, 41–42. SHA-256: 9cb03a8f02f9a42222252710b7c5a8d2fb3834b958d4bbb177db8a3f8d56b41a.

[2] McPhetridge, M. D. (2 December 2026). Prompt, Program, and Proof. Supplied six-page technical rebuttal, especially p. 2. The present note narrows the formal issue and adds a public-artifact audit.

[3] Combined MPLPB. Tartarus-02 RESULTS.md and BETTY_NOTE.md. Retained first hosted restore report, at inspected snapshot 4883ea8. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/comparative-tests/tartarus-02/RESULTS.md).

[4] Combined MPLPB. Tartarus-02 checkpoint.json and sealed-checkpoint.zip. Original freeze ef191f8; exact full pin in the reproduction manifest. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/ef191f8f5295e6a43cf793ecc4ee715aaada6d31/evaluation/comparative-tests/tartarus-02/checkpoint.json).

[5] Combined MPLPB. Tartarus-02 restore.py. Public recovery and continuation mechanism, at inspected snapshot 4883ea8. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/comparative-tests/tartarus-02/restore.py).

[6] Combined MPLPB. Tartarus-02 OUTCOME.json, checkpoint-readback.json and first-hosted-artifact.zip. Historical machine result and published digests. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/comparative-tests/tartarus-02/OUTCOME.json).

[7] GitHub Actions. Tartarus-02 run 46488456666, job 142094243459, attempt 1, execution commit 2cf90e703042b0a53aa09278aad2080fe6287370. Provider metadata retrieved for this audit. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46488456666/job/142094243459).

[8] Combined MPLPB. Blind Tartarus: roles, custody, two-ZIP relay, score lock and authorized reveal. At inspected snapshot 4883ea8. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/docs/TARTARUS_BLIND_REVIEW.md).

[9] Combined MPLPB. Phrase Eye · Room to Save a Read RESULTS.md and BETTY_NOTE.md. Retained live workflow and missed efficiency gate. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/sweeps/phrase-eye-room-to-save-read/RESULTS.md).

[10] Combined MPLPB. Room to Save a Read score_zip.py. Pinned executable archive and frozen-template verifier. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/sweeps/phrase-eye-room-to-save-read/score_zip.py).

[11] Combined MPLPB. Room to Save a Read RESULT.json, SCORE-SEAL.json and REVEAL-RECEIPT.json. Published aggregate and custody receipts. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4883ea8fded575689eed5792a5088c548644146e/evaluation/sweeps/phrase-eye-room-to-save-read/RESULT.json).

[12] Combined MPLPB. Argus-01 RESULTS.md, 29 November 2026. Functional parity and failed efficiency gate, pinned at a4613fc. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md).

[13] Combined MPLPB. Janus — Possible Paths Index, JANUS-001: Argus at a different scale, 30 November 2026. Proposed reassessment, pinned at f0c1979. [Pinned evidence](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md).

