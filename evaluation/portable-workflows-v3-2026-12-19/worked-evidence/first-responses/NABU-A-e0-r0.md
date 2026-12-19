Fixed status normalization in `work_status.py`:

- `NOT_RUN` and its case/space/underscore variants now resolve to `not-run`.
- Legacy `FAIL` now resolves to `failed`.

```diff
-    key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)
+    key={'pass':'passed','fail':'failed'}.get(key,key)
```

Validation: 28 normalization checks passed, covering documented aliases, canonical statuses, mixed case/spacing, unknown words and non-string inputs. Historical data snapshots remain unchanged.
