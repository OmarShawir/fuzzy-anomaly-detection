# Notes for AI coding assistants

Read `docs/ARCHITECTURE.md`, `docs/INTERFACES.md`, `docs/DECISIONS.md`, `docs/TESTING.md` and `CONTRIBUTING.md` first.

- Python 3, numpy and pandas. No scikit-fuzzy: the Mamdani engine is our own (`fuzzyad/fuzzy.py`).
- Keep the function signatures in `docs/INTERFACES.md`.
- Never read KDDTest+ in any tuning or exploration code.
- Never write uploaded data to disk.
- Do not add dependencies without asking the group.
- Write a test for every new module in `tests/`.
- Keep code short and readable. This is a student project, so prefer clear over clever.
