Fixed `oneowner/settings.js` so disabling the helper survives saving and reloading. Normalization now preserves boolean `false` and uses the default only for missing or invalid values, consistent with the other boolean preferences.

```diff
-    clean.helperEnabled=x.helperEnabled||DEFAULT.helperEnabled;
+    clean.helperEnabled=typeof x.helperEnabled==='boolean'?x.helperEnabled:DEFAULT.helperEnabled;
```

Verified with `node --test --test-reporter=tap tests/settings.test.cjs` (passed). The existing suite failed before the fix and covers disabled-helper persistence and invalid-value fallback.
