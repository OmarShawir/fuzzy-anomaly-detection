# Fuzzy Logic Anomaly Detection for Network Security

SCSE3103 Cognitive Computing, Group 5, Section 5, Sem 1 2026/27 (UTM).

The system scores each NSL-KDD connection record from 0 to 100 with a Mamdani fuzzy rule base. It labels the record Normal, Suspicious or Anomalous and lists the rules behind the label. Suspicious records go to a human reviewer. The system never acts on the network.

## Setup

Clone the repository:

```bash
git clone https://github.com/OmarShawir/fuzzy-anomaly-detection.git
cd fuzzy-anomaly-detection
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks the activate script, run this once and try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Windows (Command Prompt):

```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Keep the repository outside OneDrive or any synced folder. A synced `.venv` is slow and can break.

Put the NSL-KDD files in `data/` (they are not in git). See `data/README.md`.

## Run

```bash
streamlit run app.py             # interface (add "python -m" first if the command is not found: python -m streamlit run app.py)
python -m fuzzyad.evaluate       # metrics on the validation split
pytest                           # tests
```

## Project layout

```
fuzzyad/
  data.py          loading, split, Scaler                       (done)
  fuzzy.py         membership functions, Mamdani step, centroid (done)
  rules.py         the 14 rules as data                         (planned)
  engine.py        three rule modules in a row                  (planned)
  decision.py      levels and review flag                       (planned)
  validator.py     input checks                                 (planned)
  baseline.py      single-threshold baseline                    (planned)
  evaluate.py      metrics on a split                           (planned)
  sensitivity.py   effect of moving membership corners          (planned)
app.py             Streamlit interface                          (planned)
tests/             one test file per module
docs/              plan, architecture, interfaces, decisions, testing, contributions, demo, AI use
data/              NSL-KDD files (ignored by git) and the data sheet
outputs/           generated metrics and plots (ignored by git)
```

## Where to read next

| If you want to know | Read |
|---|---|
| Who does what and what is done | `docs/PLAN.md` |
| How the pieces fit | `docs/ARCHITECTURE.md` |
| The function signatures to keep | `docs/INTERFACES.md` |
| Why we chose this design | `docs/DECISIONS.md` |
| How we test | `docs/TESTING.md` |
| Branches, commits, pull requests | `CONTRIBUTING.md` |
| Who built which part | `docs/CONTRIBUTIONS.md` |
| What the system can and cannot do | `MODEL_CARD.md` |
| The demo script | `docs/DEMO.md` |

## Team

Hasif (A24CS0205), Irfan (A24CS0281), Aidid (A24CS0288), Omar (A24CS4031).
