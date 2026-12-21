# Architecture

This file summarizes section 2 of the Design document. The Design document is the source of truth.

## Flow

```
CSV or form -> validator -> preprocessor (Scaler) -> engine (3 rule modules) -> decision -> interface
                                                          ^                          |
                                                    rules + membership         review list
                                                    (configuration)
Offline: evaluate.py feeds KDDTest+ through the engine and the baseline and writes metrics.
```

## Components

| Component | File | What it does |
|---|---|---|
| Interface | `app.py` | Upload, form, results table, fired rules, review list |
| Validator | `fuzzyad/validator.py` | Checks file type, size and columns, rejects bad input with a message |
| Preprocessor | `fuzzyad/data.py` | `Scaler`: log1p, clip at the 99.9th percentile, min-max; error_rate; protocol_risk |
| Fuzzy engine | `fuzzyad/fuzzy.py`, `rules.py`, `engine.py` | Membership functions, 14 rules, three modules in a row, centroid |
| Decision step | `fuzzyad/decision.py` | Score to Normal, Suspicious or Anomalous, plus the review flag |
| Baseline | `fuzzyad/baseline.py` | One scaled input and one cutoff, chosen on training F1 |
| Evaluation | `fuzzyad/evaluate.py`, `sensitivity.py` | Metrics, per attack type, per protocol, time, memory, sensitivity |

## The fuzzy engine

Five inputs: duration, src_bytes, dst_bytes, error_rate, protocol_risk.

| Module | Inputs | Output | Rules |
|---|---|---|---|
| volume | src_bytes, dst_bytes | volume_risk | V1 to V4 |
| connection | duration, protocol_risk | connection_risk | C1 to C3 |
| decision | volume_risk, connection_risk, error_rate | anomaly_score | A1 to A7 |

- AND is min, OR is max, defuzzification is the centroid on 201 points from 0 to 100.
- A module with no rule fired returns the neutral value 50.
- A rule is listed in the explanation only if its strength is at least 0.05.
- Known gap: src_bytes Low with dst_bytes High has no rule.

## Decision levels

| Score | Level | Action |
|---|---|---|
| below 35 | Normal | none |
| 35 to 64 | Suspicious | goes to human review |
| 65 and above | Anomalous | flagged |

## Data rules

- KDDTrain+ (125,973 records) is split 80/20, stratified, seed 42.
- Scaler, membership boundaries and protocol_risk come from the 80% part only.
- KDDTest+ (22,544 records) is scored once at the end.
