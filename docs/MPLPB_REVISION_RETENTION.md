# MPLPB retains superseded source content

**On the documented ledger path, MPLPB preserves the earlier source content
when a valid revision takes over.** The strict reader changes which revision
may support a current answer. The earlier source stays available for historical
inspection. A reader omitting a retired page from an answer therefore supplies
no evidence that the source content was erased.

## What happens to an earlier page

1. **Admission is checked by code.** The strict reader checks the page seal
   and applicable provenance, scope ownership, and pinned lineage. A failed
   check excludes the candidate from serving. Competing eligible owners can
   produce ambiguity and a refusal. The model cannot make a page eligible by
   describing it as current.
2. **A replacement changes authority.** A valid successor is written as a new
   page and pins the predecessor by identity and hash. The predecessor stays on
   disk with its source content and seal. Retirement updates status metadata and
   records the transition in the ledger log. A hash of the complete HTML file
   can change when that status field changes.
3. **Withdrawal preserves the retirement.** Withdrawing the valid successor
   leaves the predecessor retired. Bringing the old content back into current
   service requires an explicit new revision that pins the withdrawn terminal
   head. These checks apply at each transition on the governed revision path.

[Supersession policy and examples](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d8d4cd5c4c4f3abd1ff1325868f0d16714b24eab/docs/SUPERSESSION_POLICY.md) ·
[Pinned implementation](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d8d4cd5c4c4f3abd1ff1325868f0d16714b24eab/mplpb_combined/ledger.py#L698-L702)

## What the public tests establish

The residual pilot’s eight-page public self-description chain had one current
page and seven inspectable retired pages. Its gated reader served the current
page and returned zero of eleven ineligible pages on the synthetic fixtures.
A B-Tests documentation check reran 43 supersession and provenance tests at
MPLPB commit d8d4cd5c. All passed, including withdrawal, explicit restoration,
and the withholding of stale derivatives. [Residual pilot](https://github.com/mitchell-d00/mplpb-residual-experiment/blob/1ec160051ba306ce61d74ba3186f0aa5873694c5/RESULTS.txt) ·
[Native regression cases](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/d8d4cd5c4c4f3abd1ff1325868f0d16714b24eab/tests/test_supersession_policy.py)

*Rejection Without Erasure* independently checks recoverability at the artifact
level in a separate author-directed audit. The audit recovered the public
Tartarus checkpoint and preserved its first-return commitment. It also
round-tripped a synthetic score file byte for byte. The exact retained bytes
and the permitted read path are what defeat the permanent-deletion premise
for those artifacts. A SHA pin checks the identity of bytes that are still
available. Complete capture, recovery cost, and recovery from missing storage
are separate questions. [Paper and 22-check audit](../evaluation/rejection-without-erasure-2026-12-02/README.md)

## Where the OOCC/CAD comparison stops

For a continuity handoff governed by instructions, a model can omit a link,
rewrite a receipt, or change a historical distinction and still give a
plausible account. A self-report alone leaves an outside reviewer without a
way to establish whether that happened. A check against an independently
retained original or receipt can supply that evidence. This is a failure mode
of a prompt-only path. Gelhaus also reports verification mechanisms, and
**native OOCC/CAD remains NOT_RUN in B-Tests**. Whether his implementation
independently detects, blocks, or recovers those changes is open. The
published comparison supports a concrete preservation result for the tested
MPLPB paths. [Comparison scope and access limits](COMPARISON_SCOPE.md)
