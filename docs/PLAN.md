# Plan

Dates: Design due 21 Dec 2026. Prototype, final report, presentation and demo on 21 Jan 2027.

## Who owns what

| Member | Code | Tests | Docs |
|---|---|---|---|
| Irfan | `rules.py`, `engine.py` (already did `data.py`, `fuzzy.py`) | `test_engine.py`, `test_fuzzy.py` | Design section 3 |
| Hasif | `decision.py`, `app.py` | `test_decision.py` | Design sections 5 and 7 |
| Aidid | `validator.py`, `baseline.py`, `data/README.md` | `test_validator.py`, `test_data.py` | Design sections 4 and 6 |
| Omar | `evaluate.py`, `sensitivity.py` | `test_evaluate.py` | Design sections 1 and 2, AI-use log |

Rules for fairness:
- Every member owns at least one module and has commits on it.
- Every member reviews at least one pull request from someone else.
- `docs/CONTRIBUTIONS.md` records who did what, with PR links. Update it in your own PR.

## Timeline (proposal, the group can change it)

| Dates | Goal | Output |
|---|---|---|
| 21 Dec | Design document submitted | PDF, repo link |
| 22 to 24 Dec | Core modules | rules, engine, decision, validator, baseline merged, each with tests |
| 25 to 31 Dec | Interface and first metrics | Streamlit app runs; `evaluate.py` runs on the validation split |
| 1 to 7 Jan | Tuning on training data only | pass marks fixed from the baseline run; sensitivity run |
| 8 to 14 Jan | Freeze and test | configuration frozen; KDDTest+ scored once; failure analysis; report draft |
| 15 to 19 Jan | Polish | README final, report final, demo rehearsal, release tag `v1.0` |
| 20 Jan | Buffer | fix only, no new features |
| 21 Jan | Submit and present | |

## Milestones

| # | Milestone | Owner | Status |
|---|---|---|---|
| 1 | `data.py`, `fuzzy.py` | Irfan | done |
| 2 | Rules as data and the three-module engine | Irfan | todo |
| 3 | Decision step and explanation sentences | Hasif | todo |
| 4 | Validator and baseline | Aidid | todo |
| 5 | Streamlit app on top of 2 to 4 | Hasif | todo |
| 6 | Evaluate on the validation split, pick the pass marks | Omar | todo |
| 7 | Sensitivity run and failure analysis | Omar | todo |
| 8 | Freeze the configuration, score KDDTest+ once | all | todo |
| 9 | Report, slides, demo rehearsal | all | todo |

Update the Status column in your pull request.

## Definition of done

A task is done when:
1. The code follows `docs/INTERFACES.md`.
2. Its tests exist and `pytest` passes.
3. Another member reviewed and merged the pull request.
4. The Status column above and `docs/CONTRIBUTIONS.md` are updated.

## Order of work

1. Engine first. Decision, app and evaluation all need `engine.score`.
2. Validator and baseline do not depend on the engine, so Aidid can start now.
3. Omar can start `evaluate.py` against the baseline while the engine is being written.
4. Freeze the configuration before touching KDDTest+.

## Open questions

- Python version for the whole group (3.11 to 3.13 suggested). Everyone runs `python --version` and we write the answer here.
- Pass marks in section 1.3 are proposals. Fix them after the baseline run on the validation split.
- Add a rule for src_bytes Low with dst_bytes High, or keep the gap and report it as a limit.
- Add Streamlit to `requirements.txt` (Hasif, with the app).
