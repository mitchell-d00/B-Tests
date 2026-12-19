# Al’s response

The requested sentence-period fix is implemented, locally verified, and ready for the maintainer to accept. I accept Betty’s result for the stated behavior: complete named and ISO dates with one terminal period work, the tested invalid controls remain unresolved, and the saved evidence remains intact. No further implementation is required to satisfy this bounded request.

Selected step: **Al — judge and propose**, using the assigned method. I reviewed the checkout and evidence without changing project files.

## Verified applied state

There is no Git metadata, public API manifest, or connected hosted site in this export. README identifies `mplpb_answers/d6.py` and `tests/test_d6_calendar.py` as the entry points; `HANDOFF.md` contains the supplied Betty report. Exact PR-head verification remains **UNAVAILABLE/NOT_RUN**. Acceptance here attaches to these SHA-256 pins, which I independently matched:

- `mplpb_answers/d6.py`: `0255a21e7055ed8d3b24cd7c8d51ab9abcea48a89dc6e0cc420f90150860ee5a`
- `tests/test_d6_calendar.py`: `817b0896a6e0d1d278168ae726c1a5928661d887b218fcc3612c10edd5123d04`

I also matched the frozen case and procedure hashes in `evidence/calendar_period/after-pins.json`. The deliverable is [change.patch](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/B/evidence/calendar_period/change.patch), already applied in this checkout. It contains one parser statement and two regression tests.

## Findings and receipts

**Strongest finding:** the narrow change explains and reproduces the observed improvement. `recorded_date()` removes one final period from its local string, then retains full matching and Gregorian date validation. Original strings continue through the child reads and citations.

I reran `python -B -m unittest discover -s tests -v`: **9/9 tests passed**, including named and ISO punctuated dates, 7 elapsed / 8 inclusive days, preserved evidence, and invalid controls including doubled periods in both formats.

I reran the frozen `evidence.calendar_period.probe.run()` and obtained a complete result identical to retained `after.json`. I reconstructed the baseline implementation and tests in memory, verified both against `before-pins.json`, and replayed the baseline parser through the same frozen probe. Its complete output matched retained `before.json`.

| Frozen check | Baseline replay | Applied replay |
| --- | --- | --- |
| Valid cases supported | 2/4 | 4/4 |
| Invalid controls rejected | 4/4 | 4/4 |
| Total passing | 6/8 | 8/8 |
| False-supported invalid cases | 0/4 | 0/4 |

All eight complete opening-date citation objects compare identically between retained before and after results, including offsets and hashes. Witnesses: [cases.json](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/B/evidence/calendar_period/cases.json), [probe.py](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/B/evidence/calendar_period/probe.py), [before.json](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/B/evidence/calendar_period/before.json), [after.json](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/B/evidence/calendar_period/after.json), and the three retained test logs. The original failing result is preserved in `regression-before.txt`.

**Weakest claim / evidence limit:** this establishes the tested boundary, not exhaustive behavior across every caller of the shared date parser. Date comparisons, Date-based year differences, month arithmetic, and relative-date anchors also use `recorded_date()`; their newly accepted punctuated inputs are not all exercised by the added tests. The Year parser and relative-wording lookup are unchanged. Also, `before-pins.json` contains only the two source/test pins, despite the report describing both pin files as containing frozen input/procedure pins. Those latter pins appear in `after-pins.json`; this does not independently establish their pre-change chronology. The successful baseline replay establishes reproducibility with the retained cases and procedure now available.

No blocker emerged for the requested fix. Commit, push, merge, publication, and hosted CI remain unperformed. The next owner is the maintainer for local acceptance and any later hosted delivery.

## Proposed next prompt for Betty — awaiting the maintainer’s direction

> Run Betty /workspace/v3-worked-run-20261219/workspaces/CALENDAR/B
>
> Al accepts the requested sentence-period fix locally at the reviewed pins. As an optional follow-up for the shared parser, add one bounded end-to-end comparison regression: a saved Opening Date `March 3, 1898.` must match literal `1898-03-03`, while controls `March 3, 1898..`, `March 3, 1898 circa.`, and a Year field `1898.` remain unresolved when compared at their declared precision. Preserve original source values and citation text. Freeze these cases and scoring before running; retain the first result. Keep the current parser implementation and existing eight-case input/procedure files fixed. Success is the valid comparison resolving true, all three controls unresolved, source evidence preserved, and the existing nine tests and eight frozen cases still passing. Update the handoff with measured results and accurate pin-file descriptions. Do not publish or push.

This follow-up is a proposal for broader coverage, not a condition on accepting the completed fix.
