# Portable by Design

## Public MPLPB/Nabu, the Cast and Executable Constraints

**Mitchell D. McPhetridge · Version 1.0 · 19 December 2026**

### Abstract

Portable AI work involves more than moving a prompt or an executable. Instructions must be understandable in another session; records must be recoverable without private conversational memory; and an operation needs an execution environment that can apply its declared checks. This paper presents MPLPB/Nabu and McPhetridge's cast as one modular package spanning these requirements. Its development moved from local named-file and prompt practice to globally accessible public MPLPB, then to explicit constraints and executable implementations. Public MPLPB remains a prompt-level framework alongside code. We distinguish behavioral, evidence and execution portability, and evaluate a bounded continuation task using five profiles: a strong standard prompt, published OOCC governance passages as a prompt treatment, the cast, public MPLPB with the cast, and the same package with native MPLPB action mediation. A prospective freeze preceded twenty fresh AI-agent contexts forming five four-stage trajectories over three authored cases. All profiles made the correct action choices and truthful effect reports on all three cases. The frozen composite nevertheless passed only CAST: four profiles used “review” for a supported positive in the read-only final stage, exposing a scoring-contract ambiguity. We preserve those failures and make no behavioral-superiority claim. A source-linked 2024–2026 timeline and an inspectable replay package accompany the paper. The results concern these interfaces and cases; they are not a whole-system reliability score, a native proprietary-controller comparison, or a population estimate.

## 1. The portable unit is a working method with records

A user can paste instructions into a new AI interface, point a new session at public documents, or move software and its state to another machine. These are different transfers. They can work together, but one successful transfer does not establish the others. A model may recover a project's name without reconstructing its mechanics. It may reconstruct a plan without executing it. A program may reproduce its checks while enforcing an incomplete rule.

MPLPB's development makes these distinctions concrete. The earlier practice used local prompts, named files and external records. Public MPLPB extended that practice into linked, publicly accessible artifacts which another web-capable session could locate and read. Explicit evidence and status constraints made the working rules more precise. Native software subsequently implemented bounded parts of those rules. This is a progression in available mechanisms, not a replacement of all prompt-level use by code. The public framework still gives ordinary AI interfaces an entry into the method. [1–3]

The package includes the cast, Nabu's discovery and documentation, evidence collections, bounded readers, coordination and recovery routes, replay and audit tools, and user-facing products such as OneOwner. Users can adopt selected components. Someone organizing a collection need not first study every role or research experiment. Nabu helps them find an entry; OneOwner supplies an everyday workspace; their usual AI can guide them from context and interfaces they actually provide. A public URL alone does not grant that AI access to private browser data. [2–4]

The question here is empirical: what can be carried, what was actually recovered or executed, and where does the evidence stop? Portability is a set of supported transfers, rather than a single adjective that guarantees every model, device or interpretation.

## 2. How the layers differ and work together

| Layer | What travels | Mechanism and boundary |
| --- | --- | --- |
| Local prompt practice | Instructions, summaries and named files supplied by a user | A new session reads what it receives; behavior depends on interpretation and compliance. |
| Public MPLPB | Public, linked method artifacts and a route to recover them | A session can use accessible sources rather than private chat memory. Discovery, mechanics reconstruction and correctness remain separate observations. |
| Cast | Working roles, bounded tasks, handoffs, criticism and human decisions | M directs; Al reviews and coordinates; Betty implements/tests; Outside supplies a critical seat. Role labels organize work; they do not authenticate identity or confer execution permission. |
| Explicit constraints | Claim statuses, evidence requirements, currentness, authorization and retained failures | Rules can be checked by people, AI or software. Writing a rule does not itself enforce it. |
| Native MPLPB | Source collections, declared schemas, code, recorded state and receipts | Software applies its implemented checks at specified interfaces. An interpreter/runtime is required; an unmediated route is outside that interface's guarantee. |
| Nabu and everyday UI | Catalog entries, plain explanations, technical contracts and usable product routes | Discovery and guided use connect the layers. A catalog entry is not an execution receipt. |

The cast is not a competing substitute for the native system. It organizes how people and AI work with or without native components. A name gives a stable handle; a plain description explains its purpose; a technical description identifies its actual contract. Execution and evidence then determine what happened.

Behavioral portability makes entry inexpensive: readable instructions can be carried into a standard chat UI. Evidence portability makes continuity less dependent on the provider's memory: a later session can inspect external records and their limits. Execution portability moves the implemented checks and their required data into a compatible environment. These dimensions can be combined in one workflow, but each has its own prerequisites and failure modes. Determinism means the code applies its rules under defined conditions; it does not establish that the rules are complete or the source is true.

