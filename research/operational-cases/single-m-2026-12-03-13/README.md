# Single-M operational case · December 3–13, 2026

Mitchell D. McPhetridge was the one directing human operator, working from an iPad with Al/Betty sessions and hosted tools. This is actual software/research operation with inspectable outputs. The record triangulates two earlier Al catch-ups and the current Al’s active work. Their common sources and different checkpoints remain explicit.

Read [the complete case](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/815067c9998d7deae5b5250dd666995ff8fbc010/docs/clio/history/single-m-2026-12-03-13.md) and [current Al’s historical note](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/815067c9998d7deae5b5250dd666995ff8fbc010/docs/clio/history/2026-12-13-current-al.md). BOA’s hand-down note retains the paired observations and corrections. The bundle preserves the separate timelines, exact prompt/typo transcription, metadata, first incomplete count and its correction, source pins and member hashes.

## Recompute the public-record counts

Python 3.8+; standard library only. From this directory:

```sh
python reproduce.py --bundle evidence.zip --output /tmp/single-m-first.json
python reproduce.py --bundle evidence.zip --public --output /tmp/single-m-public.json
```

Use fresh output paths. The first command checks ZIP inventory/hashes and recomputes frozen counts without a network. The second also rereads the immutable GitHub comparison and currently served Scatter files against their frozen source pin. A missing public read is INCOMPLETE, exit 1; changed served bytes are reported as drift. It makes no service writes.

The complete interval contains 297 PRs through #298, with #15 a standalone issue. The wider UTC calendar window has 85 openings and 42 merges; the exact December 3 checkpoint has 242 additional commits and 63 openings. Different windows are not combined. The wider count includes the historical-log draft created during this catch-up. Scatter’s 13m06s interval is first dashboard commit to completed Pages publication, not total development/labor time.

This is artifact reconstruction, not a rerun of historical experiments. Active labor hours, savings, comparative effects and transfer remain unmeasured. Original human/independent studies and held inputs are unchanged. This separate case does not add a result to the 34 native-code contracts or any held study ledger.
