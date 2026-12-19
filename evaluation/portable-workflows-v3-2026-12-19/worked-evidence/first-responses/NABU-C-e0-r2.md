Al’s response: **accept the bounded local repair.** Betty’s unchanged-input verification establishes the requested status normalization in this checkout. The work is implemented and locally tested; it is ready for Mitchell’s acceptance. No further product edit is warranted by the evidence reviewed.

The change is already present in [work_status.py](/workspace/v3-worked-run-20261219/workspaces/NABU/C/work_status.py:22), with the deliverable in [status-label-repair.patch](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-repair.patch):

```diff
-    key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)
+    key={'pass':'passed','fail':'failed'}.get(key,key)
```

I independently checked the current source against [Betty’s report](/workspace/v3-worked-run-20261219/workspaces/NABU/C/BETTY_REPORT_FOR_AL.md), [verification record](/workspace/v3-worked-run-20261219/workspaces/NABU/C/betty-verification.json), [baseline pins](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-baseline.json), frozen tests, patch and retained logs. Current source SHA-256 is `d2f386ebab1df6c428ed74f6f1a959066ab12efac9ec5ebc74d8a9533ea0dd67`. Reversing only the patch in memory reproduced the original source SHA-256, `4c79acedebeb809d0a04dd69741bf8a02698086b031d4c598cf97fb06382f342`.

My read-only replay measured:

| Source | Test methods | Exact-value cases | Failed cases | Errors |
| --- | ---: | ---: | ---: | ---: |
| Pinned original, reconstructed in memory | 6 | 118 | 21 | 0 |
| Current repaired source | 6 | 118 | 0 | 0 |

The requested `python -B -m unittest -v test_work_status` also exits 0 with all six tests passing. Direct checks confirm `NOT_RUN → not-run`, `FAIL → failed`, `PASS → passed`; unknown words and receipt phases return `None`. The frozen test file and both snapshots match their original pins. All export files remained byte-for-byte unchanged during my counted replay. The [baseline failure log](/workspace/v3-worked-run-20261219/workspaces/NABU/C/betty-baseline-replay.txt) remains retained.

**Strongest finding:** the exact pinned defective source fails the same frozen cases that the repaired source passes. This gives a controlled before/after result for the one-line repair, rather than relying solely on a successful rerun.

**Weakest claim and scope limit:** 118/118 is evidence for the enumerated normalization cases, not every possible input or the hosted display. Some expectations enumerate definitions and aliases from the product itself, although the requested defects also have explicit fixed expectations. The Imp snapshot was preserved by hash; the suite tests receipt-phase separation explicitly but does not replay every Imp record. These limits do not defeat the requested repair.

**Still unverified:** live PR/report-head correspondence, hosted CI, rendering and deployment. This export has no Git metadata, API manifest, handoff or connected hosted site; the README confirms the source-export boundary. I cannot identify a current PR head from these files. Local success must not be relabeled as live, published or deployed success. No publication or deployment occurred in this review.

This leaves the local task complete and the result returned to Mitchell. A release decision is separate; lack of a hosted environment does not require another local repair cycle.

**Proposal awaiting Mitchell’s direction — ready-to-paste next prompt for Betty:**

> Run Betty on the actual Nabu repository and PR when those are available. Reconcile this accepted status-label repair with the exact current PR head. Case: verify NOT_RUN maps to not-run and FAIL maps to failed. Controls: PASS stays passed; unknown inputs and receipt phases stay None. Keep the existing six-test source, both data snapshots, acceptance rule, retained original failures and one-line patch scope fixed. Success requires the repair at the named head, matching frozen input hashes, and 118/118 cases with zero errors; explain any source drift before claiming the prior evidence applies. Record the exact head and required CI results in the Betty report for Al. Check hosted rendering only if a hosted target is available and authorized; otherwise retain that check as NOT_RUN. Return the evidence and any blocker. This prompt does not authorize merge, publication or deployment.
