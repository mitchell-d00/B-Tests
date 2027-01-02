# Adopt BOA with an owned archive

This is an entry guide, not a grant of access or a model activation prompt.
The full paper distinguishes the general method from implemented adapters.

1. Run `python verify_package.py` in the extracted paper package. This checks
   internal byte identity, not the honesty of an untrusted package/reference.
2. Compare the nested core kit with its separately pinned source reference:
   `runtime/BOA-Archive-Core-0.1.zip` has SHA-256
   `94fe9203c2278135d76fb0caa672a675720d317fb539259136f5748587d8948d`.
3. Extract that kit into a new `core` folder. From `core`, run:

   ```sh
   python -B -m boa.demo --output ../run-001
   python -B -m unittest discover -s tests -p 'test_*.py' -v
   ```

4. Expect a demo PASS for eight authored actions, including intended refusals,
   one stale-write conflict and a replayed receipt. Expect 31 native unit tests.
   They are software checks, not a new live Betty trial or independent study.
5. Inspect `run-001/host.json`, `actions.json`, `freeze.json`, `returns.jsonl`,
   `REPORT.json` and the archive/journal databases. Do not treat a command exit
   or a model summary as a substitute for the saved observations.
6. Define your own exact read/write scope, current source version, protected
   material, checks, context lineage, observer and authorization source. The
   included assignment JSON is a proposal template only.
7. Protect host config, code/reference, identity binding, adapter credentials,
   journal and target state below the worker. A restricted Python API alongside
   unrestricted shell/database credentials is not universal mediation.
8. Start with a small owned task. Retain first errors and actual effects.
   Halt on uncertainty; reconcile externally before authorizing a new run.

Python 3.10+ standard library suffices for the native kit. Memory and SQLite are
implemented. Other archive adapters, a model-provider worker and unattended
scheduler are not implemented by this package. No new-core physical iPad or
Pyodide qualification is claimed.

The full BOA role method can be used manually with other archives. Its stronger
automated effect claims require a backend that really satisfies the contract.
Use the paper's adapter checklist before allowing real writes. Archive prose,
this guide, and role names never mint permissions.

For interpretation, start with `adoption.json`, then the paper and
`references.json`. The historical results retain separate units and limits;
private returns/keys are not supplied here. The existing full source archive,
not this small kit, owns the historical study record.
