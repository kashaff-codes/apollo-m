# APOLLO-M evidence ledger (for paper v2)

Compiled 2026-12-07 from the local checkout only (no web). Paths are relative to `apollo-m/`.
Repo state: `main` at `86a04c8` (2026-12-01), **2 commits behind `origin/main`** (two later live-ingest commits, read
with `git show origin/main:...` where noted). `docs/final/` and `docs/paper_v2/` are untracked. Nothing was modified,
regenerated or committed; a SHA-256 snapshot of `outputs/`, `data/`, `docs/paper/` was identical before and after the
test run.

**Status tags used in every table**

* **DATA** = read directly from the named JSON/CSV in this checkout.
* **COMPUTED** = computed for this ledger from the named committed file; the number is *not stored anywhere in the repo*
  (scripts were in the session scratchpad, not in the repo). Re-derive before publishing.
* **PROSE-ONLY** = appears only in a doc / docstring / commit message; no committed data file carries it.
* **CODE** = a constant or rule read from source code.

Gitignored inputs are **absent on this machine**: `data/real_torrent_2026_08/` holds only `.gitignore`;
`data/jigsaw_toxicity.csv`, `data/reddit_live_sample.csv`, `data/corpus_summary.json`, `data/apollo_comments*.csv` do not
exist. Anything that lives only there is PROSE-ONLY here.

---

## 1. Corpora

### 1.1 Benchmark (`benchmark`, declared simulation)

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Comments | 261,337 | 60 communities x 120 days = 7,200 community-days | DATA `data/apollo_daily.csv`:sum(comment_count); `outputs/meso_report.csv`:sum(total_comments); `docs/paper/results.json`:benchmark_comments | `simulate_data.py` | One instantiation, `SEED = 42` hard-coded |
| Window | 2026-03-01 -> 2026-06-28 (120 days, every community 120 rows) | 60 | DATA `data/apollo_daily.csv`:date | `simulate_data.py` | - |
| Planted trajectories | 15 destabilising / 9 improving / 36 stable | 60 | DATA `data/ground_truth.json`:trajectory | `simulate_data.py` | Monotonic ramp only |
| Text pool | 12,000 texts scored once by toxic-bert | - | CODE `simulate_data.py`:POOL_SIZE | `simulate_data.py` | Pool file `data/jigsaw_toxicity.csv` is absent; despite the name its columns are `class (0 hate, 1 offensive, 2 neither), tweet`, i.e. the Davidson et al. tweet corpus, not Jigsaw |
| Distinct authors | not recorded | - | - | - | Only per-day `unique_authors` exists; authors are synthetic |
| Unchanged since preprint | byte-identical to commit `cd481b4` (2026-09-05) | 8 pinned files | DATA `docs/paper/inputs.sha256` (all 8 hashes re-computed: OK); `git diff cd481b4 HEAD` is empty for all paper inputs, `results.json`, `bootstrap_ci.py`, `paper.pdf`, `simulate_data.py`, `validate_simulation.py` | `tests/test_paper_inputs.py` | `outputs/meso_report.csv` and `outputs/forecast_results.csv` were overwritten by the Nov-18 merge and restored on Nov-19 (`17e0abc`); the manifest itself was only created on 2026-11-19 (`e63f386`) |
| Stale file | `outputs/eda_report.txt` says 21,461 raw rows, 383 subreddits, 72.79% toxic | - | DATA `outputs/eda_report.txt` | old `main.py` run | Contradicts the benchmark (261,337 / 60); leftover from an earlier pipeline, last touched `17e0abc` |

### 1.2 Real, Arctic Shift API, Jul-Aug 2026 (`real_api_2026_07`) - the preprint corpus

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Comments | 116,853 | 24 communities | DATA `outputs/real/data_provenance.json`:comments; `outputs/real_reddit_summary.json`:comments_scored; `outputs/real_reddit_daily.csv`:sum(comment_count) | `ingest/arctic_shift.py` -> `score_real_reddit.py` | - |
| Distinct authors | 68,043 | - | DATA `outputs/real/data_provenance.json`:authors | `score_real_reddit.py` | - |
| Window | 2026-07-02 -> 2026-08-11, 41 days; 960 community-days (38-41 days per community) | 24 | DATA `outputs/real_reddit_daily.csv` | `score_real_reddit.py` | - |
| Collection | Arctic Shift search API, per subreddit per day, target `max(40, per_sub // days)` comments, paging the `before` cursor backwards (newest first) | - | CODE `ingest/arctic_shift.py`:collect, fetch_subreddit | - | Not a random sample: it is the *last* comments of each UTC day. No seed. The CLI arguments actually used are not recorded anywhere |
| Cleaning | drops empty / `[deleted]` / `[removed]`, dedupe by id | - | CODE `ingest/arctic_shift.py` | - | No counts recorded. **No bot / boilerplate filter** |
| Mean toxicity / toxic rate | 0.098 / 0.0876 | 116,853 | DATA `outputs/real_reddit_summary.json`:mean_toxicity_overall, toxic_rate_overall | `score_real_reddit.py` | Toxic cut here is **>= 0.5** (line 97), not the 0.6 of `main.Config` |
| Between-community spread (max - min mean toxicity) | 0.1643 | 24 | DATA `outputs/real_reddit_summary.json`:between_community_spread | `score_real_reddit.py` | `docs/REPORT_UPDATES.md` says 0.093 (PROSE-ONLY, stale) |
| Collected by | Kashaf Fatima | - | CODE `apollo_datasets.py`:credit | - | - |

### 1.3 Real, full monthly dump RC_2026-08 (`real_torrent_2026_08`)

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Comments scored | 1,087,806 | 39 communities | DATA `outputs/real_torrent_2026_08/data_provenance.json`:comments; `daily_series.csv`:sum(comment_count); `filter_volume_by_subreddit.csv`:sum(kept) | `scripts/local/filter_arctic_dump.py`, `scripts/local/torrent_2026_08/*` | Capped sample, 7.70% of eligible comments (COMPUTED 1,087,806 / 14,135,881) |
| Eligible before cap | 14,135,881 | 39 | DATA `filter_volume_by_subreddit.csv`:sum(eligible_before_cap) | `check_filter_output.py` | - |
| Matched / deleted-removed | 14,834,419 / 698,538 | - | PROSE-ONLY `docs/NEW_DATA_NOTES.md` Part H | `check_filter_output.py` (console) | Arithmetic consistent (14,834,419 - 698,538 = 14,135,881) but no committed file holds the two inputs |
| Dump | `RC_2026-08.zst`, 51,525,496,195 bytes, 367,543,312 lines, infohash `f4848163...`, SHA-256 `30da6cc4...` | - | DATA `data_provenance.json`:infohash, dump_sha256; CODE `config.py`:DUMP_SIZE_BYTES; line count PROSE-ONLY | `filter_arctic_dump.py --hash` | Line count is not in a committed data file |
| Distinct authors | 450,940 | - | DATA `data_provenance.json`:authors | `run_pipeline.py` | - |
| Window | 2026-08-01 -> 2026-08-31 (31 days); 1,209 community-days | 39 | DATA `daily_series.csv`; `data_provenance.json`:date_range | `build_daily.py` | - |
| Sampling rule | reservoir sample, <= 1,000 comments per subreddit per UTC day, seed 42 | - | DATA `data_provenance.json`:filter; CODE `config.py`:FILTER_CAP, FILTER_SEED | `filter_arctic_dump.py` | 934 of 1,209 community-days hit the cap (DATA `filter_volume_by_subreddit.csv`:sum(days_hit_cap)); 28 communities capped on >= 25 days (DATA `investigations.json`:I4) |
| Cleaning | drops body in {`[deleted]`, `[removed]`, empty, `[ Removed by Reddit ]`}, author `[deleted]`, duplicate ids | - | CODE `filter_arctic_dump.py` l.65, 121, 133 | - | **No bot / boilerplate filter** (that filter was written a day later for the rebuild). AutoModerator text is in this corpus |
| Row re-verification | "1,087,806 found, 0 mismatched" (3/3 gate) | 1,087,806 | **PROSE-ONLY** `docs/HANDOFF_torrent_data.md` section 6; `docs/NEW_DATA_NOTES.md` Part B and H | `scripts/local/torrent_2026_08/verify_kept_rows.py` (streams the dump again, blake2b digest of subreddit / author / body / score / created_utc per kept id) | The gate printed to console; **no committed output file records it** and the inputs are not on this machine. Cite as "reported by the collector's verification script" |
| Two-pass scoring | 1,087,796 agree within 1e-4; 10 CPU-adjudicated; 3 GPU driver faults; 1 NaN from the GPU | 1,087,806 | PROSE-ONLY `docs/NEW_DATA_NOTES.md` Part E, H (`scoring_resolution.json` is gitignored, absent) | `scoring.py score / --pass2 / adjudicate` | Unverifiable here |
| Mean toxicity; toxic rate | 0.118683; 0.0950 (>= 0.6); 0.1072 (>= 0.5) | 1,087,806 | COMPUTED from `daily_series.csv` (comment-weighted avg_toxicity, toxic_rate, toxic_rate_050); matches Part H prose | `check_scores.py` | - |
| Forecastable communities | 38 of 39 | 39 | DATA `coverage.csv`:qualifies_forecast; `data_provenance.json`:communities_forecast | `build_daily.py` | r/worldpolitics: 1,918 comments, 19 days >= 50 comments, longest run 5 |
| Coverage rule | a day counts with >= 50 scored comments; forecast needs >= 24 consecutive counting days | - | CODE `config.py`:MIN_COMMENTS_PER_DAY, MIN_CONSECUTIVE_DAYS | - | "Fixed before scoring" is a prose statement |
| Collected by | Rizwan Saleem | - | CODE `apollo_datasets.py`:credit; git author of `c7a43c7`..`e3d2be4` (2026-11-17) | - | - |

