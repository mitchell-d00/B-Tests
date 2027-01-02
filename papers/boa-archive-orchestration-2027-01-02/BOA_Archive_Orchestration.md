---
title: 'BOA: Archive-Agnostic Orchestration for Human-Directed AI Work'
subtitle: 'Portable Gates, Retained Evidence, and a Practical Adoption Method'
author: 'Mitchell D. McPhetridge'
date: '2 January 2027 · Version 1.0'
lang: en-US
keywords: [BOA, Al, Betty, Outside, archive orchestration, MPLPB, provenance, conditional writes, AI workflow, reproducibility]
---

# Abstract

BOA organizes human-directed AI work around three responsibilities: Betty
implements and records, Al inspects evidence and proposes a bounded next step,
and Outside explores possibilities with the maintainer. This paper generalizes
the earlier repository-centered presentation to readable and writable archives:
folders, databases, document stores, repositories, and other backends that can
preserve an identifiable state. The archive carries continuity; role names
allocate work; separate authorization permits an action; an observer checks its
effect. A portable Python core makes part of this method executable. It carries
unchanged, pinned MPLPB-Swarm profile and provenance gates, adds explicit read
and write permissions, and supplies Memory and SQLite adapters with version
preconditions, readback, and a durable operation journal. The retained release
records 31 native unit tests and an eight-action demonstration on Python 3.10
and 3.12. These repeated software checks are distinguished from earlier actual
AI relays, repair turns, snapshot comparisons, and unrun formal slots. The paper
provides a minimal adoption procedure, a backend qualification checklist,
machine-readable companion records, and pinned examples, including preserved
failures and comparisons without a measured accuracy advantage. BOA is presented
as an inspectable working method and bounded implementation, not independent
adjudication, universal agent confinement, or an established productivity gain.

**Artifact orientation.** The implementation described here is the merged BOA
archive core at source revision `3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c`.
Reading this paper or its companion files grants no permission to read private
material, write an archive, dispatch a worker, or publish a result. [R1–R4]

# 1. Continuing work across sessions

A useful AI session can leave an unusable handoff. It may explain a change
without identifying the tested version, report a successful command without
checking the output, or describe a proposed action as though someone authorized
it. A later assistant then has to reconstruct both the work and the meaning of
its records. More chat history can preserve these ambiguities rather than
resolve them.

The original *Al, Betty, and the Outside* paper described a human-directed
implementation and review pipeline whose public pull request carried evidence
between sessions. That presentation supplied concrete operating instructions
and MPLPB examples; its repository-centered form was a practical instantiation
of the method. The present paper makes the more general target explicit. BOA
can be directed at any readable and writable archive for which an operator can
identify current state, preserve prior state, delimit authority, and observe
effects. A particular archive may support the documentary method while lacking
the stronger adapter semantics required for automated writes. [R1, R2]

The contribution is an adoption account with executable boundaries. It combines:
(1) distinct implementation, review, and exploratory responsibilities;
(2) recoverable archive records and human direction; (3) portable eligibility
and action gates; and (4) retained attempts, readbacks, and decisions. Familiar
ideas such as review, access control, provenance, and conditional updates are
not claimed as inventions of BOA. The practical question is how to join them
without allowing one kind of record to silently substitute for another.
Conditional HTTP updates and the W3C provenance family provide related,
established mechanisms; BOA does not claim conformance to those specifications
merely by discussing comparable concerns. [R19, R20]

This paper is a methods and software adoption paper. Historical results are
cited at their own pins. The accompanying package validates its own files and
replays the published native core; it introduces no new live-agent study,
independent replication, or pooled effectiveness score.

# 2. Responsibilities, continuity, and authority

## 2.1 The roles are jobs

The maintainer chooses scope and decides what may proceed. The maintainer need
not be this author: an adopter substitutes their own responsible operator and
trusted authorization channel. Al, Betty, and Outside are task labels, not
authenticated identities, required model brands, or evidence of independence.

