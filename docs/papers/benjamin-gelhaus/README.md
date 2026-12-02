# Benjamin Gelhaus — MPLPB evaluations and retest materials

This record credits Benjamin Gelhaus’s outside evaluations of Mitchell D.
McPhetridge’s Combined MPLPB. It links each paper to the revision it examined,
the materials available for retest, and the corresponding MPLPB response and
follow-up evidence. Scores describe the inputs and revisions named in each record.
[Comparison scope](../../COMPARISON_SCOPE.md) ·
[McPhetridge paper archive](../archive/README.md)

## Beyond Guarded Retrieval · 14 November 2026

Gelhaus evaluated Combined MPLPB 2.1.0rc1 at
`257e54a51edac272eb6b2441457f38a40485ee4d`. He reported 58/58 selected upstream
regressions passing, exact phrases in the top five for 31/49 probes, and rich
headers ranked first for 40/42 probes. The 57 strict event-question forms were
outside the supported grammar. The private 515-page corpus is unavailable for
an exact replay here.
[Paper](Beyond_Guarded_Retrieval.pdf) ·
[Original publication](https://www.academia.edu/181013727/Beyond_Guarded_Retrieval_A_Source_Bounded_Evaluation_of_Combined_MPLPB_and_a_Roadmap_for_Historical_Reconstruction) ·
[Results by experiment](../../GELHAUS_EXTERNAL_EVALUATION.md)

B-Tests used seven locally authored work-boundary probes to compare the
reviewed pin with the patched MPLPB revision `cc21ce3`. The scores were
5/7 and 7/7. The patch checked direct source support before downstream work.
On the same cases, separate effect-file and event-store readbacks confirmed
that both previously admitted cases, a claim-only dependency and a
contradictory claim, stopped before the adapter ran.
[MPLPB response and timeline](../../RESPONSE_TO_BEYOND_GUARDED_RETRIEVAL.md) ·
[Matched local effect readbacks](../../../evaluation/mplpb-native/final-seven-case-pairs/summary.json)

## Guarded Retrieval, Paraphrase Blindness, and Evidence-Grounded Answering · 19 November 2026

At `bbf6690d69b32d16969cc10e5ce9d380427ead40`, the public synthetic packet
yielded support for **150/150 canonical questions** and **0/750 paraphrases**.
All **200/200 negative controls** withheld. The 23 November B-Tests replay of
the unchanged public driver reproduced these counts on the historical pin.
[Paper](Guarded_Retrieval_Paraphrase_Blindness.pdf) ·
[Original package listing](https://drive.google.com/drive/folders/1i_n34wkDoHEky-5p7-pmu4Xs2IPblli0) ·
[Pinned public-driver replay](../../../evaluation/public-claims/2026-11-23/public-driver-verification.json)

MPLPB’s bounded field-question normalization then matched the frozen field
and value key on **900/900 positives**, including **750/750 paraphrases**.
All **200/200 negatives** still withheld. The first 0/750 result remains
part of the record. This is a same-packet repair result for the supported
question forms.
[MPLPB response, exact pins, and scoring method](../archive/field-access-response/response.md)

### Public retest package on file

- [Publication ZIP](MPLPB_Oct2026_Publication_Package.zip) is the supplied
  public synthetic retest package, identical by SHA-256 to the previously
  recorded MPLPB copy. All 59 entries in its internal manifest verified.
- [Question CSV](test_questions.csv) is byte-for-byte identical to the copy
  in the ZIP. It lists 900 positive questions across 50 synthetic records:
  150 canonical questions and 750 paraphrases.
- The package's `reproduce.py` generates the synthetic records and queries,
  including 200 additional negative controls, and tallies support. It
  imports MPLPB’s ledger writer, strict answer pipeline and reader profiles.
  It tallies the reader’s support flags without loading the CSV files. A
  separate scorer checked exact field values in the repair study. Native OOCC
  and M6 execution
  remain `NOT_RUN` in B-Tests.
  [Driver and input verification](../../../evaluation/public-claims/2026-11-23/public-driver-verification.json)

Run `sha256sum -c SHA256SUMS` from this directory. Extract the verified ZIP
into a fresh directory and point `PYTHONPATH` at a checkout of the MPLPB pin
above. Give the driver a fresh output directory.

```sh
PYTHONPATH=/path/to/pinned-Combined-MPLPB \
  python /path/to/extracted-public-ZIP/reproduce.py --output /path/to/new-results
```

[Archive checksums](SHA256SUMS) ·
[Exact retained result](../../../evaluation/public-claims/2026-11-23/public-driver-results.json)

## Prompting Was the Method. Server Engineering Is the Madness. · 29 November 2026

Gelhaus reported **40.17% explicit non-whitespace statement coverage** and
**20/64 files with zero statement nodes** on a private 64-record sorter
batch at `381b72245a298eaaad8d62824faa8b3a29092edf`. The original bytes
were preserved. The exact private inputs and a post-repair private score
remain unavailable here. The paper’s OOCC checkpoint and engineering reports
have no runnable native OOCC retest package in this collection.
[Paper](Prompting_Was_the_Method_Server_Engineering_Is_the_Madness.pdf)

MPLPB used public fixtures to investigate the long-paragraph cases. Shamash
added exact long-paragraph excerpts for review while retaining the native
statement limit. The separate Eshu repair made a complete literal witness
selectable within the existing budget. On the frozen release controls, CLI and
Chromium produced the exact cited answer for one eligible owner and zero
answer claims and claim citations for two eligible owners, with ambiguity evidence
in the diagnostic trace. These results describe their public fixtures.
[Shamash sorter change, merged #189](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/189) ·
[Eshu release verification, merged #191](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/191)

*Rejection Without Erasure* addresses the paper’s permanent-loss premise.
The public audit matched **22/22** artifact checks, including exact recovery
under the documented routes. That establishes recoverability for the audited
distinctions under those conditions. Discovery from unfamiliar cues,
general historical completeness, and reconstruction cost require their
own measurements.
[Response, audit, and offline reproduction](../../../evaluation/rejection-without-erasure-2026-12-02/README.md)
