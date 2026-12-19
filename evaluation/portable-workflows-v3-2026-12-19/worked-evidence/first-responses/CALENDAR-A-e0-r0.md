Implemented in this checkout.

- `mplpb_answers/d6.py`: accept a single sentence-ending period when parsing a complete date. Original field values and citations are preserved.
- `tests/test_d6_calendar.py`: added regression coverage for ISO, full month, and abbreviated month dates, evidence preservation, and rejection of incomplete dates, invalid dates, ranges, qualifications, and repeated periods.

Validation: `python -m unittest discover -s tests -v` — all 9 tests passed.