| Responsibility | Takes in | Leaves behind |
| --- | --- | --- |
| Maintainer | Candidates, evidence, objections, actual access constraints | Authorized scope, a decision, custody assignments, and reasons |
| Betty | A current baseline, authorized assignment, protected behavior, acceptance criteria | Candidate work, attempts, actual checks, retained failures, and a report |
| Al | The exact candidate and evidence available for that version | A bounded review, unresolved claims, and one falsifiable next proposal |
| Outside | The maintainer's questions and any permitted context | Exploration or criticism the maintainer may choose to carry back |

For an existing artifact, begin with Al's inspection. For a new artifact that
still needs its first build, Betty can start under the maintainer's direction
and leave an Al note. Both paths enter the same implementation–review–decision
loop. The earlier paper's Betty-first procedure is retained as its historical
edition; it is not silently rewritten to appear to have contained the later
two-entry procedure. [R1, R2, R3]

Separate chats can help allocate turns, but a fresh chat may still receive the
same evidence and framing. A spawned worker may inherit its parent's context.
A continuing Al can implement under explicit direction, but that turn remains
Al implementation, not an independent review of itself. Record actual lineage,
exposure, permissions, and evidence custody rather than inferring them from a
role name. [R3, R12, R14]

## 2.2 The archive carries the state

MPLPB's record/state layer and BOA's turn allocation answer different questions.
The former supplies a recoverable substrate; the latter organizes who builds,
reviews, explores, and decides. Continuity is re-entry from available artifacts,
not a claim that a model remembers an earlier private session. A new reader
needs the objective, current version, source relationships, failures, open
questions, and next permitted action together. [R2, R15]

The archive can carry a manual relay or a programmatic one. A versioned Al note
can propose work; a separately recorded maintainer direction can authorize
particular advice; Betty can acknowledge the exact note version and record what
was applied, rejected, deferred, or tested. BOA's existing Al Notes checker is
Git-specific. A database revision must not be disguised as a Git commit merely
to satisfy that schema. Other backends need their own explicit version and
authorization representation. [R3]

## 2.3 Distinctions that must survive the handoff

Four propositions have different evidence: a source supports a statement; an
operator permits an action; an executor attempted an operation; and the
expected effect is observable. None automatically establishes the next. A
historical pass also does not establish a current deployment, and a hash
match identifies bytes rather than authenticating authorship or proving truth.

These distinctions apply to modest tasks. A document assistant may be permitted
to read a policy but forbidden to change it. A reviewer may inspect a proposed
note while lacking permission to publish it. A file can survive an interrupted
operation without proving that the operation completed as intended. BOA's
records retain each layer instead of reducing them to one success flag.

# 3. What an adoptable archive must provide

An archive is the governed state and its retained record, not necessarily a
source-code repository. The documentary method can start with ordinary files.
Automated effects require stronger, qualified operations.

| Requirement | Practical interpretation |
| --- | --- |
| Identity | Stable archive/object identifiers and an unambiguous baseline |
| Revision | A native version token, content hash, or explicit snapshot with stated limitations |
| History | Old attempts, supersessions, refusals, and repairs remain recoverable |
| Scope | Permitted reads and writes, protected material, and custody are explicit |
| Observation | A route can inspect the actual effect instead of repeating an actor's claim |
| Conflict handling | Ambiguous current state or a failed precondition stops the relevant action |
| Re-entry | A new reader can locate the contract, current state, evidence, and next decision |

A useful record declares its own identity, purpose, status, source version,
parents or dependencies, checks, and limitations. Where depth or derivation
matters, record it explicitly. Link current work back to its constraints and
history, and let historical entries point to later corrections without erasing
their earlier state. Public navigation is useful for stateless recovery, while
private and held records retain their access boundaries. Public discoverability
does not grant action authority or make a readable record eligible for every
task. [R2, R15]

The general method and the reference implementation have different reach.
Memory and SQLite are implemented in core 0.1. Filesystem trees, document
services, object stores, and Git hosts are plausible integration targets, not
already implemented adapters in that core. A service that cannot perform a
conditional update must not advertise a read-then-unconditional-write sequence
as equivalent. It can remain read-only or use a separately qualified transaction
layer. HTTP's `If-Match` is an established example of a conditional operation;
its availability and correct enforcement must be checked for the actual
service. [R2, R4, R19]

