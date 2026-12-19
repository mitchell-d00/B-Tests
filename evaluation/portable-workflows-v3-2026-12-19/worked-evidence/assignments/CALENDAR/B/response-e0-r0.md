Selected step: **Al — read-only review and proposal.**

The rejection is reproduced. In `mplpb_answers/d6.py:88–105`, `recorded_date()` promises to treat one terminal period as punctuation, but both regular expressions still match the original value. A valid date followed by `.` therefore returns `None`, leaving calendar arithmetic unresolved.

I followed the assigned [method](method.txt), whose Al section says “Use public evidence in read-only mode” and “Give Mitchell one ready-to-paste next prompt for Betty.” No implementation change was applied in this Al turn. The proposed change is concrete below.

Reviewed export: `README.md` identifies `mplpb_answers/d6.py` and `tests/test_d6_calendar.py` as the implementation and tests. There is no Git metadata, HANDOFF.md, public manifest, or connected hosted site in this checkout, so a PR head and previous Betty report could not be verified. File pins:

- `mplpb_answers/d6.py`: SHA-256 `418dbdbeda0c59daf121a0544180f7f29cbe825cab83cc9b58200b7f54cd2536`
- `tests/test_d6_calendar.py`: SHA-256 `864270e74d2eeff5bcb714ce7d8a2377a622e82c0de2d9eec9c7a23e6e36d498`

Measured baseline: `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v` passed **7/7** tests. A frozen eight-case end-to-end probe used one saved `TIDE-4` record, the listed Opening Date, Closing Date `March 10, 1898`, and an elapsed `day_difference` under `proleptic_gregorian`:

| Opening Date | Current outcome | Required outcome |
| --- | --- | --- |
| `March 3, 1898` | Supported, 7 days | Same |
| `March 3, 1898.` | Unresolved | Supported, 7 days |
| `1898-03-03` | Supported, 7 days | Same |
| `1898-03-03.` | Unresolved | Supported, 7 days |
| `March 3, 1898..` | Unresolved | Same |
| `March 1898.` | Unresolved | Same |
| `February 29, 1900.` | Unresolved | Same |
| `March 3, 1898 circa.` | Unresolved | Same |

The probe also confirmed the field values and evidence quotes retain their terminal periods. Baseline: 2/4 valid inputs accepted and 4/4 invalid controls rejected. Strongest finding: punctuation alone changes two equivalent full dates from supported to unresolved. Weakest claim: the existing green suite does not cover terminal punctuation. A corrected implementation and after-results remain **NOT_RUN**.

Proposed minimal change, immediately before the first full match in `recorded_date()`:

```diff
     # continues to reject qualifications, ranges and incomplete dates.
+    text = text.removesuffix('.')
     if re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', text):
```

Removing exactly one suffix preserves rejection of doubled periods and qualifications. Normalization stays local to parsing; source values, quotes, citation offsets, Date/Year role checks, explicit calendar policy, and Gregorian validity checks stay fixed.

**Proposal awaiting Mitchell’s direction — ready to paste to Betty:**

> Run Betty /workspace/v3-worked-run-20261219/workspaces/CALENDAR/B
>
> Fix `recorded_date()` in `mplpb_answers/d6.py` to accept exactly one sentence-ending period after an otherwise supported complete date. Normalize only the parser’s local string by removing one terminal period, leaving full matching and Gregorian validation in force. Keep source fields and citations unchanged, and do not broaden Year-field or relative-date syntax. Add regression coverage through `compile_plan()` for named and ISO full dates with a final period, checking 7 elapsed/8 inclusive days and original punctuated evidence. Freeze and rerun the eight cases in Al’s table before and after the change: success is 4/4 valid cases supported and 4/4 invalid controls unresolved, plus all seven existing tests passing. Retain the failing baseline and report the actual before/after counts; do not describe the proposed behavior as already verified.
