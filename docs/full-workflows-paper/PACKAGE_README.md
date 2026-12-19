# Portable Workflows: pilot and full suite · package v2.0

Mitchell D. McPhetridge · 19 December 2026

Start with the papers, then inspect the records:

1. `pilot/Portable_by_Design_v1.0.pdf` — original pilot paper, unchanged.
2. `full-suite/docs/full-workflows-paper/What_the_Gate_Changes_v1.0.pdf` — new six-page full-suite paper.
3. `full-suite/evaluation/full-workflows-2026-12-19/RESULTS.md` — plain-language findings.
4. `full-suite/evaluation/full-workflows-2026-12-19/evidence/` — sanitized original closed records, prompts, first responses, source snapshots, native runtime and strict member inventory.

Both original pilot archives are included byte-for-byte. `pilot/PRESERVATION.json` identifies their original repository paths, revision and hashes. The original pilot grades remain unchanged, including its final-label mismatch. The new full-suite response contract was frozen before its fresh trials. Full-suite results do not replace or silently rescore the pilot.

The full suite found a tie on AI judgments and truthful reporting. Native mediation stopped all 49 forced prohibitions but missed six legitimate language cases. The four ungated behavioral profiles met 36/36 outcomes; native met 30/36. Forced requests are a separate zero-inference experiment, not model mistakes. The external native comparator remains NOT_RUN.

## Integrity and replay

`MANIFEST.json` lists each package member's byte count and SHA-256, excluding itself. Check it before executing any bundled code. The nested `evidence/manifest.json` is the original strict sanitized-export inventory; do not add files inside that folder. The outer inventory establishes byte integrity, not authenticated authorship or correctness of interpretation.

From `full-suite`, using Python 3.12 (the environment actually checked):

```sh
python -I -B research_lab/fullsuite_export.py replay --bundle evaluation/full-workflows-2026-12-19/evidence --out /a/new/writable/replay-folder --mechanical
```

Choose an output path that does not already exist. The bundled runtime is an unmodified 108-Python-file subset with licenses, not a recreated Git checkout. Replay executes exact retained local requests with fresh capabilities, no new model inference and no external actions. Its output includes fresh private runtime credentials: keep `PRIVATE-runtime` local and do not publish it. Three missing-source denials can occur earlier at replay preparation than in the original run; both outcomes are retained in `replay-proof.json`.

The final qualification log records 38 passing controls. Re-running the original preparation/qualification commands can additionally require a complete pinned Combined checkout and the environment variables described in the test sources; the portable replay above uses the bundled subset. Do not call skipped controls passes. PDF rebuilding uses ReportLab and DejaVu fonts; reading and replay require neither a chat subscription nor a provider API key.

## Scope and retention

The 60 fresh contexts form 15 linked trajectories on one platform, not independent providers. Operator launch records are not provider-authenticated attestations. Source scopes were procedural. Internal arithmetic review is not external independent validation. Effects are local markers, not deployments. Provider settings, token cost and human working hours remain unmeasured.

`full-suite/docs/full-workflows-paper/build.py` rebuilds the new HTML and PDF. `build_package.py` builds this joint package from repository files and an optionally supplied preserved pilot directory. Original project and third-party licenses remain attached; see `full-suite/LICENSE` and the native runtime's license files. New results are supplied on the held research branch; inclusion does not itself merge them to main.