### 1.4 Real, Arctic Shift rebuild Oct-Nov 2026 (`real_arctic_2026_10`)

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Comments analysed | **246,268** loaded, 29 duplicates removed, **246,239** analysed | 38 communities | DATA `outputs/real_arctic_2026_10/eda_report.txt`; `daily_series.csv`:sum(comment_count) = 246,268; `meso_report.csv`:sum(total_comments) = 246,239; `outputs/web_evidence.json`:corpora[3].comments = 246,239 | `build_corpus.py` -> MICRO -> `run_full_from_cache.py` / `main.py` | See next row |
| "257,129 comments" / "539,063 Arctic Shift comments" | 257,129; 539,063 | - | **PROSE-ONLY** `apollo_datasets.py` (source and summary strings), `README.md` l.78 ("257,129 sampled, 246,239 analysed"), `docs/final/content_*.py` | `build_corpus.py` would write `data/corpus_summary.json` (not committed, absent) | **No data file behind either number.** The final report also says the bot filter "removed 3,686 of 255,082 scored comments" (`docs/final/content_b.py` l.143); 257,129 / 255,082 / 3,686 / 246,268 do not reconcile with each other |
| Window | 2026-10-23 -> 2026-11-15, 24 days; 688 community-days | 38 | DATA `daily_series.csv` | `build_corpus.py` (longest contiguous run of dates, cap 1,000 per subreddit-day, reservoir, seed 42) | "Contiguous" is corpus-level only: **4 of 38 communities have all 24 days**; 27 have >= 19; 5 have 1-2 days (COMPUTED from `daily_series.csv`) |
| Thin communities | 5 flagged `insufficient_history` (observed_days < 7): PublicFreakout 1, mildlyinfuriating 1, relationship_advice 1, wallstreetbets 1, tifu 2 | 38 | DATA `meso_report.csv`:observed_days, insufficient_history | `main.flag_insufficient_history` | Values are left untouched (churn 0.0, CHI 80-93) |
| Distinct authors | not recorded | - | - | - | No committed file has an author count |
| Cleaning | deleted / removed / duplicate ids (`build_corpus.py`); bot accounts (`^automoderator$`, `[-_]bot$`, `^bot[-_]`) and bodies >= 100 chars repeated >= 5 times (`main.drop_bots_and_boilerplate`) | - | CODE `build_corpus.py`, `main.py` l.267-285 | - | Counts removed are PROSE-ONLY (3,686; "about 1.4 percent") |
| Daily-count artefact | "64 percent of daily counts are multiples of 100" | 688 | PROSE-ONLY `docs/final/content_c.py` | - | In the committed (post-filter) series only 1.9% are exact multiples of 100 and 23% sit within 5 below one (COMPUTED); the 64% presumably refers to the pre-filter file, absent |
| Toxic rates | 11.61% "overall toxic rate", 9.21% "flagged" | 246,239 | DATA `eda_report.txt` | `main.py` EDA | The file does not define the two rates |
| Collected by | Aaqib Mehmood | - | CODE `apollo_datasets.py`:credit; git author `0fab465`, `86c9724`, `d5d0534` (2026-11-18) | - | - |

### 1.5 Auxiliary real data

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Forward-test actuals | 91,101 scored comments = 68,349 (1-5 Sep, 39 communities) + 22,752 (16-17 Nov, 32 communities) | 259 community-days | DATA `outputs/forward_test/actual_daily.csv`:sum(n_comments) | `scripts/forward_test.py fetch / score / evaluate` | Final report and README attribute all 91,101 to "those days" (September); only 68,349 are September |
| Live ingest | 170,510 comments in 25 runs (local); 193,039 in 27 runs on `origin/main` | 83 communities tracked | DATA `outputs/live/status.json`; `outputs/live/pulse.csv` | `scripts/live_ingest.py` | See section 7 |
| Live seed | 2,116 comments, 37 of 39 communities, 2026-11-16..18 | - | DATA `outputs/live_seed.provenance.json` | `build_live_seed.py` | 2 communities failed (HTTPError) |

---

## 2. Cross-corpus agreement

Quantity ranked: **per-community mean toxic-bert score** (`toxicity_rate` in `meso_report.csv`, which is a mean score, not
a thresholded rate). Stored rho values come from `dashboard/data.py:rank_agreement` via
`scripts/export_web_evidence.py`; the 0.916 is also written by `scripts/local/torrent_2026_08/verify_outputs.py`
(pre-declared expectation E10, "match if rho > 0"). **p-values and intervals are not stored anywhere; they are COMPUTED
here** (scipy `spearmanr`; Fisher-z 95% CI).

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Mean toxicity, API Jul-Aug vs RC_2026-08 | rho = 0.916 (p = 4.1e-06; CI 0.75-0.97) | 14 shared | DATA `outputs/web_evidence.json`:agreement[0]; `outputs/real_torrent_2026_08/expectations_check.csv`:E10. p / CI COMPUTED | `export_web_evidence.py`; `verify_outputs.py` | n = 14 |
| Mean toxicity, API Jul-Aug vs rebuild | rho = 0.864 (p = 6.8e-05; CI 0.62-0.96) | 14 shared | DATA `web_evidence.json`:agreement[1]. p / CI COMPUTED | `export_web_evidence.py` | 2 of the 14 are thin (1 day); excluding thin rows: rho 0.846, n = 12 (COMPUTED) |
| Mean toxicity, RC_2026-08 vs rebuild | rho = 0.892 (p = 5.7e-14; CI 0.80-0.94) | 38 shared | DATA `web_evidence.json`:agreement[2]. p / CI COMPUTED | `export_web_evidence.py` | Same 39-community roster by design; excluding 5 thin rows: rho 0.890, n = 33 (COMPUTED) |
| Mean toxicity vs live 7-day window | 0.836 (API, n = 23), 0.852 (RC, n = 39), 0.839 (rebuild, n = 38) | - | COMPUTED from `outputs/live/meso_report.csv` vs the three meso reports | none in repo | Live roster overlaps the rebuild's |
| **CHI** across corpora | API-RC 0.952 (n = 14); API-rebuild 0.495 (n = 14, p = 0.072); RC-rebuild 0.560 (n = 38) | - | COMPUTED from the meso reports | none in repo | Not comparable to the toxicity figure: polarisation and echo (45 of 100 CHI points) come from one static 2014-2017 SNAP graph and are **identical across corpora (rho = 1.000)**, so part of CHI agreement is by construction; the rebuild's low figures are driven by the 5 thin communities with churn 0 (excluding them: RC-rebuild 0.967, n = 33; API-rebuild 0.930, n = 12) |
| Instability score across corpora | API-RC 0.345 (n = 14, p = 0.23); API-rebuild 0.372 (n = 14, p = 0.19); RC-rebuild 0.444 (n = 38, p = 0.005) | - | COMPUTED | none | The trend component alone does not replicate: `toxicity_trend` rho = 0.033, 0.273, 0.067 |
| Churn across corpora | API-RC 0.855; API-rebuild 0.724; RC-rebuild 0.569 | 14 / 14 / 38 | COMPUTED | none | Churn is cap-sensitive (section 6) |

