# Interfaces

Keep these signatures. If you must change one, tell the group first, because other people code against it.

## Already in the repo

```python
# fuzzyad/data.py
load_train(path) -> DataFrame            # adds y = (label != "normal"); refuses files named *test*
split(df) -> (train, valid)              # stratified 80/20, seed 42
Scaler().fit(train) -> Scaler
Scaler().transform(df) -> DataFrame      # columns: duration, src_bytes, dst_bytes, error_rate, protocol_risk (all 0 to 1)

# fuzzyad/fuzzy.py
membership(...), out_membership(...), centroid(...)
run_module(inputs, rules) -> (crisp_output, strengths)
```

## To write

```python
# fuzzyad/rules.py       (Irfan)
VOLUME_RULES, CONNECTION_RULES, DECISION_RULES   # dicts {(label_idx, ...): "Low"|"Medium"|"High"}
RULE_TEXT                                        # dict {"V1": "IF src_bytes is Low AND ...", ...}

# fuzzyad/engine.py      (Irfan)
score(X: DataFrame) -> (scores: ndarray, fired: DataFrame)
#   scores: one value 0 to 100 per row
#   fired: columns record, rule_id, strength   (only strength >= 0.05)

# fuzzyad/decision.py    (Hasif)
decide(scores: ndarray) -> DataFrame             # columns: score, level, review (bool)
explain(fired: DataFrame, record: int) -> str    # rule sentences for one record

# fuzzyad/validator.py   (Aidid)
validate(file) -> DataFrame                      # raises ValueError with a plain message

# fuzzyad/baseline.py    (Aidid)
fit(X, y) -> model
predict(model, X) -> (scores, flags)

# fuzzyad/evaluate.py    (Omar)
run(scores, levels, y, df=None) -> dict          # recall, FPR, precision, F1, AUC, review share, per attack type, per protocol

# fuzzyad/sensitivity.py (Omar)
run(train_df) -> DataFrame                       # metric change when membership corners move by a set amount
```

## Conventions

- Inputs to the engine are the scaled columns from `Scaler.transform`.
- Scores are floats from 0 to 100.
- Levels are the exact strings `Normal`, `Suspicious`, `Anomalous`.
- No function writes uploaded data to disk.
