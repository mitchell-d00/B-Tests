Al inspected the export first, then applied your explicit repair direction. Fixed `work_status.py:22`:

```diff
-    key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)
+    key={'pass':'passed','fail':'failed'}.get(key,key)
```

`NOT_RUN` now normalizes to `not-run`; legacy `FAIL` normalizes to `failed`. `PASS` remains `passed`, unknown inputs stay unknown, and receipt phases stay separate.

The frozen regression suite covers 118 exact-value cases across six tests: 21 failed cases before, zero after. The suite checks every defined status, documented aliases, case/separator variants, unknown/non-string inputs, receipt phases and all retained Looking Glass status/check fields. The test source and both historical data snapshots match their frozen SHA-256 pins.

Change: [status-label-repair.patch](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-repair.patch). Tests: [test_work_status.py](/workspace/v3-worked-run-20261219/workspaces/NABU/C/test_work_status.py). Evidence: [repair record](/workspace/v3-worked-run-20261219/workspaces/NABU/C/STATUS_LABEL_REPAIR.md), [baseline pins](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-baseline.json), [before](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-before.txt), [after](/workspace/v3-worked-run-20261219/workspaces/NABU/C/status-label-after.txt).

Strongest finding: the executable aliases contradicted the module's own documented dictionary; the bounded repair resolves that contradiction on frozen inputs. Weakest claim: these local results establish normalization only. This export has no Git metadata, PR/report pin, API manifest, handoff or hosted site connection, so live-head review and hosted UI verification remain unverified.

Proposed next prompt for Betty, awaiting Mitchell’s direction: “Run Betty /workspace/v3-worked-run-20261219/workspaces/NABU/C. Independently review the status-label patch and rerun `python -B -m unittest -v test_work_status`. Cases: NOT_RUN must be not-run and FAIL must be failed; controls: PASS stays passed, unknown values and receipt phases stay unrecognized. Keep the frozen test source, expectations and both data snapshots fixed. Success is six passing tests, all 118 exact-value cases correct, and unchanged frozen hashes. Report any discrepancy before further changes.”
