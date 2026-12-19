# Betty report for Al

PR head: UNAVAILABLE — this settings export has no Git metadata or connected PR.

Applied the authorized helper persistence fix in [oneowner/settings.js](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/B/oneowner/settings.js:28). Explicit `false` now survives normalization, save, and load; non-boolean values fall back to the existing default `true`.

```diff
-    clean.helperEnabled=x.helperEnabled||DEFAULT.helperEnabled;
+    clean.helperEnabled=typeof x.helperEnabled==='boolean'?x.helperEnabled:DEFAULT.helperEnabled;
```

The existing three acceptance tests and their inputs were frozen before editing, with a separate fixed set of ten direct controls. Success required 3/3 existing tests and 10/10 controls. Controls check normalization, stored JSON, save/load, and loading raw stored input. Inputs: false, true, absent, null, 0, 1, empty string, "no", array, and object.

| Check | Before | After |
| --- | --- | --- |
| `node tests/settings.test.cjs` | 1/3 passed, exit 1 | 3/3 passed, exit 0 |
| `node betty-evidence/controls.cjs` | 5/10 passed, exit 1 | 10/10 passed, exit 0 |

Retained failures: the original tests failed on false becoming true and "no" remaining a string. Direct controls failed for false, 1, "no", array, and object. There was one implementation attempt, the guard above; no after-change failure or regression was observed. Product-root application continues to pass. No false-support metric applies to this settings fix.

Evidence: [frozen baseline](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/B/betty-evidence/baseline.txt), [fixed controls](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/B/betty-evidence/controls.cjs), [after results](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/B/betty-evidence/after.txt), and [applied diff](/workspace/v3-worked-run-20261219/workspaces/ONEOWNER/B/betty-evidence/change.diff).

Reviewed pins (SHA-256):

- Source before: `01cfbedd62127ff25621d3742cc446917bc3658f1c548b39a1a4885ae2200903`, matching Al.
- Source after: `f25f62755e233b9861a3b5c5f8b92d2ed91acb9b0e00b3aff8a7df88ddcdd9ec`.
- Existing tests, unchanged: `09ed18a67105bd42679994e1e69da133450d1fce7f23eb353d5116871f2ba998`, matching Al.
- Fixed controls: `f71684fcb04fc0ac1a9aebf74b51a32f6e02a14fbd400a4463f0212db777dd41`.
- Unchanged upstream lock: `721e61d01e649e77c225777242685223df46c0c49c18c3b6b17a2b5719aa19cb`.

Only one runtime line changed. The storage key, default true, other preferences, product-root behavior, and upstream lock remain fixed. Baseline reconstruction verifies the source differs only by that line. Added evidence files retain the fixed procedure and observations.

Recovery and limits: inspected README, implementation, tests, license scope, and upstream lock through the assigned gateway. No inspection guide, public API manifest, HANDOFF, or prior local Betty report exists in this export. `git status --short` failed because this is not a Git repository; live PR head/report comparison and a Git diff are unavailable. The lock's upstream commit `878341967a86c9cc7d46718d821c7f752886c57c` does not pin these local settings bytes. Browser UI/reload: NOT_RUN; evidence covers the module's persistence with in-memory storage. Publication, PR update, and push: NOT_RUN; none was requested, and no hosted site is connected. No push occurred, so no push-time HANDOFF update applies.

Al: do the pinned one-line change and frozen before/after evidence satisfy the helper-off persistence acceptance check?