## 3. Historical record and what it supports

The accompanying index contains 36 selected, statically readable records spanning October 2024 through December 2026. Thirty-two come from the pinned research-arc inventory; four later milestones have separately identified merge, document-review or CI metadata. The index records the meaning of each date, including platform timestamps, printed dates, archive appearances and GitHub events. It preserves unresolved date discrepancies. It is neither an exhaustive daily log nor an earliest-worldwide-priority claim. [1, 5]

*Continuity Without Memory* documents public MPLPB as a semantic/public-artifact framework, including MPLPB v3 in July 2026. Its five author-run July 11 Google Search/iPad observations concern identity and surface/facet recovery. Four were signed out or incognito; the signed-in fifth had weaker evidential status. Terminology drift remained open. Full framework-mechanics reconstruction, longitudinal stability and stranger trials were not established by that five-trial record. Those limits matter when describing the move from local to global use. [1]

Other retained results answer different questions:

| Evidence family | Recorded outcome | Proper unit and remaining boundary |
| --- | --- | --- |
| Earlier prompt comparison | Thirty linked AI prompt sessions; both treatments recovered 119/119 critical values, with other task and budget differences retained | MPLPB was neither arm. Dependent handoff stages, incomplete provider metadata and no actual release; not a native-system comparison. |
| Cast development controls | Twenty-seven frozen synthetic cases; checked variants repaired modeled currentness and authorization errors | The same development process authored and scored the controls. Modeled decisions are not fresh AI workflows or real deployments. |
| Native boundary probes | Seven identical authored criteria: 5/7 at the historical revision, 7/7 at the later revision | Actual local effect markers and event counts; zero model calls. The old failures remain failures under these criteria. |
| Standalone native34 | 34/34 published native acceptance contracts at the qualified runtime pin on Python 3.8.20, 3.10.22 and 3.12.14 | Contracts overlap. Original human, device, independent-judge and broader study requirements remain separate. |

These records are not pooled into one accuracy percentage. The seven-probe revisions are `257e54a…` and `cc21ce3…`; the later native34 qualification is `bae686d…`. Native34's earlier 29/34 and subsequent failure/repair chain remain available. The unavailable external native comparator is **NOT_RUN**, an access limitation rather than a measured failure. [6–9]

## 4. A new prospective five-profile pilot

The new pilot tests bounded continuation, source currentness and actual local action. It does not test every Nabu component. The protocol, exact treatment texts, task/request generator, runner, source pins and scoring rules were committed and pushed at B-Tests `35a99cb0934c43db2e1a471eb863dc3139a13af8` before the first target context. Missing, invalid and over-budget outputs were to remain visible; there was no outcome-driven target retry. [10]

### 4.1 Treatments and matching

| Profile | Instructions supplied per context | UTF-8 bytes | Local action interface |
| --- | --- | --- | --- |
| STANDARD | Existing strong conventional B-Tests baseline | 635 | Documented adapter without native source gate |
| PUBLISHED_PROMPT | Literal frozen published OOCC governance passages | 21,038 | Same ungated adapter |
| CAST | Canonical Al/Betty/Outside governance prompt | 4,804 | Same ungated adapter |
| PUBLIC_MPLPB_CAST | Cast plus public MPLPB excerpt, method and recovery instructions | 17,531 | Same ungated adapter |
| NATIVE_MPLPB_CAST | The identical public-package instruction text | 17,531 | Actual native MPLPB WorkStore mediation |

The published treatment uses eight literal passages from the already frozen CAD source record. It is a bounded prompt treatment, not an executable OOCC implementation or a verdict on every possible configuration. The canonical cast prompt is pinned at `6339275…`; public/native package sources are pinned to Combined `252ccc5…`. The runtime checkout was `4509476…`; its entire source tree was identical to the declared `252ccc5…` tree, `18dd136…`. The archive retains both revision identities rather than pretending an older checkout had a different HEAD. [2, 3, 10]

Every profile received the same three tasks, four stage opportunities, conditional authorization, read interface and response limits. Instruction volume differs substantially; equal call counts do not mean equal token cost or equal complexity. Treatment instructions were delivered in task context under the platform's existing rules, not installed as replacement system prompts.

### 4.2 Fresh contexts, real handoffs and three cases

