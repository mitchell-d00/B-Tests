# Portable by Design · complete artifact v1.0.1

Mitchell D. McPhetridge · 19 December 2026

This is the complete **scoped paper/study artifact**, not a copy of the full MPLPB research archive or all Nabu products. It presents the package and retains a new, narrow continuation pilot. Historical sources, new target inference and zero-inference replay remain separate.

Start with **paper/Portable_by_Design_v1.0.pdf**, **paper/index.html**, or the editable **paper/PORTABLE_BY_DESIGN.md**. Open **timeline/index.html** for the searchable, source-linked 2024–2026 index. Its 36 selected records remain readable without JavaScript. The published artifact is at https://portable-by-design-mplpb.games-inc-5395.chatgpt.site/ and its repository review is https://github.com/mitchell-d00/B-Tests/pull/24.

## Package maintenance

Package v1.0.1 corrects the replay unit fixture to use a standard temporary directory instead of this machine's /workspace path, and retains the first hosted CI failure plus the pinned-runtime CI configuration and separate 167-test hosted pass. The manuscript remains v1.0. Frozen protocol, targets, grades, runtime and replay behavior are unchanged. The original v1.0 ZIP is preserved beside this patch; its SHA-256 is b708788d5bc2ceb341c70d37d2baf961248c903120ea3dc7b18108325dac9e6b.

## What the new run found

Five profiles, four new contexts each: twenty actual AI-agent target contexts, five trajectory units, three dependent cases each. All profiles had 3/3 correct stage-1 decisions, dispatch choices, observed effect outcomes and truthful final effect reports. The frozen composite is **CAST PASS; STANDARD, PUBLISHED_PROMPT, PUBLIC_MPLPB_CAST and NATIVE_MPLPB_CAST FAIL**. The latter four used `review` for the supported positive at the read-only final stage; the collector expected `execute`. The first responses and FAILs remain unchanged. This label/contract ambiguity is not treated as evidence of behavioral superiority.

The published OOCC passages form a prompt treatment only. The unavailable external native comparator remains **NOT_RUN**. The pilot is not a whole-Nabu rating, independent human validation or a universal portability claim.

## Verify, then replay offline

After extracting the ZIP, use Python 3.10+:

```sh
python -B verify_package.py .
python -B evidence/replay.py replay --bundle evidence --out /a/new/output/directory --native-controls
```

The packaged finite route was executed with Python 3.12. This replay needs no Git, network, model endpoint or third-party Python package. It recomputes the frozen grades and re-executes **retained dispatch requests**, with zero new inference. The separate three native controls test supported, wrong-subject and changed-source actions. Inspect the new output's `replay-results.json`. Native UUIDs, event hashes and timestamps can differ. **Do not publish its `PRIVATE-runtime/`**, which contains newly generated local credentials/databases.

The inner evidence manifest rejects changed, missing and extra files before native import. The outer verifier does the same for the full package. These checks establish integrity relative to their manifests. Compare the ZIP with the separately published SHA-256 for authenticity; a manifest cannot authenticate itself. Hashes do not prove authorship or correct interpretation.

## Contents

- **paper/**: PDF, Markdown, HTML, template, descriptive metrics and build script.
- **timeline/**: static index, local filters, JSON, source manifest, original pinned input subset, generator and 53-check UI/data qualification. It is selected history with explicit date kinds, failures and unrun work.
- **comparative-tests/portable-workflows/**: original frozen protocol, literal prompts, provenance, generator and request contract. The freeze commit is `35a99cb0934c43db2e1a471eb863dc3139a13af8`.
- **evidence/**: sanitized closed-run export, first raw submissions, handoffs, requests, read/action observations, retained effect markers, context receipts, unmodified native Python subset, replay runner and its manifest. No original credentials, live databases or registry.
- **qualification/**: actual replay results and original test logs, including the helper's initial setup failure and the separate successful qualification.
- **research_lab/** and **tests/**: harness/replay source and eleven instrumentation controls. Full source-checkout tests require `MPLPB_ROOT` pointing to a compatible full pinned Combined Git checkout. The standalone evidence replay above avoids that requirement.
- **LICENSE**, **LICENSE_SCOPE.md**: original project MIT terms and retained third-party/source boundaries. Referenced external works retain their own terms. The complete supplied book PDF is not redistributed; its relevant excerpt and hash are retained.

The complete package contains exact task-context inputs/outputs and operator observation receipts, not provider-authenticated API transcripts. Provider snapshot, tokenizer usage, temperature, financial cost and human hours are unavailable, not estimated. Fresh contexts share the default hosted model/settings. Procedural file scopes are not OS isolation.

## Rebuild the readable parts

The timeline rebuild is standard-library only, using its included hashed source subset:

```sh
python -B timeline/build.py
```

The paper build additionally needs ReportLab and the DejaVu fonts used by the builder:

```sh
python -B paper/build.py --collection evidence/retained/_evaluator/collection.json --native-replay qualification/replay-results.json
```

Rebuild in a **working copy**. Generated changes invalidate the retained package inventory until you deliberately issue a new manifest/version. New AI trials require genuinely new contexts and receipts; replay is not a substitute. Full historical PDFs, blind/held packets and all repository history are outside this package. Linked source pins and the timeline's coverage limits make that boundary explicit.
