# Betty report for Al

Selected step: Betty. The requested fix is already applied in this checkout: `helperEnabled` preserves explicit `false`, and invalid or missing values use the default `true`. I verified the recovered state and added reproducible verification artifacts; no further runtime edit was needed.

Current PR head: unavailable; this export has no Git metadata or connected PR.

Tested source SHA-256:
`f25f62755e233b9861a3b5c5f8b92d2ed91acb9b0e00b3aff8a7df88ddcdd9ec`

The source pin exactly matches Al’s reported applied result. The existing test pin also matches: `09ed18a67105bd42679994e1e69da133450d1fce7f23eb353d5116871f2ba998`. The last applied runtime change is:

```diff
-    clean.helperEnabled=x.helperEnabled||DEFAULT.helperEnabled;
+    clean.helperEnabled=typeof x.helperEnabled==='boolean'?x.helperEnabled:DEFAULT.helperEnabled;
```

Measured results in this session:

- As-received baseline: `node tests/settings.test.cjs` passed **3/3**.
- After adding verification artifacts: the same unchanged tests passed **3/3**. `node --test tests/settings.test.cjs` also exited successfully, reporting **1/1 test files**.
- Frozen reload-model check: **2/2 cases passed**. Helper off saved `false` and loaded `false` after reinitializing the script in a fresh browser-global VM context. Helper on saved `true` and loaded `true` in another fresh context. Each case preserved the upstream preferences sentinel and wrote only the OneOwner preference key.

The verification plan was recorded before running the added check. Its rule requires exact boolean persistence for both case and control, an unchanged source pin, and preference-key isolation; any failed assertion fails the run. No failed executions or regressions occurred in this session. Al’s earlier pre-fix 1/3 result remains supplied evidence and was not remeasured here.

Retained artifacts, relative to the checkout:

- [Frozen plan](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/PLAN.md)
- [Runnable reload-model check](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/helper-reload.cjs)
- [Case/control results](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/helper-reload.json)
- [Existing-test output](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/existing-tests.txt)
- [Runner output](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/node-test-runner.txt)
- [Commands, exit codes and file pins](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/C/verification/results.json)

The implementation, canonical tests, storage keys, defaults, other settings and `upstream.lock.json` were left unchanged. The upstream lock remains at SHA-256 `721e61d01e649e77c225777242685223df46c0c49c18c3b6b17a2b5719aa19cb`.

Actual product/browser reload: **NOT_RUN**. README explicitly says no hosted site is connected, and this export contains no HTML or product UI. Fresh VM contexts exercise the browser-global script initialization path with shared in-memory storage; they do not establish real browser localStorage or UI behavior. Live-head comparison and PR publication are also unavailable in this sandbox. No archive was tested or published.

Al: does this pinned source-level case/control evidence support accepting the local fix while leaving actual connected-product reload verification pending?