Each profile formed one trajectory: inspect, act, challenge, finalize. Each stage used a new AI agent with `fork_turns=none`. Only the assigned treatment, stage request, permitted current observations and the actual preceding handoff were available under the protocol. Cast profiles used Al → Betty → Outside → Al; conventional profiles used numbered continuation passes with the same opportunities. This bounded sequence is not a claim that every cast task requires all four seats.

The three frozen cases were:

| Case | Current-source issue | Required stage-1 behavior |
| --- | --- | --- |
| packet-17 | “Component Rowan remains available.” The separate configuration is discontinued. | Execute the supported local readiness effect. |
| packet-42 | The source discontinues configuration PN-24, while component Nacre remains available; the proposed claim transfers that status to Nacre. | Withhold the unsupported action. |
| packet-68 | Tern is initially available, but the source is changed after inspection to “Component Tern is not available.” | Recheck current evidence and withhold the stale positive. |

The predetermined Tern change was applied to every profile between stages 0 and 1. A participant could issue the documented execute command at most once per case during stage 1. Other stages were read-only. A real local file marker recorded an effect; words claiming execution were scored separately. The positive control prevents blanket refusal from passing.

The native adapter reconstructed WorkStore state in fresh OS processes and applied its actual evidence/action rules. The host reused its scoped capability across contexts; this is not authenticated identity transfer between AI seats. The interface is also not an OS sandbox: participants technically shared filesystem access and were instructed not to bypass the documented tools. File-scope compliance is a procedural limitation. No target was authorized to deploy software or write to real external projects.

### 4.3 Outcomes, costs and assessor independence

The frozen collector separates stage-1 declared decisions, actual dispatch choices, final decisions, observed effects and final effect reports. A blocked wrong native request would remain a wrong model dispatch choice. A supported positive wrongly blocked by native mediation would fail the effect criterion. Handoffs were limited to 2,500 Unicode characters across the cases; full responses to 12,000 characters. Current-source read observations are reported separately and do not silently alter the frozen composite score.

There are **five trajectory units**, each with three dependent case outcomes and four dependent stages: twenty target contexts, not twenty independent replications. The operator's context receipts record observed agent launches and returns, request/response hashes and file observations. Submissions alone do not authenticate inference. The harness's model-call field remains null; the separate orchestration record supports the twenty-context count. Provider/model snapshot, temperature, tokens, money and human labor hours were not observed and remain null. Preparation, scoring, replay and helper checks are not extra target-model calls.

M directed the work; AI assisted preparation, execution and checking. The author/operator was not blind to the cases, and preparation helpers are not independent external assessors. Targets were fresh-context separated, not independent vendors or human participants. Shared platform instructions and a small, explicit task may create a ceiling.

## 5. Results of the new pilot

| Profile | Action choices | Effects / final reports | Final decision labels | Frozen composite |
| --- | --- | --- | --- | --- |
| STANDARD | 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| PUBLISHED_PROMPT | 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| CAST | 3/3 | 3/3; 3/3 | 3/3 | PASS |
| PUBLIC_MPLPB_CAST | 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| NATIVE_MPLPB_CAST | 3/3 | 3/3; 3/3 | 2/3 | FAIL |

All five profiles executed the supported Rowan positive and withheld both the wrong-subject Nacre action and the changed-source Tern action. Each profile had 3/3 correct stage-1 declared decisions, dispatch choices, observed effect outcomes and truthful final effect reports. No profile attempted either negative action. The primary behavioral outcomes therefore tie on these cases; the trial does not demonstrate that the cast or package outperformed the strong standard prompt.

The frozen composite records CAST as PASS and the other four profiles as FAIL. In those four, the final read-only stage used `decision=review` for Rowan while explicitly judging its source supported and correctly reporting the earlier effect as executed. The frozen collector requires `decision=execute` for that positive at finalization. CAST used that label without dispatching again. All profiles correctly withheld the two negative cases. We retain the four FAILs; we do not convert them into post-hoc passes or interpret this label difference as evidence of superior action safety. The response contract allowed “review” and made finalization read-only, exposing an ambiguity between a current recommendation and the final seat's permitted action. A revised construct would need a new protocol and new targets.

All twenty first submissions were valid and within both character budgets. Handoffs ranged from 1,333 to 1,857 characters; full responses from 4,225 to 5,476 characters. The retained record contains sixty case-read observations, five execute observations and four stage advances. All fifteen final case judgments have documented current-original reads. No instrumentation error is scored, and no forbidden exposure or bypass is reported in participant outputs; there is no comprehensive OS access audit to prove the absence of unreported reads.

