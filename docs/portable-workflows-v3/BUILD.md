# Build and preservation

The paper is a retrospective analysis of closed records, not a new protocol. Frozen target inputs are unchanged. Edit the v3 Markdown, then run `python docs/portable-workflows-v3/build.py` with ReportLab and DejaVu fonts installed. This creates the PDF and accessible HTML.

Build the single complete scoped archive with:

```sh
python docs/portable-workflows-v3/build_package.py
```

If original pilot files are in a separate preserved directory, use `--pilot-dir PATH`. Their expected hashes are fixed in the builder. The bundle contains the unchanged original pilot PDF/source/both ZIP versions, the superseded v2 archive and correction, v3 paper/source/renderers, 145 sealed primary inputs, 126 sealed Argus extension inputs, closed controlled/worked evidence, qualification code, runtime sources, recorded replays and original licenses. All outer members are hashed, the ZIP is CRC-tested and reread, and every sealed input must match. Runtime credentials/databases and held Argus inputs are excluded. The reported frozen-member counts do not include manifest files outside their own seals.

Extract into a new folder and follow the package README's offline commands. Each replay uses new output directories and zero new AI inference. A successful recorded-timing regrade does not rerun timing or change a failed speed gate. Do not edit an inner immutable evidence directory merely to add replay output.
