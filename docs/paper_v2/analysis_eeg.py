"""
Third case study: the audit checks applied to a public EEG benchmark that the authors did not build.

Data   : BNCI 2014-001 (BCI Competition IV, set 2a). Nine subjects, two recording sessions on different days, four
         motor-imagery classes, 22 EEG channels at 250 Hz, 288 trials per session. Files A0xT.mat / A0xE.mat from
         https://bnci-horizon-2020.eu/database/data-sets (downloaded to data/eeg_bnci2014_001/, not committed).
Decoder: covariance matrices mapped to the tangent space at the training mean, then shrinkage LDA (a standard
         Riemannian pipeline). Trivial baseline: log-variance of each channel, then the same LDA. Chance is 25%.
Checks : C7  decoder against the trivial baseline and against chance
         C11 one decoder, four ways of holding data out: shuffled trials within a session, whole runs within a session,
             the other session (another day), another subject
         C10 leak screen: overlapping windows cut from one trial placed on both sides of a shuffled split
         C1  known answer in reverse: trial labels scrambled, so nothing can be decoded; a sound evaluation must return
             chance
         C4  do subjects keep their rank between the two sessions

Everything is deterministic (fixed seeds). Writes results_eeg.json.

    py -P docs/paper_v2/analysis_eeg.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt
from scipy.stats import spearmanr
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "data" / "eeg_bnci2014_001"
SEED, N_BOOT = 20261207, 10_000
FS, N_EEG = 250, 22
BAND = (8.0, 30.0)
T0, T1 = 2.5, 4.5            # seconds after trial start; the cue is at 2.0 s
WIN, STEP = 250, 31          # leak screen: 1 s windows every 0.124 s inside the 2 s epoch (9 per trial)
SUBJECTS = range(1, 10)


def load_session(subject: int, kind: str):
    """Return epochs (trials, channels, samples), labels 0..3 and the run index of every trial."""
    m = loadmat(DATA / f"A0{subject}{kind}.mat", struct_as_record=False, squeeze_me=True)
    sos = butter(4, BAND, btype="bandpass", fs=FS, output="sos")
    X, y, run = [], [], []
    k = 0
    for r in np.atleast_1d(m["data"]):
        starts = np.atleast_1d(r.trial)
        if starts.size == 0:
            continue
        assert int(r.fs) == FS
        sig = sosfiltfilt(sos, np.asarray(r.X, dtype=float)[:, :N_EEG], axis=0)
        for s, lab in zip(starts.astype(int), np.atleast_1d(r.y).astype(int)):
            a = s - 1 + int(T0 * FS)
            X.append(sig[a:a + int((T1 - T0) * FS)].T)
            y.append(lab - 1)
            run.append(k)
        k += 1
    return np.stack(X), np.array(y), np.array(run)


def covs(X):
    C = np.einsum("nct,ndt->ncd", X, X) / X.shape[-1]
    return C + 1e-10 * np.trace(C, axis1=1, axis2=2).mean() * np.eye(C.shape[1])


def _fun(C, f):
    w, v = np.linalg.eigh(C)
    return (v * f(w)[..., None, :]) @ np.swapaxes(v, -1, -2)


IU = np.triu_indices(N_EEG)
WGT = np.where(IU[0] == IU[1], 1.0, np.sqrt(2.0))


def tangent(Ctr, Cte):
    """Tangent-space vectors at the log-Euclidean mean of the training covariances."""
    ref = _fun(_fun(Ctr, np.log).mean(0), np.exp)
    isq = _fun(ref, lambda w: w ** -0.5)
    f = lambda C: _fun(isq @ C @ isq, np.log)[:, IU[0], IU[1]] * WGT  # noqa: E731
    return f(Ctr), f(Cte)


def logvar(Ctr, Cte):
    d = lambda C: np.log(np.diagonal(C, axis1=1, axis2=2))  # noqa: E731
    return d(Ctr), d(Cte)


PIPES = {"tangent_space_lda": tangent, "log_variance_lda": logvar}


def acc(feat, Ctr, ytr, Cte, yte) -> float:
    ftr, fte = feat(Ctr, Cte)
    clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(ftr, ytr)
    return float((clf.predict(fte) == yte).mean())


def cv(feat, C, y, splits) -> float:
    hit = n = 0
    for tr, te in splits:
        hit += acc(feat, C[tr], y[tr], C[te], y[te]) * len(te)
        n += len(te)
    return hit / n


def summarise(v, rng) -> dict:
    v = np.asarray(v, dtype=float)
    b = v[rng.integers(0, len(v), (N_BOOT, len(v)))].mean(1)
    return {"mean": float(v.mean()), "ci95": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))],
            "min": float(v.min()), "max": float(v.max()), "per_subject": [round(float(x), 4) for x in v]}


def main() -> None:
    rng = np.random.default_rng(SEED)
    S = {s: {k: load_session(s, k) for k in "TE"} for s in SUBJECTS}
    for s in SUBJECTS:
        for k in "TE":
            X, y, run = S[s][k]
            assert X.shape == (288, N_EEG, 500) and np.bincount(y).tolist() == [72] * 4 and len(set(run)) == 6, (s, k, X.shape)
    C = {s: {k: covs(S[s][k][0]) for k in "TE"} for s in SUBJECTS}
    Y = {s: {k: S[s][k][1] for k in "TE"} for s in SUBJECTS}
    R = {s: {k: S[s][k][2] for k in "TE"} for s in SUBJECTS}

    # C7 and C11: two pipelines, four ways of holding data out. The test data are always the second session,
    # except "within the first session", which is reported for C4.
    prot = {p: {k: [] for k in ("shuffled_within_session", "by_run_within_session", "other_session", "other_subject",
                                "shuffled_within_first_session")} for p in PIPES}
    for p, feat in PIPES.items():
        for s in SUBJECTS:
            c, y, run = C[s]["E"], Y[s]["E"], R[s]["E"]
            skf = StratifiedKFold(6, shuffle=True, random_state=SEED)
            prot[p]["shuffled_within_session"].append(cv(feat, c, y, skf.split(c, y)))
            prot[p]["by_run_within_session"].append(cv(feat, c, y, [(np.where(run != r)[0], np.where(run == r)[0])
                                                                    for r in sorted(set(run))]))
            prot[p]["other_session"].append(acc(feat, C[s]["T"], Y[s]["T"], c, y))
            others = [o for o in SUBJECTS if o != s]
            prot[p]["other_subject"].append(acc(feat, np.concatenate([C[o][k] for o in others for k in "TE"]),
                                                np.concatenate([Y[o][k] for o in others for k in "TE"]), c, y))
            prot[p]["shuffled_within_first_session"].append(cv(feat, C[s]["T"], Y[s]["T"], skf.split(C[s]["T"], Y[s]["T"])))
    res = {"dataset": {"name": "BNCI 2014-001 (BCI Competition IV 2a)", "subjects": 9, "sessions": 2, "classes": 4,
                       "trials_per_session": 288, "channels": N_EEG, "band_hz": list(BAND),
                       "epoch_s_after_trial_start": [T0, T1], "chance": 0.25, "trials_excluded": 0},
           "n_boot": N_BOOT, "seed": SEED,
           "protocols": {p: {k: summarise(v, rng) for k, v in d.items()} for p, d in prot.items()}}
    ts = prot["tangent_space_lda"]
    res["differences_tangent_space"] = {}
    for a, b in (("shuffled_within_session", "by_run_within_session"), ("shuffled_within_session", "other_session"),
                 ("other_session", "other_subject"), ("shuffled_within_session", "other_subject")):
        d = np.array(ts[a]) - np.array(ts[b])
        res["differences_tangent_space"][f"{a}__minus__{b}"] = dict(summarise(d, rng), subjects_lower=int((d > 0).sum()))
    res["decoder_minus_baseline"] = {k: dict(summarise(np.array(ts[k]) - np.array(prot["log_variance_lda"][k]), rng),
                                             subjects_decoder_better=int((np.array(ts[k]) > np.array(prot["log_variance_lda"][k])).sum()))
                                     for k in ts}
    r4 = spearmanr(ts["shuffled_within_first_session"], ts["shuffled_within_session"])
    res["subject_rank_between_sessions"] = {"spearman": float(r4.statistic), "p": float(r4.pvalue), "n": 9}

    # C10 and C1: overlapping windows from one trial on both sides of a shuffled split, with true and scrambled labels.
    leak = {k: [] for k in ("true_labels_windows_shuffled", "true_labels_trials_kept_together",
                            "scrambled_labels_windows_shuffled", "scrambled_labels_trials_kept_together")}
    offs = list(range(0, 500 - WIN + 1, STEP))
    for s in SUBJECTS:
        X, y, _ = S[s]["E"]
        W = np.concatenate([X[:, :, o:o + WIN] for o in offs])
        cw = covs(W)
        grp = np.tile(np.arange(len(y)), len(offs))
        yperm = np.random.default_rng(SEED + s).permutation(y)
        for name, lab in (("true_labels", y), ("scrambled_labels", yperm)):
            yw = np.tile(lab, len(offs))
            leak[f"{name}_windows_shuffled"].append(
                cv(tangent, cw, yw, StratifiedKFold(6, shuffle=True, random_state=SEED).split(cw, yw)))
            leak[f"{name}_trials_kept_together"].append(
                cv(tangent, cw, yw, StratifiedGroupKFold(6, shuffle=True, random_state=SEED).split(cw, yw, grp)))
    res["leak_screen"] = {"window_samples": WIN, "step_samples": STEP, "windows_per_trial": len(offs),
                          **{k: summarise(v, rng) for k, v in leak.items()}}
    (HERE / "results_eeg.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for p in PIPES:
        print(p, {k: round(v["mean"], 3) for k, v in res["protocols"][p].items()})
    print("leak", {k: round(v["mean"], 3) for k, v in res["leak_screen"].items() if isinstance(v, dict)})
    print("rank", res["subject_rank_between_sessions"])


if __name__ == "__main__":
    main()