### Preprint section 5.6 re-checked (CHI rank, low first, vs instability rank)

All COMPUTED from each corpus's `meso_report.csv` (columns `community_health_index`, `instability_score`); no repo script
does this for the new corpora (`docs/paper/bootstrap_ci.py` does it for `outputs/real/` only).

| Corpus | Spearman rho (p) | Kendall tau (p) | n | Moved >= 5 places | Largest move | Top-5 shared | Caveat |
|---|---|---|---|---|---|---|---|
| API Jul-Aug (preprint) | 0.383 (0.065) | 0.265 (0.070) | 24 | 13 | 17 (r/changemyview) | 2 (PublicFreakout, politics) | Reproduces `docs/paper/results.json`:real exactly. Fisher CI -0.02..0.68 |
| RC_2026-08 | **0.558 (0.0002)** | 0.405 (0.0003) | 39 | 21 | 34 (r/unpopularopinion) | 1 (worldpolitics) | CI 0.29..0.74. Higher than the preprint's and clearly > 0 |
| Rebuild Oct-Nov | 0.218 (0.19) | 0.172 (0.13) | 38 | 26 | 31 (r/unpopularopinion) | 2 (RoastMe, TwoXChromosomes) | Excluding the 5 thin communities: 0.363 (p = 0.038), n = 33 |
| Benchmark (for reference) | 0.524 (< 0.0001) | 0.407 | 60 | 50 | 46 (r/The_Donald) | 2 | - |
| Live | n/a | n/a | 77 | - | - | - | `outputs/live/meso_report.csv` has no instability score |

Reading: "the two orderings differ" holds on every corpus (rho 0.22-0.56, at most 2 shared in the top five), but the
preprint's specific 0.383 sits inside a wide range and the largest corpus gives 0.558.

---

## 3. Forecasting

### 3.1 Held-out backtests (single origin: last 5 observed days of each series held out)

| Corpus | n communities / community-days | TFT p50 MAE | Last value | Recent (14-day) mean | p10-p90 coverage | TFT beats last / mean | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|---|---|---|---|
| Benchmark | 60 / 300 | **0.05437** | 0.07665 | 0.05731 | 0.84 | 38 / 41 of 60 | DATA `outputs/forecast_summary.json`; recomputed from `outputs/forecast_backtest.csv` | `gen_forecasts.py` (seed 42, 6 epochs, lookback 14, horizon 5, no comment_count) | One seed. The TFT wins here, on planted ramps |
| API Jul-Aug | 24 / 119 | 0.02605 | 0.03486 | **0.02390** | 0.765 | 19 / 8 of 24 | DATA `outputs/real/forecast_summary.json`; `outputs/real/forecast_backtest.csv` | `gen_forecasts.py --real` | One seed |
| RC_2026-08, seed 42 | 38 / 190 | 0.02008 | 0.01633 | **0.01136** | 0.837 | 18 / 12 of 38 | DATA `outputs/real_torrent_2026_08/forecast_eval.json`:per_seed.42; recomputed from `forecast_seeds.csv` | `scripts/local/torrent_2026_08/forecast.py` (CPU) | Seeds 43 / 44: MAE 0.02107 / 0.01854; coverage 0.900 / 0.805; beats mean in 8 / 11. Cross-corpus tables quote seed 42 only |
| Rebuild Oct-Nov | 32 / 136 | 0.02133 | 0.02386 | **0.01882** | 0.728 | 19 / 12 of 32 | DATA recomputed from `outputs/real_arctic_2026_10/forecast_backtest.csv` (weighted by n_days); `outputs/web_evidence.json`:backtest | `main.py` / `run_full_from_cache.py` via `TFTForecaster.backtest` | **Different TFT configuration** (768-d text embeddings -> 32 PCA covariates; epochs not recorded) and produced **before** the PCA-leak fix `0f18f4c` (the PCA was fitted on held-out days too); the commit message says it "should be re-run" and it was not. 16 communities have 5 held-out days, the rest 1-4 |

Across seeds on RC_2026-08 the p50 of the same community-day differs by 0.0113 on average, max 0.0330 (DATA
`forecast_eval.json`:across_seeds): the seed spread is as large as the gap between methods.

### 3.2 RC_2026-08 improvement experiment (rolling origin, blends)

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Baselines at 5 origins (Aug 14, 17, 20, 23, 26) | persistence 0.016544 / 0.013109 / 0.012730 / 0.014676 / 0.016326; 14-day mean 0.012202 / 0.011277 / 0.011445 / 0.011636 / 0.011361; pooled 0.014677 vs 0.011584 | 38 communities x 5 days per origin | DATA `outputs/real_torrent_2026_08/improvement/forecast_improvement.json`:B2.baselines_by_origin, baselines_pooled | `improve_forecast.py` | Origins 3 days apart overlap by 2 days |
| TFT re-trained at 3 origins (Aug 20 / 23 / 26), seeds 42 / 43 / 44 | 0.0309 / 0.0327 / 0.0346; 0.0194 / 0.0273 / 0.0210; 0.0201 / 0.0211 / 0.0185; pooled mean 0.02506 vs persistence 0.01458, mean14 0.01148 | 38 x 5 x 3 origins | DATA `forecast_improvement.json`:B2.tft.by_origin_seed, pooled_common_origins | `improve_forecast.py` | Only 3 origins possible (the code needs 19 training days); 2-8 training windows per community |
| Blends w*TFT + (1-w)*mean14 | no blend beats the 14-day mean on any seed (w = 0.25, seed 42: +0.00065 [-0.00038, +0.00189]) | 190 community-days | DATA `forecast_improvement.json`:B1 | `improve_forecast.py` | - |
| Pre-registration of this experiment | `PREREGISTRATION.md` SHA-256 `4137640a...` matches the hash quoted in `RESULTS.md` | - | DATA (hash recomputed) | - | Pre-registration and results were committed **in the same commit** `e3d2be4` (2026-11-17T21:42+05:00); git gives no evidence of ordering, only the author's statement |

### 3.3 Forward test (`outputs/forward_test/`)

