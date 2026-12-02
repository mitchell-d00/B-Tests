# Rejection Without Erasure

**Mitchell D. McPhetridge · 2 December 2026 · Version 1.1**

Exact Recoverability, Retained Failures, and the Scope of an Information-Loss Argument.

- [Paper (PDF)](Rejection_Without_Erasure_McPhetridge.pdf)
- [Readable manuscript](Rejection_Without_Erasure.md)
- [Editable Word document](Rejection_Without_Erasure_McPhetridge.docx)
- [Reproduction ZIP](Rejection_Without_Erasure_Reproduction.zip)
- [22-check local audit result](AUDIT-RESULT.json) and [pre-execution freeze](AUDIT-FREEZE.json)
- [Source pins and acquisition hashes](source-manifest.json)
- [Publication file checksums](SHA256SUMS)

The PDF and Word document identify this public package location before the abstract.
Version 1.1 adds that location; the audit code, frozen inputs and measured result
remain unchanged from the delivered version 1.0.

## Result and scope

The new author-directed local audit matched **22/22 checks**. It recovered the
public Tartarus checkpoint, preserved first-return commitments, continued legal
turns, checked invalid submissions and reproduced a synthetic score file exactly.
The extracted reproduction ZIP generated the same audit result byte for byte.

The earlier hosted Tartarus-02 experiment separately reports **10/10 checks**;
its retained archive and provider metadata were inspected, not rerun as a new
hosted experiment. The live Phrase Eye score and trace logs remain in private
custody. This audit checks public receipt consistency and published arithmetic;
it does not independently regrade or replay those private files. The original
failed read-savings gate remains failed. Argus's original efficiency failure and
its separately proposed reuse retain their own scopes.

No native OOCC build was executed. This is not a head-to-head accuracy result,
complete historical-capture claim, or independent human certification.

## Reproduce offline

Download and extract the reproduction ZIP into an empty directory. With Python
3.10 or later, run `python audit.py`. The script uses temporary copies and needs
no network connection, original host, private score, API key or paid model call.
The upstream executable code and byte-preserved public fixture archives are in
`sources/`. Read the package's `README.txt` for the retained preparation failure,
expected output, licensing scope and manuscript build instructions.

The package includes the initial frozen script's pre-execution syntax failure,
its original freeze and the recorded correction. No experimental checks ran in
that failed preparation attempt. The corrected script was refrozen before the
22-check execution.
