# Decisions

Short record of the design choices and why we made them. Add a row when the group decides something new. The Design document (section 3.6) has the full reasoning.

| # | Decision | Why | Date |
|---|---|---|---|
| D1 | Fuzzy rule base (Mamdani) as the main method, compared with a single-threshold baseline | Every result can list the rules behind it, and the baseline shows whether the extra work pays off | Proposal |
| D2 | Python 3 with numpy and pandas; our own Mamdani engine, no scikit-fuzzy | Free tools, runs on a laptop, and we control and test every step | 21 Dec |
| D3 | Three small rule modules (volume, connection, decision) instead of one flat table | A flat table over five inputs with three labels each needs 243 rules; the cascade needs 14 | 21 Dec |
| D4 | Keep the rule base to about 10 to 15 rules | Feedback in class: a larger rule base is hard to defend and hard to read | 21 Dec |
| D5 | Levels Normal below 35, Suspicious 35 to 64, Anomalous 65 and above | Cut-points sit 15 points either side of the middle of the score range; Suspicious is also the human review band | 21 Dec |
| D6 | Split KDDTrain+ 80/20, stratified, seed 42; use KDDTest+ once at the end | Avoids tuning on the test set (NFR-4, AC-8) | 21 Dec |
| D7 | A module with no rule fired returns the neutral score 50 | A missing rule should not look like a normal or an attack | 21 Dec |
| D8 | Streamlit for the interface | One Python file, no web server to set up | 21 Dec |
| D9 | Process uploads in memory only, never store them; the system never acts on traffic | Privacy and safety (NFR-2, NFR-3) | Proposal |
| D10 | Rules are listed in the explanation only if their strength is at least 0.05 | Keeps explanations short and readable | 21 Dec |

## Open

- Whether to add a rule for src_bytes Low with dst_bytes High (known gap).
- Final pass marks for AC-4, AC-5 and AC-7, after the baseline run.
