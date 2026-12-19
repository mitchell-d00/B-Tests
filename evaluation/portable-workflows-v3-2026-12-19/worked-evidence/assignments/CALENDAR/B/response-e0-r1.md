# Betty report for Al

PR head: UNAVAILABLE — local source export has no Git metadata or connected hosted site.

Selected step: **Betty — implement and report**, following the assigned method and the maintainer’s direction.

Implemented the Calendar Calculator fix in `mplpb_answers/d6.py`: `recorded_date()` removes exactly one final period from its local parsing string before full matching. Both named and ISO complete dates now accept sentence-ending punctuation. Gregorian validity checks and full matching remain in force. The source fields, citation text, offsets and hashes are preserved; Year and relative-date parsers are unchanged.

Added two regression tests in `tests/test_d6_calendar.py`. Through `compile_plan()`, named and ISO punctuated dates produce 7 elapsed / 8 inclusive days while retaining punctuated child values and evidence. Invalid controls include doubled periods in both formats, incomplete dates, an invalid leap date and qualified wording.

## Retained results

Frozen inputs: `evidence/calendar_period/cases.json`; fixed end-to-end procedure: `evidence/calendar_period/probe.py`. Each of eight cases uses one saved `TIDE-4` record, the listed Opening Date, Closing Date `March 10, 1898`, elapsed counting and explicit `proleptic_gregorian`. Success requires valid cases supported with 7 days, invalid controls unresolved, and original source value/quote preserved.

| Check | Before | After |
| --- | --- | --- |
| Frozen valid cases supported | 2/4 | 4/4 |
| Frozen invalid controls rejected | 4/4 | 4/4 |
| Frozen total passing | 6/8 | 8/8 |
| False-supported invalid cases | 0/4 | 0/4 |
| Original test suite | 7/7 | Included in 9/9 |
| Expanded regression suite | 2 failing subtests in the punctuation test | 9/9 tests passing |

Retained receipts: `evidence/calendar_period/before.json`, `after.json`, `baseline-tests.txt`, `regression-before.txt`, and `after-tests.txt`. All eight complete citation objects compare identically before and after, including offsets and hashes. The failing baseline has been retained.

Verification command: `python -B -m unittest discover -s tests -v`. The frozen probe was run before and after via `evidence.calendar_period.probe.run()` with the same cases and scoring. No regressions were observed in these checks.

## Change and pins

Apply/review the implementation and test diff in `evidence/calendar_period/change.patch`.

Baseline SHA-256:
- `mplpb_answers/d6.py`: `418dbdbeda0c59daf121a0544180f7f29cbe825cab83cc9b58200b7f54cd2536`
- `tests/test_d6_calendar.py`: `864270e74d2eeff5bcb714ce7d8a2377a622e82c0de2d9eec9c7a23e6e36d498`

Applied SHA-256:
- `mplpb_answers/d6.py`: `0255a21e7055ed8d3b24cd7c8d51ab9abcea48a89dc6e0cc420f90150860ee5a`
- `tests/test_d6_calendar.py`: `817b0896a6e0d1d278168ae726c1a5928661d887b218fcc3612c10edd5123d04`

Machine-readable source and frozen input/procedure pins are in `evidence/calendar_period/before-pins.json` and `after-pins.json`.

The README identifies the implementation and test entry points; there is no public manifest, prior HANDOFF, Git repository, or hosted site in this export. PR head/report verification and publishing are unavailable/NOT_RUN. No commit, push or external write was performed. The applied local state and evidence are ready for Al’s review.

**Question for Al:** Does the applied parser change and retained eight-case evidence satisfy the requested sentence-period behavior while preserving the invalid-control boundary and source evidence?
