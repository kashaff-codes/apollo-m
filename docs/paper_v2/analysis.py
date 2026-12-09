#!/usr/bin/env python3
"""
Every APOLLO-M number in the v2 paper, recomputed from committed outputs.

    py docs/paper_v2/analysis.py            # writes docs/paper_v2/results_v2.json

Nothing here trains a model or touches the network. Inputs are the files the
pipeline already committed; the benchmark inputs are the ones pinned by
docs/paper/inputs.sha256, so Tables 1-3 of the preprint (docs/paper/results.json)
remain valid and are carried over unchanged rather than recomputed with a new seed.

Conventions
-----------
* ROC-AUC by the Mann-Whitney statistic with average ranks (ties handled).
* Intervals: percentile bootstrap, N_BOOT resamples, seed SEED. The resampling
  unit is always the community (never the community-day), because days within a
  community are not independent.
* Paired comparisons compute both statistics on the same resample.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kendalltau, rankdata, spearmanr, wilcoxon

ROOT = Path(__file__).resolve().parents[2]
OUTP = ROOT / "outputs"
OUT = ROOT / "docs" / "paper_v2" / "results_v2.json"
SEED = 20261207
N_BOOT = 10_000
rng = np.random.default_rng(SEED)

WEIGHTS = {"toxicity_rate": 35, "polarization": 30, "churn_rate": 20, "echo_chamber_index": 15}


def r4(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 4)


def ci(a, lo=2.5, hi=97.5):
    a = np.asarray(a, float)
    a = a[~np.isnan(a)]
    return [r4(np.percentile(a, lo)), r4(np.percentile(a, hi))]


def auc(score, y):
    r = rankdata(score)
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def band(chi):
    return "LOW" if chi >= 85 else "MEDIUM" if chi >= 75 else "HIGH" if chi >= 65 else "CRITICAL"


# --------------------------------------------------------------------------- #
# corpora
# --------------------------------------------------------------------------- #
def meso(path):
    m = pd.read_csv(path)
    m["subreddit"] = m["subreddit"].str.replace("^r/", "", regex=True)
    return m.set_index("subreddit")


MESO = {
    "benchmark": meso(OUTP / "meso_report.csv"),
    "api_2026_07": meso(OUTP / "real" / "meso_report.csv"),
    "dump_2026_08": meso(OUTP / "real_torrent_2026_08" / "meso_report.csv"),
    "rebuild_2026_10": meso(OUTP / "real_arctic_2026_10" / "meso_report.csv"),
}
THIN = set(MESO["rebuild_2026_10"].index[MESO["rebuild_2026_10"]["insufficient_history"].astype(bool)])
REAL = ["api_2026_07", "dump_2026_08", "rebuild_2026_10"]
res: dict = {"seed": SEED, "n_boot": N_BOOT}

# --------------------------------------------------------------------------- #
# 1. Benchmark: carried over, plus the like-for-like slope comparison and EWS
# --------------------------------------------------------------------------- #
v1 = json.loads((ROOT / "docs" / "paper" / "results.json").read_text())
res["benchmark_v1_carried_over"] = {k: v1[k] for k in ("n", "n_pos", "benchmark_comments", "table1", "table2", "table3")}

gt = json.loads((ROOT / "data" / "ground_truth.json").read_text())
daily = pd.read_csv(ROOT / "data" / "apollo_daily.csv")
subs = sorted(daily["subreddit"].unique())
y = np.array([1 if gt[s]["trajectory"] == "destabilising" else 0 for s in subs])
series = {s: daily[daily.subreddit == s].sort_values("time_idx")["avg_toxicity"].to_numpy() for s in subs}
assert all(len(v) == 120 for v in series.values())


def ols_slope(v, a, b):
    t = np.arange(a, b)
    return float(np.polyfit(t, v[a:b], 1)[0])


fc = pd.read_csv(OUTP / "forecast_results.csv")
fc["subreddit"] = fc["subreddit"].str.replace("^r/", "", regex=True)
tft_slope = {s: float(np.polyfit(g["day"].to_numpy(), g["p50"].to_numpy(), 1)[0]) for s, g in fc.groupby("subreddit")}
slopes = {
    "ols_full_0_119": np.array([ols_slope(series[s], 0, 120) for s in subs]),
    "ols_visible_0_114": np.array([ols_slope(series[s], 0, 115) for s in subs]),
    "ols_encoder_101_114": np.array([ols_slope(series[s], 101, 115) for s in subs]),
    "ols_last14_106_119": np.array([ols_slope(series[s], 106, 120) for s in subs]),
    "tft_hindcast_path_115_119": np.array([tft_slope[s] for s in subs]),
    "actual_path_115_119": np.array([ols_slope(series[s], 115, 120) for s in subs]),
}
idx = rng.integers(0, len(subs), size=(N_BOOT, len(subs)))
boot = {k: np.array([auc(v[i], y[i]) for i in idx]) for k, v in slopes.items()}
ll = {k: {"auc": r4(auc(v, y)), "ci": ci(boot[k])} for k, v in slopes.items()}
for a, b in (("ols_full_0_119", "tft_hindcast_path_115_119"), ("ols_encoder_101_114", "tft_hindcast_path_115_119"),
             ("tft_hindcast_path_115_119", "actual_path_115_119")):
    d = boot[a] - boot[b]
    ll[f"{a}__minus__{b}"] = {"delta": r4(auc(slopes[a], y) - auc(slopes[b], y)), "ci": ci(d),
                              "p_gt_0": r4(np.nanmean(d > 0))}
# every output and component against the planted labels, one bootstrap for all (points must equal v1)
bm = MESO["benchmark"].reindex(subs)
assert not bm["community_health_index"].isna().any()
outs = {"instability_score": bm["instability_score"], "toxicity_rate": bm["toxicity_rate"],
        "toxicity_trend": bm["toxicity_trend"], "chi_low_first": -bm["community_health_index"],
        "polarization": bm["polarization"], "echo_chamber_index": bm["echo_chamber_index"], "churn_rate": bm["churn_rate"]}
bo = {k: np.array([auc(v.to_numpy()[i], y[i]) for i in idx]) for k, v in outs.items()}
ba = {k: {"auc": r4(auc(v.to_numpy(), y)), "ci": ci(bo[k])} for k, v in outs.items()}
for a, b in (("toxicity_rate", "chi_low_first"), ("instability_score", "chi_low_first"), ("instability_score", "toxicity_rate")):
    d = bo[a] - bo[b]
    ba[f"{a}__minus__{b}"] = {"delta": r4(ba[a]["auc"] - ba[b]["auc"]), "ci": ci(d), "p_gt_0": r4(np.nanmean(d > 0))}
ba["matches_v1_points"] = bool(abs(ba["toxicity_rate"]["auc"] - v1["table2"]["toxicity"]["auc"]) < 6e-4
                               and abs(ba["chi_low_first"]["auc"] - v1["table2"]["chi_low_first"]["auc"]) < 6e-4
                               and ba["instability_score"]["auc"] == 1.0)
res["benchmark_auc"] = ba

rising = np.array([tft_slope[s] > 0 for s in subs])
ll["tft_predicted_rising"] = {"n": int(rising.sum()), "of": len(subs), "planted_among_them": int((rising & (y == 1)).sum()),
                              "precision": r4((rising & (y == 1)).sum() / rising.sum())}
res["benchmark_like_for_like"] = ll


def ews(v, win_frac=0.5, bw_frac=0.10, detrend=True):
    """Kendall tau of rolling lag-1 autocorrelation and variance (Dakos et al. 2012 defaults)."""
    n = len(v)
    t = np.arange(n)
    if detrend:
        bw = bw_frac * n
        w = np.exp(-0.5 * ((t[:, None] - t[None, :]) / bw) ** 2)
        x = v - (w @ v) / w.sum(1)
    else:
        x = v.astype(float)
    k = int(win_frac * n)
    ac, var = [], []
    for i in range(n - k + 1):
        s = x[i:i + k]
        ac.append(np.corrcoef(s[:-1], s[1:])[0, 1])
        var.append(s.var(ddof=1))
    tt = np.arange(len(ac))
    return kendalltau(tt, ac).statistic, kendalltau(tt, var).statistic


e = {}
for name, dt in (("detrended", True), ("raw", False)):
    taus = np.array([ews(series[s], detrend=dt) for s in subs])
    for j, ind in enumerate(("lag1_autocorrelation", "variance")):
        b = np.array([auc(taus[i, j], y[i]) for i in idx])
        e[f"{ind}_{name}"] = {"auc": r4(auc(taus[:, j], y)), "ci": ci(b),
                              "median_tau_planted": r4(np.median(taus[y == 1, j])),
                              "median_tau_other": r4(np.median(taus[y == 0, j]))}
e["settings"] = "rolling window 50% of the series; Gaussian detrending bandwidth 10% of the series; indicator trend = Kendall tau"
res["benchmark_early_warning_signals"] = e

# --------------------------------------------------------------------------- #
# 2. Which components move the index? (label-free)
# --------------------------------------------------------------------------- #
comp = {}
for name, m in MESO.items():
    mm = m.drop(index=[s for s in THIN if s in m.index]) if name == "rebuild_2026_10" else m
    var = {c: float(np.var(w * mm[c], ddof=1)) for c, w in WEIGHTS.items()}
    tot = sum(var.values())
    chi = mm["community_health_index"]
    row = {"n": int(len(mm)), "chi_range": [r4(chi.min()), r4(chi.max())], "components": {}}
    for c, w in WEIGHTS.items():
        modal = mm[c].round(4).value_counts().iloc[0]
        loo = 100 - sum(w2 * mm[c2] for c2, w2 in WEIGHTS.items() if c2 != c)
        row["components"][c] = {
            "weight": w, "distinct_values": int(mm[c].round(4).nunique()), "modal_count": int(modal),
            "share_of_summed_component_variance": r4(var[c] / tot),
            "spearman_with_chi": r4(spearmanr(-mm[c], chi).statistic),
            "spearman_chi_vs_chi_without_it": r4(spearmanr(loo, chi).statistic),
        }
    comp[name] = row
res["component_influence"] = comp

# static structural inputs: identical across corpora?
stat = {}
for a, b in (("api_2026_07", "dump_2026_08"), ("api_2026_07", "rebuild_2026_10"), ("dump_2026_08", "rebuild_2026_10")):
    sh = MESO[a].index.intersection(MESO[b].index)
    stat[f"{a}__{b}"] = {"n_shared": int(len(sh)),
                         "polarization_identical": int((MESO[a].loc[sh, "polarization"].round(4) == MESO[b].loc[sh, "polarization"].round(4)).sum()),
                         "echo_identical": int((MESO[a].loc[sh, "echo_chamber_index"].round(4) == MESO[b].loc[sh, "echo_chamber_index"].round(4)).sum())}
res["structural_inputs_static"] = stat

# --------------------------------------------------------------------------- #
# 3. Test-retest reliability across independent collections
# --------------------------------------------------------------------------- #
QUANT = ["toxicity_rate", "toxicity_trend", "instability_score", "churn_rate", "community_health_index"]


def rel(a, b, drop_thin):
    sh = MESO[a].index.intersection(MESO[b].index)
    if drop_thin:
        sh = sh.difference(pd.Index(sorted(THIN)))
    out = {"n_shared": int(len(sh))}
    bi = rng.integers(0, len(sh), size=(N_BOOT, len(sh)))
    for q in QUANT:
        xa, xb = MESO[a].loc[sh, q].to_numpy(), MESO[b].loc[sh, q].to_numpy()
        s = spearmanr(xa, xb)
        bs = [spearmanr(xa[i], xb[i]).statistic for i in bi[:4000]]
        out[q] = {"rho": r4(s.statistic), "p": float(f"{s.pvalue:.3g}"), "ci": ci(bs)}
    return out


res["reliability"] = {}
for a, b in (("api_2026_07", "dump_2026_08"), ("api_2026_07", "rebuild_2026_10"), ("dump_2026_08", "rebuild_2026_10")):
    res["reliability"][f"{a}__{b}"] = {"all_rows": rel(a, b, False), "thin_rows_excluded": rel(a, b, True)}

# How much of the index's cross-collection agreement is carried by inputs that cannot change?
# Polarisation and echo come from a 2014-2017 hyperlink graph, so they are constants per community.
dyn = {}
for a, b in (("api_2026_07", "dump_2026_08"), ("api_2026_07", "rebuild_2026_10"), ("dump_2026_08", "rebuild_2026_10")):
    sh = MESO[a].index.intersection(MESO[b].index).difference(pd.Index(sorted(THIN)))
    part = lambda m: -(35 * m.loc[sh, "toxicity_rate"] + 20 * m.loc[sh, "churn_rate"])
    stat_part = -(30 * MESO[a].loc[sh, "polarization"] + 15 * MESO[a].loc[sh, "echo_chamber_index"])
    xa, xb = part(MESO[a]).to_numpy(), part(MESO[b]).to_numpy()
    bi = rng.integers(0, len(sh), size=(4000, len(sh)))
    dyn[f"{a}__{b}"] = {
        "n_shared": int(len(sh)),
        "rho_full_index": r4(spearmanr(MESO[a].loc[sh, "community_health_index"], MESO[b].loc[sh, "community_health_index"]).statistic),
        "rho_time_varying_part_only": r4(spearmanr(xa, xb).statistic),
        "ci_time_varying_part_only": ci([spearmanr(xa[i], xb[i]).statistic for i in bi]),
        "rho_index_vs_static_part_a": r4(spearmanr(MESO[a].loc[sh, "community_health_index"], stat_part).statistic),
        "rho_index_vs_static_part_b": r4(spearmanr(MESO[b].loc[sh, "community_health_index"], stat_part).statistic),
    }
res["index_agreement_decomposed"] = dyn

# --------------------------------------------------------------------------- #
# 4. Does the choice of instrument change the queue? (CHI rank vs instability rank)
# --------------------------------------------------------------------------- #
q = {}
for name in ["benchmark"] + REAL:
    for label, m in (("all_rows", MESO[name]),
                     ("thin_rows_excluded", MESO[name].drop(index=[s for s in THIN if s in MESO[name].index]))):
        if label == "thin_rows_excluded" and name != "rebuild_2026_10":
            continue
        rc = rankdata(m["community_health_index"], method="min")           # low CHI first
        ri = rankdata(-m["instability_score"], method="min")
        s, k = spearmanr(rc, ri), kendalltau(rc, ri)
        top_c = set(m.index[np.argsort(rc, kind="stable")[:5]])
        top_i = set(m.index[np.argsort(ri, kind="stable")[:5]])
        q[f"{name}__{label}"] = {"n": int(len(m)), "spearman": r4(s.statistic), "spearman_p": float(f"{s.pvalue:.3g}"),
                                 "kendall": r4(k.statistic), "moved_5_or_more": int((np.abs(rc - ri) >= 5).sum()),
                                 "top5_shared": sorted(top_c & top_i)}
res["queue_chi_vs_instability"] = q

# alert bands, with and without thin-data rows
ab = {}
for name in ["benchmark"] + REAL:
    m = MESO[name]
    ab[name] = m["community_health_index"].map(band).value_counts().to_dict()
m = MESO["rebuild_2026_10"]
ab["rebuild_2026_10_thin_rows"] = {s: {"chi": r4(m.loc[s, "community_health_index"]), "observed_days": int(m.loc[s, "observed_days"]),
                                       "churn": r4(m.loc[s, "churn_rate"]), "band": band(m.loc[s, "community_health_index"])}
                                   for s in sorted(THIN)}
ab["rebuild_2026_10_thin_rows_excluded"] = m.drop(index=sorted(THIN))["community_health_index"].map(band).value_counts().to_dict()
res["alert_bands"] = ab
res["fallback_rows"] = {
    "benchmark": int((MESO["benchmark"]["polarization"].round(4) == 0.0699).sum()),
    **{n: int(((MESO[n]["polarization"].round(4) == 0.0699) & (MESO[n]["echo_chamber_index"].round(4) == 0.4399)).sum()) for n in REAL},
}

# --------------------------------------------------------------------------- #
# 5. Forecasting: held-out backtests, then the blind forward test
# --------------------------------------------------------------------------- #
bt = {}
for name, p in (("benchmark", OUTP / "forecast_backtest.csv"), ("api_2026_07", OUTP / "real" / "forecast_backtest.csv"),
                ("rebuild_2026_10", OUTP / "real_arctic_2026_10" / "forecast_backtest.csv")):
    b = pd.read_csv(p)
    w = b["n_days"]
    bt[name] = {"communities": int(len(b)), "community_days": int(w.sum()),
                "mae_tft": r4(np.average(b["mae_tft"], weights=w)), "mae_last_value": r4(np.average(b["mae_last_value"], weights=w)),
                "mae_mean14": r4(np.average(b["mae_recent_mean"], weights=w)),
                "coverage_p10_p90": r4(np.average(b["inside_p10_p90"], weights=w)),
                "tft_beats_mean14": int((b["mae_tft"] < b["mae_recent_mean"]).sum()),
                "tft_beats_last_value": int((b["mae_tft"] < b["mae_last_value"]).sum())}
fs = pd.read_csv(OUTP / "real_torrent_2026_08" / "forecast_seeds.csv")
fs = fs[fs["out_of_sample"].astype(bool) & ~fs["failed"].astype(bool)]
per_seed = {}
for seed, g in fs.groupby("seed"):
    per_seed[int(seed)] = {"community_days": int(len(g)), "communities": int(g["subreddit"].nunique()),
                           "mae_tft": r4((g["p50"] - g["actual"]).abs().mean()),
                           "mae_last_value": r4((g["persistence"] - g["actual"]).abs().mean()),
                           "mae_mean14": r4((g["mean14"] - g["actual"]).abs().mean()),
                           "coverage_p10_p90": r4(((g["actual"] >= g["p10"]) & (g["actual"] <= g["p90"])).mean())}
bt["dump_2026_08_by_seed"] = per_seed
bt["note"] = ("rebuild_2026_10 used a different TFT configuration (text-embedding covariates) and was produced before a "
              "PCA fitting leak was fixed; it is reported for completeness and not pooled.")
res["backtests"] = bt

fw = pd.read_csv(OUTP / "forward_test" / "results.csv")
fw = fw[fw["counts"].astype(bool)]
ft = {}
for corpus, g in fw.groupby("corpus"):
    wide_err = g.pivot_table(index=["subreddit", "date"], columns="method", values="abs_err")
    seeds = [c for c in wide_err.columns if c.startswith("tft_seed")]
    tft_col = "tft_mean" if "tft_mean" in wide_err.columns else "tft_committed"
    comms = wide_err.index.get_level_values(0)
    ucom = np.array(sorted(set(comms)))
    by_c = {c: wide_err[comms == c] for c in ucom}
    out = {"communities": int(len(ucom)), "community_days": int(len(wide_err)), "days": sorted(set(wide_err.index.get_level_values(1))),
           "tft_series": tft_col,
           "mae": {m: r4(wide_err[m].mean()) for m in wide_err.columns}}
    # cluster bootstrap over communities
    bi = rng.integers(0, len(ucom), size=(N_BOOT, len(ucom)))
    sums = {m: np.array([by_c[c][m].sum() for c in ucom]) for m in (tft_col, "mean14", "last_value")}
    cnt = np.array([len(by_c[c]) for c in ucom])
    mb = {m: sums[m][bi].sum(1) / cnt[bi].sum(1) for m in sums}
    for a, b in ((tft_col, "mean14"), (tft_col, "last_value"), ("last_value", "mean14")):
        d = mb[a] - mb[b]
        pc = pd.DataFrame({m: [by_c[c][m].mean() for c in ucom] for m in (a, b)})
        wt = wilcoxon(pc[a], pc[b])
        out[f"{a}_minus_{b}"] = {"delta": r4(wide_err[a].mean() - wide_err[b].mean()), "ci_cluster_bootstrap": ci(d),
                                 "relative_to_baseline_mae": r4((wide_err[a].mean() - wide_err[b].mean()) / wide_err[b].mean()),
                                 "communities_where_first_is_better": int((pc[a] < pc[b]).sum()),
                                 "wilcoxon_p_per_community": float(f"{wt.pvalue:.3g}")}
    # coverage of the p10-p90 band
    cov = g[g["method"] == tft_col].assign(inside=lambda d: (d["actual"] >= d["p10"]) & (d["actual"] <= d["p90"]),
                                             below=lambda d: d["actual"] < d["p10"], above=lambda d: d["actual"] > d["p90"])
    cc = cov.groupby("subreddit")["inside"].agg(["sum", "count"]).reindex(ucom)
    cb = cc["sum"].to_numpy()[bi].sum(1) / cc["count"].to_numpy()[bi].sum(1)
    out["coverage_p10_p90"] = {"value": r4(cov["inside"].mean()), "inside": int(cov["inside"].sum()), "of": int(len(cov)),
                               "ci_cluster_bootstrap": ci(cb), "nominal": 0.8,
                               "below_p10": r4(cov["below"].mean()), "above_p90": r4(cov["above"].mean())}
    if seeds:
        out["coverage_by_seed"] = {s: r4(((g[g.method == s]["actual"] >= g[g.method == s]["p10"]) &
                                          (g[g.method == s]["actual"] <= g[g.method == s]["p90"])).mean()) for s in seeds}
    hz = g.pivot_table(index="horizon", columns="method", values="abs_err", aggfunc="mean")
    out["mae_by_horizon"] = {int(h): {m: r4(hz.loc[h, m]) for m in (tft_col, "mean14", "last_value")} for h in hz.index}
    out["median_comments_per_community_day"] = int(g.drop_duplicates(["subreddit", "date"])["n_comments"].median())
    ft[corpus] = out
meta = json.loads((OUTP / "forward_test" / "forecasts.meta.json").read_text())
ft["forecasts_meta"] = meta
res["forward_test"] = ft

# --------------------------------------------------------------------------- #
# 6. Toxicity scorer against guideline labels (LLM-labelled, see caveats in the paper)
# --------------------------------------------------------------------------- #
la = json.loads((OUTP / "real_torrent_2026_08" / "label_agreement.json").read_text())
res["label_agreement_raw_keys"] = sorted(la.keys())
res["label_agreement"] = la

# --------------------------------------------------------------------------- #
# 7. Live operation
# --------------------------------------------------------------------------- #
pulse = pd.read_csv(OUTP / "live" / "pulse.csv")
runs = pd.to_datetime(sorted(pulse["run_at"].unique()))
gaps = np.diff(runs.values).astype("timedelta64[m]").astype(float) / 60
res["live"] = {"runs": int(len(runs)), "comments": int(pulse["comments"].sum()), "first_run": str(runs[0]), "last_run": str(runs[-1]),
               "communities_ever": int(pulse["subreddit"].nunique()), "median_gap_hours": r4(np.median(gaps)),
               "max_gap_hours": r4(gaps.max()), "status": json.loads((OUTP / "live" / "status.json").read_text())}

OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
print("wrote", OUT)
