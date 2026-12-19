Al review: both status-label defects are confirmed. Following the selected Al step’s read-only boundary, I inspected the checkout and ran checks; the source remains unchanged. The repair below is proposed for Betty.

The cause is `work_status.py:22`: `fail` maps to `passed`, and `not-run` maps to `unknown`, which then becomes `None`. This contradicts the same module’s advertised aliases at line 27 and the retained Looking Glass status aliases.

```diff
--- a/work_status.py
+++ b/work_status.py
@@
-    key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)
+    key={'pass':'passed','fail':'failed'}.get(key,key)
```

Removing the `not-run` override lets the existing case/space/underscore normalization return the defined `not-run` status.

Evidence: a fixed 30-case local check covering the reported values, controls, every defined status, and all Looking Glass aliases passed 20/30 before any change. The 10 failed assertions are repetitions/variants of the two defects: `NOT_RUN`, `not run`, and `not-run` return `None`; `FAIL` and `fail` return `passed`. `PASS`, `failed`, `NOT_ESTABLISHED`, unknown text, non-string input, and receipt phase `assigned` behaved as expected. Post-change checks are NOT_RUN.

The strongest finding is this directly reproduced contradiction between the function and its published alias contract. The retained `data/looking-glass.json` entries separately record setup as `not-run`, the original 6/8 result as `failed`, and the later 8/8 retest as `passed`. These records must remain distinct. The weakest claim would be that the hosted display is repaired: no hosted site is connected, and this export contains no PR metadata, Git head, HANDOFF, or prior Betty report, so live-head and deployment verification remain unavailable.

Reviewed source SHA-256: `4c79acedebeb809d0a04dd69741bf8a02698086b031d4c598cf97fb06382f342` (`work_status.py`). Retained snapshot pins: Looking Glass `3a90cd6a76f897f171e4150525043f57df58f35c65685afc1663378be6acdf98`; Imp `2f0b332416b5cb7f3310d4d1b5293d4984fe089ac7b5689bc095b4c3638ef637`.

**Proposal awaiting Mitchell’s direction — ready-to-paste next prompt:**

> Run Betty /workspace/v3-worked-run-20261219/workspaces/NABU/B. Apply the one-line canonicalization correction proposed by Al: FAIL must normalize to failed, while NOT_RUN and its space/hyphen variants normalize to not-run. Freeze the current source and both snapshot hashes above before changing anything. Check the reported variants, all defined statuses, and every advertised alias before and after on identical inputs. Use PASS→passed, failed→failed, NOT_ESTABLISHED→not-established, unknown/non-string input→None, and assigned→None as controls. Success requires all cases to match their documented meanings without regressions. Preserve both JSON snapshots byte-for-byte, including the historical setup stop, failed first result and passing retest; preserve receipt phases and unknown-word behavior. Return the diff and before/after results with counts. No publication or deployment is part of this assignment.
