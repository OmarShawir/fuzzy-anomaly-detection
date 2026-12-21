# Data sheet

| Item | Value |
|---|---|
| Dataset | NSL-KDD |
| Origin | Canadian Institute for Cybersecurity, University of New Brunswick |
| Reference | Tavallaee et al. (2009) |
| Files used | KDDTrain+.txt (125,973 records), KDDTest+.txt (22,544 records) |
| Features | 41 plus label and difficulty |
| Use | Academic coursework only |

## Where to get the files

The UNB page may list the dataset as unavailable. A mirror under CC-BY-4.0 is on Zenodo: https://zenodo.org/records/17424143

Check your download:

- `KDDTrain+.txt` has 125,973 lines and MD5 `120b13c9092ab72d4902f2079143cc2c`.

## Format

The Zenodo copy uses tabs between columns. The original UNB files use commas. The loader in `fuzzyad/data.py` must accept both.

## Rules

- Put the two files in this folder. Git ignores them. Do not commit data.
- KDDTest+ is used once, at the end of the project. Do not open it for exploration.
- Anyone who uses the data cites Tavallaee et al. (2009).