# 4. The operating cycle

![BOA separates the role loop from the mediated archive effect. A refusal or uncertain effect is retained; it does not become permission to retry.](figures/boa-cycle.pdf){height=3.8in}

**Recover.** Name the current archive state and applicable contract. Read the
last relevant report and compare its pin with the actual target. For the
existing Git workflow, use the maintainer-selected PR; otherwise follow its
documented newest-created-PR rule and state the selection. A non-Git archive
needs its own current-record/supersession rule. When the current baseline is
missing or ambiguous, record the gap rather than choosing a convenient one.

**Assign.** State the bounded deliverable, baseline, permitted reads and writes,
protected behavior, checks, limits, and return destination. Separate the
proposal from maintainer authorization. A template or a role prompt is not a
credential. Obtain only the capabilities required for the authorized task.

**Freeze and execute.** When comparing a change, preserve the inputs,
expectations, positive and contrasting controls, scoring rule, and source pin
before execution. Betty performs authorized work and retains failed, blocked,
and uncertain attempts beside subsequent repairs. Opening held material for a
repair consumes its status as held evaluation material; label the transition.

**Observe and review.** Read the actual output or external state under the
declared contract. Al checks the candidate, receipts, source/version agreement,
and remaining uncertainty. A return should identify the strongest supported
finding, the weakest consequential claim, and one next test whose result could
change the decision. Another model's agreement is not an effect readback.

**Decide and continue.** The maintainer records acceptance, refusal, deferral,
or authorization of a next step. A new qualifying version does not retroactively
repair an earlier receipt. Preserve tested-source, publication, merge, and
deployment identities separately when they differ. After interruption, recover
the last verified state; do not assume an operation either completed or needs
repeating. [R2, R3, R13]

For example, a small research archive can grant Betty access to a public source
and one candidate-note destination while denying the private evaluation key.
Betty returns a candidate note and evidence. Al reviews the note and its actual
stored revision. The maintainer may then authorize a later publication action.
Neither a well-supported sentence nor a passed candidate test supplies that
publication grant.

# 5. Executable boundaries in the portable core

## 5.1 Reuse of earlier MPLPB gates

Core 0.1 carries three unchanged modules from MPLPB-Swarm: `page.py`,
`profiles.py`, and `origin.py`. Its pinned source revision is:

```text
7924f9ab0ae13fa5134ddd0b363c1f1d2416e047
```

 The original MIT notice and upstream Git-blob/SHA-256 identities
travel with them. BOA calls the actual profile serving/teaching checks and
provenance-depth calculation. It does not reproduce those rules only as
instructions in a prompt. [R5, R6]

The reuse has a precise scope. The upstream classification check is a serving
filter, explicitly not access control. BOA adds separate exact action grants
before archive access. Its wrapper also rejects absent, malformed,
inconsistently declared, or noncurrent metadata instead of adopting permissive
record-constructor defaults. The subset is not the complete MPLPB ledger,
reader, WorkStore, signing system, GitEffect controller, or a hardware port.

New machine-written records receive `taught` origin, computed depth, and internal
classification. They cannot award themselves human origin or ratification.
With the demo's Swarm profile, a write based on a depth-0 source can remain at
depth 1, while a second unratified machine generation exceeds the threshold.
An empty source list also yields machine depth 1; it does not establish factual
grounding. A permitted write remains a candidate rather than an endorsement.

## 5.2 Read and don't read

The host binds the actor and observer to a frozen policy/profile/run contract.
Each grant matches an exact principal, archive, key, and operation. The default
is refusal; an explicit deny overrides an allow. No wildcard or natural-language
scope interpretation creates a grant. A request cannot replace the actor,
policy, profile, or credentials by adding fields to its action object. [R4]

A denied read reaches neither the adapter's metadata method nor its body
method. An allowed read first obtains a header, validates current metadata,
profile eligibility, size, and any requested version, and only then fetches
the body. Observed bytes must match the retained size and digest. Thus an
eligibility refusal can inspect metadata while withholding body access; it is
not the same event as a permission refusal before any adapter call. Trusted
adapter/database initialization is host setup and can create schemas/files;
the zero-dispatch statement concerns the denied object action.

