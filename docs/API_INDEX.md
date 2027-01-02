# B-Tests API discovery and application index

Last reviewed: 2026-12-30.

[Observed search-only use](../evaluation/search-led-replays-2026-12-29/README.md)
records two supplied discovery-and-replay reports and one API-status report.
All began with search cues, without direct repository/API links. Published hashes
and inventory counts were corroborated at the exact reported source revision.

[From First Perspective to Pinned Enactment](research/principles-to-enactment/README.md)
links the six-step dependency account to its source editions, code, qualifications
and retained failures. The `principles-to-enactment` workflow exposes its closed
HTML ledger, machine ledger and commit index. This is a source guide, not a new
native qualification or model study.

Start at [api/v1/index.json](../api/v1/index.json), discoverable through
[.well-known/b-tests.json](../.well-known/b-tests.json). These are static public
JSON files accessible through GitHub raw or its contents API. No API server or
execution service is installed.

The index provides every Git-indexed repository artifact's path, byte count,
SHA-256 and raw URL in `api/v1/artifacts.jsonl`; collection entry points and artifact pages (at most 250 records each) in
`api/v1/collections.json`; and links to full test/status/archive metadata in
`research/test-inventory.jsonl`. It connects papers, code, fixtures, original
failures, repairs, results and archives. Reviewed application recipes live in
`research/api-workflows.json` and include the certificate repair, public criticism
probe, separate state-contamination pilot, native34, stress replay and unit tests.

Resolve a source revision first, then replace `main` with that commit in all raw
URLs. Verify the artifact hashes and read its contract, status and prerequisites
before applying its command or Python interface within the authorized task.

```bash
python3 -m tools.btests_api search certificate --limit 8
python3 -m tools.btests_api search memory --limit 8
python3 -m tools.btests_api workflow reported-certificate-v3
```

Lookup returns metadata and instructions; it executes no commands. Inventory
presence is not a passed result or authority grant. NOT_RUN remains NOT_RUN.
Archive member names are indexed one layer deep, not certified extracted inputs.
Private and untracked workspace files are excluded.

Stage new source files, then regenerate/check both inventories:

```bash
python3 -m tools.build_test_index
python3 -m tools.build_api_index
python3 -m tools.build_test_index --check
python3 -m tools.build_api_index --check
```

The main-branch workflow maintains both. The generated API namespace is excluded
from the source inventory to prevent self-hash cycles; its routes are explicit
in the discovery manifest. Paper editions and original evidence remain unchanged.

The `boa-archive-adoption` workflow links the new paper, machine-readable adoption record, exact portable core kit, and local verifier. It supplies discovery/instructions rather than archive authority, a provider worker or a new research score. The native module is used from the extracted kit, not assumed installed at repository root.
