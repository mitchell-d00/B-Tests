# Explore, run and inspect the standalone native 34

## Published outcome and comparison status

**Combined MPLPB/Nabu stepped up to the challenge: all 34 published native-code contracts passed, with pinned results and a repeatable evidence trail.**

**OOCC: `NOT_RUN` against this set.** Its proprietary executable implementation was not available to this evaluation. The public prompt-level versions available to the evaluator were not treated as a runnable native implementation for these contracts, so no comparative result is claimed. This is an access limitation, not a measured OOCC failure.

The result is the standalone native-code acceptance set linked below. Original research requirements, including human, independent-judge and device studies, remain separately identified and open.

This is Combined MPLPB / Nabu's independently runnable native acceptance set.
It is separate from original research studies. A native PASS is evidence for its
stated code contract; it does not close a human, independent-judge, device or
other original protocol. You do not have to join any study to use this set.

1. **Explore:** [Choose T01–T34](MPLPB_NABU_NATIVE_34_CROSSWALK.md). Each entry links
   its original B-Test family, literal native contract, exact executable controls,
   pinned native receipt and remaining original requirements.
2. **Run:** [Download the evidence ZIP](../evaluation/mplpb-nabu-native-34/mplpb-nabu-native-34-repair-01-evidence.zip).
   It includes a smaller tracked runtime/test bundle, frozen inputs and replay
   scripts. It does not require cloning the full repository history.
3. **Inspect:** [Read the qualification and first-failure chain](../evaluation/mplpb-nabu-native-34/RESULTS.md),
   [per-family receipts](../evaluation/mplpb-nabu-native-34/results.json), and the
   machine-readable [crosswalk](mplpb_nabu_native_34_crosswalk.json).

The final native contracts pass **34/34** on Python 3.8.20, 3.10.22 and 3.12.14
at `bae686de2ac66d22a119ea0837cb459b97f346c9`, with unchanged source after each run.
The original first **29/34**, later failures, separate repairs and retests remain
available. Controls overlap; this is not 34 independent studies or universal
accuracy. The crosswalk explicitly identifies narrower native scope, including
the unimplemented original multi-view graph requirement in T33.

## Run the smaller bundle

Use Python 3.8+ on Linux and a new replay output directory. Check the download
against this complete SHA-256:

```text
069c5a597b7316a078af1abddb579e95851bf567947eee48204a4d2d6023b44d
```

```sh
python -m zipfile -e mplpb-nabu-native-34-repair-01-evidence.zip native34-evidence
python native34-evidence/verify_evidence.py mplpb-nabu-native-34-repair-01-evidence.zip --sha256 069c5a597b7316a078af1abddb579e95851bf567947eee48204a4d2d6023b44d
python native34-evidence/replay_bundle.py --output /tmp/new-native34-replay
```

Verification checks CRC, inventory and every member hash. It does not execute
behavior. The separate replay runs 127 native invocations plus 14 guard checks
and writes the original log. The packet is a native runtime/test subset, not a
full repository distribution. No model, device installation or learner is needed.

## Run per-family receipts from a pinned checkout

```sh
python -m research_lab.mplpb_native_34 --source /path/to/Combined-MPLPB --output /tmp/new-native34-run
```

Check out the Combined source pin above first. The equivalent Combined command
is `python tools/native_contracts_34.py --source . --output /tmp/new-native34-run`.
Output must be new and outside source. Both runners and frozen matrices match.
The runner records each command, source/interpreter pins, process ID, stdout,
stderr, exit code and observed costs. Zero tests, skips, timeouts or changed
source cannot silently qualify. Unknown human, monetary and tokenizer costs
stay null. Open original studies remain open, and all existing holds remain.

The [frozen-protocol repair receipt](../evaluation/mplpb-nabu-native-34/REPAIR-QUALIFICATION.md) preserves the first hosted rejection. The original harness/importer bytes and seals are unchanged; the minimum-version runtime bridge is separately pinned. The original packet remains in this directory under its original filename and hash.
