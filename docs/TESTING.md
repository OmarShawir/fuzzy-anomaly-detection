# Testing

Run all tests from the repository root:

```bash
pytest
```

## Rules

- One test file per module in `tests/`, named `test_<module>.py`.
- Tests use small hand-made data. They never need the NSL-KDD files, so they run on any laptop and in CI.
- Tests never open KDDTest+.
- Fix a failing test or tell the owner. Do not delete it.

## Which test covers which criterion

| Criterion | What it checks | Where |
|---|---|---|
| AC-1 | Invalid files are rejected with a message, a valid file is scored | `tests/test_validator.py` |
| AC-2 | Five hand-worked records match the engine within 1 point; same score on every run; score stays between 0 and 100 | `tests/test_engine.py` |
| AC-3 | Every result lists its fired rules | `tests/test_engine.py`, `tests/test_decision.py` |
| AC-4 | At most 20% of KDDTest+ records go to review | `evaluate.py` output (not a unit test) |
| AC-5 | Recall at least 0.70 and false-positive rate at most 0.15 | `evaluate.py` output |
| AC-6 | Both systems reported with the same metrics | `evaluate.py` output, `tests/test_evaluate.py` |
| AC-7 | Median under 50 ms per record, 1,000 records under 1 minute | `evaluate.py` timing |
| AC-8 | KDDTest+ not used in tuning | `tests/test_data.py` (loader refuses test files) and PR review |
| AC-9 | No file is stored, no code acts on traffic | `tests/test_validator.py` and PR review |

## Worked example for the engine tests

The worked example in Design section 3.4: src_bytes and dst_bytes both Low gives volume_risk about 86.1 (High 0.87); duration 0 with protocol_risk 0.5 gives connection_risk 50.0. Use it as the first engine test.

## Manual check before the demo

1. Upload a valid CSV and see scores, levels and fired rules.
2. Upload a wrong file type, a file with missing columns and an empty file; each shows a clear message.
3. Confirm and dismiss a flagged record in the review list.
4. Close and reopen the app; nothing from the earlier session remains.
