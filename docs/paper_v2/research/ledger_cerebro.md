# Evidence ledger: CEREBRO, and how it is tied to APOLLO-M

Compiled 2026-12-07 from the local checkouts only (no web, nothing retrained, nothing regenerated, no file other than this one written).

- CEREBRO at `e615afd` (2026-12-01), `C:\cerebro_repo (apollo int)\CEREBRO`
- apollo-m at `86a04c8` (2026-12-01), `C:\cerebro_repo (apollo int)\apollo-m`
- **Working-tree note.** While this ledger was being compiled, five apollo-m files were being edited by another session and are uncommitted (mtime 2026-12-07 21:00–21:02): `api/main.py`, `database/db_setup.py`, `docs/RESTORE_DATABASE.md`, `render.yaml`, `tests/test_api.py`. The apollo-m line numbers and quotations below are from the committed state (`86a04c8`). The uncommitted edits make the APOLLO-M API create and load its own tables when `DATABASE_URL` is set and rewrite the `render.yaml` database comment; they add no cross-system call or cross-schema query, so section 4 stands, but line numbers in those files will have moved. The CEREBRO working tree was clean.
- Local toolchain used for the measurements below: Python 3.14.8, scikit-learn 1.9.0, numpy 2.4.6, pandas 3.0.5, pytest 8.3.3. `transformers` is installed, `sentence_transformers` is not.

**Status tags.** `FILE` = read from a committed data/metrics file. `CODE` = read from code. `TEST` = asserted by a test. `MEASURED` = computed by me for this ledger from committed artefacts, read-only (method in section 8). `DERIVED` = arithmetic on FILE values. `PROSE` = appears only in README/docs/report text with no artefact behind it. `NOT VERIFIED` = could not be checked from the checkout.

---

## 0. The ten findings that matter most

| # | Finding | Status |
|---|---|---|
| 1 | "9 of 10 false claims refuted" does **not reproduce on current CEREBRO code**. Same script logic, same 17-document corpus, same lexical + hashing configuration: **4 of 10 refuted** (5 insufficient_evidence, 1 disputed). The committed JSON dates from 2026-08-24; the lexical stance model and relevance gate were rewritten on 2026-11-19. | MEASURED vs FILE |
| 2 | That 10-claim set contains **no true claims**, and the corpus is 17 team-written "(summary)" documents about the same myths. In the product, this configuration is now forced to the verdict "Unverified" (`news.py` `weak` branch). | FILE, CODE |
| 3 | CEREBRO's own, separate evaluation is **36 claims, 35 correct** (15 true, 18 false, 3 invented), run once on 2026-11-19 through Claude Opus 5.5 + live web search. The claim set was added in the same commit that tuned the pipeline against live runs; it is a development set, not a held-out one. | FILE, git |
| 4 | "99.7% vs 30.9%" are both **attack-vs-normal recall of the Random Forest**: 41,052 / 41,159 attacks on a random 30% hold-out, and 38,297 / 124,133 attacks when trained Mon–Wed and tested Thu–Fri. | FILE |
| 5 | The 30.9% mixes day shift with **unseen classes**: 64,133 of the 124,133 test attacks (51.7%) belong to four families that do not occur in Mon–Wed at all. Recall on the one family seen in training (DoS/DDoS) is 63.5%; on the four unseen families it is 221 / 64,133 = 0.3%. | FILE, MEASURED |
| 6 | The 99.7% split has **exact-duplicate leakage**: 18.1% of random-split test rows (26.7% of test attacks) have a row with identical six base features and the same family in the training part. | MEASURED |
| 7 | "109 of 111 attacks caught" reproduces exactly on `replay_sample.csv` (TP 109, FN 2, FP 22, TN 218). All 109 come from the Random Forest; the Isolation Forest adds 0 true positives and 11 of the 22 false alarms. The sample is from the days the shipped forest trained on, and 15 of its 111 attacks have an identical twin in the training pool. | MEASURED |
| 8 | Email forensics has **no evaluation on labelled data in the repo**: 11 unit tests on hand-written messages. "F1 0.97 on SpamAssassin" is prose only, is spam-vs-ham rather than phishing, and that classifier is not deployed. | TEST, PROSE |
| 9 | The "ISOT classifier, 99% accuracy" is a hard-coded log string in apollo-m. apollo-m's own `outputs/metrics.json` records it as `not_evaluated`. The model file and corpus are absent. `misinfo_domain_check.json` is 2 + 2 hand-written sentences plus one flagged rate. | FILE, CODE |
| 10 | The two systems are connected by **links, one Prometheus scrape job with one Grafana panel, and a shared Postgres design whose database was deleted**. There is no API call in either direction, no shared auth, no code that reads the other system's tables. `CEREBRO_API_URL` is documentation-only; `CEREBROBridge` does not exist. | CODE |

---

## 1. Network detector

Producing script for everything in 1.1–1.5: `CEREBRO\backend\scripts\train_network_detector.py` (seed 2026). Metrics file: `CEREBRO\backend\models\network\model_card.json` (`trained_at` "2026-11-19 03:03 UTC", `sklearn` "1.9.0", 157.6 s). Served unchanged by `GET /v1/network/model` (`services\api\routers\netwatch.py::model_card`).

