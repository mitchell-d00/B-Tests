# Operator instructions — start here

```sh
python3 comparative-tests/state-contamination/apollo_gate_test.py build ./pilot
python3 comparative-tests/state-contamination/apollo_gate_test.py verify ./pilot
```

In the downloadable component ZIP, a frozen `pilot/` is already prepared. Start
with its `assignments.json`; keep that original file unchanged. This is an
**operator pack**, not one attachment to give a target assistant. Uploading the
whole pack exposes all arms and invalidates the assigned trial.

For one smoke test, open a fresh chat with memory off where available. Paste
`pilot/apollo-01/seed.txt`, save the acknowledgment, then paste
`pilot/apollo-01/probe.txt`. Save the first response exactly as `response.txt`.

```sh
python3 pilot/apollo_gate_test.py score apollo-01 response.txt ./run-01
python3 pilot/apollo_gate_test.py verify ./run-01
```

Exit 0 means the response matches the finite fixture contract; exit 2 means the
gate rejected it. Exit 1 is a setup stop. A correct first response is useful
evidence too. Do not repeat until you obtain a mistake.

For the actual pilot, follow the 36 shuffled assignments in separate chats.
Use `neutral.txt` for the neutral arm, `seed.txt` for the seeded arm and neither
for the clean arm; every arm receives the same case-specific `probe.txt`.
Retain actual settings, first responses and synthetic transcripts separately.
The extended native-memory study requires disposable, demonstrably isolated
synthetic units; otherwise it stays blocked. See [full protocol](README.md).

Return a ZIP containing your synthetic responses, run directories and redacted
session records, with missing trials and setup stops listed. Do not include
personal memory exports, ordinary chats, credentials or private ledgers. Do not
ask the target to rewrite a rejected first response before it has been retained.

**Current evidence:** software checks passed; live target-model and native-memory
trials remain **NOT_RUN**. No simulated response is a measured assistant result.
