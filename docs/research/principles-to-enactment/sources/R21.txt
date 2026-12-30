# Reported-certificate compatibility repair v3

**Mitchell D. McPhetridge · 29 December 2026**

## Bug and preserved baseline

The frozen checker compares the reporting-role dictionary exactly. Newer outputs
add `embedded_content_negative: false`, so all 21 fail its exact-shape rule.
[BASELINE.json](BASELINE.json) reproduces **0/21 newer outputs** and **21/21 older
controls** before implementation. Baseline commit: `c64ddfb` (full hash in Git).
[SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) pins 183 unchanged public synthetic
source/result/key/checker files. The original revisit report and ZIP are unchanged.

## Versioned fix

The new evaluator-side consumer validates every original field and JSON type.
It permits only the named additive Boolean, checks its polarity against a complete
unconditional reporting clause, then sends a **copy** through the unchanged old
source, qualification and canonical/original-byte witness checks. It rejects
unknown fields, mismatched polarity, altered roles and unsupported migration
classes. It never rewrites native output or changes native reader rules.

[QUALIFICATION.json](QUALIFICATION.json) records the separate outcomes:

| Rule and input | Passed |
| --- | ---: |
| Frozen checker on unchanged newer outputs | **0/21** |
| New v3 consumer on unchanged newer outputs | **21/21** |
| New v3 consumer on unchanged older controls | **21/21** |

Eleven regression methods cover changed/non-Boolean polarity, unknown additions,
altered actors/negation/conditions/authority, corrupted source/citation witnesses,
missing qualifications, malformed input, and fresh Unicode examples with both
literal polarities. These are software controls, not model participants.
This same-case retrospective repair is not an unseen evaluation or a new full
score for the 1,000-case study. The unavailable private key is not reconstructed.

## Replay and apply

```bash
python3 -m research_lab.reported_certificate_v3 --output /tmp/new-certificate-v3.json
python3 -m unittest tests.test_reported_certificate_v3 -v
```

Use a new output path. The runner verifies retained hashes and reports old and
new acceptance separately. Only two hash-pinned old function definitions are
loaded; the old experiment's main program is never launched.

Apply to another authorized certificate with its explicit evaluator-owned key:

```bash
python3 -m research_lab.reported_certificate_v3 \
  --packet-folder /path/to/packet --result /path/to/result.json \
  --key /path/to/expected-certificate.json --output /tmp/new-assessment.json
```

Python interface: `assess(packet_folder, result_object, key_object)`.
The CLI key is one object with the contract illustrated by a single entry in
`frozen/positive-witness-key.json`. Agreement with this finite source/key contract
does not establish outside-world truth or authorize actions.

[AI API index](../../api/v1/index.json) · [Original failed revisit](../dpercent-revisit-01/REPORT.md)