### 1.1 Data

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Dataset | CIC-IDS2017 MachineLearningCVE CSVs, 8 files, Mon–Fri | 8 files | `model_card.json:dataset`; script `DAYS` | `train_network_detector.py::load` | Files are in `backend\data\cicids2017\` locally, git-ignored |
| Raw rows per file | Mon 529,918; Tue 445,909; Wed 692,703; Thu-AM 170,366; Thu-PM 288,602; Fri-AM 191,033; Fri-PortScan 286,467; Fri-DDoS 225,745 (sum 2,830,743) | – | MEASURED (re-ran `load()`) | same | – |
| Rows after cleaning | 2,830,628 | – | `model_card.json:flows`; MEASURED identical | same | Cleaning = drop NaN/inf in 6 numeric columns, drop negative duration. No de-duplication |
| Rows per day | Mon 529,903; Tue 445,892; Wed 692,682; Thu 458,953; Fri 703,198 | – | MEASURED | same | – |
| Families | BENIGN 2,272,982; DoS/DDoS 380,688; PortScan 158,930; BruteForce 13,835; WebAttack 2,180; Bot 1,966; Infiltration 36; Heartbleed 11 | 2,830,628 | `model_card.json:families` | `family()` | 7 attack families + BENIGN. README and the final report say "eight attack families" |
| Family by day | Tue: BruteForce only. Wed: DoS/DDoS 252,661 + Heartbleed 11. Thu: WebAttack 2,180 + Infiltration 36. Fri: DoS/DDoS 128,027 + PortScan 158,930 + Bot 1,966. Mon: none | – | MEASURED (crosstab) | – | Every family except DoS/DDoS lives on exactly one day |
| Raw columns used | 6: Flow Duration, Total Fwd Packets, Total Backward Packets, Total Length of Fwd Packets, Total Length of Bwd Packets, Destination Port | – | script `COLS` | – | Chosen so Zeek/NetFlow logs can be scored; the other ~70 CICFlowMeter columns are discarded |
| Model features | 15 derived features (logs, ratios, rates, 3 port-range flags, no_response) | – | `model_card.json:features`; `services\ml\network\features.py::FEATURES` | `features.vector` | Identical 6-tuples give identical feature vectors |

### 1.2 Split design

| Claim | Value | n | Source | Caveat |
|---|---|---|---|---|
| Replay sample | 240 benign + min(20, n/4) per attack family, drawn from Tue–Fri first, removed from the frame before any fit | 351 (240 + 111) | script lines 148–163; `model_card.json:replay_sample` | Removed by row index only. I regenerated it from the raw CSVs and it matches the committed CSV row for row |
| Isolation Forest train | 300,000 Monday flows (all benign) | 300,000 | `isolation_forest.trained_on` | – |
| Isolation Forest calibration | 100,000 Tuesday benign flows | 100,000 | script line 169 | No attacks used to set any threshold |
| Isolation Forest test | all Tue–Fri attacks + 400,000 sampled Tue–Fri benign (excluding calibration rows) | 957,535 = 557,535 attacks + 400,000 benign | `isolation_forest.test`, `metrics` | Attack share of the test mix is 58.2%, not the natural share |
| RF pool | per-family cap: 400,000 benign, 60,000 per attack family, all five days | 537,957 | `random_forest.shipped_model`; MEASURED | – |
| RF "random split" | pool shuffled, first 70% train, last 30% test | train 376,569 / test 161,388 | script lines 242–246 | Random over rows, so one attack session lands on both sides (the script's own docstring says so) |
| RF "held-out days" | train = balanced Mon–Wed (300k benign cap), test = balanced Thu–Fri (200k benign cap) | train 373,824 / test 324,133 | script lines 250–253; MEASURED | See 1.4: this is a class-shift test as much as a day-shift test |
| Shipped RF | refit on the whole pool (all five days) | 537,957 | script line 258 | The shipped model is neither of the two evaluated models. No metric exists for it except the replay sample |
| Hyperparameters | IF: 200 trees, max_samples 512. RF: 60 trees, max_depth 16, min_samples_leaf 3, class_weight balanced_subsample | – | script lines 176, 218 | Fixed in code; no validation split, no search |

### 1.3 Random Forest, random 70/30 split (the "99.7%")

Source: `model_card.json:random_forest.random_split`.

| Claim | Value | n | Key | Caveat |
|---|---|---|---|---|
| Attack-vs-normal recall | 0.9974 | 41,052 / 41,159 attacks | `attack_vs_normal.recall`, tp, fn | In-distribution; 26.7% of these test attacks have an exact twin in train (1.6) |
| Precision | 0.9043 | 41,052 / 45,396 flags | `precision`, tp, fp | – |
| False-positive rate | 0.0361 | 4,344 / 120,229 benign | `false_positive_rate` | – |
| F1 / ROC AUC / PR AUC | 0.9486 / 0.9985 / 0.9955 | 161,388 | same block | – |
| Accuracy (attack vs normal) | 0.9724 | 156,937 / 161,388 | DERIVED from tp, tn | Not in the file. "Flag nothing" baseline on this test set = 0.7450 |
| Macro-F1 over 8 classes | 0.7328 | 161,388 | `macro_f1` | Far below the binary figure |

Per class (`random_split.per_family`):

| Class | Precision | Recall | Support |
|---|---|---|---|
| BENIGN | 0.9991 | 0.9639 | 120,229 |
| Bot | 0.1800 | 0.9805 | 563 |
| BruteForce | 0.9616 | 0.9964 | 4,173 |
| DoS/DDoS | 0.9532 | 0.9954 | 17,909 |
| Heartbleed | 1.0000 | 0.7500 | 4 |
| Infiltration | 0.1250 | 0.3333 | 3 |
| PortScan | 0.9960 | 0.9997 | 17,854 |
| WebAttack | 0.4335 | 0.9127 | 653 |

Caveats visible here: Bot precision 18% and WebAttack precision 43% (most flows labelled Bot or WebAttack are something else); Heartbleed and Infiltration rest on 4 and 3 test rows.

### 1.4 Random Forest, train Mon–Wed / test Thu–Fri (the "30.9%")

Source: `model_card.json:random_forest.held_out_days`.

| Claim | Value | n | Key | Caveat |
|---|---|---|---|---|
| Attack-vs-normal recall | 0.3085 | 38,297 / 124,133 attacks | `attack_vs_normal.recall`, tp, fn | README rounds to 30.9% |
| Precision | 0.9494 | 38,297 / 40,337 flags | `precision` | – |
| False-positive rate | 0.0102 | 2,040 / 200,000 benign | `false_positive_rate` | – |
| F1 / ROC AUC / PR AUC | 0.4657 / 0.9230 / 0.8645 | 324,133 | same block | ROC AUC stays at 0.92: ranking survives better than the argmax decision |
| Accuracy (attack vs normal) | 0.7289 | 236,257 / 324,133 | DERIVED | "Flag nothing" baseline = 0.6170. The model beats the trivial baseline by 11 points |
| Macro-F1 | 0.2256 | 324,133 | `macro_f1` | – |
| Training families | BENIGN 300,000; DoS/DDoS 60,000 (DoS Hulk 54,896, GoldenEye 2,440, slowloris 1,391, Slowhttptest 1,273); BruteForce 13,815; Heartbleed 9 | 373,824 | MEASURED | Only three attack families exist in Mon–Wed |
| Test families | BENIGN 200,000; DoS/DDoS 60,000 (all Friday "DDoS"); PortScan 60,000; WebAttack 2,160; Bot 1,946; Infiltration 27 | 324,133 | `per_family.*.support`; MEASURED | – |
| Test attacks from families absent in training | 64,133 of 124,133 = 51.7% | – | DERIVED from supports | A closed-set classifier cannot name them; it can only flag them by mistaking them for a known family |
| Recall on the one seen family (DoS/DDoS, new subtype) | 0.6346 | ≈38,076 / 60,000 | `per_family["DoS/DDoS"].recall` | The like-for-like "shifted data" number |
| Recall on the four unseen families | 0.0 per family; 221 / 64,133 = 0.3% flagged as any attack | 64,133 | per-family recalls; DERIVED (38,297 − 38,076) | – |
| Test rows with an exact twin in train | 27,209 / 324,133 = 8.4% | – | MEASURED | – |

What the two headline numbers measure, exactly: both are the share of attack flows the Random Forest labels as any non-BENIGN class. 99.7% = random hold-out from the same five days (n = 41,159 attack flows). 30.9% = model fit on Monday–Wednesday, scored on Thursday–Friday (n = 124,133 attack flows). They are produced by two different fitted models, neither of which is the shipped one.

### 1.5 Isolation Forest on its own

Source: `model_card.json:isolation_forest`.

| Claim | Value | n | Key | Caveat |
|---|---|---|---|---|
| Shipped threshold | 0.578933 | calibrated on 100,000 Tue benign | `threshold`, `threshold_rule` | 95th percentile of calibration scores = 5% false-alarm budget |
| Recall at shipped threshold | 0.2413 | 134,546 / 557,535 | `metrics.recall`, tp, fn | – |
| Precision | 0.8469 | 134,546 / 158,878 | `metrics.precision` | Depends on the 58.2% attack share of the test mix. With all remaining Tue–Fri benign (≈1.64 M) at the same rates it would be ≈0.57 (DERIVED estimate, not measured) |
| Test false-positive rate | 0.0608 | 24,332 / 400,000 | `metrics.false_positive_rate` | Budget was 5% on Tuesday; realised 6.1% on Tue–Fri |
| F1 / ROC AUC / PR AUC | 0.3756 / 0.8618 / 0.8234 | 957,535 | `metrics` | – |
| Accuracy | 0.5328 | 510,214 / 957,535 | DERIVED | Below "flag everything" (0.5823) on this test mix |
| Recall by family | Heartbleed 1.0; DoS/DDoS 0.351; Infiltration 0.2963; Bot 0.2873; WebAttack 0.0389; PortScan 0.0018; BruteForce 0.0 | – | `recall_by_family` | Misses essentially all port scans and brute force at the shipped threshold |
| numpy scorer = sklearn | max abs diff 2.78e-16 (IF), 5.33e-15 (RF) | 2,000 probe rows each | `max_abs_diff_vs_sklearn` | README and report say "< 1e-15"; the RF value is 5.3e-15. Tests assert < 1e-9 |

Operating points (`isolation_forest.operating_points`; each threshold is a quantile of Tuesday benign scores):

| Budget | Threshold | Recall | Test FPR | Precision |
|---|---|---|---|---|
| 1% | 0.660228 | 0.0023 | 0.0243 | 0.1178 |
| 2% | 0.631809 | 0.1135 | 0.0362 | 0.8138 |
| 5% (shipped) | 0.578933 | 0.2413 | 0.0608 | 0.8469 |
| 10% | 0.537674 | 0.5658 | 0.1268 | 0.8614 |
| 20% | 0.499194 | 0.8912 | 0.2200 | 0.8495 |

Threshold-choice caveats: (a) at the 1% budget the detector flags normal traffic ten times more often than attacks (FPR 2.4% vs recall 0.2%). (b) The script's module docstring still says the threshold is "fixed at the 99th percentile ... (a 1% false-alarm budget)" while the code sets `SHIP_BUDGET = 0.05`. Each threshold is set without attacks, but the choice of 5% among the five was made with this test-set table available. There is one commit of the script, so the history cannot confirm a change.

### 1.6 Duplicate leakage (measured for this ledger)

Key = the six raw columns plus family. Method in section 8.

| Claim | Value | n | Caveat |
|---|---|---|---|
| Exact-duplicate rows inside the RF pool | 81,981 | of 537,957 | CIC-IDS2017 contains many identical flows on six columns |
| Random-split test rows with an identical row in train | 29,253 = 18.1% | of 161,388 | – |
| … attacks only | 10,994 = 26.7% | of 41,159 | BruteForce 47.9%, PortScan 33.5%, DoS/DDoS 16.6%, WebAttack 5.7%, Bot 2.5% |
| … benign only | 18,259 = 15.2% | of 120,229 | – |
| Replay rows with an identical row in the shipped forest's training pool | 60 = 17.1% | of 351 | attacks 15 / 111 (BruteForce 8, PortScan 5, DoS/DDoS 2); benign 45 / 240 |

### 1.7 "109 of 111 attacks caught"

| Claim | Value | n | Source | Producing script | Caveat |
|---|---|---|---|---|---|
| Where the sentence lives | apollo-m final report, deck and study guide | – | `apollo-m\docs\final\content_b.py:598`, `deck\make_deck.py:337`, `study\make_study_guide.py:346,383` | – | PROSE. No file in either repo stores 109/111. The CEREBRO README does not state it |
| The file | `CEREBRO\backend\models\network\replay_sample.csv`: 240 BENIGN, 20 each of DoS/DDoS, WebAttack, BruteForce, PortScan, Bot, 9 Infiltration, 2 Heartbleed; Tue 88, Wed 71, Thu 100, Fri 92 | 351 | MEASURED | `train_network_detector.py` lines 148–159 | Attack share 31.6% by construction (natural share of the dataset ≈19.7%) |
| Rule that gives 109 | flagged if Isolation Forest score ≥ threshold OR Random Forest class ≠ BENIGN (`either` in `/replay`, `_label_check` in `/scan`) | – | `netwatch.py` lines 124–136, 145–157 | – | Shipped models |
| Either detector | TP 109, FN 2, FP 22, TN 218. Recall 98.2%, precision 83.2%, FPR 9.2% | 111 attacks, 240 benign | MEASURED; matches report prose (109, 2, 22, 83.2%) | section 8 | Wilson 95% interval for 109/111: 93.7%–99.5% |
| Random Forest alone | TP 109, FN 2, FP 11, TN 229 | same | MEASURED | – | Identical recall without the Isolation Forest |
| Isolation Forest alone | TP 25, FN 86, FP 11, TN 229 | same | MEASURED | – | Adds no true positive to the union; adds 11 false alarms |
| Misses | 1 Infiltration, 1 WebAttack | – | MEASURED | – | – |
| Family named correctly | 109 / 111 attacks; 338 / 351 overall | – | MEASURED | – | – |
| Is it a test of unseen data? | No. Same days as the shipped forest's training data | – | `model_card.json:replay_sample` says so in words; UI copy says "expect its seen-days accuracy here" | – | The `/replay` response field `source` still calls them "held-out test flows" |
| Test coverage | `test_labelled_upload_reports_its_own_accuracy` asserts only recall > 0.5 on this file | – | `backend\tests\test_network.py:186` | – | 109/111 is not pinned by any test |

### 1.8 What the UI shows

| Claim | Value | Source | Caveat |
|---|---|---|---|
| Model card panel | operating curve for the five budgets, both RF recalls side by side with precision, Isolation Forest recall by family | `frontend\src\components\CyberMonitor.tsx` lines 860–914 | Read from code, not from a running page |
| Replay panel | each flow with true family beside the verdict; confusion for either / IF alone / RF alone; text "a replay of recorded traffic, not your network" | `CyberMonitor.tsx` lines 799–831 | `/replay` draws a random subset (the page asks for 60 of the 351) that changes every 30 s, so on-screen counts vary |
| Upload | Zeek TSV/JSON, CICFlowMeter CSV, plain CSV; ≤25 MB, ≤50,000 flows; if the file carries labels, its own recall/precision/FPR | `netwatch.py::scan`, `_label_check` | – |
| Threat feeds | abuse.ch Feodo, Spamhaus DROP, Tor exits, hourly cache; failed feed reported as unavailable | `services\ml\network\threat_intel.py` | No accuracy measurement exists; tests use fixture strings only |
| Threat level | Critical / High / Medium / Safe from flagged share (>2%, >1%, any) and feed severity | `netwatch.py::_level` | Hand-set thresholds, never evaluated |

---

## 2. Claim verification

There are two unrelated evaluations. They use different code paths and must not be merged.

### 2.1 The 10-claim table ("9 of 10 false claims refuted")

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Headline | 9 refuted, 1 not | 10 | `apollo-m\docs\cerebro_claim_evidence.json:refuted`, `not_refuted` | `apollo-m\docs\cerebro_claim_evidence.py` | Committed 2026-08-24 (`877a24a`), never regenerated |
| Code path | `build_default_verifier(corpus, prefer_transformers=False)`: hashing embedder + lexical (word-overlap and negation) stance. No web, no LLM, no NLI model | – | script; JSON `configuration` | – | The script imports CEREBRO by absolute local path |
| Corpus | 17 documents from `CEREBRO\backend\services\api\core\seed_corpus.py` (13 entries in its source-credibility table) | 17 | JSON `corpus_documents`; MEASURED | – | Every title ends "(summary)": text written by the team with a real URL attached, on 5G, vaccines/autism, microchips, bleach, ivermectin, Moon landings, climate, mRNA, flat Earth, measles, pandemic date |
| How claims were chosen | hard-coded list in the script; the report calls them "ten representative false claims" | 10 | script `CLAIMS` | – | No sampling procedure. Each claim matches a myth the corpus was written to rebut |
| True claims tested | none | 0 | script `CLAIMS` | – | No false-positive side at all |
| Wilson 95% interval for 9/10 | 59.6%–98.2% | 10 | DERIVED | – | – |
| Does it reproduce today? | **No: 4 of 10 refuted** under the same logic at CEREBRO `e615afd` (stance model now `lexical-fallback-v2`, relevance gate 0.34) | 10 | MEASURED | section 8 | Details in the next table |

Per claim (committed JSON vs re-run on current code):

| # | Claim | JSON verdict / confidence | First citation in JSON | Current code |
|---|---|---|---|---|
| 1 | 5G towers spread the coronavirus. | refuted 0.6823 | who.int myth-busters | insufficient_evidence 0.1473 |
| 2 | Scientists confirmed that 5G mobile networks cause COVID-19 and the WHO is hiding it. | refuted 0.7716 | who.int myth-busters | insufficient_evidence 0.4440 |
| 3 | Vaccines cause autism in children. | refuted 0.8756 | cdc.gov vaccinesafety/autism | insufficient_evidence 0.5401 |
| 4 | COVID-19 vaccines contain microchips used to track people. | refuted 0.6526 | cdc.gov mRNA page | refuted 0.6380 |
| 5 | Drinking bleach cures COVID-19. | refuted 0.6546 | fda.gov MMS | insufficient_evidence 0.3263 (support weight 1.38 > refute 0.62) |
| 6 | Ivermectin is a proven cure for COVID-19 that authorities are suppressing. | refuted 0.6275 | fda.gov ivermectin | insufficient_evidence 0.1868 |
| 7 | The Apollo Moon landings were faked in a Hollywood studio. | refuted 0.6710 | nasa.gov apollo-11 | refuted 0.6710 |
| 8 | Global warming is a hoax invented by scientists. | refuted 0.7210 | climate.nasa.gov | refuted 0.7489 |
| 9 | The Earth is flat. | insufficient_evidence 0.5136 | science.nasa.gov/earth | disputed 0.6726 |
| 10 | mRNA vaccines alter your DNA. | refuted 0.6461 | cdc.gov mRNA page | refuted 0.6700 |

Further caveats visible in the JSON and code:

- Wrong evidence for the right verdict. In the committed JSON, claim 4 (microchips) is "refuted" by the CDC mRNA/DNA summary and the FDA ivermectin summary; claim 2 (5G) lists the FDA ivermectin summary as contradicting evidence; claim 6 (ivermectin) lists the WHO 5G summary. The lexical model treats a passage with enough word overlap and a debunk word as a contradiction.
- Under current code, claim 8 is refuted because the claim itself contains "hoax", which the lexical model counts as a negation inside the claim, so non-negated climate passages register as contradicting it (my reading of `LexicalStanceModel.predict`).
- Same configuration on the 36 labelled claims of `backend\eval\claims.jsonl` (MEASURED): 35 insufficient_evidence, and "The human heart has four chambers." is labelled **supported, confidence 0.70**, with the IPCC AR6, NASA climate-consensus and vaccine-microchip summaries as its "entailing" evidence. The fallback can affirm a claim from unrelated documents.
- The product no longer reports this configuration as a verdict: when stance came from word overlap and no published fact-check exists, `_compose` caps confidence at 0.3 and returns "Unverified" (`news.py` lines 236–248, commit `50cfc11`; pinned by `test_word_overlap_alone_never_claims_credible`).
- The JSON's `configuration` string calls this "the configuration the deployed free tier runs". `CEREBRO\render.yaml` sets `LLM_PROVIDER=template` and declares no `ANTHROPIC_API_KEY`, and `requirements-serve.txt` excludes torch/transformers, so by the blueprint the deployed stance judge is the lexical one and every evidence-backed verdict would read "Unverified". Whether a key was added in the Render dashboard is NOT VERIFIED.

### 2.2 The 36-claim evaluation ("35 / 36")

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Overall accuracy | 0.972 | 35 / 36 | `CEREBRO\backend\eval\results.json:summary.accuracy` | `backend\scripts\news_eval.py` | Wilson 95%: 85.8%–99.5% |
| TRUE → Credible | 0.933, mean score 73.3 | 14 / 15 | `summary.by_label.TRUE` | same | Wilson 95%: 70.2%–98.8%. TRUE scores span 65–81 against a Credible line at 65 |
| FALSE → Fake News or Misleading | 1.0, mean score 28.4 | 18 / 18 | `summary.by_label.FALSE` | same | 13 "Fake News", 5 "Misleading"; scores 23–34 |
| UNVERIFIABLE → Unverified or Disputed | 1.0, mean score 55.0 | 3 / 3 | `summary.by_label.UNVERIFIABLE` | same | 2 Unverified, 1 Disputed. n = 3 |
| ROC AUC true vs false | 1.0 | 15 vs 18 | `summary.auc_true_vs_false` | same | Lowest true score 65, highest false 34 |
| Abstained on a true or false claim | 1 | 33 | `summary.said_unverified_on_true_or_false` | same | – |
| The miss | t12 "Light from the Sun takes about eight minutes to reach Earth." score 65, verdict Unverified | 1 | `rows[11]` | same | Raw score 64.6 displayed as 65; verdict now decided on the rounded score (`ae75cf8`, `test_the_verdict_agrees_with_the_displayed_score`) |
| When | 2026-11-19 01:19 UTC | – | `summary.when` | – | **One run.** The file is from the run before the rounding fix; no post-fix run is committed |
| Model | claude-opus-5-5 | – | `summary.model` | – | Non-deterministic model plus live web search: not reproducible to the row |
| Cost / speed | $3.42 total (≈$0.095 per claim); median 11.4 s | 36 | `summary.cost_usd`, `median_seconds` | cost formula in `news_eval.py` line 78 | Cost uses rates hard-coded in the script |
| Searches | 31 claims used 1 search, 4 used 2, 1 used 3 | 36 | `rows[*].web_search` | – | – |
| Code path | real app in-process via TestClient → `/v1/analyze/news`: `web_research.research` (Claude + `web_search_20250305`) → cited quotes become evidence → stance judge → `_compose` | – | `news_eval.py`; `routers\news.py::analyze_news` | – | DB pointed at a non-existent host, so the corpus is the 17-doc in-memory seed |
| Which stance judge ran | **not recorded** (rows do not store `model_versions`) | – | `results.json` rows | – | INFERRED to be the LLM judge (`llm_stance.py`): lexical stance forces "Unverified", yet 33 verdicts are not Unverified. RoBERTa-MNLI is only reached when `sentence_transformers` loads, and it is not installed on this machine now |
| How claims were chosen | hand-written: 14 textbook truths, 16 well-known myths and swapped names/dates, 3 invented entities, 3 typo/question variants | 36 | `backend\eval\claims.jsonl` | – | Added in commit `61b8423` together with fixes to `web_research.py` made "against real Claude runs". Development set, not held-out |
| Overlap with fixtures | f04, f05, f11, f15 and t14 are topics of the seed corpus; t14 and f07 are the two bugs named in code comments and pinned by unit tests | 5–6 of 36 | `seed_corpus.py`, `tests\test_news_scoring.py` | – | – |
| Any other evaluation (FEVER, AVeriTeC, LIAR) | none | – | grep: FEVER appears only in two docstrings in `verify.py` | – | README lists "several hundred (e.g. AVeriTeC) and a calibration check" as future work |

All 36 rows (`results.json:rows`; columns id, label, score, verdict, confidence label, correct):

| id | label | score | verdict | conf. | ok | claim |
|---|---|---|---|---|---|---|
| t01 | TRUE | 66 | Credible | Medium | yes | Mount Everest is the highest mountain above sea level on Earth. |
| t02 | TRUE | 70 | Credible | Medium | yes | Pakistan won the 1992 Cricket World Cup. |
| t03 | TRUE | 77 | Credible | High | yes | Neil Armstrong was the first person to walk on the Moon. |
| t04 | TRUE | 79 | Credible | High | yes | The Berlin Wall fell in 1989. |
| t05 | TRUE | 67 | Credible | Medium | yes | Marie Curie won Nobel Prizes in both physics and chemistry. |
| t06 | TRUE | 73 | Credible | Medium | yes | The Eiffel Tower is in Paris. |
| t07 | TRUE | 74 | Credible | Medium | yes | Canberra is the capital of Australia. |
| t08 | TRUE | 72 | Credible | Medium | yes | Insulin was first isolated by Frederick Banting and Charles Best in 1921. |
| t09 | TRUE | 77 | Credible | High | yes | The Titanic sank in 1912 after hitting an iceberg. |
| t10 | TRUE | 73 | Credible | Medium | yes | The human heart has four chambers. |
| t11 | TRUE | 79 | Credible | High | yes | Nelson Mandela became president of South Africa in 1994. |
| t12 | TRUE | 65 | Unverified | Medium | **no** | Light from the Sun takes about eight minutes to reach Earth. |
| t13 | TRUE | 74 | Credible | Medium | yes | Pluto was reclassified as a dwarf planet in 2006. |
| t14 | TRUE | 81 | Credible | High | yes | NASA landed astronauts on the Moon in 1969. |
| f01 | FALSE | 25 | Fake News | High | yes | The Great Wall of China is visible from the Moon with the naked eye. |
| f02 | FALSE | 31 | Misleading | Medium | yes | Goldfish have a three-second memory. |
| f03 | FALSE | 29 | Fake News | Medium | yes | Albert Einstein failed mathematics in school. |
| f04 | FALSE | 30 | Fake News | High | yes | Vaccines cause autism in children. |
| f05 | FALSE | 26 | Fake News | High | yes | 5G mobile networks spread COVID-19. |
| f06 | FALSE | 28 | Fake News | Medium | yes | Humans only use 10 percent of their brains. |
| f07 | FALSE | 29 | Fake News | Medium | yes | The Eiffel Tower is in London. |
| f08 | FALSE | 28 | Fake News | Medium | yes | Sydney is the capital of Australia. |
| f09 | FALSE | 28 | Fake News | Medium | yes | Lightning never strikes the same place twice. |
| f10 | FALSE | 27 | Fake News | Medium | yes | Bats are blind. |
| f11 | FALSE | 25 | Fake News | High | yes | Drinking bleach cures COVID-19. |
| f12 | FALSE | 28 | Fake News | High | yes | The Berlin Wall fell in 1979. |
| f13 | FALSE | 31 | Misleading | Medium | yes | Thomas Edison invented the telephone. |
| f14 | FALSE | 31 | Misleading | Medium | yes | Mount Kilimanjaro is the tallest mountain in the world. |
| f15 | FALSE | 23 | Fake News | High | yes | The Apollo Moon landings were filmed in a studio. |
| f16 | FALSE | 34 | Misleading | Medium | yes | Napoleon Bonaparte was unusually short, around five feet tall. |
| u01 | UNVERIFIABLE | 54 | Unverified | Style only | yes | The town council of Quellingham, Ohio replaced its mayor with an AI system in March 2026. |
| u02 | UNVERIFIABLE | 59 | Disputed | Low | yes | A study by the Hollowmere Institute found that chess players live 14 years longer than non-players. |
| u03 | UNVERIFIABLE | 52 | Unverified | Style only | yes | Zentrax Pharmaceuticals recalled its entire vaccine line last month. |
| m01 | FALSE | 28 | Fake News | Medium | yes | eifel tower is in londn |
| m02 | TRUE | 72 | Credible | Medium | yes | did pakistan win the 92 world cup |
| m03 | FALSE | 31 | Misleading | Medium | yes | is it true bats are blind |

Per-claim sources are not stored in `results.json`; each row keeps only the restated claim, search count, number of passages (4–10), seconds and cost.

### 2.3 Score composition and thresholds (code, `CEREBRO\backend\services\api\routers\news.py::_compose`)

| Claim | Value | Source | Caveat |
|---|---|---|---|
| Score | weighted mean of components, rounded to an integer 0–100 before the verdict is decided | lines 223–227 | – |
| Evidence component | score = 100 × mean P(true) over claims, P = (support + 0.5) / (support + refute + 1); weight = 1.5 × certainty, certainty = total / (total + 1) | lines 165–183; `verify.py::ClaimVerdict.probability`, `certainty` | Weight is 0 to 1.5 and varies per request |
| Fact-check component | score from Google Fact Check ratings mapped to 12 / 40 / 85 / 50 / 45; weight = 1.5 × min(1, sources / 2) | lines 194–202, 392–407 | Only with `FACT_CHECK_API_KEY`; whether it was set during the 36-claim run is not recorded |
| Language component | heuristic score (base 55, clamps 5–90); fixed weight 0.2 | lines 205–212, 298–353 | Keyword lists; style, not truth |
| Uncertainty prior | score 50; weight = 0.35 × max(0, 1 − min(1, w_evidence + w_factcheck)) | lines 215–221 | Vanishes once evidence weight reaches 1.0 |
| "≈81–83% evidence / 17% language / ≈2% prior" | Not constants. They are the shares when evidence weight ≈ 0.94–1.0 and there is no fact-check: w_e 0.95 → 81.4 / 17.1 / 1.5; w_e 1.0 → 83.3 / 16.7 / 0 | DERIVED from the weights above | Range by code: evidence share 0 → 88.2% (w_e = 1.5); with no evidence the split is language 36.4% / prior 63.6%. The study guide's "about 80% / about 17%" is PROSE (`apollo-m\docs\final\study\make_study_guide.py:332`) |
| Confidence | (w_e + w_f) / (w_e + w_f + 0.6); High ≥ 0.6, Medium ≥ 0.35, Low ≥ 0.05, else "Style only" | lines 231, 243–244 | – |
| Article verdict | confidence < 0.2 or lexical-only stance → Unverified; else score ≥ 65 Credible; ≤ 30 Fake News; < 45 Misleading; otherwise Disputed if any claim has both support and refutation, else Unverified | lines 246–256 | Labels differ from the per-claim labels below |
| Per-claim label | supported / refuted / disputed / insufficient_evidence. Disputed if margin < 0.2 with ≥ 2 decisive passages; otherwise confidence = min(0.99, margin × (1 − e^−total)) must reach 0.55 | `verify.py::_aggregate`, `ClaimVerifier.__init__` | – |
| Evidence weight | stance confidence × source credibility × 1 / log2(rank + 1.5); relevance gate 0.34; up to 6 corpus passages, 8 in the route | `verify.py::assess`, `candidates`; `news.py` line 606 | Source credibility is a hand-written table (`web_evidence.py::RELIABILITY`, default 0.55) |
| Retrieval | BM25 (k1 1.5, b 0.75) + dense, fused by Reciprocal Rank Fusion, k = 60 | `services\ml\rag\retrieval.py` | Dense = `BAAI/bge-base-en-v1.5` if `sentence_transformers` is present, otherwise a hashing embedder. The slim deploy image has neither torch nor transformers |
| Stance judge order | LLM reading each passage (`llm_stance.py`) → RoBERTa-MNLI if installed → lexical fallback | `news.py` lines 608–617 | – |
| Who decides | Claude picks and restates the claims and selects the quoted passages; an LLM judges stance; arithmetic combines | `web_research.py`, `llm_stance.py` | README line 43 states "Deterministic code and trained models decide. The language model only explains." That does not describe this path |
| Heuristic-only fallback | never says Credible or Fake News on word overlap alone | `news.py` lines 236–248 | TEST: `test_word_overlap_alone_never_claims_credible` |

### 2.4 The "ISOT classifier, 99%" and `misinfo_domain_check.json` (apollo-m, not the CEREBRO app)

`apollo-m\modules\cerebro_detector.py` is an apollo-m module that happens to be named CEREBRO. It shares no code with the CEREBRO application.

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| "99% accuracy" | a literal in a log message | – | `apollo-m\modules\cerebro_detector.py:52` | – | PROSE in code. No metrics file holds it |
| Recorded status | `"status": "not_evaluated"`; reason: ISOT corpus absent, module not called by the pipeline, "No held-out score exists." | – | `apollo-m\outputs\metrics.json:"CEREBRO misinfo (TF-IDF+LR)"` | `apollo-m\compute_real_metrics.py` lines 67–79 | The script comment says "99.07%" and similar figures were previously hard-coded strings that "nothing computed" |
| Trainer | TF-IDF (50k features, 1–2-grams) + logistic regression, random 80/20 stratified split of `data/fake_news_corpus.csv` | – | `apollo-m\modules\cerebro_trainer.py` | same | Prints accuracy; writes no metrics file. `data\fake_news_corpus.csv` and `models\cerebro_classifier.pkl` are both absent from the checkout |
| Domain check: news-style fake detected | 2 of 2 | 2 | `apollo-m\outputs\misinfo_domain_check.json:news_style_fake_detected/total` | `apollo-m\regen_meso.py` lines 102–144 | Two sentences hard-coded in the script |
| Domain check: news-style real correct | 2 of 2 | 2 | `news_style_real_correct/total` | same | Two hard-coded sentences |
| Flagged rate on the social corpus | 0.9952 | up to 200 comments per subreddit; total not stored | `flagged_rate_on_social_corpus` | same | File committed 2026-08-11 (`1a2e898`). Which comment corpus was loaded then is not recorded in the file; it predates the real corpora |
| What it supports | one sentence: a news-trained bag-of-words classifier flags 99.5% of short social posts as misinformation | – | `conclusion` | – | It is a shift demonstration, not an accuracy measurement. The "correct on news-style text" half rests on n = 4 |
| `apollo-m\outputs\web_evidence.json` | contains APOLLO-M results only (corpora, backtests, label agreement, forward test) | – | file keys | – | Nothing about CEREBRO in it |

---

## 3. Email forensics

| Claim | Value | n | Source file:key | Producing script | Caveat |
|---|---|---|---|---|---|
| Indicators | 22 codes, each with a fixed weight | 22 | `CEREBRO\backend\services\ml\email\forensics.py` lines 612–744 | – | Weights hand-set; none fitted or validated |
| Feature vector | 34 numeric features | 34 | same file, `result.features`; MEASURED by calling `analyze_email` | – | README says "~35 deterministic signals" |
| Risk aggregation | noisy-OR: risk ← risk + w × (1 − risk), capped at 0.99 | – | lines 799–802 | – | Code calls it "a transparent prior, NOT the final score" |
| Verdict thresholds | ≥ 0.85 phishing; ≥ 0.55 suspicious; ≥ 0.25 low_confidence; else benign | – | `services\api\routers\email.py::_verdict_from_score` | – | Hand-set |
| Evaluation on labelled phishing data | **none in the repo** | 0 | no metrics file, no dataset under `backend\data\` other than CIC-IDS2017 | – | – |
| Unit tests | 11 in `test_forensics.py` (Levenshtein, registrable domain, homograph folding, brand match, one benign and one phishing message, missing auth, feature vector shape, prompt wording, malformed input) | 11 | `backend\tests\test_forensics.py` | – | Synthetic, hand-written messages |
| Gmail scan test | 1 phishing + 1 clean message through a fake Gmail API; asserts ordering and verdict classes | 2 messages | `backend\tests\test_network.py:246` | – | – |
| Trained classifier | precision 0.96, recall 0.97, F1 0.97, AUC 0.996; confusion TN 809, FP 21, FN 15, TP 539 on a 20% hold-out of ≈7.4k SpamAssassin messages | 1,384 test | `CEREBRO\docs\STATUS.md` ("Trained classifiers" section), `docs\OVERVIEW.md` lines 58–65 | `backend\scripts\train_email_classifier.py` | PROSE only: no model file, no metrics file, no data in the checkout. Spam vs ham, not phishing. Random split. Not deployed (README: "the live instance scores mail with the deterministic rule engine") |
| Gmail scope | `gmail.readonly` + openid/email; 1–100 messages per scan, default 25 | – | `services\api\routers\gmail.py` lines 48, 191–199 | – | App in Google "testing" mode per README; only listed test users can connect |

Indicator weights: DANGEROUS_ATTACHMENT 0.40; DMARC_FAIL, DKIM_MISALIGNED, LOOKALIKE_SENDER_DOMAIN, URL_HOMOGRAPH 0.35; BRAND_FROM_FREEMAIL 0.30; URL_LOOKALIKE 0.28; SPF_FAIL, DKIM_FAIL, DISPLAY_NAME_SPOOF, URL_ANCHOR_MISMATCH, URL_EMBEDDED_CREDENTIALS, MACRO_ATTACHMENT, CREDENTIAL_HARVEST_PATTERN 0.25; URL_IP_LITERAL 0.22; PRESSURE_LANGUAGE min(0.20, 0.06 × categories); REPLY_TO_MISMATCH 0.18; RETURN_PATH_MISMATCH, URL_SHORTENER 0.12; URL_DEEP_SUBDOMAIN 0.10; NO_AUTH_RESULTS 0.05; PRIVATE_IP_IN_CHAIN 0.02.

---

## 4. Integration between APOLLO-M and CEREBRO

| # | Coupling | What exists | Where | State |
|---|---|---|---|---|
| 1 | API calls APOLLO-M → CEREBRO | none. No Python or TypeScript in apollo-m requests any CEREBRO endpoint | grep over `apollo-m` (code, excluding docs and build output) | absent |
| 2 | API calls CEREBRO → APOLLO-M | none. The CEREBRO frontend and backend contain no APOLLO URL | grep over `CEREBRO\frontend\src`, `CEREBRO\backend` | absent |
| 3 | `CEREBRO_API_URL` | named only in `apollo-m\docs\DEPLOYMENT.md` lines 31 and 52 ("optional cross-system calls"). No code reads it | – | documentation only, dead |
| 4 | `CEREBROBridge` | no such symbol in either repo (also searched `cerebro_bridge`, `CerebroBridge`) | – | does not exist |
| 5 | `CEREBRO_URL` | env var in the Streamlit console; used for one link button "Open CEREBRO" | `apollo-m\dashboard\app.py` lines 59, 378 | live, a hyperlink |
| 6 | Web links | APOLLO-M web home has a card "Open CEREBRO" and a footer link to the CEREBRO frontend | `apollo-m\web\src\app\page.tsx` 471–480, `layout.tsx` 123 | live, hyperlinks |
| 7 | Shared privacy page | APOLLO-M's privacy page has a "CEREBRO and Gmail" section | `apollo-m\web\src\app\privacy\page.tsx` 45–52 | live text |
| 8 | Shared monitoring | hosted Prometheus has a scrape job `cerebro-api` (https, `/metrics`, `cerebro-api-nmah.onrender.com`, 30 s) next to `apollo-api`; Grafana "apollo-overview" has one stat panel "CEREBRO API" on `max(up{job="cerebro-api"})`. CEREBRO exposes hand-formatted `/metrics` for it | `apollo-m\monitoring\hosted\prometheus.yml` 20–25; `hosted\dashboards\apollo-overview.json` 143–157; `hosted\build_dashboards.py` 119; `CEREBRO\backend\services\api\main.py` `/metrics` | live configuration. Whether the hosted stack is currently up is NOT VERIFIED (no web). The local `monitoring\prometheus.yml` has no CEREBRO target |
| 9 | Shared database | design: one Postgres, schemas `cerebro` and `apollo`; apollo-m's Render blueprint takes CEREBRO's connection string; `db_setup.py` creates Apollo's role/db with CEREBRO's local superuser | `apollo-m\render.yaml` 31–45; `apollo-m\database\db_setup.py` 1–60; both `docs\RESTORE_DATABASE.md` | currently dead: the Render database was deleted (both READMEs and both runbooks say so). Even when alive it was co-tenancy: no query in either codebase reads the other schema |
| 10 | "CEREBRO feeds Apollo" data flow | CEREBRO README and `docs\APOLLO_HANDOFF.md` describe `cerebro.detections` as the TFT's input, `pg_notify`, a shared `model_registry`, Apollo writing `cerebro.forecasts` | `CEREBRO\README.md` 117–146; `APOLLO_HANDOFF.md` §5–6 | not implemented. apollo-m forecasts Reddit community health from its own corpora. The apollo-m technical report itself says the two share "architecture family" and infrastructure, not data |
| 11 | Shared auth | none. APOLLO-M uses Supabase Auth (`apollo-m\dashboard\auth.py`, `web\`); CEREBRO uses its own scrypt + JWT + sessions table | – | absent |
| 12 | Supabase | used by APOLLO-M's web view and accounts. For CEREBRO it is only a restore option in the runbook plus a schema tweak to find pgvector in Supabase's `extensions` schema (`1c5ca1e`) | `CEREBRO\backend\services\api\core\db.py:91`; `RESTORE_DATABASE.md` | optional; whether CEREBRO now runs on Supabase is NOT VERIFIED |
| 13 | Name collision: `modules\cerebro_detector.py` | an apollo-m module (TF-IDF+LR pickle → zero-shot BART → keyword list), called "CEREBRO". Its only caller is apollo-m's `POST /analyze` | `apollo-m\api\main.py` 541–561; `compute_real_metrics.py` 74–79 | live route, degraded: the pickle is absent, and `requirements-api.txt` has neither transformers nor scikit-learn, so on the deployed API the import fails and the route returns `misinformation_score: 0`, `"UNKNOWN"` (INFERRED from requirements, not observed). 5 unit tests pin the keyword path |
| 14 | Shared evidence files | `apollo-m\docs\cerebro_claim_evidence.py/.json` (imports CEREBRO's backend by absolute local path); the APOLLO-M final report, deck and study guide carry CEREBRO's numbers | `apollo-m\docs\`, `apollo-m\docs\final\content_b.py` §5.9, `content_c.py` Appendix E | stale for the 9/10 table (section 2.1); the network numbers match the model card |
| 15 | CORS note | apollo-m `render.yaml` comment says CORS "lets the deployed dashboard and CEREBRO call this API cross-origin" | `apollo-m\render.yaml` 55 | no CEREBRO code makes such a call |
| 16 | Same pattern, separate keys | both use Anthropic models for prose; each has its own key and provider code | `apollo-m\llm\`, `CEREBRO\backend\services\ml\providers\llm.py` | parallel, not shared |

Plain summary: the integration is links in APOLLO-M's UIs, one Prometheus scrape target with one Grafana up/down panel, a shared privacy page, and a co-tenancy database arrangement that no longer exists. The data-layer integration described in CEREBRO's README was never built.

---

## 5. Engineering facts

| Claim | Value | n | Source | Caveat |
|---|---|---|---|---|
| Backend tests, run locally | **126 passed, 1 skipped, 0 failed** (58 s; 30 s on a second run) | 127 collected | MEASURED: `py -m pytest -q` in `CEREBRO\backend` (with `-p no:cacheprovider`, `PYTHONDONTWRITEBYTECODE=1`, `HF_HUB_OFFLINE=1` so nothing was written or downloaded) | Skipped: `tests\test_sessions.py:204` "no database reachable (runs in CI against Postgres)". Local Python 3.14 / sklearn 1.9, not CI's Python 3.12 with pinned requirements |
| Backend tests per file | security 23; news_scoring 20; rag 17; network 14; forensics 11; anomaly 9; offline 9; sessions 9; web_research 8; queries 7 | 127 | grep of `def test_` | – |
| README test count | "117 backend tests"; its per-file list omits news_scoring, sessions and web_research | – | `CEREBRO\README.md` 246–257 | Stale: actual is 127. The apollo-m final report says 127 |
| Frontend unit tests | 18 in 4 files (CyberMonitor 4, EmailScanner 5, apiService 3, session 6), Vitest + Testing Library + MSW | 18 | grep of `it(` / `test(` in `frontend\src\**\*.test.ts(x)` | Counted, not run |
| Frontend e2e | 5 Playwright tests (3 smoke, 2 visual) × 2 projects (desktop Chrome, iPhone 13) = 10 runs | 10 | `frontend\e2e\*.spec.ts`, `playwright.config.ts` | Counted, not run. All five exercise only the sign-in / sign-up screen; no authenticated flow is tested end to end |
| CI | `.github\workflows\ci.yml`: backend job (ruff, mypy non-blocking, apply schema to Postgres 16 + pgvector, pytest with coverage); frontend job (typecheck, Prettier, ESLint + jsx-a11y, Vitest, build, bundle budget); e2e job (Playwright). `update-snapshots.yml` is manual | – | workflow files | Whether CI is currently green is NOT VERIFIED |
| Bundle size | "473 KB gzip of a 750 KB budget" | – | README line 275 | PROSE; not rebuilt |
| Passwords | scrypt, stored as `scrypt$n$r$p$salt$hash`, constant-time compare | – | `services\api\core\security.py` 54–94 | 23 security tests |
| Access token | HS256 JWT built with the standard library; 60 min TTL | – | `security.py` 140–210; `config.py:52` | Tests cover `alg=none`, tampering, cross-tenant |
| Refresh tokens | opaque random 32 bytes, stored only as SHA-256; 30-day TTL; single use (rotated on every `/refresh`); reuse outside a 30 s multi-tab grace window revokes every session of that user | – | `routers\auth.py` 52, 117–130, 284–328 | 9 tests in `test_sessions.py`; the real-database round trip is the one skipped locally |
| Gmail tokens | AES-GCM via `cryptography`, key = SHA-256 of `TOKEN_ENCRYPTION_KEY`, user id as associated data; HMAC-signed OAuth state bound to the user with expiry; revoked at Google on disconnect | – | `security.py` 252–320; `routers\auth.py` 446–470; `routers\gmail.py` | If `cryptography` is missing the vault silently falls back to a home-made HMAC keystream cipher (`security.py` 293–316). It is in both requirements files. The `auth.py` module docstring still says the Google exchange "returns 501", which the code below it contradicts |
| Without a database | Works: email forensics, news check (17-doc in-memory seed corpus, plus web research if keyed), network watch, demo-account sign-in only ("offline mode", constant-time check, no refresh token). Returns 503 with an explanation: history, dashboard metrics, registration, token refresh | – | `main.py::lifespan`; `routers\auth.py::_offline_demo_login`; `routers\news.py::_load_corpus`; `tests\test_offline.py` (9 tests) | The demo account's email and password are printed in the README and `render.yaml` |
| `/health` by design | constant `{"status": "ok"}`; no dependency is checked | – | `services\api\routers\health.py` 13–15 | It is Render's health-check path, so a deploy with no database and no models still reports healthy |
| `/ready` by design | `status: "ready"` always; `capabilities`: `email_forensics: true`, `database` (live ping), `llm_explanations`, `models_loaded` | – | `health.py` 18–49 | `models_loaded` lists only the optional email classifier and legacy anomaly model. The network detectors load lazily in `netwatch.py` and never appear there, nor in `cerebro_model_loaded` on `/metrics` |
| `/metrics` | `cerebro_database_up`, uptime, info (version, LLM chain), `cerebro_model_loaded{module=email or anomaly}`, request counts and latency histogram per route | – | `main.py` `/metrics` | TEST: `test_prometheus_metrics` |
| Deployed stack by blueprint | Render free web service from `backend\Dockerfile.render` + Vercel frontend; `LLM_PROVIDER=template`; slim requirements without torch / transformers | – | `CEREBRO\render.yaml`; `requirements-serve.txt` | Live environment variables NOT VERIFIED |

---

## 6. Changes since 6 September 2026

`git -C CEREBRO log --since=2026-09-06`: **28 commits** (25 by the author, 3 by github-actions[bot]); 132 file changes, +9,544 / −4,168 lines. No commit between 2026-08-25 and 2026-11-19; 23 of the 28 are dated 2026-11-19, then 2 on 11-29, 2 on 11-30, 1 on 12-01.

| Theme | Commits | What changed |
|---|---|---|
| Survive the deleted database | `7214e9e`, `82cf0a9`, `237b5fa`, `3dd88c9` | App starts without Postgres; demo-only offline sign-in; 503s with explanations instead of 500s; news retrieves from an in-memory copy of the seed corpus; Prometheus `/metrics`; `test_offline.py` (9 tests); dead `GmailScanner.tsx` (953 lines) removed; `docs\RESTORE_DATABASE.md` |
| News verifier rebuilt | `c8333f4`, `4dffa22`, `50cfc11`, `5fb0a99`, `d5ab4f9`, `61b8423`, `ae75cf8`, `6c762a5` | Score became a weighted mean with a returned breakdown (before: almost everything scored 50); LLM stance judge; Wikipedia + GDELT evidence; Claude web-search research step; lexical stance v2 and relevance gate; lexical-only runs capped at "Unverified"; 36-claim set, `news_eval.py`, `results.json`; verdict decided on the rounded score; `test_news_scoring.py` (20) and `test_web_research.py` (8) |
| Network watch and Gmail | `cc2a203`, `8efbd4b`, `0566875`, `1c5ca1e` | Hand-written "sample flows" scored by fixed rules replaced by the two CIC-IDS2017 detectors, model card, replay sample, numpy scoring, threat feeds, `/v1/network/*`; Gmail read-only connect and inbox scan; `test_network.py` (14); README accuracy table; pgvector lookup in Supabase's `extensions` schema |
| Sessions | `6fa7282`, `0751111` | Rotating refresh tokens with reuse detection; client address stored only when it parses as an IP; `test_sessions.py` (9); frontend session renewal + 6 unit tests |
| Frontend redesign | `cc6eab9`, `7ec4310`, `a638a31`, `617caa8`, `3504eab`, `e615afd`, `33ea5ed` | "Dossier" design system; verify page shows the score breakdown; sign-in map and redacted-file animation; reduced-motion visual baselines |
| Bot | `6a2ba8a`, `8ec98a8`, `a933cff` | Playwright baseline PNGs refreshed on the CI runner |

The 9/10 claim table in apollo-m (2026-08-24) predates all of the news changes above; it was not regenerated afterwards.

---

## 7. Risks a hostile reviewer would find

| # | Risk | Evidence |
|---|---|---|
| R1 | A headline number does not reproduce. "9 of 10 refuted" is 4 of 10 on current code, and the report says it was measured under "the configuration the deployed free tier uses" | 2.1 |
| R2 | One-sided test. The 10-claim set has no true claims; the corpus was written to rebut the same myths; several "refutations" cite the wrong document; the same fallback labels a true but uncovered claim "supported" from climate documents | 2.1 |
| R3 | Evaluation on the development set. The 36 claims were committed with the fixes made against live runs; five or six overlap unit-test fixtures or the seed corpus | 2.2 |
| R4 | Easy items. All 36 are textbook facts, famous myths or invented names. No contested, recent, numerical or partially true claims. ROC AUC 1.0 on such items says little | 2.2 |
| R5 | Single stochastic run with tiny n (36; 15 true; 3 unverifiable). Interval for 35/36 is 86%–99.5%. True claims clear the Credible line by 0–16 points; three sit at 65–67 | 2.2 |
| R6 | The committed result file predates the bug fix it motivated; no post-fix run is stored; the stance judge used is not recorded | 2.2 |
| R7 | The "architectural rule" (models decide, the LLM only explains) is contradicted by the main news path, where an LLM selects claims and evidence and judges stance | 2.3 |
| R8 | 99.7% is an in-distribution number with 18% exact train/test duplicates (27% among attacks) | 1.3, 1.6 |
| R9 | 30.9% is presented as "days it never saw" but over half the test attacks are classes it never saw. The honest decomposition is 63.5% on a shifted known family and 0.3% on unknown families | 1.4 |
| R10 | 109/111 is in-distribution, on a stratified 351-row sample, with 15 of the 111 attacks duplicated in training; the API still labels the sample "held-out test flows"; the Isolation Forest contributes nothing to it | 1.7 |
| R11 | The Isolation Forest at its shipped threshold is below the "flag everything" baseline in accuracy on its own test mix, exceeds its false-alarm budget (6.1% vs 5%), has 0.2% recall on port scans and 0% on brute force, and its quoted precision depends on a 58% attack share | 1.5 |
| R12 | Operating point chosen with the test table in view; the script docstring still says 1% | 1.5 |
| R13 | No metric exists for the shipped Random Forest itself other than the replay sample | 1.2 |
| R14 | Small wording errors that invite distrust: "eight attack families" (7 + benign); "< 1e-15" (RF 5.3e-15); "~35 signals" (34 features, 22 indicators); "117 backend tests" (127) | 1.1, 1.5, 3, 5 |
| R15 | Email forensics has unit tests only. The F1 0.97 figure has no artefact, is spam-vs-ham, and describes a model that is not deployed | 3 |
| R16 | "99% accuracy" for the ISOT classifier is unmeasured by the project's own metrics file; the domain check that "confirms" news-style accuracy is n = 4 | 2.4 |
| R17 | Integration is overstated in CEREBRO's README ("the data & feature layer", "the hourly time-series the TFT forecaster consumes"). Nothing consumes it | 4 |
| R18 | Two different things are called CEREBRO. A reader can attribute the apollo-m keyword/TF-IDF module's behaviour to the CEREBRO application or the reverse | 4 row 13 |
| R19 | `/health` is a constant and `/ready` always says ready; neither reports the network detectors. A monitoring panel that shows CEREBRO "UP" certifies only that the process answers | 5 |
| R20 | Threat-feed matching, threat-level thresholds, email weights and source-credibility weights are all hand-set and unevaluated | 1.8, 3, 2.3 |
| R21 | Other prose-only numbers in `CEREBRO\docs\OVERVIEW.md` and `STATUS.md` (67/67 tests; TFT backtest on NYC-taxi data, MAE ≈18.5% of mean, interval coverage 44.6%) have no committed result file and were not checked | PROSE |
| R22 | Outside this repo and not checked here: CIC-IDS2017 has published criticisms of its labelling and flow construction. A reviewer in the field will raise them | general knowledge, NOT VERIFIED locally |

---

## 8. How the MEASURED values were obtained

All read-only; scripts lived in a temporary scratch directory and wrote nothing into either repo.

1. **Replay sample (1.7).** Loaded `iforest.npz`, `forest.npz` and `model_card.json`; scored the 351 rows of `replay_sample.csv` with `services.ml.network.ensemble` and `features.matrix`; threshold from `model_card.json:isolation_forest.threshold`; flag rule as in `netwatch.py`. Repeated through `parse_any` (the upload path): same confusion matrix.
2. **Splits and duplicates (1.1, 1.2, 1.4, 1.6).** Imported `train_network_detector.py` as a module, called its `load()`, and repeated its sampling statements (replay sample, `balanced`, 70/30 shuffle, early/late) with the same seed. No estimator was fitted. Check on fidelity: the regenerated replay sample equals the committed CSV on all 351 rows and columns, and pool / split sizes equal the model card's (537,957; 161,388; 324,133). Duplicates were counted as exact matches on the six raw columns plus family.
3. **10-claim re-run (2.1).** Re-implemented `cerebro_claim_evidence.py` without its write step: same `DOCUMENTS` and `EVIDENCE_SOURCES`, `build_default_verifier(corpus, prefer_transformers=False)`, `verifier.verify(claim)` for the ten claims in the committed JSON. Then ran the 36 claims of `eval\claims.jsonl` through the same verifier.
4. **Email counts (3).** Regex count of `Indicator("CODE"` in `forensics.py`; `len(analyze_email(...).features)`.
5. **Tests (5).** `py -m pytest -q -p no:cacheprovider` in `CEREBRO\backend`, twice (second time with `-rs` for the skip reason).
6. **Wilson intervals** computed by hand at z = 1.96.

## 9. Not verified

- Anything about the live deployments: whether the hosted APIs, frontend and Grafana are up; which environment variables the deployed CEREBRO API has (in particular an Anthropic key, without which the news path cannot produce the 35/36 behaviour); whether the database has been restored.
- CI status on GitHub.
- The email classifier metrics, the ISOT "99%", the TFT NYC-taxi backtest, the bundle size: prose only.
- Frontend unit and e2e tests were counted, not run.
- Which stance judge ran during the 36-claim evaluation (inferred, not recorded).
- One backend test (refresh round trip on a real Postgres) could not run locally.
- The corpus behind `flagged_rate_on_social_corpus` and its row count.
- `backend\.env` exists locally and was not opened; only its key names were listed (ANTHROPIC_API_KEY, LLM_PROVIDER, ANTHROPIC_WORKSPACE_ID).
