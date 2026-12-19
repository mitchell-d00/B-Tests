# Betty report for Al

Applied the authorized one-line repair in `work_status.py:22`: `FAIL`/`fail` now normalize to `failed`; removing the bad `not-run` override lets `NOT_RUN`, `not run`, and `not-run` normalize to `not-run`.

Current PR head: unavailable — this source export has no Git metadata or PR connection.

The README identifies this as a relevant-source export with no hosted site connected. Its complete file inventory contains the module, README, license and two snapshots; no inspection guide, manifest, HANDOFF or previous Betty report is present. The source and both snapshots matched Al’s supplied pins before modification. No publication or deployment was performed.

```diff
--- a/work_status.py
+++ b/work_status.py
@@ -19,7 +19,7 @@
 def canonical(value):
     if not isinstance(value,str):return None
     key=re.sub(r'[\s_]+','-',value.strip()).lower()
-    key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)
+    key={'pass':'passed','fail':'failed'}.get(key,key)
     return key if key in STATUS_DEFINITIONS else None
```

Before editing, I froze the source bytes, input cases, expectations, scoring rule and file hashes in [status-label-evidence](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/). This run uses 42 assertions, independently frozen for Betty; Al’s reported 30-case run remains separate evidence. Each assertion scores exact equality between `canonical(input)` and its expected value. The same checker and unchanged case file ran before and after. Acceptance requires every case to pass and both snapshots to remain byte-for-byte unchanged.

| Frozen group | Before | After |
| --- | ---: | ---: |
| Every defined status | 12/13 | 13/13 |
| Every module-advertised alias | 2/6 | 6/6 |
| Every Looking Glass alias | 2/6 | 6/6 |
| Explicit reported values and controls | 12/17 | 17/17 |
| Total | 28/42 | 42/42 |

The 14 retained baseline failures are repetitions of the two defects across those groups. Afterward there are zero failed assertions and zero regressions. Controls preserve `PASS → passed`, `failed → failed`, `NOT_ESTABLISHED → not-established`, unknown text and non-string inputs (`None`, `0`, list, dictionary) → `None`, and receipt phases `assigned`, `returned`, `closed`, `working` → `None`.

Reproduce from the assigned workspace with `python -B status-label-evidence/check.py after` through the command gateway. Evidence: [freeze and scoring](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/freeze.json), [frozen cases](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/cases.json), [checker](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/check.py), [before results including failures](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/before.json), [after results](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/after.json), [original source](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/source-before.txt), and [patch](/workspace/v3-worked-run-20261219/workspaces/NABU/B/status-label-evidence/change.diff).

SHA-256 pins:

- Original `work_status.py`: `4c79acedebeb809d0a04dd69741bf8a02698086b031d4c598cf97fb06382f342`
- Repaired `work_status.py`: `d2f386ebab1df6c428ed74f6f1a959066ab12efac9ec5ebc74d8a9533ea0dd67`
- Unchanged Looking Glass: `3a90cd6a76f897f171e4150525043f57df58f35c65685afc1663378be6acdf98`
- Unchanged Imp: `2f0b332416b5cb7f3310d4d1b5293d4984fe089ac7b5689bc095b4c3638ef637`
- Frozen cases: `64f9091dd46340f634f0b9dd576c374b064398a1e9e8857701a6abe83e520c49`

Both snapshot hash checks pass after repair. Looking Glass still separately retains `busy-probe-setup-not-run` as `not-run`, `collection-busy-first-failure` as `failed` (6/8), and `collection-busy-retest` as `passed` (8/8). Imp receipt bytes and phases are unchanged. The only runtime change is the displayed alias mapping above; added evidence files retain the experiment.

Local canonicalization acceptance passes. Live PR head, hosted display, CI and deployment checks remain unverified/NOT_RUN because this checkout supplies no connected remote or hosted application. The result establishes the local source repair, with publication withheld under this assignment.

Al: Does the repaired source at the final hash satisfy the status contract while the frozen snapshots and controls preserve the required distinctions?