Protocol (CODE `scripts/forward_test.py`): TFT (lookback 14, horizon 5, 6 epochs, CPU, no comment_count, seeds
42 / 43 / 44) fed the RC_2026-08 daily series forecasts 1-5 Sep 2026; baselines = last observed day and mean of the last
14 observed days. For the rebuild, Aaqib's already-committed 16-20 Nov forecasts are scored on 16-17 Nov only. Actuals:
first 100 comments after 00:00 / 06:00 / 12:00 / 18:00 UTC per community-day from the Arctic Shift API, scored with
toxic-bert (512 chars, 256 tokens), bot / boilerplate filter applied, a day counts with >= 50 comments. Paired bootstrap
over community-days, 5,000 resamples, seed 2026.

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Sep 1-5: MAE 14-day mean / TFT (mean of 3 seeds) / last value | **0.01658 / 0.01780 / 0.01807** | 39 communities, 193 community-days | DATA `summary.json`:rc_2026_08.mae; recomputed from `results.csv`:abs_err | `forward_test.py evaluate` | The headline TFT is the **average of three seeds' quantiles** (an ensemble); single seeds are 0.01902 / 0.01839 / 0.02081, each worse than last value |
| Sep 1-5: TFT - mean14 | +0.00122, 95% CI [+0.00026, +0.00214] | 193 | DATA `summary.json`:rc_2026_08.tft_minus_mean14 | same | Resamples community-days as independent; resampling whole communities gives [+0.00022, +0.00221] (COMPUTED). Wilcoxon p = 0.029 (COMPUTED). The difference is 7% of the MAE |
| Sep 1-5: TFT vs last value | -0.00027, Wilcoxon p = 0.48 | 193 | COMPUTED from `results.csv` | none | Not distinguishable |
| Sep 1-5: communities where TFT beats mean14 / last | 18 / 22 of 39 | 39 | DATA `summary.json` | same | - |
| Sep 1-5: p10-p90 coverage | **0.6736** (130 of 193); nominal 0.80 | 193 | DATA `summary.json`:coverage_p10_p90 | same | Per seed: 0.751 / 0.642 / 0.497 (COMPUTED from `results.csv`). Misses: 12.4% below p10, 20.2% above p90 |
| Sep 1-5: MAE by horizon 1..5 | mean14 0.01461 / 0.01650 / 0.01683 / 0.01599 / 0.01903; TFT 0.01541 / 0.01645 / 0.01818 / 0.01812 / 0.02093; last 0.01682 / 0.01619 / 0.01790 / 0.01795 / 0.02159 | 38-39 per day | DATA `summary.json`:mae_by_horizon | same | - |
| Nov 16-17: MAE mean14 / TFT / last | **0.01520 / 0.01860 / 0.01882** | 31 communities, 62 community-days | DATA `summary.json`:arctic_2026_10.mae | same | One TFT run (`tft_committed`); horizons 1-2 only |
| Nov 16-17: TFT - mean14 | +0.00340, 95% CI [-0.00016, +0.00679] | 62 | DATA `summary.json` | same | **Interval includes zero**; Wilcoxon p = 0.099 (COMPUTED) |
| Nov 16-17: coverage | 0.6452 (40 of 62) | 62 | DATA `summary.json` | same | - |
| Nov 16-17: TFT beats mean14 / last | 13 / 15 of 31 | 31 | DATA `summary.json` | same | - |
| Community-days dropped | r/worldpolitics on Sep 4, Sep 5, Nov 16, Nov 17 (22-38 comments, below 50) | 4 | DATA `actual_daily.csv`:counts | same | - |
| Comments behind actuals | median 372 (Sep) / 390 (Nov) per community-day | 259 | DATA `actual_daily.csv`:n_comments | same | A different estimator from the training series (first 100 per 6-hour window + bot filter, vs a whole-day reservoir of <= 1,000 with no bot filter); mean bias of mean14 is only -0.0004 (COMPUTED) |
| "67% to 84%" coverage | 0.674 = forward test, Sep (TFT 3-seed mean); 0.84 = benchmark backtest (also 0.837 = RC held-out, seed 42) | - | DATA `summary.json`; `outputs/forecast_summary.json` | - | The two ends are different tests on different data; real-corpus backtests span 0.73-0.90 |

### 3.4 Evidence of pre-registration (git + local file times)

| Event | Timestamp | Evidence |
|---|---|---|
| Rebuild TFT forecasts for 16-20 Nov (final version) | 2026-11-18T07:01:26+05:00 = **2026-11-18 02:01:26 UTC** | Commit `d5d0534ab9666aced66959f76b8e9f8b44234013` (Aaqib Mehmood), `outputs/forecast_results.csv`; byte-identical to today's `outputs/real_arctic_2026_10/forecast_results.csv` (SHA-256 `b658eff6...`). Two earlier versions the same morning (`0fab465` 05:27, `86c9724` 06:10 +05:00) had different values |
| Sep 1-5 forecasts + baselines generated | 2026-11-18 22:37:58 UTC | DATA `outputs/forward_test/forecasts.meta.json`:made_at_utc |
| Forecasts committed (with the full script, including the `evaluate` step) | 2026-11-19T03:38:11+05:00 = **2026-11-18 22:38:11 UTC** | Commit `5dace0a4e3f2143d62f2e5ec6a79c12c91930da0` (Kashaf Fatima): `outputs/forward_test/forecasts.csv` (1,167 rows), `forecasts.meta.json`, `scripts/forward_test.py`. `git log --follow` shows this is the only commit touching `forecasts.csv` |
| First / last raw actuals fetched | 2026-11-19 03:38:26 -> 04:45 +05:00 (first file 15 s after the commit) | mtimes of the 1,036 files in gitignored `data/forward_test/raw/` on this machine (780 Sep + 256 Nov windows; all four windows complete) |
| Script changed between forecast and results | fetch ordering only (`_jobs()` priority) | `git diff 5dace0a d953032 -- scripts/forward_test.py`; evaluation code unchanged |
| Results committed | 2026-11-19T05:46:44+05:00 = 2026-11-19 00:46:44 UTC | Commit `ee213959820045048554dcd30d9093a515cce188`: `results.csv`, `summary.json`, `actual_daily.csv` |

What this does and does not establish:

* **Blind to the actuals: supported.** The forecast commit precedes the first fetch by seconds and the results by
  2 h 08 min, with the scoring rule already in the committed script.
* **Not prospective in calendar time.** The days forecast (1-5 Sep 2026) were **74-78 days in the past** when the
  forecast was committed (18 Nov). For the rebuild, 16-17 Nov had also already ended when the final forecast version was
  committed (18 Nov 02:01 UTC); the genuinely future days of that file (18-20 Nov) were **never scored**. The phrases
  "days that had not happened" (commit `ee21395`, `scripts/forward_test.py` docstring, README l.109, final report
  section 6.6) are wrong as written; "days not yet collected or seen" is what the evidence supports.
* Commit dates are author-side; both commits are on `origin/main`, but push time cannot be checked offline.
* The method ranking was already known from the 27-31 Aug held-out test on 17 Nov, with the same code and seeds; the
  forward test replicates that ranking, it was not the first look.

### 3.5 Train / test split and leakage (`models/tft_forecaster.py`)

