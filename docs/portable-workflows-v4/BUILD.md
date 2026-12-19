# Build V4

V4 is a synthesis of retained records; do not change an earlier protocol, response, artifact, source pin or grade to rebuild it.

1. Edit `PORTABLE_WORKFLOWS_V4.md` and retain its evidence qualifications.
2. Run `python -B docs/portable-workflows-v4/verify.py` to check the supplied source identities and descriptive counts.
3. Run `python -B docs/portable-workflows-v4/build.py` with ReportLab and DejaVu fonts installed. This produces the PDF and HTML from the same manuscript.
4. Run `python -B docs/portable-workflows-v4/build_package.py`. The prior v3 and Argus packet hashes are fixed in that builder. A missing packet requires recovery of the exact published bytes, not substitution with a new run.
5. Check the outer/member manifests and run `paper/verify.py --archives archives` from a clean extraction.

The complete ZIP contains two previously compressed source/evidence packages and is larger than 25 MB. Its direct public download is served by the GitHub repository. The paper’s public Site hosts the PDF, HTML and editable manuscript and links to that exact ZIP. Keep all earlier download URLs and bytes unchanged.

New arithmetic/identity verification is an artifact check, not a new experimental result. Full runtime replay commands and their restrictions remain inside the v3 package. No private credentials or held material belong in a public package.
