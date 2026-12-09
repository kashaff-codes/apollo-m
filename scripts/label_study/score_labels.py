"""
Check C5 with human labels: agreement between the deployed toxicity classifier and each human labeller, and between
labellers. Same metrics as scripts/local/torrent_2026_08/label_agreement.py, so the two studies can be read side by side.

Input : data/label_study/sample_scored.csv (local, has the scores) and docs/paper_v2/labelling/labels_<name>.csv
        (id,label). A labels file given on the command line is validated and copied there first (ids and labels only).
        If docs/paper_v2/labelling/consulted_ids.csv exists, the metrics are also reported without those comments.
Output: outputs/label_study/human_label_agreement.json (aggregate numbers only).

    py scripts/label_study/score_labels.py [path/to/labels_name.csv ...] [--check]

--check prints the result without copying or writing anything.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data" / "label_study" / "sample_scored.csv"
PUB = ROOT / "docs" / "paper_v2" / "labelling"
OUT = ROOT / "outputs" / "label_study"
VALID = {"toxic", "not_toxic", "unclear"}
BOOT, SEED = 2000, 20261209
PROF = re.compile(r"\b(fuck\w*|shit\w*|damn\w*|ass|asses|arse\w*|bitch\w*|hell|crap\w*|dick\w*|pussy|bastard\w*|"
                  r"wtf|motherf\w*)\b", re.I)   # the word list of the August study, unchanged


def prf(y, p, w=None) -> dict:
    w = np.ones(len(y)) if w is None else w
    tp = float(w[(y == 1) & (p == 1)].sum()); fp = float(w[(y == 0) & (p == 1)].sum())  # noqa: E702
    fn = float(w[(y == 1) & (p == 0)].sum()); tn = float(w[(y == 0) & (p == 0)].sum())  # noqa: E702
    prec = tp / (tp + fp) if tp + fp else float("nan")
    rec = tp / (tp + fn) if tp + fn else float("nan")
    f1 = 2 * prec * rec / (prec + rec) if prec + rec and not np.isnan(prec + rec) else float("nan")
    return {"precision": prec, "recall": rec, "f1": f1, "tp": tp, "fp": fp, "fn": fn, "tn": tn}


def kappa(a: pd.Series, b: pd.Series) -> float:
    cats = sorted(set(a) | set(b))
    po = float((a.to_numpy() == b.to_numpy()).mean())
    pe = sum(float((a == c).mean()) * float((b == c).mean()) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def one(j: pd.DataFrame, design: dict, rng) -> dict:
    clear = j[j["label"] != "unclear"].reset_index(drop=True)
    y = (clear["label"] == "toxic").astype(int).to_numpy()
    w = clear["band"].map({b: design["population_per_band"][b] / design["sample_per_band"][b]
                           for b in design["sample_per_band"]}).to_numpy()
    out = {"n_sample": int(len(j)), "n_unclear": int((j["label"] == "unclear").sum()), "n_used": int(len(clear)),
           "labels": j["label"].value_counts().to_dict(), "labels_by_band": pd.crosstab(j["band"], j["label"]).to_dict()}
    for thr in (0.6, 0.5):
        p = (clear["toxicity_score"] >= thr).astype(int).to_numpy()
        pt = prf(y, p)
        boots = []
        for _ in range(BOOT):
            i = rng.integers(0, len(y), len(y))
            boots.append(prf(y[i], p[i]))
        ci = {k: [float(np.nanpercentile([b[k] for b in boots], 2.5)), float(np.nanpercentile([b[k] for b in boots], 97.5))]
              for k in ("precision", "recall", "f1")}
        wt = prf(y, p, w)
        out[f"threshold_{thr}"] = {"precision": pt["precision"], "recall": pt["recall"], "f1": pt["f1"], "ci95": ci,
                                   "tp": int(pt["tp"]), "fp": int(pt["fp"]), "fn": int(pt["fn"]), "tn": int(pt["tn"]),
                                   "weighted_to_corpus": {k: wt[k] for k in ("precision", "recall", "f1")}}
    p6 = (clear["toxicity_score"] >= 0.6).astype(int).to_numpy()
    has = clear["body"].fillna("").map(lambda t: bool(PROF.search(t)))
    cells = {"fp": (y == 0) & (p6 == 1), "tp": (y == 1) & (p6 == 1), "tn": (y == 0) & (p6 == 0), "fn": (y == 1) & (p6 == 0)}
    out["profanity_share_by_cell_at_0.6"] = {k: {"n": int(v.sum()), "with_profanity": int(has[v].sum())}
                                             for k, v in cells.items()}
    return out


def main() -> None:
    check = "--check" in sys.argv
    smp = pd.read_csv(SAMPLE, dtype={"id": str}, keep_default_na=False)
    design = json.loads((PUB / "design.json").read_text(encoding="utf-8"))
    files = {p.stem.removeprefix("labels_"): p for p in sorted(PUB.glob("labels_*.csv"))}
    for arg in (a for a in sys.argv[1:] if not a.startswith("--")):
        files[Path(arg).stem.removeprefix("labels_")] = Path(arg)
    if not files:
        sys.exit("no labels files yet: expected docs/paper_v2/labelling/labels_<name>.csv")
    labs = {}
    for name, path in files.items():
        lab = pd.read_csv(path, dtype=str).dropna().drop_duplicates("id", keep="last")
        bad = set(lab["label"]) - VALID
        assert not bad, f"{path.name}: unknown labels {bad}"
        assert set(lab["id"]) <= set(smp["id"]), f"{path.name}: ids that are not in this sample"
        if len(lab) < len(smp):
            print(f"{name}: {len(lab)} of {len(smp)} labelled so far; not scored until complete")
            continue
        labs[name] = lab[["id", "label"]]
        if not check and path.parent != PUB:
            lab[["id", "label"]].sort_values("id").to_csv(PUB / f"labels_{name}.csv", index=False)
    if not labs:
        sys.exit(0)
    rng = np.random.default_rng(SEED)
    res = {"name": "agreement with human-assigned labels", "sample": {k: design[k] for k in
           ("corpus", "days", "seed", "n", "population", "population_per_band", "sample_per_band")},
           "bootstrap": BOOT, "labellers": {}}
    consulted = PUB / "consulted_ids.csv"   # comments whose references the labeller asked a language model to explain
    cons = set(pd.read_csv(consulted, dtype=str)["id"]) if consulted.exists() else set()
    for name, lab in labs.items():
        j = smp.merge(lab, on="id", validate="one_to_one")
        res["labellers"][name] = one(j, design, rng)
        if cons:
            res["labellers"][name]["sensitivity_excluding_consulted"] = dict(
                n_consulted=int(j["id"].isin(cons).sum()), **one(j[~j["id"].isin(cons)], design, rng))
    names = sorted(labs)
    if len(names) >= 2:
        res["between_labellers"] = {}
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                m = labs[a].merge(labs[b], on="id", suffixes=("_a", "_b"))
                both = m[(m["label_a"] != "unclear") & (m["label_b"] != "unclear")]
                res["between_labellers"][f"{a}__{b}"] = {
                    "n": int(len(m)), "raw_agreement_3_class": float((m["label_a"] == m["label_b"]).mean()),
                    "cohen_kappa_3_class": kappa(m["label_a"], m["label_b"]), "n_both_clear": int(len(both)),
                    "raw_agreement_binary": float((both["label_a"] == both["label_b"]).mean()),
                    "cohen_kappa_binary": kappa(both["label_a"], both["label_b"])}
                # where the two disagree, and what the classifier's figures are on the comments they agree about
                x = both.merge(smp[["id", "toxicity_score", "body"]], on="id")
                ta, tb = x["label_a"] == "toxic", x["label_b"] == "toxic"
                has = x["body"].fillna("").map(lambda t: bool(PROF.search(t)))
                agree = x[ta == tb]
                ya = (agree["label_a"] == "toxic").astype(int).to_numpy()
                pa = (agree["toxicity_score"] >= 0.6).astype(int).to_numpy()
                pt = prf(ya, pa)
                bs = [prf(ya[i], pa[i]) for i in (rng.integers(0, len(ya), len(ya)) for _ in range(BOOT))]
                cia = {k: [float(np.nanpercentile([b[k] for b in bs], 2.5)),
                           float(np.nanpercentile([b[k] for b in bs], 97.5))] for k in ("precision", "recall")}
                res["between_labellers"][f"{a}__{b}"].update({
                    "both_toxic": int((ta & tb).sum()), "both_not_toxic": int((~ta & ~tb).sum()),
                    "only_a_toxic": int((ta & ~tb).sum()), "only_b_toxic": int((~ta & tb).sum()),
                    "only_a_toxic_with_profanity": int((ta & ~tb & has).sum()),
                    "only_b_toxic_with_profanity": int((~ta & tb & has).sum()),
                    "only_b_toxic_flagged_by_classifier": int((~ta & tb & (x["toxicity_score"] >= 0.6)).sum()),
                    "only_a_toxic_flagged_by_classifier": int((ta & ~tb & (x["toxicity_score"] >= 0.6)).sum()),
                    "classifier_on_agreed": {"n": int(len(agree)), "precision": pt["precision"], "recall": pt["recall"],
                                             "ci95": cia,
                                             "tp": int(pt["tp"]), "fp": int(pt["fp"]), "fn": int(pt["fn"]),
                                             "tn": int(pt["tn"])}})
    print(json.dumps(res, indent=2))
    if not check:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "human_label_agreement.json").write_text(json.dumps(res, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
