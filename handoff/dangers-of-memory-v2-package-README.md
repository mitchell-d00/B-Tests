# The Dangers of Memory v2.0 and public criticism probe v1.0

Mitchell D. McPhetridge · 29 December 2026

The paper leads with shared context, opaque selection and the limits of a
readable memory list. Its tests follow as bounded illustrations and prospective
procedures. The fictional Larch proposal is a public probe designed to draw
criticism. No private source document or private memory screenshot is included.

After extraction, open:

- `docs/papers/archive/dangers-of-memory-v2-2026-12-29/The_Dangers_of_Memory.pdf`
- `docs/papers/archive/dangers-of-memory-v2-2026-12-29/README.md`
- `comparative-tests/criticism-probe-v1/README.md`

For the simplest repeat, paste the probe's `review-request.txt` into a fresh
review chat, preserve its first completed response, then apply `rubric.json`.
Keep the rubric out of the target chat. The PDF includes the same public input
and key in appendices. A single review does not establish a memory effect.

The twelve-review active-context extension and separate optional native-memory
extension remain NOT_RUN. Eight custody software checks and 233 repository unit
tests passed. Existing state-contamination model-trial blocks also remain NOT_RUN.
The original v1.0 paper and earlier pilot ZIP remain separate, unchanged records.

Verify the extracted package from its root with standard-library Python:

```bash
python3 - <<'PY'
from pathlib import Path
import hashlib, json
root = Path('.')
manifest = json.loads((root / 'PACKAGE_MANIFEST.json').read_text())
for name, wanted in manifest['files'].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == wanted, name
print('All listed package bytes match; this is integrity verification, not model evidence.')
PY
python3 comparative-tests/criticism-probe-v1/probe.py verify
python3 comparative-tests/criticism-probe-v1/selfcheck.py
```

The sidecar `.sha256` identifies the distributed ZIP. PDF/TXT can be rebuilt with
the paper's `build.sh` using Pandoc, XeLaTeX and DejaVu fonts. Rebuilding can change
PDF timestamps and therefore the PDF hash; retain published bytes for identity.
The repository links in some guides refer to additional archived material not
duplicated in this ZIP. No Academia.edu or PhilArchive submission is claimed.
