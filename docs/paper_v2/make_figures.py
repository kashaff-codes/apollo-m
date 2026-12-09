#!/usr/bin/env python3
"""Figures for the v2 paper, drawn only from results_v2.json and results_cerebro.json.

    py docs/paper_v2/make_figures.py   ->  docs/paper_v2/figures/fig1..fig4 (.png 600 dpi, .pdf)

IEEE single-column width (3.5 in). Series are told apart by marker shape as well as
colour, so every figure reads in greyscale."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "results_v2.json").read_text(encoding="utf-8"))
C = json.loads((HERE / "results_cerebro.json").read_text(encoding="utf-8"))
FIG = HERE / "figures"
FIG.mkdir(exist_ok=True)
INK, MUTE, GRID = "#1a1a1a", "#666666", "#d9d9d9"
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#7a7a7a"          # Okabe-Ito, colour-blind safe
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 8, "axes.edgecolor": MUTE, "axes.linewidth": 0.6,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "xtick.major.width": 0.6,
                     "ytick.major.width": 0.6, "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42, "savefig.dpi": 600})


def save(fig, name):
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---- Fig. 1: known-answer benchmark -------------------------------------------
b, l, e = R["benchmark_auc"], R["benchmark_like_for_like"], R["benchmark_early_warning_signals"]
rows = [("Outputs", None),
        ("Instability score", b["instability_score"]), ("Health index (CHI)", b["chi_low_first"]),
        ("Forecast slope (TFT)", l["tft_hindcast_path_115_119"]),
        ("Index components", None),
        ("Toxicity level (35%)", b["toxicity_rate"]), ("Polarisation (30%)", b["polarization"]),
        ("Churn (20%)", b["churn_rate"]), ("Echo chamber (15%)", b["echo_chamber_index"]),
        ("Reference statistics", None),
        ("Line fit, all 120 days", l["ols_full_0_119"]), ("Line fit, same 14 days as TFT", l["ols_encoder_101_114"]),
        ("Rolling variance, raw", e["variance_raw"]), ("Rolling variance, detrended", e["variance_detrended"]),
        ("Lag-1 autocorr., detrended", e["lag1_autocorrelation_detrended"])]
fig, ax = plt.subplots(figsize=(3.5, 3.35))
yt, yl = [], []
for i, (name, d) in enumerate(rows):
    y = len(rows) - 1 - i
    if d is None:
        ax.text(-0.02, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=8, fontweight="bold", color=INK)
        continue
    ax.plot(d["ci"], [y, y], color=BLUE, lw=1.1, solid_capstyle="butt")
    ax.plot(d["auc"], y, "o", color=BLUE, ms=3.6, mec="white", mew=0.5)
    ax.text(1.035, y, f"{d['auc']:.3f}", va="center", fontsize=7.5, color=INK)
    yt.append(y); yl.append(name)
ax.axvline(0.5, color=MUTE, lw=0.7, ls=(0, (3, 2)))
ax.text(0.5, len(rows) - 0.35, "chance", ha="center", va="bottom", fontsize=7, color=MUTE)
ax.set_yticks(yt); ax.set_yticklabels(yl); ax.tick_params(axis="y", length=0)
ax.set_xlim(0.28, 1.02); ax.set_ylim(-0.7, len(rows) - 0.3)
ax.set_xlabel("ROC-AUC for finding the 15 planted communities (95% interval)")
ax.spines["left"].set_visible(False); ax.xaxis.grid(True, color=GRID, lw=0.5); ax.set_axisbelow(True)
save(fig, "fig1_benchmark")

# ---- Fig. 2: test-retest across independent collections ------------------------
pairs = [("api_2026_07__dump_2026_08", "Jul–Aug vs. Aug", "o", BLUE), ("api_2026_07__rebuild_2026_10", "Jul–Aug vs. Oct–Nov", "s", ORANGE),
         ("dump_2026_08__rebuild_2026_10", "Aug vs. Oct–Nov", "D", GREY)]
quant = [("Level", None), ("Toxicity level", "toxicity_rate"), ("Churn", "churn_rate"), ("Health index", "community_health_index"),
         ("Index, time-varying part", "DYN"),
         ("Change", None), ("Instability score", "instability_score"), ("Toxicity trend", "toxicity_trend")]
fig, ax = plt.subplots(figsize=(3.5, 2.75))
yt, yl = [], []
for i, (name, q) in enumerate(quant):
    y = len(quant) - 1 - i
    if q is None:
        ax.text(-0.02, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=8, fontweight="bold")
        continue
    for j, (key, lab, mk, col) in enumerate(pairs):
        if q == "DYN":
            d = R["index_agreement_decomposed"][key]; rho, c = d["rho_time_varying_part_only"], d["ci_time_varying_part_only"]
        else:
            d = R["reliability"][key]["thin_rows_excluded"][q]; rho, c = d["rho"], d["ci"]
        yy = y + (1 - j) * 0.24
        ax.plot(c, [yy, yy], color=col, lw=0.9)
        ax.plot(rho, yy, mk, color=col, ms=3.4, mec="white", mew=0.4, label=lab if i == 1 else None)
    yt.append(y); yl.append(name)
ax.axvline(0, color=MUTE, lw=0.7)
ax.set_yticks(yt); ax.set_yticklabels(yl); ax.tick_params(axis="y", length=0)
ax.set_xlim(-0.8, 1.02); ax.set_ylim(-0.6, len(quant) - 0.4)
ax.set_xlabel("Spearman correlation between two collections (95% interval)", x=0.38)
ax.spines["left"].set_visible(False); ax.xaxis.grid(True, color=GRID, lw=0.5); ax.set_axisbelow(True)
ax.legend(loc="lower center", bbox_to_anchor=(0.3, 1.0), ncol=3, frameon=False, fontsize=7, handletextpad=0.1, columnspacing=0.8)
save(fig, "fig2_reliability")

# ---- Fig. 3: the toxicity classifier against four sets of labels -----------------
HLP = HERE.parents[1] / "outputs" / "label_study" / "human_label_agreement.json"
if HLP.exists():
    H = json.loads(HLP.read_text(encoding="utf-8"))
    first, second = H["labellers"]["kashaf_fatima"], H["labellers"]["rizwan"]
    both = H["between_labellers"]["kashaf_fatima__rizwan"]["classifier_on_agreed"]
    llm = R["label_agreement"]
    rows = [(f"Language model\n(August sample, n = {llm['n_used']})", llm["threshold_0.6"]),
            (f"First person\n(September sample, n = {first['n_used']})", first["threshold_0.6"]),
            (f"Second person\n(same comments, n = {second['n_used']})", second["threshold_0.6"]),
            (f"Comments the two people\nagree on (n = {both['n']})", both)]
    fig, ax = plt.subplots(figsize=(3.5, 2.05))
    for i, (_, d) in enumerate(rows):
        for k, dy, colour, marker in (("precision", -0.17, BLUE, "o"), ("recall", 0.17, ORANGE, "D")):
            ax.plot(d["ci95"][k], [i + dy, i + dy], color=colour, lw=1.1, solid_capstyle="butt")
            ax.plot(d[k], i + dy, marker=marker, color=colour, ms=4.2, ls="none",
                    label=k.capitalize() if i == 0 else None)
            ax.text(1.02, i + dy, f"{d[k]:.2f}", va="center", ha="left", fontsize=7, color=colour,
                    transform=ax.get_yaxis_transform())
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=7)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_xlim(0.0, 1.0)
    ax.grid(axis="x", color=GRID, lw=0.5)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Classifier at the 0.6 threshold (95% bootstrap interval)", fontsize=7)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=7, handletextpad=0.3,
              columnspacing=1.2)
    save(fig, "fig3_labels")

# ---- Fig. 4: blind forward test, error by horizon ------------------------------
h = R["forward_test"]["rc_2026_08"]["mae_by_horizon"]
xs = sorted(int(k) for k in h)
fig, ax = plt.subplots(figsize=(3.5, 2.2))
for key, lab, mk, col, dy in (("last_value", "Repeat last day", "s", GREY, 0.0006), ("tft_mean", "Transformer (3 seeds)", "o", ORANGE, 0.0),
                              ("mean14", "14-day mean", "D", BLUE, -0.0006)):
    ys = [h[str(x)][key] for x in xs]
    ax.plot(xs, ys, marker=mk, color=col, lw=1.2, ms=3.8, mec="white", mew=0.5)
    ax.text(xs[-1] + 0.12, ys[-1] + dy, lab, color=INK, va="center", fontsize=7.5)
ax.set_xticks(xs); ax.set_xticklabels([f"{x} Sep" for x in xs]); ax.set_xlim(0.8, 6.9); ax.set_ylim(0.013, 0.0232)
ax.set_ylabel("Mean absolute error"); ax.set_xlabel("Forecast day (193 community-days, 39 communities)")
ax.yaxis.grid(True, color=GRID, lw=0.5); ax.set_axisbelow(True)
save(fig, "fig4_forward")

# ---- Fig. 5: the same classifier under two splits ------------------------------
rs, hd = C["random_split"]["recall_by_family"], C["held_out_days"]["by_model_seed"][str(C["seed"])]["by_label"]
web = [v for k, v in hd.items() if k.startswith("Web Attack")]
held = {"DoS/DDoS": (hd["DDoS"]["recall"], hd["DDoS"]["n"]), "PortScan": (hd["PortScan"]["recall"], hd["PortScan"]["n"]),
        "WebAttack": (sum(v["flagged"] for v in web) / sum(v["n"] for v in web), sum(v["n"] for v in web)),
        "Bot": (hd["Bot"]["recall"], hd["Bot"]["n"])}
names = {"DoS/DDoS": "DoS / DDoS", "PortScan": "Port scan", "WebAttack": "Web attack", "Bot": "Botnet"}
fig, ax = plt.subplots(figsize=(3.5, 1.95))
for i, k in enumerate(held):
    y = len(held) - 1 - i
    a, bb = rs[k]["recall"] * 100, held[k][0] * 100
    ax.plot([bb, a], [y, y], color=GRID, lw=2.2, solid_capstyle="round", zorder=1)
    ax.plot(a, y, "o", color=BLUE, ms=5, mec="white", mew=0.6, label="Random 70/30 split" if i == 0 else None, zorder=3)
    ax.plot(bb, y, "D", color=ORANGE, ms=4.6, mec="white", mew=0.6, label="Train Mon–Wed, test Thu–Fri" if i == 0 else None, zorder=3)
    ax.text(bb + 3.5 if bb < 50 else bb - 3.5, y + 0.3, f"{bb:.1f}%", ha="left" if bb < 50 else "right", va="center", fontsize=7.5)
    ax.text(a - 3.5, y - 0.3, f"{a:.1f}%", ha="right", va="center", fontsize=7.5)
ax.set_yticks(range(len(held))); ax.set_yticklabels([f"{names[k]}\n(n = {held[k][1]:,})" for k in reversed(list(held))], fontsize=7.5)
ax.tick_params(axis="y", length=0); ax.set_xlim(-3, 104); ax.set_ylim(-0.75, len(held) - 0.1)
ax.set_xlabel("Attacks flagged (%); n = attacks in the Thursday–Friday test")
ax.spines["left"].set_visible(False); ax.xaxis.grid(True, color=GRID, lw=0.5); ax.set_axisbelow(True)
ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.2), ncol=2, frameon=False, fontsize=7, handletextpad=0.2, columnspacing=1.0)
save(fig, "fig5_network")
print("wrote", sorted(p.name for p in FIG.glob("*.png")))


# ---- Fig. 6: third-party EEG benchmark (drawn only if results_eeg.json exists) -------------------
if (HERE / "results_eeg.json").exists():
    E = json.loads((HERE / "results_eeg.json").read_text(encoding="utf-8"))
    P, L = E["protocols"], E["leak_screen"]
    rows = [("Shuffled trials, same session", "shuffled_within_session"), ("Whole runs, same session", "by_run_within_session"),
            ("Other session (another day)", "other_session"), ("Other subjects", "other_subject")]
    lrows = [("True labels, windows shuffled", "true_labels_windows_shuffled"),
             ("True labels, trials kept together", "true_labels_trials_kept_together"),
             ("Scrambled labels, windows shuffled", "scrambled_labels_windows_shuffled"),
             ("Scrambled labels, trials kept together", "scrambled_labels_trials_kept_together")]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.5, 3.0), sharex=True, gridspec_kw={"hspace": 0.32})

    def dot(ax, y, d, colour, marker, label=None):
        ax.plot(d["ci95"], [y, y], color=colour, lw=1.1, solid_capstyle="butt")
        ax.plot(d["mean"], y, marker=marker, color=colour, ms=4.2, ls="none", label=label)
        ax.text(1.02, y, f"{d['mean']:.2f}", va="center", ha="left", fontsize=7, color=colour, transform=ax.get_yaxis_transform())

    for i, (_, k) in enumerate(rows):
        dot(a1, i - 0.16, P["tangent_space_lda"][k], BLUE, "o", "Decoder" if i == 0 else None)
        dot(a1, i + 0.16, P["log_variance_lda"][k], ORANGE, "D", "Trivial baseline" if i == 0 else None)
    for i, (_, k) in enumerate(lrows):
        dot(a2, i, L[k], BLUE, "o")
    for ax, rr in ((a1, rows), (a2, lrows)):
        ax.axvline(E["dataset"]["chance"], color=MUTE, lw=0.7, ls=(0, (3, 2)))
        ax.set_yticks(range(len(rr)))
        ax.set_yticklabels([r[0] for r in rr], fontsize=7)
        ax.set_ylim(len(rr) - 0.5, -0.5)
        ax.set_xlim(0.15, 1.0)
        ax.grid(axis="x", color=GRID, lw=0.5)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
    a1.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=7, handletextpad=0.3,
              columnspacing=1.2)
    a1.text(E["dataset"]["chance"], -0.62, "chance", fontsize=6.5, color=MUTE, ha="center", va="bottom")
    a2.set_xlabel("Accuracy, four classes (mean of 9 subjects, 95% interval)")
    save(fig, "fig6_eeg")
