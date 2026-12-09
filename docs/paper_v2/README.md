# Reproducing the paper's numbers

Everything the paper "A Twelve-Check Audit for Deployed Machine-Learning Measurement Systems: Protocol and Three Case
Studies" reports is produced by four scripts. Each writes a JSON file; the figures and the text are drawn from those
files. All seeds are fixed.

| Script | Needs | Writes |
|---|---|---|
| `analysis.py` | only files committed in this repository | `results_v2.json` |
| `analysis_cerebro.py [path-to-CEREBRO/backend]` | a clone of [CEREBRO](https://github.com/kashaff-codes/CEREBRO) beside this repository, and the CIC-IDS2017 "MachineLearningCVE" CSV files in `CEREBRO/backend/data/cicids2017/` | `results_cerebro.json` |
| `analysis_eeg.py` | the 18 files `A01T.mat` … `A09E.mat` of BNCI 2014-001 from the BNCI Horizon 2020 database, in `data/eeg_bnci2014_001/` | `results_eeg.json` |
| `../../scripts/label_study/score_labels.py` | the label files in `labelling/` and the sampled comment text, which is not redistributed | `../../outputs/label_study/human_label_agreement.json` |

```
python docs/paper_v2/analysis.py
python docs/paper_v2/analysis_cerebro.py
python -P docs/paper_v2/analysis_eeg.py
python docs/paper_v2/make_figures.py
```

Python 3 with numpy, scipy, pandas, scikit-learn and matplotlib is enough. No script trains a neural network, calls an
API or needs a key.

## What can and cannot be re-run by someone else

- `analysis.py`, `analysis_cerebro.py` and `analysis_eeg.py` can be re-run from public material. The committed JSON
  files are their output, so a re-run should reproduce them exactly.
- The two label-study numbers cannot be recomputed without the comment text, which is not published. The labels
  themselves (comment ids and labels only), the sampling design and the guidelines are in `labelling/`.
- Comment text and user names are not in this repository.

## Other files

- `make_figures.py`: the five figures, from the JSON files.
- `refs.py`: the reference list, each entry checked against its publisher record.
- `labelling/GUIDELINES.md`: the labelling rules and a record of how the labelling was done.
- `research/`: the audit ledgers and literature notes made while preparing the paper.
