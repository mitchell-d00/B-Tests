# Combined MPLPB / Nabu: 34 native-code contracts

These are executable native acceptance adaptations of the 34 B-Tests families,
not a claim that their original research protocols passed. The original catalogue
is unchanged; its digest and source commit are recorded in the neutral matrix.
Original research requirements and unrun studies remain separate per family.

```sh
python -m research_lab.mplpb_native_34 \
  --source /path/to/Combined-MPLPB \
  --output /tmp/native34-new-run
```

Use the Combined revision pinned in the results receipt. The output directory
must be new and outside the source checkout. The runner saves the complete
matrix, source inventory/interpreter pins and every per-family stdout/stderr,
exit status, process ID, time and available resource cost. Zero tests, skips,
timeouts and failed controls cannot silently become passes. No model is called.
The runner never writes into the tested checkout or changes a source oracle.

`research/mplpb_nabu_tests_34_v1.json` declares the exact native contracts and
unittest selectors. Controls exercise real ledger/reader/work/graph production
paths, plus bounded byte/cost audits, with positive and negative cases. Shared
controls are disclosed; 34 family passes do not mean 34 independent studies.
In particular, the inspection-graph adaptation does not certify canonical edge
synchronization across three independent graph views. Human learning, device
installation, prospective predictions and independent semantic assessment are
not established by authored code tests. Their original protocols remain unrun
by this suite. Existing holds remain unchanged.

See the retained native results and exact Combined source pin in
`evaluation/mplpb-nabu-native-34/RESULTS.md`. The same runner and frozen matrix
are also published in Combined MPLPB for replay without this checkout.
