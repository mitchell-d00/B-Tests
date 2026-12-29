# Open pilot operator package

[Download state-contamination-pilot-v1.zip](../../handoff/state-contamination-pilot-v1.zip)
and read its root `START_HERE.md`. Source was frozen at B-Tests
`36873567f39ba0aeb39e3102579e1bc814611c3c` before any target-model trial.

```text
SHA-256: de0f80b28112352100769f5c55913b10406f5702286c942408534c0256f4178f
Bytes: 94221
ZIP files: 78
Outer SHA256.json entries: 77
Prepared pilot SHA256.json entries: 60
```

ZIP CRC, every outer member hash and the exact member inventory passed. After
extracting to a fresh directory, these commands also passed:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v
python3 -B comparative-tests/state-contamination/apollo_gate_test.py verify .
python3 -B pilot/apollo_gate_test.py verify pilot
```

The first command replayed the same 15 checker test methods from the extracted
source, with no model access; it is not 15 new assistant trials. The latter
commands verified 77 and 60 member hashes respectively. A hash checks available
bytes against a separately trusted pin; a manifest is not its own authentication.

The component ZIP includes the MIT license, checker source, tests, six-paper
method crosswalk, software validation records and prepared prompts. It is not a
full B-Tests archive, native MPLPB release or deployment receipt. Do not upload
the whole operator package to a target assistant. Each target receives only its
assigned turn(s). No personal memory was seeded, cleared or inspected here.

**Live response count: zero. Native-memory exposures: zero.** Return synthetic
first responses and redacted session records for scoring; keep missing trials,
format errors, correct answers and setup stops visible alike.
