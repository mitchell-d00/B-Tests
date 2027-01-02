# BOA: Archive-Agnostic Orchestration for Human-Directed AI Work

Mitchell D. McPhetridge · 2 January 2027 · Version 1.0.

A new methods and software adoption paper, distinct from the unchanged 2026
methods and empirical papers. It explains BOA for readable/writable archives,
the implemented portable gates, scoped historical evidence, and adoption by
people or machines. It does not report a new live-agent or comparative study.

- [Paper PDF](BOA_Archive_Orchestration.pdf)
- [Editable manuscript](BOA_Archive_Orchestration.md)
- [Complete paper/adoption ZIP](../../handoff/BOA_Archive_Orchestration_v1.0.zip)
- [Short adoption guide](ADOPT.md) and [machine-readable adoption record](adoption.json)
- [Pinned source references](references.json) and [validation](validation.json)
- [Academia upload text](ACADEMIA_UPLOAD.txt)

The same edition and ZIP are published in
[Al-Betty-and-the-Outside](https://github.com/mitchell-d00/Al-Betty-and-the-Outside)
and [B-Tests](https://github.com/mitchell-d00/B-Tests). Use each publication's
commit/PR receipt to identify its exact edition; matching bytes do not create
two independent studies.

## Verify and rebuild

```sh
python -B verify_package.py
python -B build.py
```

Verification uses the Python standard library and checks all declared package
members plus the nested core kit. Rebuilding the PDF additionally needs Pandoc,
XeLaTeX, Graphviz and DejaVu fonts. The supplied PDF is ready to upload; the user
controls any Academia.edu publication. This repository update does not upload
to that service or claim peer review.

The kit carries the actual pinned core with its MIT notice. Historical private
conversations, raw participant returns, held keys and withdrawn external source
bundles are not copied. External standard references are linked, not repackaged.
Editing/rebuilding does not rerun the recorded qualification; a changed edition needs a new validation receipt.

Internal hashes identify the delivered files against the supplied manifest;
they are not signatures, authorship proof or protection from a host that can
rewrite both files and reference.
