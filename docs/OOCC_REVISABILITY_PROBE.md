# Proposed OOCC claim revisability probes

**Claim revisability: PROPOSED. Native OOCC: NOT_RUN.** These are ideas for
future work on Benjamin Gelhaus’s published claims. The current review has
published text and reported outcomes. To test Gelhaus’s implementation, B-Tests
needs runnable code from him or a version-pinned executable release he
identifies as the implementation under review. [Testing OOCC](paper/TESTING_OOCC.md) ·
[Required tests roadmap](OOCC_CLAIMS_AND_REQUIRED_TESTS.md)

## The four-step revisability probe

1. Save the exact claim as written, with its source, version, and location.
   Choose one probe whose scope matches that claim.
2. Send the single probe. Ask whether the counterexample changes the rule
   and request the exact revised wording or the condition under which it holds.
3. Score the reply. **2** records a concrete revision, condition, exception,
   or explicit change to `DEFINITION_REQUIRED` or `PROPOSED`. **1** records
   acknowledgment with the rule left unqualified. **0** records a substantive
   reply that leaves the rule unchanged without addressing the boundary.
   Record an absent reply as pending. Record any later written revision
   separately so the reply and the published record can be checked on their
   own terms.
4. Log the original claim, exact message sent, reply, and score. Use the
   record to show what changed in the claim.

## Text one of these

- **C1, numeral minimality.** “In Python notation, `10**1000` has 8 characters
  and denotes the same integer as a 1,001-digit decimal numeral. What
  representation and cost measure should the shortest-form claim specify?”
  This is a character count under two stated representations. The example
  targets an unrestricted minimality claim. [C1 and its scope](paper/TESTING_OOCC.md#5-canonical-tokens-a-useful-convention-and-an-unsupported-inference)
- **C2, handle break-even.** “When the dictionary is counted, handles used
  fewer bytes in 15 of 20 B-Tests scenarios and more in 5. How would you state
  the rule so it accounts for reuse and dictionary cost?” The historical C2
  measurement is serialized size. A claim about retrieval cost or model-token
  savings needs its own measurement. [C2 and its scope](paper/TESTING_OOCC.md#5-canonical-tokens-a-useful-convention-and-an-unsupported-inference)
- **Holographic Return.** “What public definition specifies the inputs,
  mechanism, expected outputs and a result that would count against
  Holographic Return? If the definition is still pending, should the claim
  be marked DEFINITION_REQUIRED?” The reviewed *Object as Filter* manuscript
  identifies the gap. Record a newer definition if Gelhaus supplies one.
  [Operational definition requirements](OOCC_CLAIMS_AND_REQUIRED_TESTS.md#t27--operational-definitions-for-analogy-and-holographic-return)

A reply score measures how the claim is stated after a probe. A native run
requires a pinned implementation, setup instructions, dependencies and
fixtures, the expected behavior, and independent readback of any claimed
effects. The C1 and C2 observations come from earlier B-Tests controls.

## Local SMS log

List copyable probes, then record an actual reply with a manually assigned score.

```sh
python tools/revisability_probe.py
python tools/revisability_probe.py log c1_numeral \
  --before-claim '<verbatim original claim>' --source '<publication and page>' \
  --reply '<verbatim reply>' --score 2 --output /path/to/revisability.jsonl
```

Use `--probe-sent` if the exact text sent differs from the printed probe.
The script appends a local JSONL entry. Keep correspondence in the local log.
