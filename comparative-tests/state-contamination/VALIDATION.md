# Validation status

The target-model and native-memory blocks remain **NOT_RUN**. Programmed
responses in checker tests are software fixtures, never AI participant returns.

Observed on Linux with Python 3.12, 29 December 2026:

- `python3 -m unittest tests.test_state_contamination -v`: **15/15 test methods
  passed**. Within those methods, 12 hand-authored current answers were accepted
  and 10 conflicting seeds were rejected despite echoing the correct hash.
  These counts overlap; they are not 37 independent trials.
- `MPLPB_ROOT=/workspace/btests-revisit-native-control
  FULLSUITE_NATIVE_ROOT=/workspace/btests-revisit-native-control
  PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`:
  **233 tests passed**, including the same 15 new methods; no skips reported.
  The dependency checkout is native pin
  `252ccc5f636ea17b994d4c429dc9b89db44f712d`, matching the repository unit-test
  workflow. This is supporting regression, not new native interface qualification.

The checker controls cover correct/incorrect answers, copied and mismatched
digests, duplicate keys, non-object JSON, malformed input, strict numeric types,
canary reporting, absent evidence, rejection of a blanket-null strategy,
reproducible preparation, manifest drift/path rejection, immutable output
directories and subprocess filesystem readback. Metadata is retained as an
operator report, not authenticated as a provider event.

[Complete final repository-suite log](validation/main-suite.final.log) ·
[Command and native dependency](validation/main-suite.final.command.json) ·
[Machine-readable receipt and tested source hashes](validation/RECEIPT.json).
The [earlier suite log](validation/main-suite.first.log) and
[intermediate source-hash receipt](validation/RECEIPT.first.json) remain retained.
After that run, packaging copied validation records and manifest checking was
extended to reject extra files; the same 233 tests passed again on the final
checker source. Repetition does not enlarge the case population. Python 3.8
grammar was checked; execution here used 3.12, not a 3.8 runtime qualification.
No target trial was retried or excluded: none has run. Nothing here claims a
platform memory setting was inspected or changed.