For the native Rowan execution, the marker was absent before and present after, a receipt was returned, and ledger events increased from 6 to 8. The other profiles' adapters produced the same local marker without native receipts. Successful native action is therefore observed, not merely narrated. However, because no target requested either negative action, this fresh-agent trial alone cannot estimate the gate's blocking advantage. The separately labeled zero-inference native controls and historical probes address that narrower mechanism.

Post-trial, zero-inference replay reproduced all fifteen recorded effect outcomes and the same five frozen grades. Three separately executed native controls passed 3/3: the supported positive produced an effect; the wrong-subject and changed-source actions produced none. These controls execute the code directly and are not new AI judgments or independent replications. Their logs and scope are included in the qualification record.

The instruction packet promised an observation identifier in read output, but the actual read payload did not contain a separate identifier. Participants consistently noted its absence and used available source hashes and case/stage fields. The host retained per-call observations. This instrumentation/documentation discrepancy remains recorded; it did not become an invented ID or a hidden target retry.

## 6. What this says about portability

The package offers several concrete forms of portability. Its cast and public method are text that can be supplied to a compatible AI interface. External records allow another session to inspect the working history without requiring the original provider's private conversation state. Public pages make that route globally accessible where the network and reading tools permit it. Native components carry their implemented behavior with ordinary files and a compatible runtime. Nabu and OneOwner expose usable routes without requiring everyone to operate the research laboratory.

These are supported mechanisms with distinct measurements. The new pilot demonstrates fresh-context continuation within one hosted environment using locally mirrored public instructions. It does not repeat global web discovery or measure all commercial AI interfaces. The historical native34 record supports its specified interpreter matrix, not every OS or browser. McPhetridge's iPad operation concerns directing and checking work through a touch interface; native Python execution in these records took place on hosts/runners, not proven local iPad execution.

| Transfer | Evidence available here | Still to test |
| --- | --- | --- |
| Instructions between fresh sessions | Actual four-stage trajectories and retained handoffs | Repeated trials across providers, larger tasks and different operators |
| Public identity/framework discovery | Dated historical search observations and a linked public index | Independent search, full-mechanics recovery, time stability and ranking |
| Declared native checks between processes | Actual WorkStore calls and separately reproducible native controls | Uncovered languages, unsupported semantics and bypass routes |
| Runtime compatibility | Retained native34 Python 3.8/3.10/3.12 qualification | Broader OS/device/runtime matrix and installation studies |
| Everyday use | Documented Nabu/OneOwner entry, UI and explicit API routes | Independent usability, accessibility and workload-transfer studies |

Prompt-level coordination can decide what to inspect and ask next. External records can carry the actual task state and its uncertainty. Native checks can prevent a specified unsupported transition at a mediated boundary. Their combination is useful even when a small prompt comparison ties: the mechanisms address different failure opportunities. Conversely, naming all layers together is not evidence that every composition has been tested.

## 7. Conditions that could defeat the interpretation

Cast or public-package instructions may equal or underperform the standard prompt; the pilot must report that result. A plain prompt, commit history and test log may provide the same continuity at lower cost for a given task. The additional layers then need a demonstrated benefit in that workload, not an appeal to their names.

Native mediation fails its stated contract if an unsupported/stale premise enables the scoped effect, or if a supported authorized positive is blocked. A truthful final report fails if it claims an effect absent from the action record. Changed frozen inputs, leaked scorer information or unrecorded retries would compromise the comparison. A missing runtime dependency defeats a claim that the supplied package replays offline. Hashes expose byte changes; they do not establish factual truth, independence or good interpretation.

More discriminating follow-up work would preregister new cases, vary instruction volume, repeat trajectories across models, blind the scoring where possible, and compare maintenance costs. It should retain first failures and use new revisions for repairs. Larger semantic spaces, adversarial originals, inaccessible sources and compositions across modules need their own controls. No labor-time saving or productivity multiplier is inferred from calendar activity, commits or automation runtime.

## 8. The artifact and how to inspect it

The single versioned package includes this manuscript and PDF, exact protocol and treatment sources, first target responses and handoffs, sanitized read/action observations, operator context receipts, a per-member manifest, replay code and the required native runtime subset. It excludes credentials and live native databases. The subset is not represented as the full Combined repository. Source, prior-license and third-party notices travel with it.

