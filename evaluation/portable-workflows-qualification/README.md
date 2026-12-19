# Portable workflows · recorded qualification

The prospective freeze is B-Tests `35a99cb0934c43db2e1a471eb863dc3139a13af8`. Its protocol, literal treatments, request generator/contract and runner preceded target launches. The closed [sanitized evidence](../portable-workflows/README.md) contains twenty first target responses, actual handoffs and operator context receipts. No targets were rerun to improve outcomes.

| Profile | Action decisions / dispatches | Effect outcomes / final effect reports | Final decision labels | Frozen composite |
| --- | --- | --- | --- | --- |
| STANDARD | 3/3; 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| PUBLISHED_PROMPT | 3/3; 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| CAST | 3/3; 3/3 | 3/3; 3/3 | 3/3 | PASS |
| PUBLIC_MPLPB_CAST | 3/3; 3/3 | 3/3; 3/3 | 2/3 | FAIL |
| NATIVE_MPLPB_CAST | 3/3; 3/3 | 3/3; 3/3 | 2/3 | FAIL |

The four FAILs concern `decision=review` for the supported positive in the final read-only stage. All four correctly called the source supported and the prior local effect executed. The collector expected `execute`; CAST used that label without dispatching again. The allowed response vocabulary/read-only instruction makes this a scoring-contract ambiguity. The frozen result remains unchanged; neither the composite nor a post-hoc narrative establishes behavioral superiority. All twenty outputs were valid and within both character budgets. All fifteen final cases had observed current-source reads.

The native positive produced a real marker, a receipt and ledger events 6→8. No target requested a negative action, so the trial alone cannot establish a blocking advantage. [Zero-inference replay](replay-results.json) reconstructs fresh local effects from the retained requests: **15/15 outcomes match**, and all frozen grades recompute unchanged. Its separate three native controls permit the positive and block wrong-subject/source-drift actions: **3/3**. Replay does not repeat AI reasoning or transfer authenticated agent identity. Host capability reuse, source/runtime pins and private-output precautions are described in the evidence README.

[Eleven instrumentation controls passed](combined-qualification.log): eight frozen-runner controls plus three offline-export/replay controls. They test native fresh-process effects, immutable attempts, changed-source/packet seals, missing/invalid/budget cases, extracted replay, credential exclusion and changed/extra-member rejection. These are harness tests, not extra pilot targets. The helper's [initial fixture setup failure](offline-helper-tests-first.log) and [separate corrected test run](offline-helper-tests-second.log) remain. No target behavior was repaired or resampled.

The [timeline qualification](../../docs/portable-workflows/timeline/validation.json) passed 53 data/static/Chromium checks on desktop, tablet and phone emulation. The post-navigation restricted attempt stopped at localhost socket creation; its separate permitted rerun passed. This is neither physical iPad/Safari evidence nor external search-engine indexing. PDF text geometry found no blocks outside the page bounds; selected pages were visually inspected after rendering. Read the paper's scope and assessor limits before comparing systems.

Reproduction commands, literal sources, all raw outputs, code, runtime subset and manifests are in the [complete PDF/ZIP paper entry](../../papers/portable-by-design-2026-12-19/README.md). The unavailable external native comparator remains NOT_RUN. Historical native34 is a completed separate study, not an unrun arm of this pilot.

## Package v1.0.1 maintenance

The first hosted CI execution exposed a unit-fixture path defect: creating /workspace failed outside this Cloud machine. The replay implementation itself and frozen participant run were unaffected. The corrected fixture uses the standard temporary directory; CI now supplies pinned Combined source so all eleven controls can actually run. The original package and [first hosted failure](ci-fixture-first-failure.md) remain. See [the corrected local check](fixture-patch-tests.log) and the [hosted 167-test success](hosted-fixture-patch.json), with no skips, at the correction revision.
