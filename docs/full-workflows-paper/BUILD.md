# Build and scope

The manuscript was written after all full-suite target contexts and mechanical rows closed. It does not change the protocol, first returns or labels. The original pilot paper is not rebuilt or edited.

Render the six-page paper and accessible HTML:

```sh
python -B docs/full-workflows-paper/build.py
```

PDF rendering requires ReportLab and DejaVu fonts. PDF dates are fixed to the artifact date; they do not assert execution timestamps. The retained receipts carry observed timestamps.

Build the joint package from a complete repository checkout:

```sh
python -B docs/full-workflows-paper/build_package.py
```

For a sparse checkout, supply `--pilot-dir /path/to/preserved-pilot`, containing the original four files. The builder checks fixed original hashes, all 15 prospective frozen hashes, every ZIP member and its CRC. It never creates provider or model-trial receipts. The outer inventory excludes itself and does not replace the nested original evidence inventory.

`evaluation/full-workflows-2026-12-19/replay-proof.json` records the actual completed replay and its three earlier-rejection differences. `qualification-final.log` records 38 passing instrumentation/export controls. PDF pages were checked for text outside page bounds and representative pages visually inspected. Neither check is a human evaluation of the system.

The joint package is version 2.0; it contains two separate paper versions, preserved pilot v1.0 and new full-suite v1.0. No full-suite merge is implied by building or publishing downloads.