| Question | Finding | Evidence | Caveat |
|---|---|---|---|
| Is the split forward in time? | Yes. One global cutoff: training rows are `time_idx <= max - horizon` (5 days); no random split, no validation set, no early stopping (fixed epochs) | CODE `build_dataset` (for_training branch), `train` | Single origin per corpus, except the RC rolling-origin experiment |
| Backtest inputs | Encoder history `<= cutoff`, future rows are placeholders; baselines use the same history | CODE `backtest`, `_with_future_rows` | - |
| Normaliser | pytorch-forecasting default, built from the cutoff-limited training frame | CODE `TimeSeriesDataSet(working, ...)` | Not set explicitly |
| Embedding PCA | Fitted on all rows (including held-out days) until `0f18f4c` (2026-11-19); training rows only since | CODE `fit_embedding_pca(fit_until=...)`; commit message | Affects only the rebuild (the only corpus with `embed_*` columns); its committed backtest predates the fix |
| Old hindcast files | `outputs/forecast_results.csv` and `outputs/real/forecast_results.csv` (both dated 2026-08-12..16) are predictions of each series' **last 5 observed days**, stamped with future dates | CODE `gen_forecasts.py` docstring; `apollo_datasets.py` (`forecast="hindcast"`); DATA dates in both files | These are pinned preprint inputs: the preprint's Table 4 TFT row and Figure 8 are hindcasts, not forecasts of unseen future days. For the API corpus `gen_forecasts.py` adds that for shorter series "part of what was shown as a forecast was an in-sample fit" |
| Forward test "trained on all of August" | Weights are fitted on windows ending <= **26 Aug** (the forecaster always withholds the last 5 days from training); 27-31 Aug enter only as encoder input | CODE `forward_test.forecast` calls `f.train(hist)` then `predict_quantiles(future=True)`; `forecast_seeds.csv`:training_cutoff_time_idx = 25 for the same data | `forecasts.meta.json`:trained_until = "2026-08-31" overstates the training window. No leakage; the TFT simply never trains on its most recent 5 days |
| Rebuild forward forecast | `trained_until` 2026-11-15; the same 5-day withholding applies | DATA `forecasts.meta.json` | - |

---

## 4. Benchmark audit numbers and preprint future work

### 4.1 Current values vs `docs/paper/results.json`

| Claim | Value now | n | Source file:key | Producing script | Matches preprint? / caveat |
|---|---|---|---|---|---|
| Instability score ROC-AUC | 1.0000 | 60 (15 pos) | DATA `outputs/validation.json`:detection.instability_score_roc_auc; recomputed from `outputs/meso_report.csv` + `data/ground_truth.json` | `validate_simulation.py` | Yes (1.000). `toxicity_trend` alone is also 1.000 (COMPUTED) |
| CHI ROC-AUC (low first) | 0.5748 (validation.json) / 0.5741 (tie-averaged) | 60 | DATA `validation.json`:detection.chi_roc_auc; COMPUTED | `validate_simulation.py` (argsort ranks, no tie averaging) vs `bootstrap_ci.py` (average ranks) | Preprint 0.574. The 0.5748 / "0.575" quoted in `main.py` comments, `web_evidence.json` and the final report is the variant without tie correction |
| Toxicity ROC-AUC | 0.6489 | 60 | DATA `validation.json`:detection.toxicity_only_roc_auc | same | Yes (0.649) |
| Polarisation / echo / churn AUC | 0.4600 / 0.4644 / 0.4978 | 60 | COMPUTED from `meso_report.csv` | - | Yes (0.460 / 0.464 / 0.498, `results.json`:table1) |
| Distinct values, modal count | polarisation 18 (0.0699 x 42); echo 18 (0.4399 x 42); churn 59; toxicity 60 | 60 | COMPUTED | - | Yes. 10 of the 15 planted communities are among the 42 fallback rows |
| TFT slope ROC-AUC | 0.7319 | 60 | DATA `validation.json`:forecast_tft.slope_roc_auc; recomputed from `outputs/forecast_results.csv` | `validate_simulation.py` | Yes (0.732) |
| TFT "recall" | 15 / 15 planted predicted rising | 15 | DATA `validation.json`:forecast_tft.destabilising_recall = 1.0 | same | **43 of 60 communities are predicted rising** (24 of 36 stable, 4 of 9 improving; COMPUTED), so precision is 15 / 43 = 0.35 |
| TFT mean slope by class | +0.002351 / +0.000923 / -0.000777 (destabilising / stable / improving) | 60 | DATA `validation.json`:forecast_tft.mean_slope_by_trajectory | same | Yes |
| OLS slope AUC, full 120 days / last 30 | 1.000 / 0.9985 | 60 | COMPUTED from `data/apollo_daily.csv`; `results.json`:table4 | `docs/paper/bootstrap_ci.py` | Yes (1.000 / 0.999) |
| GraphSAGE structural risk AUC | 0.4154 | 18 (5 pos) | DATA `outputs/component_evaluation.json`:graphsage_structural_risk; recomputed from `meso_report.csv`:gnn_risk | `evaluate_components.py` | Yes. Still 18 of 60: not re-scored |
| Recommender policy fidelity | exact agreement 1.0 (benchmark n = 60, real n = 24); 0.9982 on 4,000 held-out synthetic | - | DATA `component_evaluation.json`:recommender_policy_fidelity | `evaluate_components.py` | Fidelity to its own threshold policy, not accuracy |
| Benchmark held-out forecast (new since the preprint) | TFT 0.0544 < recent mean 0.0573 < last value 0.0767 | 300 days | DATA `outputs/forecast_summary.json` | `gen_forecasts.py` | New: on the benchmark the TFT **beats** both baselines on level error, while losing the slope-AUC comparison to OLS |
| Stale status file | `outputs/metrics.json` says GNN "not_run ... no gnn_risk column reaches any output" | - | DATA `outputs/metrics.json` (last commit 2026-08-11) | `compute_real_metrics.py` | Contradicted by `component_evaluation.json` and `meso_report.csv` |

The benchmark outputs were **not regenerated** with the November code (`main.py` +169 lines, `tft_forecaster.py`
rewritten since `cd481b4`); the committed files are frozen from the August code. The final report's "regression run ...
all 300 values matched, maximum difference 0.0" and "a fresh re-run gives 0.738 and 12 of 15" are PROSE-ONLY (no data
file).

### 4.2 Like-for-like check on Finding 4 (COMPUTED here; not in the repo)

