#!/usr/bin/env python3
"""
Every CEREBRO number in the v2 paper, recomputed from the CEREBRO repository.

    py docs/paper_v2/analysis_cerebro.py [path-to-CEREBRO/backend]
        -> docs/paper_v2/results_cerebro.json

Part A re-executes the network classifier's two published evaluations with the
project's own loader, features, sampling and seed (scripts/train_network_detector.py),
then adds the checks the audit protocol asks for: a duplicate screen, a
de-duplicated split, a per-label breakdown of the held-out-days test, trivial
baselines and model-seed variation.

Part B re-runs the ten-claim check behind a headline the project published in
August 2026 against the current code, and reads the 36-claim evaluation file.

Needs the CIC-IDS2017 MachineLearningCVE CSVs in backend/data/cicids2017/ (not
redistributed here). No network access, no API calls.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
BACKEND = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "CEREBRO" / "backend"
OUT = HERE / "results_cerebro.json"
sys.path.insert(0, str(BACKEND))
spec = importlib.util.spec_from_file_location("tnd", BACKEND / "scripts" / "train_network_detector.py")
tnd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tnd)
SEED = tnd.SEED
KEY = tnd.COLS[:-1]          # the six raw fields every feature is derived from
res: dict = {"backend": str(BACKEND.name), "seed": SEED}
t0 = time.time()


def say(*a):
    print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 4), round(c + h, 4)]


def binm(y, flag):
    tp = int((flag & y).sum()); fp = int((flag & ~y).sum()); fn = int((~flag & y).sum()); tn = int((~flag & ~y).sum())
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "recall": round(tp / (tp + fn), 4) if tp + fn else None,
            "recall_wilson95": wilson(tp, tp + fn) if tp + fn else None,
            "precision": round(tp / (tp + fp), 4) if tp + fp else None,
            "false_positive_rate": round(fp / (fp + tn), 4) if fp + tn else None,
            "accuracy": round((tp + tn) / len(y), 4)}


# --------------------------------------------------------------------------- #
# A. network classifier
# --------------------------------------------------------------------------- #
def part_a():
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.tree import DecisionTreeClassifier

    say("loading CIC-IDS2017")
    df = tnd.load()
    res["flows_after_cleaning"] = int(len(df))
    res["family_by_day"] = {d: g["family"].value_counts().to_dict() for d, g in df.groupby("day")}
    later = df[df["day"] != "Monday"]
    parts = [later[later["family"] == "BENIGN"].sample(n=240, random_state=SEED)]
    for fam, g in later[later["family"] != "BENIGN"].groupby("family"):
        parts.append(g.sample(n=max(1, min(20, len(g) // 4)), random_state=SEED))
    rep = pd.concat(parts).sample(frac=1.0, random_state=SEED)
    df = df.drop(rep.index)          # identical to the training script: replay sample removed first

    def balanced(frame, cap_b, cap_a):
        return pd.concat([g.sample(n=min(cap_b if fam == "BENIGN" else cap_a, len(g)), random_state=SEED)
                          for fam, g in frame.groupby("family")])

    def rf(seed=SEED):
        return RandomForestClassifier(n_estimators=60, max_depth=16, min_samples_leaf=3,
                                      class_weight="balanced_subsample", random_state=seed, n_jobs=-1)

    def keys(frame):
        return pd.MultiIndex.from_frame(frame[KEY])

    # ---- random 70/30 split, exactly as published --------------------------
    pool = balanced(df, 400_000, 60_000)
    shuffled = pool.sample(frac=1.0, random_state=SEED)
    cut = int(len(shuffled) * 0.7)
    tr, te = shuffled.iloc[:cut], shuffled.iloc[cut:]
    say(f"random split: train {len(tr):,}  test {len(te):,}; features")
    Xtr, Xte = tnd.features(tr), tnd.features(te)
    ytr, yte = tr["family"].to_numpy(), te["family"].to_numpy()
    m = rf().fit(Xtr, ytr)
    pred = m.predict(Xte)
    y, f = yte != "BENIGN", pred != "BENIGN"
    out = {"train": int(len(tr)), "test": int(len(te)), "all_test_rows": binm(y, f)}

    seen = keys(te).isin(keys(tr))
    seen_same = pd.MultiIndex.from_frame(te[KEY + ["family"]]).isin(pd.MultiIndex.from_frame(tr[KEY + ["family"]]))
    out["duplicate_screen"] = {
        "definition": "a test flow whose six raw fields (duration, packet and byte counts each way, destination port) "
                      "are identical to a training flow; all 15 features are functions of these six",
        "test_rows_with_identical_train_row": int(seen.sum()), "share_of_test": round(float(seen.mean()), 4),
        "share_of_test_attacks": round(float(seen[y].mean()), 4), "share_of_test_benign": round(float(seen[~y].mean()), 4),
        "same_family_among_those": round(float(seen_same[seen].mean()), 4),
        "share_by_family": {fam: round(float(seen[yte == fam].mean()), 4) for fam in sorted(set(yte))},
    }
    out["test_rows_with_a_twin_in_train"] = binm(y[seen], f[seen])
    out["test_rows_without_a_twin_in_train"] = binm(y[~seen], f[~seen])
    fams = sorted(set(yte) - {"BENIGN"})
    out["recall_by_family"] = {fam: {"n": int((yte == fam).sum()), "recall": round(float(f[yte == fam].mean()), 4),
                                     "exact_family": round(float((pred[yte == fam] == fam).mean()), 4)} for fam in fams}

    # ---- de-duplicate first, then split ------------------------------------
    dd = pool.drop_duplicates(subset=KEY + ["family"]).sample(frac=1.0, random_state=SEED)
    cut2 = int(len(dd) * 0.7)
    tr2, te2 = dd.iloc[:cut2], dd.iloc[cut2:]
    conflict = keys(te2).isin(keys(tr2))
    say(f"de-duplicated pool {len(dd):,} of {len(pool):,}")
    m2 = rf().fit(tnd.features(tr2), tr2["family"].to_numpy())
    p2 = m2.predict(tnd.features(te2))
    y2 = te2["family"].to_numpy() != "BENIGN"
    out["deduplicated_then_split"] = {"pool_before": int(len(pool)), "pool_after": int(len(dd)),
                                      "removed_share": round(1 - len(dd) / len(pool), 4),
                                      "families_after": dd["family"].value_counts().to_dict(),
                                      "test_rows_same_fields_other_family_in_train": int(conflict.sum()),
                                      **binm(y2, p2 != "BENIGN")}

    # ---- trivial baselines on the same split --------------------------------
    base = {}
    for name, depth in (("one_split_stump", 1), ("depth_3_tree", 3)):
        t = DecisionTreeClassifier(max_depth=depth, class_weight="balanced", random_state=SEED).fit(Xtr, ytr != "BENIGN")
        base[name] = binm(y, t.predict(Xte).astype(bool))
        if depth == 1:
            base[name]["rule"] = f"{tnd.FEATURES[t.tree_.feature[0]]} <= {t.tree_.threshold[0]:.4g}"
    base["flag_nothing_accuracy"] = round(float((~y).mean()), 4)
    out["baselines"] = base
    res["random_split"] = out
    say("random split done", out["all_test_rows"])

    # ---- held-out days: train Mon-Wed, test Thu-Fri --------------------------
    early = balanced(df[df["day"].isin(["Monday", "Tuesday", "Wednesday"])], 300_000, 60_000)
    late = balanced(df[df["day"].isin(["Thursday", "Friday"])], 200_000, 60_000)
    Xe, Xl = tnd.features(early), tnd.features(late)
    ye, yl = early["family"].to_numpy(), late["family"].to_numpy()
    lab_l = late["Label"].to_numpy()
    y = yl != "BENIGN"
    hd = {"train": int(len(early)), "test": int(len(late)),
          "train_families": early["family"].value_counts().to_dict(), "train_labels": early["Label"].value_counts().to_dict(),
          "test_labels": late["Label"].value_counts().to_dict()}
    by_seed = {}
    for s in (SEED, SEED + 1, SEED + 2):
        ms = rf(s).fit(Xe, ye)
        ps = ms.predict(Xl)
        fs = ps != "BENIGN"
        by_seed[s] = {"all": binm(y, fs),
                      "by_label": {lab: {"n": int((lab_l == lab).sum()), "flagged": int(fs[lab_l == lab].sum()),
                                         "recall": round(float(fs[lab_l == lab].mean()), 4),
                                         "family_in_train": bool(late["family"].to_numpy()[lab_l == lab][0] in set(ye)),
                                         "label_in_train": bool(lab in set(early["Label"]))}
                                   for lab in sorted(set(lab_l)) if lab != "BENIGN"}}
        if s == SEED:
            f = fs
            fam_seen = np.isin(yl, list(set(ye)))
            hd["attacks_of_a_family_seen_in_training"] = binm(y[fam_seen & y | ~y], f[fam_seen & y | ~y])
            hd["attacks_of_a_family_never_seen"] = {"n": int((y & ~fam_seen).sum()), "flagged": int(f[y & ~fam_seen].sum()),
                                                    "recall": round(float(f[y & ~fam_seen].mean()), 4)}
            twin = keys(late).isin(keys(early))
            hd["duplicate_screen"] = {"share_of_test": round(float(twin.mean()), 4), "share_of_test_attacks": round(float(twin[y].mean()), 4),
                                      "share_of_test_benign": round(float(twin[~y].mean()), 4)}
            hd["benign_false_positive_rate_by_day"] = {d: round(float(f[(late["day"].to_numpy() == d) & ~y].mean()), 4)
                                                       for d in ("Thursday", "Friday")}
        say("held-out days seed", s, by_seed[s]["all"])
    hd["by_model_seed"] = by_seed
    hd["recall_range_over_model_seeds"] = [min(v["all"]["recall"] for v in by_seed.values()),
                                           max(v["all"]["recall"] for v in by_seed.values())]
    base = {}
    for name, depth in (("one_split_stump", 1), ("depth_3_tree", 3)):
        t = DecisionTreeClassifier(max_depth=depth, class_weight="balanced", random_state=SEED).fit(Xe, ye != "BENIGN")
        base[name] = binm(y, t.predict(Xl).astype(bool))
        if depth == 1:
            base[name]["rule"] = f"{tnd.FEATURES[t.tree_.feature[0]]} <= {t.tree_.threshold[0]:.4g}"
    base["flag_nothing_accuracy"] = round(float((~y).mean()), 4)
    hd["baselines"] = base
    res["held_out_days"] = hd

    card = json.loads((BACKEND / "models" / "network" / "model_card.json").read_text(encoding="utf-8"))
    pub_r = card["random_forest"]["random_split"]["attack_vs_normal"]
    pub_h = card["random_forest"]["held_out_days"]["attack_vs_normal"]
    a, b = res["random_split"]["all_test_rows"], by_seed[SEED]["all"]
    res["re_execution"] = {
        "random_split": {"published": {k: pub_r[k] for k in ("tp", "fp", "fn", "tn")}, "recomputed": {k: a[k] for k in ("tp", "fp", "fn", "tn")},
                         "identical": all(pub_r[k] == a[k] for k in ("tp", "fp", "fn", "tn"))},
        "held_out_days": {"published": {k: pub_h[k] for k in ("tp", "fp", "fn", "tn")}, "recomputed": {k: b[k] for k in ("tp", "fp", "fn", "tn")},
                          "identical": all(pub_h[k] == b[k] for k in ("tp", "fp", "fn", "tn"))},
        "sklearn_published": card.get("sklearn"),
    }
    import sklearn
    res["re_execution"]["sklearn_here"] = sklearn.__version__
    res["isolation_forest_from_model_card"] = {k: card["isolation_forest"][k] for k in
                                               ("trained_on", "threshold_rule", "operating_points", "test", "metrics", "recall_by_family")}


# --------------------------------------------------------------------------- #
# B. claim verification
# --------------------------------------------------------------------------- #
def part_b():
    from services.api.core.seed_corpus import DOCUMENTS, EVIDENCE_SOURCES
    from services.ml.rag.retrieval import Document
    from services.ml.rag.verify import Label, build_default_verifier

    old = json.loads((HERE.parents[0] / "cerebro_claim_evidence.json").read_text(encoding="utf-8"))
    w = {d: x for d, _, x, _ in EVIDENCE_SOURCES}
    dom = lambda u: u.split("://", 1)[-1].split("/", 1)[0].removeprefix("www.")
    corpus = [Document(id=str(i), title=t, text=b, url=u, domain=dom(u), credibility=w.get(dom(u), 0.5))
              for i, (_, t, b, u) in enumerate(DOCUMENTS)]
    v = build_default_verifier(corpus, prefer_transformers=False)
    rows = []
    for r in old["results"]:
        o = v.verify(r["claim"])
        rows.append({"claim": r["claim"], "published_aug_2026": r["verdict"], "current_code": o.label.value,
                     "current_confidence": round(float(o.confidence), 4)})
    res["ten_claims"] = {"configuration": old["configuration"], "corpus_documents": len(corpus),
                         "published_refuted": old["refuted"], "recomputed_refuted": sum(r["current_code"] == Label.REFUTED.value for r in rows),
                         "recomputed_verdicts": pd.Series([r["current_code"] for r in rows]).value_counts().to_dict(), "rows": rows}
    ev = json.loads((BACKEND / "eval" / "results.json").read_text(encoding="utf-8"))
    rws = ev["rows"]
    k = sum(bool(r.get("correct")) for r in rws)
    res["thirty_six_claims"] = {"summary": ev["summary"], "correct": k, "n": len(rws), "wilson95": wilson(k, len(rws)),
                                "by_label": pd.DataFrame(rws).groupby("label")["correct"].agg(["sum", "count"]).astype(int).to_dict("index")}
    say("claims", res["ten_claims"]["recomputed_refuted"], "of 10;", k, "of", len(rws))


if __name__ == "__main__":
    part_b()
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    part_a()
    res["seconds"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print("wrote", OUT)