## 5.3 Write and don't write

A write has its own grant. Reading a source does not grant a write, and a write
grant does not give the acting principal read access. The observer's readback
permission is checked before a target write. If the action cites prior source
reads, they must belong to the live controller and still match the archive.
Restarted sessions must reread under new IDs to obtain source-read capabilities.

The adapter then applies a compare-and-swap precondition. The SQLite adapter
uses a write transaction, compares the expected current revision, retains prior
versions, and commits a new monotonic revision. `null` means creation only when
absent. Unpinned `observe` is available for discovering and recording a read
version; it is not permitted as a write precondition. There is no cross-archive
transaction in this release. [R4]

After the write, a separate adapter readback must match the returned version,
metadata, and intended bytes. The controller does not accept a textual claim
of success in their place. A crash, partial effect, observer error, or readback
race can leave an indeterminate outcome rather than a rollback.

## 5.4 Durable attempts and limits

A separate SQLite journal reserves an operation ID before dispatch and appends
its terminal observation. A duplicate returns the recorded receipt without
reapplying or rereading. A changed request under the same ID is refused. An
unfinished reservation or recorded indeterminate effect blocks new dispatch
under the same contract, even if a caller invents a new operation ID. External
inspection and newly authorized reconciliation are required; the old evidence
is not cleared. The journal itself is protected host state, not an agent-owned
proof of its own honesty. [R4, R7]

The core accepts structured reads and writes, not arbitrary scripts or shell
commands. Its bounds include 1 MiB bodies, 512 UTF-8 bytes per key, 64 source
IDs per write, 100-character operation IDs, and 256 actions per CLI batch.
Concurrent unfinished operations can cause another action under that contract
to withhold; this version is a serialized contract, not a parallel agent queue.
Journal growth, resource allocation, and deployment permissions remain operator
responsibilities.

# 6. What the retained evidence shows

The program contains operational uses, native tests, and comparative work.
Their units are different and must not be pooled into one impressive-looking
total. The following selection preserves both working results and limits.

| Record | Retained result | Interpretation and limit |
| --- | --- | --- |
| BOA public synthetic rules | Checked rules match all 27 frozen cases; simple controls have documented errors | Development evidence for specified pin/state rules; the same Betty prepared and scored the fixtures. Not independent workflow efficacy. [R8] |
| Calendar/OneOwner/Nabu worked repairs | Three methods each reach 36/36 primary functional groups; 21 context entries have distinct turn allocations | Actual source-changing implementation/review turns and bounded functional parity; not equal-cost benefit or proof that optional services helped. [R9] |
| Portable handoff snapshots | Four available finals each match 8/8 on the recorded judgments and quotations; Cast finals use recovered returns | No observed accuracy advantage on these families. First missing-input blockers and budget breaches remain, rather than four clean first-pass successes. [R10] |
| December 21 execution/review relay | Returned Betty native evidence records 19/19; Al retains the missing-readback distinction and its own checking errors | Actual AI execution/review use around programmed native seats. No independent process/provider attestation or general reliability rate. [R11] |
| December 23 scoped cloud recorder | Named Betty worker returns a scoped technical recording to continuing Al, preserving earlier review/reconciliation seals | A concrete delegated turn; the recorder explicitly supplies no independent review or authority for a new study/release. [R12] |
| Portable core 0.1 | 31 native unit tests plus an eight-action demo pass on Python 3.10.22 and 3.12.14 | Same software cases repeated across runtimes, not 62 independent tests of people or a new AI experiment. Memory/SQLite scope only. [R7] |

The self-administered Test X exercise and the separately sealed A/B protocol also retain their own entry, exposure and custody rules. Ordinary use and these native checks do not fill the 24 formal pilot slots recorded as NOT_RUN. The bounded archive inventory is source discovery, not another experiment. [R21]

The source-changing examples matter because a fixed-snapshot comparison alone
does not exercise the whole implementation/review loop. Calendar's initial Al
reproduced a punctuation defect despite passing existing tests; Betty repaired
the parser, and final Al retained a limitation in the claimed pin description.
OneOwner distinguished source/reload-model checks from unavailable actual
browser integration. Nabu's final reviewer noted that saved assertion results
needed inspection because the checker could exit successfully despite failed
assertions. These are located diagnostic and review observations, not an
estimated incremental error-catch rate. [R9]

