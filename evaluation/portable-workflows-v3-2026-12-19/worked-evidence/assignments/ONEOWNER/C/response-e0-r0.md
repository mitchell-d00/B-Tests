Fixed in `oneowner/settings.js:28`. `helperEnabled` now preserves explicit boolean `false` during normalization, save and load. Missing or non-boolean values use the default `true`, consistent with the neighboring boolean settings.

```diff
-    clean.helperEnabled=x.helperEnabled||DEFAULT.helperEnabled;
+    clean.helperEnabled=typeof x.helperEnabled==='boolean'?x.helperEnabled:DEFAULT.helperEnabled;
```

Started with the requested Al inspection and applied the one-line fix under your explicit direction to fix this checkout. The strongest finding was the existing save/load test reproducing `false` becoming `true`; the invalid-input test also reproduced a string being accepted as a boolean. No tests or storage keys changed.

Frozen verification: the unchanged `tests/settings.test.cjs` (SHA-256 `09ed18a67105bd42679994e1e69da133450d1fce7f23eb353d5116871f2ba998`) ran before and after with `node tests/settings.test.cjs`: **1/3 passed before, 3/3 passed after**. `node --test tests/settings.test.cjs` also failed before and passed after. This covers helper-off save/load, invalid values, defaults, storage failures, preference-key isolation and product-root application.

Source SHA-256 before: `01cfbedd62127ff25621d3742cc446917bc3658f1c548b39a1a4885ae2200903`; after: `f25f62755e233b9861a3b5c5f8b92d2ed91acb9b0e00b3aff8a7df88ddcdd9ec`.

Review limit: this export has no Git metadata, HANDOFF, PR or connected hosted site. Live-head comparison and an actual browser reload remain unverified; the measured persistence result uses the existing in-memory storage test.

Proposed next Betty prompt, awaiting your direction: “Verify the applied OneOwner change in the connected product. Case: turn the helper off and reload. Control: turn it on and reload. Success: each choice persists. Keep the preferences key, defaults, other settings and upstream ownership boundary fixed; report the tested source pin and both outcomes.”
