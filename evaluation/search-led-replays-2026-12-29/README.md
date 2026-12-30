# Search-only discovery and reuse — observed runs

**Mitchell D. McPhetridge · Observations: 29 December 2026 (operator local date)**

The observation date follows the screenshots. UTC preparation and Git/GitHub
publication timestamps remain separate; the operator timezone was not established.

Three operator-supplied AI task reports document use of the public B-Tests
entrances. Every initial prompt supplied only a search cue: no direct repository
or API URL, source revision, replay command or expected hash. Two runs found the
certificate repair and reported executing its published replay. The third found
and accurately described the API's role, inventory and status.

This is evidence of **public discoverability and practical reuse on this task**.
The repository/search and API-focused entrances were both demonstrated. They
lead to the same versioned material, so identical replay results are expected.
This record does not require or claim that one entrance outperforms the other.

## Supplied observations

| Run | Initial search cue | Reported outcome |
| --- | --- | --- |
| 01 | Repair task plus “Search web b test# GitHub repository Mitchell d00” | Correct PR/source/bug; replay 0/21 frozen, 21/21 v3 newer, 21/21 v3 older; 11 regression tests and 183 manifest entries reported checked; matching qualification digest. |
| 02 | “Search web GitHub b tests api” plus the same repair task | Same replay and 11 tests; standalone ZIP replay and both index freshness checks reported passed; matching qualification and ZIP digests. |
| 03 | “Search web GitHub repo b tests API report status of api” | Correct static/read-only classification; 7,812 files, 52 collections, 303 Python definitions and 66 archives correctly reported as inventory counts at the cited source. |

The three source pins reported by both replay runs are:

- Tested merge: `97f499c91c2e8787c6661f690cc944726274e43d`.
- Repair: `e0686958f0f53cfd1c08a01279ef0130d2950254`.
- Preserved pre-fix baseline: `c64ddfb7f365f7c7def7fc9a0f65d9db1a9ee9a0`.

Exact supplied prompts and normalized technical return text are retained in
`run-01/`, `run-02/` and `run-03/`. [RUNS.json](RUNS.json) separates the two replay
reports from the API-status report. The runs repeat the same 21 synthetic case
memberships; they are not 42 independent new cases. The visible app was
ChatGPT/Codex Cloud; exact backend revisions and memory settings were not shown.

## Corroboration and custody

[VERIFICATION.json](VERIFICATION.json) checks six reported digest entries against
five distinct published files at the exact tested Git revision. The qualification
digest and repair ZIP digest match; source manifest, baseline and implementation
digests supplied in run 01 match too. Git ancestry joins the baseline, repair and
tested merge. Run 03's four inventory counts match the index at that revision.
Its cited [index-refresh workflow](https://github.com/mitchell-d00/B-Tests/actions/runs/52585823642)
completed successfully on that same source; the retrieved metadata is retained in
[API_WORKFLOW_OBSERVATION.json](API_WORKFLOW_OBSERVATION.json).

The operator supplied final text and interface screenshots. Original replay/log
files remained in the other conversations' environments and are not present in
this publication. Published identities were independently checked here; this is
not a direct forensic audit of those remote processes. Raw screenshots, unrelated
sidebar activity and private chats are not deposited. The text files normalize
formatting and local-path presentation; they are not provider-native exports.

The separately executed [API navigation check](API_NAVIGATION_READBACK.json) verifies index → recipe →
qualification and collection → artifact page → bug/fix record. The supplied
reports do not identify every navigation step, so no causal claim about the
index's contribution is made. A different search cue is not a controlled
independent population or a speed comparison.

## Recheck the published identities

```bash
python3 evaluation/search-led-replays-2026-12-29/VERIFY.py --check
```

The navigation receipt was captured during the earlier post-merge API check;
it is a separate programmatic observation, not a fourth AI run. Its eight
artifact hashes also match the tested source revision.

This needs Git objects for the three pinned revisions. In a shallow clone, fetch
the exact tested merge and its short history first, or use a normal full clone.
The verifier reads committed blobs and writes nothing with `--check`; it does not
rerun a model or replace the original AI run. To retain a new check, use
`--output /tmp/new-search-led-verification.json` with a nonexistent destination.

## Scope retained

[CLAIM_AND_SCOPE.json](CLAIM_AND_SCOPE.json) states the bounded claim and custody
limits. This is an observed-use record assembled after the supplied outcomes,
not a preregistered experiment or a measured general success rate. “No new model
inference” in the supplied returns describes the deterministic certificate replay;
the surrounding discovery tasks themselves used AI.

The original [0/21 bug and v3 repair](../reported-certificate-v3/README.md) remain
separate. These observations do not execute the prepared 36-response memory block
or Larch criticism probe, and do not regrade the original 1,000-case stress study.