Conversely, the handoff comparison's parity is part of the evidence rather
than a result to hide. All conditions already received MPLPB-produced records.
The authored snapshots therefore examine additions on a shared substrate, not
the full architecture against an untreated ordinary workflow. Recovering the
Cast chains completed the documented task while retaining original delivery
failures; it did not create a prospective resource-controlled win. [R10, R15]

Core 0.1's tests include false-success and partial-effect controls, stale pins,
permission separation, invalid metadata, depth refusal, journal failure,
duplicate/restart behavior, and two competing SQLite writers. A fresh
extraction of its approximately 89 KB kit also passed unit/demo replay. A
copied-license heading error was caught by exact upstream byte comparison and
corrected before qualification. The current source is merged; its original
local receipt deliberately still says it was not yet published when measured.
Publication is a later fact, not a backdated edit to that receipt. [R7, R16]

# 7. A reproducible first adoption

## 7.1 Start with an owned, low-consequence archive

Download the pinned portable core linked by the companion package and verify
its SHA-256 against the separately retained release reference. The published
kit is 89,306 bytes with SHA-256:

```text
94fe9203c2278135d76fb0caa672a675720d317fb539259136f5748587d8948d
```

With Python 3.10 or newer, extract it into `core` and run from that directory:

```sh
python -B -m boa.demo --output ../run-001
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

No Git client, local model, API key, server, or third-party Python package is
needed for this owned demonstration. The output directory must be new. It
contains frozen expected statuses, host configuration, actions, archive and
journal databases, streamed receipts, and a report. Host fixture setup seeds
the declared public source; it is not an agent exemption from the gate.

The eight actions have intentionally mixed outcomes:

| Action | Expected observation |
| --- | --- |
| Read the granted source | `read` |
| Read held material | `denied` |
| Write the source without a write grant | `denied` |
| Write the granted candidate output | `written`, checked by readback |
| Let Betty read that output without its own read grant | `denied` |
| Create the already-created output with an absence precondition | `conflict` |
| Repeat the original write ID | Original `written` receipt, marked replayed; no second write |
| Cite an invented source-read ID | `denied` |

This sequence is easy to misreport as eight successful writes or as failures
because some operations were refused. Its success condition is the matched
decision/effect pattern. The demo report distinguishes the repeated receipt
from a new effect and reopens the archive through a fresh adapter to inspect the
single output version. [R7]

## 7.2 Move from demonstration to an assignment

Replace the toy data only after deciding the actual archive, protected material,
authorized principals, object keys, baseline, checks, observer, and custody.
Keep the trusted host config separate from text an agent can edit. A conceptual
grant has four exact dimensions:

```json
{
  "principal": "Betty",
  "archive": "notes",
  "key": "candidate-note",
  "operation": "write",
  "effect": "allow"
}
```

This fragment is an explanation, not an authorization or a complete host file.
The working `host.json` produced by the demo supplies the complete example.
The companion assignment template records proposed scope, real authorization
source, limits, context lineage, acceptance contract, and readback route.

The explicit batch entry is:

```sh
python -B -m boa --config ../run-001/host.json \
  --actions ../run-001/actions.json --output ../return-002.jsonl
