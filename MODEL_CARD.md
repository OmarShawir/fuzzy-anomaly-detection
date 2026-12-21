# Model card

## What it is

A Mamdani fuzzy rule base that scores an NSL-KDD connection record from 0 to 100 and labels it Normal, Suspicious or Anomalous. It lists the rules behind every score.

## Intended use

- Help an analyst decide which connection records deserve a closer look.
- Teach how a fuzzy decision is reached, because the rules can be read.

## Not intended for

- Blocking traffic or any automatic action on a network.
- Deciding about a person.
- Live traffic or modern attack types. The data is from the 1990s.

## Data

NSL-KDD. KDDTrain+ has 125,973 records and KDDTest+ has 22,544. We split KDDTrain+ 80/20 (seed 42) for tuning and validation, and use KDDTest+ once at the end. See `data/README.md`.

## Inputs and outputs

| | |
|---|---|
| Inputs | duration, src_bytes, dst_bytes, error_rate, protocol_risk |
| Output | score from 0 to 100, level, review flag, fired rules |
| Levels | Normal below 35, Suspicious 35 to 64, Anomalous 65 and above |

## Results

To be filled after the evaluation: recall, false-positive rate, precision, F1, AUC, review share, speed. We report them for both the fuzzy system and the baseline, whichever wins.

## Known limits

- NSL-KDD is old, so the results say nothing about modern traffic.
- The rule outcomes are reasoned design hypotheses and are checked against the training data, not learned from it.
- One input pattern (src_bytes Low with dst_bytes High) has no rule, so that module returns the neutral score 50.
- Scores tend to cluster on a few values, so they separate groups of records more than single records.
- An unseen protocol gets protocol_risk 0.5.

## Oversight and safety

- Suspicious records go to a human reviewer who confirms or dismisses them.
- The system only scores and flags. It never acts on the network.
- Uploaded files are processed in memory and never stored.
- A score is never shown as certain.
