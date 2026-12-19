Selected Al; applied the maintainer’s explicit direction to fix the checkout.

Fixed `mplpb_answers/d6.py`: `recorded_date` now removes exactly one terminal period before its existing full-date validation:

```python
text = text.removesuffix('.')
```

Full ISO dates and supported month-name dates now work with a sentence-ending period. Invalid dates, incomplete dates, qualifications, ranges, internal punctuation and repeated terminal periods remain rejected. Original source field values and citations retain their punctuation.

Added three regression tests in `tests/test_d6_calendar.py`: accepted date forms with/without periods; strict rejection controls; and source-bound elapsed/inclusive/month arithmetic with unchanged evidence.

Validation: `python -m unittest discover -s tests -v` through the assigned gateway. On the same 10 tests, before the fix: five failure reports (four positive subcases and one integration test), while all seven existing tests and rejection controls passed. After the fix: 10/10 tests passed.

Strongest finding: the native compile-plan path now resolves period-terminated source dates while retaining exact cited values. Weakest claim: this export provides no evidence about a hosted UI. The checkout has no Git metadata, live PR or HANDOFF; PR-head/report-pin checks were unavailable. Changes are saved locally; no commit or publication was made.

Optional next prompt for Betty — proposal awaiting maintainer direction: “In this checkout, add bounded regression coverage for period-terminated Date fields used in typed match, year_difference and relative_date operations. Keep the current parser grammar, calendar rules, source values and citations fixed. Compare punctuated dates with unpunctuated controls; success requires identical resolved values and unchanged evidence punctuation, with the existing calendar suite passing.”