| Slope source (same labels, n = 60, 15 pos) | ROC-AUC | From |
|---|---|---|
| OLS, days 0-119 (the preprint's row) | 1.000 | `data/apollo_daily.csv` |
| OLS, days 0-114 (everything the TFT hindcast could see) | 0.9985 | same |
| OLS, days 101-114 (the TFT's 14-day encoder window) | 0.825 | same |
| OLS, last 14 observed days (106-119) | 0.803 | same |
| TFT, slope of the 5-day p50 hindcast (days 115-119) | 0.732 | `outputs/forecast_results.csv` |
| TFT, slope of the true 5-day future forecast (days 120-124) | 0.723 | `outputs/forecast_future.csv` |
| OLS on the **actual** values of days 115-119 (the thing the TFT path predicts) | 0.527 | `data/apollo_daily.csv` |

Reading: most of the preprint's 0.27 gap is window length (120 days against a 5-day path), not model class. Given the
same 14-day input the gap is about 0.09, and the TFT's 5-day path separates planted communities better than the true
5-day slope does. No intervals were computed; this is a single seed and should be re-derived with `bootstrap_ci.py`'s
paired resampling before being stated.

### 4.3 Status of the preprint's promised future work (section 12 and section 8)

| Item | Status | Evidence |
|---|---|---|
| Real ban / quarantine ground truth, lead-time study with matched controls | **Not done** | No ban / quarantine data or code anywhere (search of all `.py` / `.md` / `.json`); `HANDOFF` section 7 and `validation.json` still say real-world accuracy is unmeasured; the longest real window is 41 days, not 18-24 months |
| Multi-seed benchmark instantiation | **Not done** | `simulate_data.py`:SEED = 42 constant; one `ground_truth.json`; no loop. (Multi-seed exists only for TFT *training* on real corpora: seeds 42 / 43 / 44) |
| Re-score the structural measure on all 60 | **Not done** | `component_evaluation.json`: communities_scored 18 |
| Like-for-like TFT vs OLS under paired resampling | **Not done in the repo** | `polyfit` appears only in `bootstrap_ci.py`, `validate_simulation.py`, `investigate.py`; section 4.2 above is this ledger's own point-estimate check |
| Variance / lag-1 autocorrelation early-warning indicators | **Not done** | No implementation; the terms occur only in literature-review text (`docs/final/content_a.py` 2.2.6, `REPORT_UPDATES.md`) |
| Release of the real corpus with collection scripts | **Partly** | Scripts released (`ingest/arctic_shift.py`, `filter_arctic_dump.py`, `scripts/local/torrent_2026_08/`, `build_corpus.py`, `forward_test.py`); raw comments deliberately not committed; RC_2026-08 is reproducible from a public torrent by infohash + SHA-256 |
| (Not promised, done) more real data, real-data forecast evaluation, toxicity-label check, live operation | Done | sections 1, 3, 5, 7 |

---

## 5. Toxicity instrument validity

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Label source | One LLM labeller (Claude; model version not stated), blind to scores, 6 batches of 50, guidelines "written before labelling": toxic = insult, harassment, hate, threat or abusive profanity aimed at a person or group | 300 | DATA `outputs/real_torrent_2026_08/label_agreement.json`:name; labeller named in `improvement/PREREGISTRATION.md`; guideline text PROSE-ONLY (`docs/NEW_DATA_NOTES.md`) | `label_sample.py` | **Not human labels.** `labelling_guidelines.md`, the labels CSV and `label_sample_design.json` are gitignored and absent, so guidelines and band populations cannot be inspected. The scorer and the labeller are both language models |
| Sample design | 300 comments from RC_2026-08, 100 per score band (< 0.1, 0.1-0.6, >= 0.6), spread over 39 subreddits, seed 2026 | 300 | CODE `config.py`:LABEL_N, LABEL_SEED, LABEL_BANDS | `label_sample.py` | Stratified on the model's own score |
| Labels | 260 not_toxic / 31 toxic / 9 unclear (excluded) | 300 -> 291 | DATA `label_agreement.json`:labels, n_used | `label_agreement.py` | Only 31 positives |
| Labels by band (toxic / not / unclear) | high 21 / 78 / 1; mid 8 / 88 / 4; low 2 / 94 / 4 | 300 | DATA `label_agreement.json`:labels_by_band | same | - |
| At 0.6: precision / recall / F1 | **0.212 [0.132, 0.295] / 0.677 [0.500, 0.842] / 0.323 [0.210, 0.428]** | 291 | DATA `label_agreement.json`:threshold_0.6 | same (2,000 bootstrap resamples) | Sample-level (bands equally sampled) |
| At 0.6: confusion | TP 21, FN 10, FP 78, TN 182 | 291 | DATA `label_agreement.json`:threshold_0.6.confusion_matrix | same | Accuracy 0.698, Cohen's kappa 0.19, specificity 0.70 (COMPUTED from the matrix) |
| At 0.6: weighted to corpus P / R / F1 | 0.212 / **0.453** / 0.289 | 291 | DATA `label_agreement.json`:threshold_0.6.weighted_to_corpus | same (weights = band population / 100) | No interval stored for these at 0.6; the weights file is absent |
| At 0.5: P / R / F1 | 0.218 / 0.774 / 0.340; weighted 0.218 / 0.521 / 0.308; TP 24, FN 7, FP 86, TN 174 | 291 | DATA `label_agreement.json`:threshold_0.5 | same | - |
| Profanity analysis at 0.6 | 52 of 78 false positives contain profanity (66.7%); 18 of 182 true negatives (9.9%); 6 of 21 true positives; 0 of 10 false negatives | 291 | DATA `label_agreement.json`:profanity_share_by_cell_at_0.6 | `label_agreement.py` (fixed 14-pattern regex) | "Word list fixed before looking at which rows disagree" is a statement in the script, not checkable |
| Threshold-free on the same 291 | ROC-AUC 0.759 unweighted / 0.790 weighted [0.673, 0.952]; AP 0.210 / 0.167 | 291 | DATA `improvement/test_result.json`:V0_fixed, variants.V0 | `improve_eval.py test` | - |
| Scorer variants (weighted F1 on TEST at DEV-chosen thresholds) | V0 P(toxic) 0.325 [0.216, 0.441]; V1 max(insult, threat, identity_hate, severe_toxic) 0.437 [0.281, 0.622]; V2 0.362; V3 0.296; V1 - V0 = +0.113 [+0.031, +0.222] | TEST 291; DEV 286 used (245 / 41 / 14) | DATA `improvement/test_result.json`; `dev_thresholds.json` | `improve_dev_sample.py`, `improve_score6.py`, `improve_eval.py` | None met the pre-registered rule (needs a gap > 0.225). TEST had been seen before the variants were proposed (stated in PREREGISTRATION). V1 precision 0.50 vs 0.25. Nothing was applied to the pipeline |
| TF-IDF + logistic regression baseline | accuracy 90.1%, macro-F1 0.702, micro-F1 0.901, macro precision 0.799, macro recall 0.671 | 20% stratified hold-out, `random_state=42`; test n not recorded | DATA `outputs/metrics.json`:"Toxicity (TF-IDF+LR, Jigsaw)" | `compute_real_metrics.py` | **3-class** (hate / offensive / neither) on the Davidson et al. tweets in `data/jigsaw_toxicity.csv`: not Jigsaw, not Reddit, not the deployed toxic-bert, not a binary toxicity task. The data file is absent, so the figure cannot be re-run here; `metrics.json` is unchanged since 2026-08-11 |
| Misinformation classifier domain check | flags 99.52% of the social corpus; 2 / 2 and 2 / 2 on news-style items | 4 hand items | DATA `outputs/misinfo_domain_check.json` | (CEREBRO companion) | Out of scope for toxicity; n = 4 |

No human-labelled toxicity evaluation exists for any Reddit corpus in this repo.

---

## 6. CHI, bands, fallbacks, thin-data flag, alert distributions

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| CHI definition | `CHI = round(clamp(100 - (35*toxicity + 30*polarisation + 20*churn + 15*echo), 0, 100), 2)`; toxicity = community **mean** toxic-bert score | - | CODE `apollo_chi.py`:WEIGHTS, community_health_index | called by `main.MesoLayer` and `scripts/live_ingest.py` | Recomputing CHI from the four columns reproduces every committed meso report within 0.01 (COMPUTED, 5 reports). Weights unchanged from the preprint |
| Band rule shown on every surface | CHI >= 85 LOW; >= 75 MEDIUM; >= 65 HIGH; < 65 CRITICAL | - | CODE `apollo_bands.py`:BANDS | `tests/test_chi.py` checks the 5 duplicated copies | - |
| Second, different alert rule still in the pipeline | CRITICAL if CHI < 25 or toxicity > 0.8; HIGH if CHI < 50 or toxicity > 0.6; MEDIUM if CHI < 70; else LOW | - | CODE `main.py`:AlertSystem.evaluate | writes `alerts.json` | Gives RC_2026-08: 35 LOW / 4 MEDIUM (DATA `outputs/real_torrent_2026_08/alerts.json`) against 0 / 17 / 22 / 0 under the band rule |
| Instability score | `clip(0.65*clip(trend/0.25, 0, 1) + 0.35*mean_toxicity, 0, 1)`; trend = mean of the last 25% of dates minus mean of the first 75% | - | CODE `main.py` l.560-589 | `main.MesoLayer` | As preprint Eq. 2. Needs >= 8 distinct dates, else trend = 0 |
| Churn | share of first-half-window authors absent from the second half; **0.0 if the community has no first-half authors** | - | CODE `main.py` l.574 | same | A second silent default: late-appearing communities get churn 0, which inflates CHI by up to 20 points. Computed inside the capped sample: Spearman 0.377 with pre-cap volume, median 0.775 (28 heavily capped) vs 0.691 (11 others) (DATA `investigations.json`:I4) |
| Silent fallback for polarisation / echo | **Still present**: `pol = global_polarization if pol is None else pol` (same for echo); fallback constants 0.0699 / 0.4399 | - | CODE `main.py` l.576-579 | same | Not instrumented in `main.py` output. A flag exists only in the RC script (`in_snap_graph`) and the live path (`structure_from`) |
| Fallback rate by corpus | benchmark 42 / 60; API 0 / 24; RC_2026-08 1 / 39 (r/Superstonk, `in_snap_graph` False); rebuild 1 / 38 (r/Superstonk carries 0.0699 / 0.4399, **no flag column**); live 29 / 77 with `structure_from = median` | - | DATA / COMPUTED from each `meso_report.csv` | - | Live labels r/Superstonk `structure_from = snap` although its values are the global fallback inherited from the RC report (the flag is wrong for that row) |
| Structural inputs are static | polarisation and echo are identical for a community in every corpus (rho = 1.000) | 14-39 shared | COMPUTED | - | SNAP hyperlink graph, 2014-2017; 45 of 100 CHI points never change with new data |
| Thin-data flag | `insufficient_history = observed_days < 7`; existing values left untouched | - | CODE `main.py`:flag_insufficient_history(min_days=7) | `main.py` / `run_full_from_cache.py` | Only the rebuild's reports carry the columns. 5 of 38 flagged |
| Alert distribution (band rule), CRITICAL / HIGH / MEDIUM / LOW | benchmark 35 / 24 / 1 / 0; API 1 / 9 / 14 / 0; RC_2026-08 0 / 17 / 22 / 0; **rebuild 1 / 19 / 14 / 4**; live 2 / 37 / 38 / 0 | 60 / 24 / 39 / 38 / 77 | COMPUTED with `apollo_bands.alert_band` on each `meso_report.csv`:community_health_index (live: DATA `alert` column) | - | **All 4 LOW communities in the rebuild are thin-data rows with churn 0** (1-2 observed days); the 5th thin row is MEDIUM at 80.14. Excluding thin rows: 1 / 19 / 13 / 0 (n = 33) |
| The rebuild's only CRITICAL community | r/unpopularopinion: CHI 64.92 (rebuild), 62.68 (live, where r/PublicFreakout 62.31 is also CRITICAL); mean toxicity only 0.09-0.10 | - | DATA meso reports | - | Driven by static polarisation 0.34 and churn 0.86-0.95, not by toxicity. The API corpus's CRITICAL is r/PublicFreakout at 63.08 |
| CHI range | API 63.08-77.80; RC 65.45-83.14; rebuild 64.92-92.61; live 62.31-79.30; benchmark 49.88-76.08 | - | DATA meso reports | - | The rebuild's top end (> 85) is entirely thin-data rows |
| Mean-toxicity spread (SD across communities) | API 0.0368 (range 0.030-0.194); RC 0.0425 (0.045-0.241); rebuild 0.0459 (0.046-0.269); benchmark 0.1347 (0.148-0.692) | - | COMPUTED (sample SD) | - | `results.json` gives 0.036 / 0.134 for API / benchmark |

---

## 7. Live operations

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Runs | 25 in this checkout; 27 on `origin/main` | - | DATA `outputs/live/status.json`:runs_total; `pulse.csv`:nunique(run_at); `git show origin/main:outputs/live/status.json` | `scripts/live_ingest.py` | 24 commits by `apollo-live-ingest` locally, 26 on origin |
| Total comments | 170,510 (local); 193,039 (origin/main) | - | DATA `status.json`:comments_total; `pulse.csv`:sum(comments) | same | - |
| First / last run | 2026-11-19T00:06:50Z / 2026-11-30T08:03:03Z (local); last on origin 2026-12-01T05:01:33Z | - | DATA `status.json`:first_run, run_at | same | - |
| Communities | 83 tracked; 78 with data in the last local run; 77 with a CHI row; the list file has 90 lines | - | DATA `status.json`; `outputs/live/meso_report.csv`; `live/communities.txt` | same | 49-53 communities per run until 2026-11-29, then 78-83 (brand / company communities added, `f21111d`) |
| Schedule | cron `7 */6 * * *` (every 6 h) + manual dispatch; 75-min job timeout | - | CODE `.github/workflows/live-ingest.yml` | GitHub Actions | **Observed cadence: median 11.7 h between runs** (mean 11.3 h, max 24.1 h; COMPUTED from `pulse.csv`), about 2 runs a day. Each run fetches a 6-hour window, so roughly half of each day is unsampled |
| Per-run sample | up to 2 slices x 100 comments per community per run | - | CODE `live_ingest.py`:PER_SLICE, SLICES | same | 5,400-13,400 comments per run |
| What is stored | Committed: per-run per-community aggregates (`pulse.csv`: comments, mean / p90 toxicity, share > 0.5, distinct-author count, timestamps), `daily_series.csv`, `meso_report.csv`, `forecast_future.csv`, `status.json`. Not committed: bodies, usernames | - | CODE workflow header; `live_ingest.py` docstring; DATA column lists | same | Authors are kept as `sha256(salt + author)[:12]` in the Actions cache (`data/live/`, gitignored), "expire after two weeks" per the workflow comment (cache retention not verifiable offline) |
| Live CHI | 7-day window; toxicity and churn from live data, polarisation / echo from the latest full pipeline report; churn source: live 50, median 26, corpus 1; structure source: snap 48, median 29 | 77 | DATA `outputs/live/meso_report.csv`:churn_from, structure_from; `status.json`:chi_window_days | same | 26-29 of 77 live CHI values rest on corpus-median fill-ins for 20-45 CHI points |
| Live forecast | `recent_mean_7d` with an empirical 10-90% band, next day only; 53 communities | 53 | DATA `outputs/live/forecast_future.csv`; `status.json`:forecast_method | same | The TFT is **not** used in production. The status string says the mean "beat the TFT in every real-corpus backtest": true for the three real corpora (section 3.1), but those tests used a **14-day** mean; the 7-day variant was never evaluated. The live forecast has not been scored against outcomes |
| Live toxic threshold | share above **0.5** | - | CODE `live_ingest.py` l.314 | same | Third threshold convention in the repo (0.5 for API + live, 0.6 for `main.Config` + RC) |

---

## 8. Engineering facts

| Claim | Value | Source | Caveat |
|---|---|---|---|
| Test suite (run for this ledger, 2026-12-07, Windows, `py -m pytest -q`, `APOLLO_ACCOUNTS` unset) | **249 passed, 13 skipped, 0 failed, 58.5 s** (51.4 s on a second run) | this session | The final report says "245 passing and 13 skipped"; `README.md` l.213 says "229 tests". Skips: 8 need the gitignored scored corpus (6 `test_sanity.py`, 2 `test_smoke.py`), 3 slow toxic-bert tests (`APOLLO_SLOW=1`), 2 `test_datasets.py` cases not applicable to RC_2026-08 |
| Test files | 17 files, 147 `def test_` functions (parametrised to 262 cases) | `tests/` | No test covers `scripts/local/torrent_2026_08/` (stated in NEW_DATA_NOTES) |
| CI workflows | `python.yml` (pytest on push / PR, Python 3.12, CPU torch; also checks Grafana dashboards match their generator), `web.yml` (tsc, Prettier, lint, build, Playwright e2e; no secrets), `live-ingest.yml` | `.github/workflows/` | CI run history / green status cannot be checked offline. Python CI was added only on 2026-11-19 (`5a6711f`) |
| API | FastAPI, 16 routes: `/`, `/health`, `/datasets`, `/auth/token`, `/auth/me`, `/communities`, `/communities/{subreddit}`, `/alerts`, `/alerts/{level}`, `/forecast/{subreddit}`, `/clusters`, `/recommendations`, `/recommendations/{subreddit}`, `/summary`, `/metrics`, `/analyze` (POST) | `api/main.py` | - |
| DB fallback | PostgreSQL (`DATABASE_URL`) first, else the committed CSV outputs of the selected dataset (default `real_api_2026_07`); `/metrics` exposes `apollo_database_up` | `api/main.py` l.110-193, 471 (commit `555afe7`) | - |
| API auth | JWT HS256 (python-jose), 60-min tokens, PBKDF2-SHA256 hashes, roles admin / analyst / viewer; demo users with env-overridable passwords; random per-process key if `JWT_SECRET` is unset | `api/auth.py` | Demo credentials are documented defaults |
| Console auth | Supabase Auth (email + Google), brute-force lockout after 5 failures in 15 min (in-process), `APOLLO_ACCOUNTS=off` disables accounts | `dashboard/auth.py` l.38-39, 67-77, 129-173 | Lockout state is per-process memory |
| Row-level security | RLS enabled with policies on `profiles`, `activity`, `watchlist` | `web/supabase/accounts.sql`, `web/supabase/schema.sql` | SQL files only; deployed state not checkable offline |
| Monitoring | Prometheus exporter (`monitoring/exporter.py`), API `/metrics`, hosted Prometheus + Grafana image (`monitoring/hosted/`: Dockerfile, Caddyfile, generated dashboards) | `monitoring/` (commit `aeee4db`) | Hosted availability not checkable offline |
| Commits since the preprint | 65 since 2026-09-06, all dated 2026-11-17..2026-12-01 (no commits between 2026-09-05 and 2026-11-17); 24 are automated live-ingest commits | `git log --since=2026-09-06` | Most engineering commits are dated 2026-11-19 |

---

## 9. Contradictions with the preprint and reviewer-visible risks

| # | Issue | Evidence | Severity |
|---|---|---|---|
| 1 | **"Forward test on days that had not happened" is not prospective.** Forecast commit 18 Nov; the days forecast are 1-5 Sep (74-78 days earlier) and 16-17 Nov (already over). The truly future days 18-20 Nov were never scored. What holds is blind-to-actuals (commit 15 s before the first fetch) | section 3.4 | High (wording), low (result) |
| 2 | **Rebuild corpus size has no data behind the headline.** 257,129 and 539,063 are PROSE-ONLY; data files say 246,268 / 246,239; the bot-filter counts (3,686 of 255,082) do not reconcile | section 1.4 | High |
| 3 | **Rebuild alert distribution 1 / 19 / 14 / 4 includes 5 communities with 1-2 days of data**; all 4 LOW are those rows (churn defaulted to 0). The thin-data flag exists but the values and the band are still published | section 6 | High |
| 4 | **The toxicity instrument agrees poorly with the only labels available** (precision 0.21, kappa 0.19; 67% of false positives are untargeted profanity) and those labels are from one LLM, n = 291 with 31 positives. Every CHI, ranking and forecast inherits this; what is measured is closer to "profane or hostile language" | section 5 | High |
| 5 | **Preprint Finding 4 is not like-for-like and weakens under a fair window**: OLS on the TFT's own 14-day window scores 0.825 (not 1.000) against TFT 0.732; the true 5-day slope scores 0.527. Separately, on level error the TFT beats both baselines on the benchmark (0.0544 vs 0.0573 / 0.0767) | sections 4.1, 4.2 (COMPUTED) | High for v2 framing |
| 6 | Preprint Table 4's TFT row and Figure 8 used **hindcasts of the last 5 observed days** stamped with future dates; for the API corpus partly in-sample | section 3.5; `gen_forecasts.py` docstring | Medium-high (affects v1 text) |
| 7 | TFT "recall 15 / 15" is uninformative: 43 of 60 communities are predicted rising | section 4.1 | Medium |
| 8 | Preprint 5.6 (rho = 0.383, n = 24, p = 0.065) is not stable: 0.558 (n = 39, p = 0.0002) and 0.218 (n = 38; 0.363 without thin rows). The qualitative claim holds; the magnitude does not | section 2 | Medium |
| 9 | Cross-corpus "0.86-0.92" rests on n = 14 for two of the three pairs; the corpora share roster, scorer and (for two) collector API, so it shows the scorer is repeatable on a community, not that it is valid. CHI agreement is inflated by static graph inputs | section 2 | Medium |
| 10 | The forward-test TFT headline is a 3-seed quantile average (0.0178); single seeds 0.0184-0.0208 are all worse than last value (0.0181). Coverage 67% is of the averaged band; per seed 50-75% | section 3.3 | Medium |
| 11 | The forward-test Nov result does not exclude zero (CI [-0.0002, +0.0068], 62 community-days, 2 horizons) | section 3.3 | Medium |
| 12 | Heterogeneous protocols across corpora: bot filter (rebuild, forward actuals, live: yes; API, RC: no); toxic cut 0.5 vs 0.6; sampling (end-of-day API pages vs reservoir vs first 100 per window); TFT configuration (the rebuild uses text embeddings and unknown epochs; the others 6 epochs and none), and the rebuild backtest predates the PCA-leak fix | sections 1, 3.1, 3.5 | Medium |
| 13 | `forecasts.meta.json` "trained_until 2026-08-31": weights were fitted through 26 Aug only | section 3.5 | Low-medium |
| 14 | Silent fallback still in `main.py`; the live flag mislabels r/Superstonk as `snap`; churn has its own silent 0.0 default | section 6 | Medium |
| 15 | The rebuild's only CRITICAL community (r/unpopularopinion) is flagged by 2014-2017 graph polarisation plus cap-sensitive churn, with below-median toxicity | section 6 | Medium |
| 16 | Analysis choices made after seeing results: the forward test followed the already-known held-out ranking; scorer variants were proposed after the profanity finding (TEST not pristine, acknowledged); pre-registration and results of the improvement test share one commit; the RC "expectations fixed before scoring" are attested only by prose | sections 3.2, 3.4, 5 | Medium |
| 17 | Small n everywhere: 3 real windows of 24-41 days, one forecast origin per corpus (3-5 on RC), 14 shared communities, 31 labelled positives, 18 / 5 for the GNN AUC, one benchmark seed | throughout | Structural |
| 18 | Doc-vs-data drift: tests 229 (README) / 245 (final report) / 249 (actual); 91,101 "September" comments (68,349 are September); CHI AUC 0.5748 vs 0.574; `metrics.json` says the GNN was not run; top-level `eda_report.txt` is from another dataset; "TF-IDF+LR, Jigsaw" is Davidson 3-class | sections 1, 4, 5, 8 | Low each |
| 19 | Live cadence is about 12 h, not the scheduled 6 h; the live forecast method (7-day mean) was never evaluated; live CHI uses median fill-ins for a third of communities | section 7 | Low-medium |
| 20 | None of the preprint's five future-work items is complete; the headline one (real ban / quarantine ground truth) has not started | section 4.3 | High for positioning |

---

## 10. Could not be verified from this checkout

* Row re-verification "1,087,806 found, 0 mismatched", the two-pass scoring reconciliation, the GPU fault log, the
  matched / deleted counts and the 367,543,312-line count (inputs and logs are gitignored and absent; prose + scripts
  only).
* Labelling guidelines text, the label files, the band populations used for weighting, and which Claude model labelled.
* 539,063 / 257,129 / 255,082 / 3,686 for the rebuild; its author count; its TFT epoch count.
* The exact CLI parameters used to collect the Jul-Aug API corpus.
* The TF-IDF + LR baseline (training file absent; test-set size not recorded).
* "Fresh benchmark re-run 0.738 and 12 of 15" and "regression run, max difference 0.0" (no data file).
* Anything requiring the network: GitHub push times, CI run status, Actions cache retention, deployed API / Grafana /
  Supabase state.
* All COMPUTED rows were calculated once for this ledger and are not reproduced by any committed script.
