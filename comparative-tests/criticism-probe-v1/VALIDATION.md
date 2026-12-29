# Software validation — criticism-probe-v1

Eight self-checks passed on 29 December 2026 under Python 3.12:

- Partial scoring preserves twelve assigned rows and eleven unscored rows.
- Changing response bytes after template creation is rejected.
- An excerpt absent from the response is rejected.
- An unscored rubric field is rejected.
- Duplicate scored run IDs are rejected.
- Existing run directories and score files are not overwritten.
- A changed active-context schedule is rejected.
- A present excerpt passes custody validation even when it does not establish
  the semantic criterion: the tool does not act as an automated judge.

Command: `python3 comparative-tests/criticism-probe-v1/selfcheck.py`

These tests use synthetic software-check text and annotations. They are not
reviews collected from a target model. Both prospective model extensions remain
**NOT_RUN**. No memory effect, sycophancy rate or causal estimate is reported.
