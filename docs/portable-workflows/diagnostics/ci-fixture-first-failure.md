# First hosted fixture failure

B-Tests local harness run 50488944245, job 155787119525, at PR head 2f99dcd617ab04214b83f453fbb918dc3ef7fb9c. The test run stopped with one setUpClass error: test_portable_workflow_replay tried to mkdir /workspace/portability-prep-native/offline-tests-…; the hosted runner could not create /workspace (PermissionError 13). It reported 164 tests, errors=1, skipped=1. This is a new test-fixture portability defect, not a target-model or replay-runtime result. Original inputs/outputs and frozen grades remain unchanged. The first package stays preserved; the corrected fixture uses a standard temporary directory and CI supplies pinned native source.

https://github.com/mitchell-d00/B-Tests/actions/runs/50488944245