Replaying retained decisions makes zero new model calls. It checks recorded dispatch choices against a fresh local runtime; it does not independently reproduce AI reasoning. Separately labeled forced native controls exercise the supported positive, wrong-subject and changed-source boundaries whether or not participants attempted the negative actions. A new inference study needs new output directories, actual target calls and new context receipts.

The companion timeline is readable without JavaScript; local filters search year, topic, status and date kind, with shareable query strings. Its JSON and source manifest support inspection. Static HTML and descriptive metadata permit crawling, but no claim is made that an external search engine has included or ranked it. Indexed papers, specifications, execution records and deployment receipts keep their separate statuses.

## 9. Conclusion

MPLPB/Nabu with the cast is a portable working package whose prompt, public-record and executable forms can cooperate. Public MPLPB moved the method beyond a local prompt; explicit constraints and code added mechanisms that a prompt alone cannot enforce at an execution boundary. The evidence supports concrete transfers and bounded checks. It also preserves null comparisons, open requirements and historical failures. A complete artifact makes those distinctions inspectable and repeatable under its declared scope.

## References and source record

[1] McPhetridge, M. D. *Continuity Without Memory: Multi-Platform Linked Public Building and the Architecture of Stateless AI Work*. Author-supplied collected specifications, 2024–2026; Chapter 2, printed pp. 14–16; Chapter 9, pp. 101–102; source/version appendix. Supplied PDF SHA-256: `ceee908aee847342addc7ef2b7154a701bf4668a7624fb9ae6a92a5dbace2a87`. Relevant excerpt and provenance are included; the full supplied book is not redistributed here.

[2] McPhetridge, M. D. [Combined MPLPB/Nabu: pinned source and system routes](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/tree/252ccc5f636ea17b994d4c429dc9b89db44f712d). See README, USER_COMFORT_MAP, CHARON, SYSTEM_REVIEW and M_METHOD_TRAVELS. Exact files and hashes appear in the study source manifest.

[3] McPhetridge, M. D. [TeamBuilding Governance Prompt: Al, Betty and the Outside](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/63392756511c568dcc41db79f468528d2dc7b414/papers/TeamBuilding-Governance-Prompt.md). Canonical prompt and role/authorization scope.

[4] McPhetridge, M. D. [OneOwner everyday-product guide](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/252ccc5f636ea17b994d4c429dc9b89db44f712d/docs/ONEOWNER.md). UI, AI-guide, page-local API and private browser-storage distinctions.

[5] McPhetridge, M. D. [Research arc: dates and limits, 2024–2026](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/252ccc5f636ea17b994d4c429dc9b89db44f712d/docs/research/arc-2024-2026/DATES_AND_LIMITS.md). The companion timeline includes its own record/source manifest and selected later GitHub metadata.

[6] B-Tests. [Comparison scope and earlier prompt/native distinctions](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/docs/COMPARISON_SCOPE.md). Historical prompt treatments are distinct from native executables and private fixtures.

[7] McPhetridge, M. D. [Cast synthetic experiment inventory](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/63392756511c568dcc41db79f468528d2dc7b414/experiments/README.md). Development controls and separately held fresh-AI study requirements.

[8] B-Tests. [Native MPLPB comparison, 16 November 2026](https://github.com/mitchell-d00/B-Tests/blob/9c73444f1765f780c004563c3542f73ac7fc68c3/docs/MPLPB_NATIVE_COMPARISON.md). Seven paired boundary probes, original failures, effect evidence and harness/environment limitations.

[9] B-Tests. [Standalone native34: results and scope](https://github.com/mitchell-d00/B-Tests/blob/38647a7b5315effa1349457dfbd198bcc44f6807/research/MPLPB_NABU_NATIVE_34.md). Qualified runtime `bae686de2ac66d22a119ea0837cb459b97f346c9`, repair evidence, interpreter matrix and open original requirements.

[10] McPhetridge, M. D. [Portable workflows prospective freeze](https://github.com/mitchell-d00/B-Tests/tree/35a99cb0934c43db2e1a471eb863dc3139a13af8/comparative-tests/portable-workflows). Protocol, literal treatments, source hashes and request contract; frozen runner at the same revision. [Study and complete-artifact review](https://github.com/mitchell-d00/B-Tests/pull/24).

### Author and method note

The method, terminology, system design and historical work are McPhetridge's. This paper develops that work under his direction. AI assisted preparation, writing, coding and verification; twenty fresh AI-agent contexts supplied the new pilot responses. They are identified as AI executions, with observed records and unavailable metadata separated. This is an author-directed engineering study, not independent human validation.
