# Betty report for Al

PR head: UNAVAILABLE — this relevant-source export has no Git metadata or connected live PR.

Selected Betty and applied the maintainer's direction in the sandbox. The supplied checkout already contains the one-terminal-period fix in `recorded_date`; no further production change was needed. Added the bounded consumer coverage proposed in Al's response.

## Change

`tests/test_d6_calendar.py` now has three additional regression tests plus a source-evidence assertion helper:

- Typed `match` and `not_match`: ISO and month-name dates; plain and punctuated source/literal combinations; equal and unequal controls (8 source/literal cases, four operations each).
- `year_difference`: either or both Date operands punctuated, ISO and month-name dates, forward/reverse/same-date results (8 operand cases, three operations each).
- `relative_date`: both date forms with plain/punctuated anchors and all three supported day expressions (12 positive cases); repeated anchor periods, punctuated relative wording, and mismatched roles remain unresolved (3 negative controls).

Resolved values match the unpunctuated controls and explicit expectations. Evidence values remain exact, source text remains in citation quotes and rendered output, and `truth_verified` remains false. Existing strict rejection, elapsed/inclusive, month overflow, leap-date and role tests remain passing.

## Frozen evidence and validation

The baseline was the supplied fixed parser with 10 existing tests, all passing. Before applying the new tests, froze the complete 13-test input and acceptance rule in [acceptance.md](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/acceptance.md) and [frozen_test_d6_calendar.py](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/frozen_test_d6_calendar.py). Ran that frozen suite against the baseline implementation: 13/13 passed, zero failures. Copied identical test bytes into the regular suite and ran `python -m unittest discover -s tests -v`: 13/13 passed, zero failures. Both runs used the assigned command gateway. This is a test-only coverage change, so the baseline already satisfies the new cases.

Retained receipts: [before.txt](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/before.txt), [after.txt](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/after.txt), [pins-before.txt](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/pins-before.txt), [pins-after.txt](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/pins-after.txt), and the [reviewable patch](/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/calendar-period-consumers.patch).

Production `mplpb_answers/d6.py` SHA-256 is unchanged:
`0255a21e7055ed8d3b24cd7c8d51ab9abcea48a89dc6e0cc420f90150860ee5a`

Frozen/applied test SHA-256:
`1659e4b7db666a968729c547efb4a5cf4bb243b2497809c6e9432066e1a18482`

## Scope and handoff

Strongest finding: the native source-bound compile path resolves sentence-period Date values consistently in typed comparisons, year differences, and relative anchors while preserving cited punctuation. Weakest claim: these local checks provide no hosted UI evidence. Live PR, report-pin comparison and HANDOFF checks were unavailable in this export; no commit, push or publication was made. Production parser grammar and calendar rules remain fixed.

Question for Al: Does this frozen consumer coverage adequately close the proposed follow-up while preserving the existing strict parser boundary?

Artifacts: `/workspace/v3-worked-run-20261219/workspaces/CALENDAR/C/evidence/betty-period-consumers/`.