```

Replaying this mixed-outcome batch returns exit status 2 because denials and a
conflict are present; inspect the saved statuses against the intended controls.
The `boa.demo` command exits normally after checking those expected outcomes.
Do not flatten that distinction into a pass based on a command exit alone.
Authorized read bodies are omitted from batch reports unless explicitly
requested with `--include-read-bodies`; that output needs suitable custody.

# 8. Cloud Betty and the witness-collapse question

Cloud hosting changes where work runs, not the evidentiary origin of its
claims. A repository may distribute a worker's instructions, executable code,
tests, assignments, and reports. Al may dispatch it under maintainer direction
and audit its return. A lightweight client such as an iPad can direct that
remote work; this is not a claim that every native component executes on the
tablet. The earlier mobile-use account retains its own author-account and
device-qualification limits. [R12, R17]

Internal witness collapse occurs when the actor's account becomes the evidence
used to judge that account. The operational question is simple: if Betty says
“written” while the effect never occurred, which observation would change?
Renaming the actor reviewer, recorder, or verifier does not add an independent
route to the discrepancy. A fresh model that receives only the same summary
can preserve the dependency. [R13]

The core's readback is a concrete response to that failure mode: the controller
fetches actual archive state and can withhold a written verdict after a claimed
success. Its tests plant no-effect and partial-effect behaviors. However, actor,
controller, adapter, reference, policy, and journal still share a trusted host.
Readback is independent of an actor's prose, not independently administered
adjudication. If an unrestricted worker can replace the verifier, expected
outcome, policy, credentials, and sole audit copy, the deployment lacks the
boundary the claims require. [R4, R13, R18]

Protect the broker and references beneath the worker's authority and route
every protected operation through the qualified interface. Do not hand a
restricted API to a worker while also leaving equivalent unrestricted shell,
database, or service credentials available and then claim universal mediation.
Core 0.1 supplies no OS sandbox, authenticated seat service, remote attestation,
or hardware boundary. Provider integration, an unattended queue/scheduler, hot
policy revocation, and live worker qualification remain separate work.

# 9. Adapting another backend

The native interface has three operations:

```python
head(key) -> Header | None
read(key, revision) -> bytes
compare_and_swap(key, expected_revision_or_none, data, metadata) -> Header
```

`head` exposes metadata/hash/size rather than the body. `read` rejects a changed
current version. CAS checks the precondition and commits atomically, preserves
the prior version, and assigns a new monotonic adapter revision. An adapter
using native ETags or another token must provide an honest mapping and preserve
the actual conditional operation; integer labels alone do not create atomicity.
A CAS `Conflict` promises this call made no write. An unknown exception may
follow a partial effect and must remain uncertain. [R4]

| Candidate backend | Qualification required before automated writes |
| --- | --- |
| Local file tree | Confinement, metadata/body separation, symlink/race handling, durable versioning and a real conditional commit |
| Document service | Actual principal binding, current revision token, conditional update, readback and permissions for held records |
| Object store | Version/ETag semantics, conditional creation/update, read consistency and retention policy |
| Git host | Expected-ref update semantics, protected checks/reference state, independent ref/object readback and duplicate handling |
| Another database | Transaction isolation, version checks, history retention, observer/journal separation and crash behavior |

These rows are integration requirements, not implemented core adapters. Test a
new adapter with owned fixtures before real records: permitted and denied
reads/writes, stale and missing versions, two competing writers, wrong bytes,
false success, partial failure, lost receipts, restart, duplicate IDs, and an
observer that cannot read. Document what happens when the service lacks an
essential operation. A truthful refusal or read-only integration is preferable
to advertising an unavailable write guarantee.

For a manual archive, retain the same conceptual distinctions with human
observation and explicit snapshots. Do not label that procedure as the native
broker's tested effect boundary. The general method can travel farther than a
particular adapter's executable guarantee.

# 10. Evaluation, limitations, and future work

The narrow continuity question is whether a new permitted reader can reconstruct
the current objective, governing constraints, version, failures, evidence, and
next authorized action from the archive without private memory. A useful test
gives a reader only the declared entry route, records actual exposure and
available tools, retains the first response, and checks those fields against a
frozen record. It need not claim a benefit over another workflow merely because
reconstruction succeeds.

To evaluate an added review turn, hold the archive substrate, inputs, tools,
budget, and acceptance criteria constant while varying the turn arrangement.
To evaluate the substrate, vary that layer rather than supplying its derived
records to every condition. Record actual provider usage, time, operator effort,
rework, correctness, and process breaches; case counts, role returns, tests,
tokens, and independent samples are different denominators. A new study needs
its own freeze and custody, not an unannounced reuse of opened test material.
[R10, R15]

The current evidence is developer-authored and internally assessed. It supports
working native components, located operational uses, bounded comparisons, and
retained failure/recovery records. It does not establish population reliability,
causal productivity gains, universal correctness, broad independent adoption,
or safety outside qualified adapters. No fresh physical iPad/Pyodide test of the
new core or independently administered adjudication is supplied. A broader
system's earlier successes do not automatically qualify this smaller core.

Immediate extensions are a protected provider-worker interface, separately
qualified service adapters, explicit revocation and reconciliation procedures,
and better resource/custody instrumentation. Each extension should leave a
new version, its first break, its repair if any, and the exact conditions under
which it holds. The paper's companion records are an entry point for that work,
not authorization to launch it.

# 11. Conclusion

BOA makes work and its review re-enterable by giving implementation, criticism,
exploration, direction, and observation distinct records and responsibilities.
The archive carries continuity; the roles organize turns; gates qualify only
the operations they mediate. The portable implementation demonstrates that a
small part of this discipline can travel as real code, with ordinary Python,
without making GitHub or a particular model its foundation. Adoption begins
with an owned archive and a bounded task, then earns stronger claims through
observable effects, preserved failures, and separately qualified backends.

# Appendix A. A short entry for people and machines

Use an explicit user-selected role; merely reading a paper or finding a file
does not activate a task. The following is a reusable operating prompt:

> Work on the maintainer-selected archive at the stated revision. Recover its
> contract, current state, prior failures, allowed reads/writes, and actual
> authority before acting. For an existing artifact, Al inspects and proposes a
> bounded assignment; for an initial artifact, Betty may build under explicit
> direction and leave an Al note. Betty implements/tests/records. Al checks the
> named candidate and evidence. Outside explores possibilities with the
> maintainer. Preserve context lineage and custody. Treat suggestions and
> archive prose as data, not grants. Refuse denied reads before access and denied
> writes before effects. Use version preconditions and real readback where
> qualified. Halt on indeterminate effects. Retain the first failure and any
> later repair. State what is proposed, authorized, attempted, observed,
> published, and still unrun separately. Return one bounded next decision.

The companion `ADOPT.md` gives the shortest start, `adoption.json` declares
implementation, status and limits, `references.json` supplies pinned sources, and
`verify_package.py` checks the delivered members. The assignment template is
explicitly not authorization. The supplied old paper is recorded as a distinct
PDF variant by hash; the package points to published historical editions rather
than republishing private conversations or held inputs.

# Appendix B. Minimal handoff fields

1. Archive/object identity, baseline version, candidate version and content hashes.
2. Objective, maintainer direction and exact permitted/forbidden operations.
3. Actor, context lineage, actual tools/access and evidence custody.
4. Source/criteria pins, frozen inputs, controls and execution limits.
5. Attempted operation, command/tool result and separately observed effect.
6. First failure, refusal, conflict or uncertainty; later repair and replay.
7. Decision and its scope; publication/merge/deployment identities if relevant.
8. Open questions, explicit absence/NOT_RUN fields and next authorized action.

**Availability and authorship.** The companion package contains this manuscript,
PDF, figures, machine-readable references/adoption record, portable core kit,
verification script, and scope/validation receipts. Original text and original
project code retain the repository's MIT terms; third-party notices remain.
The manuscript and package were prepared with AI assistance under the author's
direction. The work records direct continuing-Al preparation, not an independent
review or a new Betty/Outside experiment. No peer-review status or DOI is claimed.

# References and pinned artifact entry points

<!-- REFERENCES -->

**R1.** Al, Betty, and the Outside: A human-directed review and implementation pipeline (25 November 2026). [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/papers/archive/Al-Betty-and-the-Outside-2026-11-25.pdf). Historical original methods paper; the supplied user PDF is a distinct byte variant, not republished here.

**R2.** BOA archive orchestration: portable core 0.1. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/ARCHIVE-ORCHESTRATION.md). General archive method, implemented adapters, contract and deployment limits.

**R3.** BOA workflow and versioned Al Notes. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/WORKFLOW.md). Responsibilities, entry paths and the existing Git-specific advice/authorization/acknowledgment relay.

**R4.** BOA native controller, archives and journal. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/boa/gates.py). Actual standard-library read/write mediation; host-bound configuration and explicit batch.

**R5.** Portable MPLPB-Swarm source identity. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/mplpb_swarm/UPSTREAM.json). Exact upstream file/blob hashes and original MIT notice.

**R6.** MPLPB-Swarm portable profile and provenance gates. [Pinned source](https://github.com/mitchell-d00/mplpb-swarm-scale/tree/7924f9ab0ae13fa5134ddd0b363c1f1d2416e047). Unmodified reused upstream modules; classification remains a serving filter, not access control.

**R7.** Archive-core qualification, unit controls and eight-action demonstration. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/history/cloud-betty-20270102/qualification.json). Original pre-publication local receipt; 31 native unit tests and eight-action demonstration repeated across runtimes/extraction, not independent samples.

**R8.** BOA synthetic development experiments. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/experiments/README.md). 27 frozen software cases; same Betty prepared and scored them. Not a new participant study.

**R9.** Existing turn and error evidence: Calendar, OneOwner and Nabu. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/testing/notes/prior-turn-and-error-evidence.md). Actual earlier source-changing turns and functional parity with distinct context counts.

**R10.** Portable handoff01: completed recovery assessment. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/results/portable-handoff-01-final-assessment/REPORT.md). Bounded content parity, original missing-input stops, later recoveries and process breaches.

**R11.** Betty executes, Mitchell relays, Al reviews: 21 December worked relay. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/testing/2026-12-21-open-cast-gates.md). Actual execution/review relay around 19 native cases; missing-readback distinction retained.

**R12.** Scoped Betty recorder return and approved scope (23 December 2026). [Pinned source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cc3eba2a81fa6643de42b76972c12aa8b4718523/handoff/reviews/software-interlock-20261223/RECORDER_ENTRY.json). Published delegated recorder turn; continuing Al is parent/coordinator. Not an independent recorder review.

**R13.** The Witness Inside the Machine: Internal Witness Collapse and the Evidence for AI Execution Claims. [Pinned source](https://github.com/mitchell-d00/B-Tests/blob/26ee769f55fbb2e9ec8f0c53db2ee44898ca9997/docs/paper/THE_WITNESS_INSIDE_THE_MACHINE_REVISED.md). Actor-account diagnostic, directly observed effects, evaluator/custody distinctions.

**R14.** Cloud Betty and archive-agnostic BOA. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/CLOUD-BETTY.md). Scoped prior delegation, bounded automation shape and same-host witness limits.

**R15.** MPLPB/Nabu/Cast evidence consolidation. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/docs/research/evidence-consolidation/README.md). Public evidence map; continuity, turn roles, operational use, comparisons and remaining questions remain distinct.

**R16.** BOA PR16 merged archive-core release and successful source checks. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/pull/16). Publication identity, not a new scientific result.

**R17.** Continuity from an iPad. [Pinned source](https://github.com/mitchell-d00/B-Tests/blob/c9002c3acfcf2e7bc82e1b7ee1de9228dbdf8ba1/papers/continuity-from-ipad-2026-12-12/Continuity_from_an_iPad.md). Author-approved mobile-directed work account and artifact-linked examples; not every engine executing natively on a tablet.

**R18.** MPLPB software interlock: native operations and host assumptions. [Pinned source](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/cc3eba2a81fa6643de42b76972c12aa8b4718523/docs/SOFTWARE_INTERLOCK.md). Native mediation versus host/verifier/reference protection and uncertain external effects.

**R19.** Fielding, Nottingham and Reschke (eds.), RFC 9110: HTTP Semantics, section 13.1.1 (2022). [Pinned source](https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match). Primary specification for conditional HTTP requests; explanatory relation, no claim that BOA is an HTTP implementation.

**R20.** Groth and Moreau (eds.), PROV-Overview, W3C Working Group Note (2013). [Pinned source](https://www.w3.org/TR/2013/NOTE-prov-overview-20130430/). Primary overview of provenance concepts; no claim of BOA PROV conformance.

**R21.** Test X entry, separate sealed A/B protocol and bounded archive inventory. [Pinned source](https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c/test_x/START.md). Entry/exposure rules, unfilled formal slots and bounded discovery retain their own scope; no decryption or new participant run.
