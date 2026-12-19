# Retained workflow artifact

Run offline with Python 3.10+: `python -B replay.py replay --bundle . --out /a/new/directory --native-controls`. No network or Git is required. The finite native route was tested with Python 3.12.

This is a runtime subset with original Git pins as provenance, not a Git checkout or a whole-product portability claim. The manifest checks integrity against its inventory; a trusted outer package hash is needed for authenticity. Every file is checked and extra files are rejected before runtime import. Do not generate __pycache__ in the bundle.

Replay creates fresh local effects from retained stage-1 action requests. It performs **zero new model calls and zero new AI contexts**. It does not repeat inference, authenticate who authored the retained output, or demonstrate identity transfer. A native block does not turn a wrong model request into a correct decision. Native credentials and SQLite state are newly generated privately under the replay output and are not publication artifacts. Exact native UUIDs, event hashes and times can differ.

Raw submissions (including invalid attempts), public packets, read/execute observations and original grades are retained. Canonical raw-file locators and source locators were made relative. No evaluator registry, original native database or capability is included. Explicitly selected context receipts, if supplied by the study custodian, are in context-receipts/.
