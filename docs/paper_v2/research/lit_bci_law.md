# Literature and legal-source verification: BCI/EEG bridge and governance mapping

Verified on 7 December 2026. Every entry in the VERIFIED sections was checked during this session against a primary or registry page: publisher metadata deposited at Crossref/DataCite, PubMed, IEEE Xplore, arXiv, the EU Publications Office ("Cellar") copy of the Official Journal, NIST, ISO, legislation.gov.uk, the Gazette of Pakistan, Diario Oficial de Chile, leginfo.legislature.ca.gov, leg.colorado.gov, UNESCO, OECD, the Council of Europe Treaty Office, IAPP. Nothing was filled from memory. Items that could not be confirmed on a primary page are in the last section, UNVERIFIED.

Conventions
- "Safe to attribute" is what the abstract or the instrument's own text supports. Do not go beyond it without reading the full text.
- Bibliographic metadata and abstracts for PubMed-indexed papers are according to PubMed; DOIs are given as links.
- EUR-Lex blocks automated clients, so EU texts were retrieved from the Publications Office, which serves the same Official Journal files: `http://publications.europa.eu/resource/celex/<CELEX>`. The ELI link is the citable one.
- All verbatim excerpts are under 25 words.

---

## 1. BCI VERIFIED

### 1.1 The block-design controversy (closest analogue of the paper's block/ordering confound)

**[B1] Li, R., Johansen, J. S., Ahmed, H., Ilyevsky, T. V., Wilbur, R. B., Bharadwaj, H. M., & Siskind, J. M. (2021). The Perils and Pitfalls of Block Design for EEG Classification Experiments. IEEE Transactions on Pattern Analysis and Machine Intelligence, 43(1), 316-333.** [doi:10.1109/TPAMI.2020.2973153](https://doi.org/10.1109/TPAMI.2020.2973153). PMID 33211652.
- Verified: IEEE Xplore document 9264220 (vol. 43, issue 1, pp. 316-333, 1 January 2021); PubMed (e-pub 19 November 2020). Preprint: arXiv:1812.07697, titled "Training on the test set? An analysis of Spampinato et al. [31]".
- Safe to attribute: the authors report that the EEG image-classification results of Spampinato et al. depend on a block design in which all stimuli of a class are presented together, and fail under a rapid-event design with classes randomly intermixed. They attribute the result to "block-level temporal correlations" present in EEG rather than stimulus-related activity, and report that a classifier built on a random codebook performed as well as or better than one built on the EEG-derived representation. This is the authors' claim, and it is contested (B5, B6).

**[B2] Spampinato, C., Palazzo, S., Kavasidis, I., Giordano, D., Souly, N., & Shah, M. (2017). Deep Learning Human Mind for Automated Visual Classification. 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 4503-4511.** [doi:10.1109/CVPR.2017.479](https://doi.org/10.1109/CVPR.2017.479).
- Safe to attribute: the study critiqued by B1. Cite only as the target of the critique.

**[B3] Palazzo, S., Spampinato, C., Kavasidis, I., Giordano, D., Schmidt, J., & Shah, M. (2021). Decoding Brain Representations by Multimodal Learning of Neural Activity and Visual Features. IEEE TPAMI, 43(11), 3833-3849.** [doi:10.1109/TPAMI.2020.2995909](https://doi.org/10.1109/TPAMI.2020.2995909).
- Safe to attribute: later work by the same group, itself the subject of two published TPAMI comments (B4, B4b).

**[B4] Ahmed, H., Wilbur, R. B., Bharadwaj, H. M., & Siskind, J. M. (2022). Confounds in the Data - Comments on "Decoding Brain Representations by Multimodal Learning of Neural Activity and Visual Features". IEEE TPAMI, 44(12), 9217-9220.** [doi:10.1109/TPAMI.2021.3121268](https://doi.org/10.1109/TPAMI.2021.3121268).

**[B4b] Bharadwaj, H. M., Wilbur, R. B., & Siskind, J. M. (2023). Still an Ineffective Method With Supertrials/ERPs - Comments on "Decoding Brain Representations by Multimodal Learning of Neural Activity and Visual Features". IEEE TPAMI, 45(11), 14052-14054.** [doi:10.1109/TPAMI.2023.3292062](https://doi.org/10.1109/TPAMI.2023.3292062).
- Safe to attribute (B4, B4b): published comments continuing the critique. Titles and bibliographic data are verified; abstracts are not deposited, so do not paraphrase their findings without reading them.

**[B5] Palazzo, S., Spampinato, C., Kavasidis, I., Giordano, D., Schmidt, J., & Shah, M. (2024). Rebuttal to "Comments on 'Decoding Brain Representations by Multimodal Learning of Neural Activity and Visual Features'". IEEE TPAMI, 46(12), 11540-11542.** [doi:10.1109/TPAMI.2024.3426296](https://doi.org/10.1109/TPAMI.2024.3426296).

**[B6] Palazzo, S., Spampinato, C., Schmidt, J., Kavasidis, I., Giordano, D., & Shah, M. (2020). Correct block-design experiments mitigate temporal correlation bias in EEG classification. arXiv:2012.03849.** Submitted 25 November 2020. Preprint; no journal reference is listed on arXiv.
- Safe to attribute (B5, B6): the criticised authors replied, in a preprint and in a published TPAMI rebuttal. The preprint disputes that their results mainly reflect temporal correlation and argues the critique was overstated and methodologically flawed. Honest framing for the paper: "a documented and still contested case", not "a refuted result".

**[B7] Ahmed, H., Wilbur, R. B., Bharadwaj, H. M., & Siskind, J. M. (2021). Object classification from randomized EEG trials. 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 3844-3853.** [doi:10.1109/CVPR46437.2021.00384](https://doi.org/10.1109/CVPR46437.2021.00384).
- Safe to attribute: follow-up by the critics using randomized trials. Bibliographic data verified; abstract not checked.

**[B8] Porbadnigk, A., Wester, M., Calliess, J., & Schultz, T. (2009). EEG-based Speech Recognition - Impact of Temporal Effects. Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009), 376-381.** [doi:10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381).
- Verified: SciTePress paper page (authors, pages, DOI); Crossref.
- Safe to attribute: an imagined (unspoken) word-recognition EEG study with 21 subjects and a 5-word vocabulary in which block presentation gave about 45.5% recognition while sequential and random presentation fell to chance, which the authors interpret as temporal artefacts rather than word-related activity. The same block/ordering confound was therefore documented in imagined-speech EEG in 2009. The figures come from the publisher's abstract as summarised by the fetch tool; re-read the PDF before quoting numbers.

### 1.2 Leakage, subject-wise versus record-wise splits, autocorrelation

**[B9] Brookshire, G., Kasper, J., Blauch, N. M., Wu, Y. C., Glatt, R., Merrill, D. A., Gerrol, S., Yoder, K. J., Quirk, C., & Lucero, C. (2024). Data leakage in deep learning studies of translational EEG. Frontiers in Neuroscience, 18, 1373515.** [doi:10.3389/fnins.2024.1373515](https://doi.org/10.3389/fnins.2024.1373515). PMID 38765672.
- Safe to attribute: in two datasets (Alzheimer's disease; epileptic seizures), performance on previously unseen subjects was "strongly overestimated" under segment-based holdout compared with subject-based holdout, and their literature survey found the majority of translational DNN-EEG studies use segment-based holdout.

**[B10] Kamrud, A., Borghetti, B., & Schubert Kabban, C. (2021). The Effects of Individual Differences, Non-Stationarity, and the Importance of Data Partitioning Decisions for Training and Testing of EEG Cross-Participant Models. Sensors, 21(9), 3225.** [doi:10.3390/s21093225](https://doi.org/10.3390/s21093225). PMID 34066595.
- Safe to attribute: replicating published models on five public datasets, accuracies fell significantly under proper cross-participant partitioning; the abstract reports error rates underestimated "between 35% and 3900%" when the guidelines are not followed.

**[B11] White, J., & Power, S. D. (2023). k-Fold Cross-Validation Can Significantly Over-Estimate True Classification Accuracy in Common EEG-Based Passive BCI Experimental Designs: An Empirical Investigation. Sensors, 23(13), 6077.** [doi:10.3390/s23136077](https://doi.org/10.3390/s23136077). PMID 37447926.
- Safe to attribute: when long trials are cut into epochs, autocorrelation among samples from the same trial makes k-fold CV unreliable; under some conditions k-fold inflated ground-truth accuracy by up to 25%, while block-wise CV underestimated it by as much as 11%. This is the verified source for "temporal autocorrelation inflates decoding accuracy".

**[B12] Shim, M., Lee, S.-H., & Hwang, H.-J. (2021). Inflated prediction accuracy of neuropsychiatric biomarkers caused by data leakage in feature selection. Scientific Reports, 11, 7980.** [doi:10.1038/s41598-021-87157-3](https://doi.org/10.1038/s41598-021-87157-3). PMID 33846489.
- Safe to attribute: with simulated and real EEG data, accuracies were considerably higher when feature selection was performed outside cross-validation than inside it.

**[B13] Lee, H.-T., Cheon, H.-R., Lee, S.-H., Shim, M., & Hwang, H.-J. (2023). Risk of data leakage in estimating the diagnostic performance of a deep-learning-based computer-aided system for psychiatric disorders. Scientific Reports, 13, 16633.** [doi:10.1038/s41598-023-43542-8](https://doi.org/10.1038/s41598-023-43542-8). PMID 37789047.
- Safe to attribute: with augmented resting-state EEG, trial-wise cross-validation produced inflated diagnostic performance relative to subject-wise cross-validation because of leakage.

**[B14] Del Pup, F., Zanola, A., Tshimanga, L. F., Bertoldo, A., Finos, L., & Atzori, M. (2025). The role of data partitioning on the performance of EEG-based deep learning models in supervised cross-subject analysis: A preliminary study. Computers in Biology and Medicine, 196, 110608.** [doi:10.1016/j.compbiomed.2025.110608](https://doi.org/10.1016/j.compbiomed.2025.110608). PMID 40602315.
- Safe to attribute: comparing five cross-validation settings over more than 100,000 trained models, the authors stress subject-based and nested cross-validation and state that leakage is "currently undermining the domain with potentially overestimated performance claims".

**[B15] West, J., Dasht Bozorgi, Z., Herron, J., Chizeck, H. J., Chambers, J. D., & Li, L. (2023). Machine learning seizure prediction: one problematic but accepted practice. Journal of Neural Engineering, 20(1), 016008.** [doi:10.1088/1741-2552/acae09](https://doi.org/10.1088/1741-2552/acae09).
- Safe to attribute: labelling small EEG windows in temporal groups and then sampling randomly from those windows for validation creates a confound that a model can learn, giving falsely high validation accuracy. Close structural match to a block/ordering confound in data loading.

**[B16] Shafiezadeh, S., Duma, G. M., Pozza, M., & Testolin, A. (2024). A systematic review of cross-patient approaches for EEG epileptic seizure prediction. Journal of Neural Engineering, 21(6), 061004.** [doi:10.1088/1741-2552/ad9682](https://doi.org/10.1088/1741-2552/ad9682). PMID 39580818.
- Safe to attribute: only 21 articles, about 4% of the seizure-prediction literature surveyed, used patient-independent validation; randomized splitting "can suffer from data leakage".

**[B17] Rosenblatt, M., Tejavibulya, L., Jiang, R., Noble, S., & Scheinost, D. (2024). Data leakage inflates prediction performance in connectome-based machine learning models. Nature Communications, 15, 1829.** [doi:10.1038/s41467-024-46150-w](https://doi.org/10.1038/s41467-024-46150-w). PMID 38418819.
- Safe to attribute (fMRI connectomes, not EEG): leakage through feature selection and repeated subjects drastically inflated performance; other forms had minor effects; small datasets made it worse.

**[B18] Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns, 4(9), 100804.** [doi:10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804). PMID 37720327.
- Safe to attribute: a survey finding leakage in 17 fields affecting 294 papers, a taxonomy of eight leakage types, and a civil-war-prediction reanalysis in which complex ML models no longer beat logistic regression once errors were corrected (the "deep model loses to a simple baseline" pattern).

**[B19] Kapoor, S., Cantrell, E. M., Peng, K., Pham, T. H., Bail, C. A., Gundersen, O. E., Hofman, J. M., Hullman, J., Lones, M. A., Malik, M. M., Nanayakkara, P., Poldrack, R. A., Raji, I. D., Roberts, M., Salganik, M. J., Serra-Garcia, M., Stewart, B. M., Vandewiele, G., & Narayanan, A. (2024). REFORMS: Consensus-based Recommendations for Machine-learning-based Science. Science Advances, 10(18), eadk3452.** [doi:10.1126/sciadv.adk3452](https://doi.org/10.1126/sciadv.adk3452).
- Safe to attribute: a 32-question checklist with paired guidelines, built by consensus of 19 researchers, for conducting and reporting ML-based science. Precedent for presenting an audit checklist.

**[B20] Saeb, S., Lonini, L., Jayaraman, A., Mohr, D. C., & Kording, K. P. (2017). The need to approximate the use-case in clinical machine learning. GigaScience, 6(5), gix019.** [doi:10.1093/gigascience/gix019](https://doi.org/10.1093/gigascience/gix019). PMID 28327985.
- Safe to attribute (wearable sensors, not EEG; 2017): record-wise CV "often massively overestimates" accuracy, and almost half of the reviewed studies used it. Origin of the record-wise/subject-wise vocabulary.

**[B21] Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., & Lee, W. H. (2024). Are EEG-to-Text Models Working? arXiv:2405.06459.** v1 10 May 2024; v4 26 October 2024. Preprint; no journal reference listed.
- Safe to attribute (preprint): earlier open-vocabulary EEG-to-text studies used teacher forcing at evaluation and did not test pure-noise inputs; performance on noise can be close to performance on real EEG. A known-answer (null-input) test in the "imagined sentences" direction.

### 1.3 Reviews and benchmarking

**[B22] Roy, Y., Banville, H., Albuquerque, I., Gramfort, A., Falk, T. H., & Faubert, J. (2019). Deep learning-based electroencephalography analysis: a systematic review. Journal of Neural Engineering, 16(5), 051001.** [doi:10.1088/1741-2552/ab260c](https://doi.org/10.1088/1741-2552/ab260c). PMID 31151119.
- Safe to attribute: a review of 154 DL-EEG papers (January 2010 to July 2018) which found that "a majority of papers would be hard or impossible to reproduce given the unavailability of their data and code". The abstract's numeric median accuracy gain over traditional baselines is rendered as a formula placeholder in PubMed; read the paper before quoting a number.

**[B23] Lotte, F., Bougrain, L., Cichocki, A., Clerc, M., Congedo, M., Rakotomamonjy, A., & Yger, F. (2018). A review of classification algorithms for EEG-based brain-computer interfaces: a 10 year update. Journal of Neural Engineering, 15(3), 031005.** [doi:10.1088/1741-2552/aab2f2](https://doi.org/10.1088/1741-2552/aab2f2). PMID 29488902.
- Safe to attribute: as of 2018, "deep learning methods have not yet shown convincing improvement over state-of-the-art BCI methods"; shrinkage LDA and random forests are useful with small training samples. Date-stamp the claim.

**[B24] Jayaram, V., & Barachant, A. (2018). MOABB: trustworthy algorithm benchmarking for BCIs. Journal of Neural Engineering, 15(6), 066011.** [doi:10.1088/1741-2552/aadea0](https://doi.org/10.1088/1741-2552/aadea0). PMID 30177583.
- Safe to attribute: across 12 open datasets and over 250 subjects, many previously validated methods "do not generalize well outside the datasets they were tested on"; validation on a single dataset is not representative.

**[B25] Varoquaux, G. (2018). Cross-validation failure: Small sample sizes lead to large error bars. NeuroImage, 180(Pt A), 68-77.** [doi:10.1016/j.neuroimage.2017.06.061](https://doi.org/10.1016/j.neuroimage.2017.06.061). PMID 28655633.
- Safe to attribute: cross-validation error bars are often underestimated, roughly plus or minus 10% for 100 samples, and the standard error across folds strongly underestimates them.

**[B26] Varoquaux, G., Raamana, P. R., Engemann, D. A., Hoyos-Idrobo, A., Schwartz, Y., & Thirion, B. (2017). Assessing and tuning brain decoders: Cross-validation, caveats, and guidelines. NeuroImage, 145(Pt B), 166-179.** [doi:10.1016/j.neuroimage.2016.10.038](https://doi.org/10.1016/j.neuroimage.2016.10.038). PMID 27989847.
- Safe to attribute: leave-one-out gives unstable and biased estimates; typical confidence intervals of about 10%; nested CV avoids circularity bias.

**[B27] Poldrack, R. A., Baker, C. I., Durnez, J., Gorgolewski, K. J., Matthews, P. M., Munafò, M. R., Nichols, T. E., Poline, J.-B., Vul, E., & Yarkoni, T. (2017). Scanning the horizon: towards transparent and reproducible neuroimaging research. Nature Reviews Neuroscience, 18(2), 115-126.** [doi:10.1038/nrn.2016.167](https://doi.org/10.1038/nrn.2016.167). PMID 28053326.
- Safe to attribute: low statistical power, flexibility in data analysis, software errors and lack of direct replication threaten neuroimaging conclusions (the abstract says "perhaps particularly" functional MRI). Not an EEG paper.

### 1.4 Seizure prediction (precedent for plausible forecasts that did not replicate)

**[B28] Mormann, F., Andrzejak, R. G., Elger, C. E., & Lehnertz, K. (2007). Seizure prediction: the long and winding road. Brain, 130(2), 314-333.** [doi:10.1093/brain/awl241](https://doi.org/10.1093/brain/awl241). PMID 17008335.
- Safe to attribute: optimistic results from the 1990s and around 2000 could not be reproduced by later evaluations, which raised a debate about validity and led the authors to propose methodological guidelines.

**[B29] Kuhlmann, L., Lehnertz, K., Richardson, M. P., Schelter, B., & Zaveri, H. P. (2018). Seizure prediction - ready for a new era. Nature Reviews Neurology, 14(10), 618-630.** [doi:10.1038/s41582-018-0055-2](https://doi.org/10.1038/s41582-018-0055-2). PMID 30131521.
- Safe to attribute: recalls that the 2007 review found insufficient evidence that seizures could be predicted, and argues that later advances (prospective intracranial-EEG prediction in a small cohort, competitions, statistical evaluation) justify renewed effort.

**[B30] Maturana, M. I., Meisel, C., Dell, K., Karoly, P. J., D'Souza, W., Grayden, D. B., Burkitt, A. N., Jiruska, P., Kudlacek, J., Hlinka, J., Cook, M. J., Kuhlmann, L., & Freestone, D. R. (2020). Critical slowing down as a biomarker for seizure susceptibility. Nature Communications, 11, 2172.** [doi:10.1038/s41467-020-15908-3](https://doi.org/10.1038/s41467-020-15908-3). PMID 32358560.
- Safe to attribute: in long-term intracranial EEG from 14 patients with focal epilepsy, critical-slowing-down signatures fluctuated over hours to days and, combined with epileptiform discharges, were associated with seizure risk. Any link to the "instability" of online communities is an analogy of method only.

### 1.5 Speech and language decoding (what the state of the art is)

**[B31] Tang, J., LeBel, A., Jain, S., & Huth, A. G. (2023). Semantic reconstruction of continuous language from non-invasive brain recordings. Nature Neuroscience, 26(5), 858-866.** [doi:10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). PMID 37127759.
- Safe to attribute: an fMRI (not EEG) decoder generating word sequences that recover the meaning of perceived speech, imagined speech and silent videos; "subject cooperation is required both to train and to apply the decoder".

**[B32] Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., Kamdar, F., Glasser, M. F., Hochberg, L. R., Druckmann, S., Shenoy, K. V., & Henderson, J. M. (2023). A high-performance speech neuroprosthesis. Nature, 620(7976), 1031-1036.** [doi:10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). PMID 37612500.
- Safe to attribute: invasive intracortical microelectrode arrays in one participant with ALS; attempted (not imagined) speech; 9.1% word error rate on a 50-word vocabulary and 23.8% on a 125,000-word vocabulary, at 62 words per minute.

**[B33] Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., & King, J.-R. (2023). Decoding speech perception from non-invasive brain recordings. Nature Machine Intelligence, 5(10), 1097-1107.** [doi:10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5).
- Safe to attribute: perceived (heard) speech, not imagined; four public MEG/EEG datasets, 175 volunteers; from 3 seconds of MEG, up to 41% accuracy identifying the segment among more than 1,000 candidates on average. The abstract's headline figure is for MEG; do not attribute it to EEG.

**[B34] Panachakel, J. T., & Ramakrishnan, A. G. (2021). Decoding Covert Speech From EEG-A Comprehensive Review. Frontiers in Neuroscience, 15, 642251.** [doi:10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). PMID 33994922.
- Safe to attribute: reviews a decade of imagined-speech EEG decoding; implementations differ so much that comparison is often difficult, and research on online speech-imagery BCI "is still in its infancy".

**[B35] Lopez-Bernal, D., Balderas, D., Ponce, P., & Molina, A. (2022). A State-of-the-Art Review of EEG-Based Imagined Speech Decoding. Frontiers in Human Neuroscience, 16, 867281.** [doi:10.3389/fnhum.2022.867281](https://doi.org/10.3389/fnhum.2022.867281). PMID 35558735.
- Safe to attribute: reviews studies since 2009; real-life EEG imagined-speech systems remain difficult because of low signal-to-noise ratio.

### 1.6 EMG and ocular artefact contamination

**[B36] Tang, Y., Corballis, P. M., & Hallum, L. E. (2026). Involuntary facial muscle activity during imagined vocalisation contaminates EEG and enables emotion decoding. Journal of Neural Engineering, 23(5), 056052.** [doi:10.1088/1741-2552/aeb073](https://doi.org/10.1088/1741-2552/aeb073). PMID 42833259.
- Safe to attribute: emotion category was decodable from single-trial EEG during imagined vocalisation (36.4%, chance 20%); the high-gamma band and lateral channels drove decoding; concurrent facial sEMG in five participants indicated that involuntary facial muscle activity contributed to those patterns. The decoded target is emotion during imagined vocalisation, not word identity.

**[B37] Sato, M., Hatakeyama, E., Inoue, M., Kabe, Y., Nobe, S., Yoshida, A., Yamamoto, A., Kita, Y., Shimizu, M., Tomeoka, K., Cohen, M. X., & Sasai, S. (2026). Delineating neural contributions to electroencephalogram-based speech decoding. Journal of Neural Engineering, 23(5), 056062.** [doi:10.1088/1741-2552/aeb68d](https://doi.org/10.1088/1741-2552/aeb68d). PMID 42899673.
- Safe to attribute: states that EEG speech decoding "remains controversial especially for overt speech" because of myoelectric artefacts, and reports evidence that, with denoising, electrode contributions are not explained by EMG. Cite for balance: the confound is recognised and tested, with results here favouring a neural contribution.

**[B38] Whitham, E. M., Pope, K. J., Fitzgibbon, S. P., Lewis, T., Clark, C. R., Loveless, S., Broberg, M., Wallace, A., DeLosAngeles, D., Lillie, P., Hardy, A., Fronsko, R., Pulbrook, A., & Willoughby, J. O. (2007). Scalp electrical recording during paralysis: Quantitative evidence that EEG frequencies above 20 Hz are contaminated by EMG. Clinical Neurophysiology, 118(8), 1877-1888.** [doi:10.1016/j.clinph.2007.04.027](https://doi.org/10.1016/j.clinph.2007.04.027). PMID 17574912.
- Safe to attribute: two subjects under neuromuscular blockade; 10- to 200-fold differences in power above 20 Hz; "Most of the scalp EEG recording above 20 Hz is of EMG origin."

**[B39] Yuval-Greenberg, S., Tomer, O., Keren, A. S., Nelken, I., & Deouell, L. Y. (2008). Transient Induced Gamma-Band Response in EEG as a Manifestation of Miniature Saccades. Neuron, 58(3), 429-441.** [doi:10.1016/j.neuron.2008.03.027](https://doi.org/10.1016/j.neuron.2008.03.027). PMID 18466752.
- Safe to attribute: the broadband transient induced gamma response in scalp EEG was time-locked to miniature saccades and reflects a saccadic spike potential rather than neuronal oscillation. Classic case of a plausible signal that was an artefact.

---

## 2. NEURORIGHTS VERIFIED

**[N1] Yuste, R., Goering, S., Agüera y Arcas, B., Bi, G., Carmena, J. M., Carter, A., Fins, J. J., Friesen, P., Gallant, J., Huggins, J. E., Illes, J., Kellmeyer, P., Klein, E., Marblestone, A., Mitchell, C., Parens, E., Pham, M., Rubel, A., Sadato, N., Sullivan, L. S., Teicher, M., Wasserman, D., Wexler, A., Whittaker, M., & Wolpaw, J. (2017). Four ethical priorities for neurotechnologies and AI. Nature, 551(7679), 159-163.** [doi:10.1038/551159a](https://doi.org/10.1038/551159a).

**[N2] Ienca, M., & Andorno, R. (2017). Towards new human rights in the age of neuroscience and neurotechnology. Life Sciences, Society and Policy, 13, 5.** [doi:10.1186/s40504-017-0050-1](https://doi.org/10.1186/s40504-017-0050-1).

**[N3] Chile, Ley Núm. 21.383, "Modifica la Carta Fundamental, para establecer el desarrollo científico y tecnológico al servicio de las personas".** Promulgated 14 October 2021; published in the Diario Oficial No. 43.086-B on 25 October 2021 (CVE 2031873). Adds a final paragraph to Article 19 No. 1 of the Constitution.
- Verbatim: "debiendo resguardar especialmente la actividad cerebral, así como la información proveniente de ella"
- URL: https://www.diariooficial.interior.gob.cl/publicaciones/2021/10/25/43086-B/01/2031873.pdf

**[N4] Chile, Corte Suprema (Tercera Sala), causa Rol 105.065-2023 (Girardi v. Emotiv Inc.).** Verified from the Poder Judicial notice dated 11 August 2023: the Court upheld the recurso de protección, held that the conduct violated Article 19 Nos. 1 and 4 of the Constitution, ordered the Instituto de Salud Pública and the customs authority to evaluate the Insight device, and ordered Emotiv to delete the data.
- URL: https://www.pjud.cl/prensa-y-comunicaciones/noticias-del-poder-judicial/96951
- The judgment date itself (9 August 2023) is in UNVERIFIED.

**[N5] Colorado HB24-1058, "Protect Privacy of Biological Data".** Signed by the Governor 17 April 2024; effective 7 August 2024; Session Laws 2024, Chapter 68. Adds biological data, including neural data, to "sensitive data" under the Colorado Privacy Act.
- URL: https://leg.colorado.gov/bills/hb24-1058

**[N6] California SB 1223 (Becker), "Consumer privacy: sensitive personal information: neural data".** "An act to amend Section 1798.140 of the Civil Code, relating to privacy." Approved by the Governor and chaptered on 28 September 2024: Chapter 887, Statutes of 2024.
- Verbatim: "information that is generated by measuring the activity of a consumer's central or peripheral nervous system, and that is not inferred from nonneural information"
- URL: https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202320240SB1223
- Limit that matters for the paper: the definition excludes data "inferred from nonneural information". Inferences about a community's state drawn from comment text are not "neural data" under this statute.

**[N7] UNESCO, Recommendation on the Ethics of Neurotechnology.** Adopted by the General Conference at its 43rd session, Samarkand, 11 November 2025.
- Verbatim: "Adopts the present Recommendation on the Ethics of Neurotechnology on this eleventh day of November 2025"
- URL: https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology
- Status: a UNESCO recommendation is a non-binding standard-setting instrument.

**[N8] OECD, Recommendation of the Council on Responsible Innovation in Neurotechnology, OECD/LEGAL/0457.** Adopted by the OECD Council on 11 December 2019.
- URL: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0457

---

## 3. LEGAL INSTRUMENTS (article-level quotes and URLs)

### 3.1 Regulation (EU) 2022/2065 (Digital Services Act)

Regulation (EU) 2022/2065 of the European Parliament and of the Council of 19 October 2022 on a Single Market For Digital Services and amending Directive 2000/31/EC (Digital Services Act). OJ L 277, 27.10.2022, p. 1.
- ELI: http://data.europa.eu/eli/reg/2022/2065/oj (text retrieved from http://publications.europa.eu/resource/celex/32022R2065)
- Application: Art. 93(2), "This Regulation shall apply from 17 February 2024." Some provisions applied from 16 November 2022.
- Scope warning: Articles 34, 35, 37, 40 and 42 bind only designated very large online platforms and very large online search engines (Art. 33(1): 45 million average monthly active recipients in the Union). Art. 15 binds providers of intermediary services generally, except micro and small enterprises that are not VLOPs (Art. 15(2)).

| Provision | Heading | Verbatim excerpt |
|---|---|---|
| Art. 15(1)(e) | Transparency reporting obligations for providers of intermediary services | "indicators of the accuracy and the possible rate of error of the automated means used in fulfilling those purposes, and any safeguards applied" |
| Art. 24 | Transparency reporting obligations for providers of online platforms | Adds dispute-settlement and suspension figures. It does not contain the accuracy wording. |
| Art. 34(1) | Risk assessment | "shall diligently identify, analyse and assess any systemic risks in the Union stemming from the design or functioning of their service" |
| Art. 34(2)(b) | Risk assessment (factors to take into account) | "their content moderation systems" |
| Art. 35(1)(d) | Mitigation of risks | "testing and adapting their algorithmic systems, including their recommender systems" |
| Art. 37(1) | Independent audit | "shall be subject, at their own expense and at least once a year, to independent audits to assess compliance" |
| Art. 40(3) | Data access and scrutiny | "explain the design, the logic, the functioning and the testing of their algorithmic systems, including their recommender systems" |
| Art. 40(4) | Data access and scrutiny (vetted researchers) | "for the sole purpose of conducting research that contributes to the detection, identification and understanding of systemic risks in the Union" |
| Art. 42(2)(c) | Transparency reporting obligations (VLOPs) | "the indicators of accuracy and related information referred to in Article 15(1), point (e), broken down by each official language of the Member States" |

The exact provision that requires "indicators of the accuracy and the possible rate of error" is **Article 15(1)(e)**. Article 42(2)(c) adds the per-language breakdown for very large online platforms.

**Commission Implementing Regulation (EU) 2024/2835 of 4 November 2024** laying down templates concerning the transparency reporting obligations of providers of intermediary services and of providers of online platforms under Regulation (EU) 2022/2065. OJ L, 2024/2835, 5.11.2024.
- ELI: http://data.europa.eu/eli/reg_impl/2024/2835/oj (text: http://publications.europa.eu/resource/celex/32024R2835)
- Art. 2(4): reports "shall be based on the templates set out in Annex I to this Regulation as of 1 July 2025."
- Annex I, item 1.6: "Use of automated means for content moderation and indicators of accuracy", with fields for Accuracy, Precision and Recall.
- Annex II instruction: "namely the accuracy, precision and recall for automatically removed content".

**Commission Delegated Regulation (EU) 2024/436 of 20 October 2023** supplementing Regulation (EU) 2022/2065 of the European Parliament and of the Council, by laying down rules on the performance of audits for very large online platforms and very large online search engines. OJ L, 2024/436, 2.2.2024.
- ELI: http://data.europa.eu/eli/reg_del/2024/436/oj (text: http://publications.europa.eu/resource/celex/32024R0436)
- Art. 18: enters into force on the twentieth day following publication (22 February 2024 by computation).
- Art. 3(1), Scope of the audit and reasonable level of assurance: "assess the audited provider's compliance with all audited obligations and commitments with a reasonable level of assurance"
- Art. 10(2)(b), Appropriate audit methodologies: "all tests and substantive analytical procedures and audit evidence that the auditing organisation intends to use to assess compliance"
- Headings verified: Art. 11 "Quality of audit evidence"; Art. 12 "Sampling methods"; Art. 13 "Specific methodologies for auditing compliance with Article 34 of Regulation (EU) 2022/2065 on risk assessment".

**Commission Delegated Regulation (EU) 2025/2050 of 1 July 2025** supplementing Regulation (EU) 2022/2065 of the European Parliament and of the Council by laying down the technical conditions and procedures under which providers of very large online platforms and of very large online search engines are to share data with vetted researchers. Adopted 1 July 2025; OJ L, 2025/2050, 9.10.2025.
- ELI: http://data.europa.eu/eli/reg_del/2025/2050/oj (text: http://publications.europa.eu/resource/celex/32025R2050)
- Art. 16: "shall enter into force on the twentieth day following that of its publication" (29 October 2025 by computation).

### 3.2 Regulation (EU) 2024/1689 (Artificial Intelligence Act), as amended

Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence.
- ELI: http://data.europa.eu/eli/reg/2024/1689/oj (text: http://publications.europa.eu/resource/celex/32024R1689; consolidated version of 27.07.2026: http://publications.europa.eu/resource/celex/02024R1689-20260727)

**Amendment ("Digital Omnibus on AI"): Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026** amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI). OJ L, 2026/1744, 24.7.2026.
- ELI: http://data.europa.eu/eli/reg/2026/1744/oj (text: http://publications.europa.eu/resource/celex/32026R1744)
- Art. 4: in force on the third day following publication (27 July 2026).

Current application timeline (Art. 113 as amended, checked in the consolidated text of 27.07.2026):
- General date: "It shall apply from 2 August 2026."
- Chapters I and II (including Art. 4 AI literacy and Art. 5 prohibited practices): 2 February 2025; the Art. 5 points added in 2026 apply from 2 December 2026.
- Chapter III Section 4, Chapter V, Chapter VII, Chapter XII and Art. 78: 2 August 2025.
- **High-risk requirements (Chapter III, Sections 1, 2 and 3, which contain Arts. 9 to 15 and 17):** "2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III" and "2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I". The original dates were 2 August 2026 and 2 August 2027.
- Art. 50 follows the general date, 2 August 2026. New Art. 111(4) gives providers of generative systems placed on the market before 2 August 2026 until 2 December 2026 to comply with Art. 50(2).
- Art. 72 is outside Chapter III, so it follows the general date, but what it monitors (high-risk systems' compliance with Chapter III Section 2) only applies from the dates above.

| Provision | Heading | Verbatim excerpt | Changed by 2026/1744? |
|---|---|---|---|
| Art. 9(1) | Risk management system | "A risk management system shall be established, implemented, documented and maintained in relation to high-risk AI systems." | No |
| Art. 9(8) | Risk management system | "Testing shall be carried out against prior defined metrics and probabilistic thresholds that are appropriate to the intended purpose of the high-risk AI system." | No |
| Art. 10(2)(d) | Data and data governance | "the formulation of assumptions, in particular with respect to the information that the data are supposed to measure and represent" | No |
| Art. 10(3) | Data and data governance | "Training, validation and testing data sets shall be relevant, sufficiently representative, and to the best extent possible, free of errors and complete" | Art. 10(1) and (6) reworded; Art. 10(5) deleted and moved to new Art. 4a |
| Art. 12(1) | Record-keeping | "High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system." | No |
| Art. 13(3)(b)(ii) | Transparency and provision of information to deployers | "any known and foreseeable circumstances that may have an impact on that expected level of accuracy, robustness and cybersecurity" | No |
| Art. 14(1) | Human oversight | "can be effectively overseen by natural persons during the period in which they are in use" | No |
| Art. 15(1) | Accuracy, robustness and cybersecurity | "achieve an appropriate level of accuracy, robustness, and cybersecurity, and that they perform consistently in those respects throughout their lifecycle" | No |
| Art. 15(3) | Accuracy, robustness and cybersecurity | "The levels of accuracy and the relevant accuracy metrics of high-risk AI systems shall be declared in the accompanying instructions of use." | No |
| Art. 17(1)(d) | Quality management system | "examination, test and validation procedures to be carried out before, during and after the development of the high-risk AI system" | Art. 17(2) replaced (proportionality for SMEs and small mid-caps) |
| Art. 50(1) | Transparency obligations for providers and deployers of certain AI systems | "the natural persons concerned are informed that they are interacting with an AI system" | Art. 50(7) replaced |
| Art. 72(1) | Post-market monitoring by providers and post-market monitoring plan for high-risk AI systems | "Providers shall establish and document a post-market monitoring system in a manner that is proportionate to the nature of the AI technologies" | Art. 72(3) replaced: Commission guidance, including a template, "by 2 September 2027" (previously an implementing act by 2 February 2026) |
| Annex IV, point 2(g) | Technical documentation referred to in Article 11(1) | "metrics used to measure accuracy, robustness and compliance with other relevant requirements" | Not among the amendments |

**Would a community-moderation or ranking tool, or an intrusion detector, be high-risk? Conservative reading.**
- Art. 6(2): "AI systems referred to in Annex III shall be considered to be high-risk." Annex III lists eight areas: biometrics; critical infrastructure; education and vocational training; employment, workers' management and access to self-employment; essential private and public services; law enforcement; migration, asylum and border control management; administration of justice and democratic processes. **None of them names content moderation, community-health scoring, content ranking or claim verification.** On the face of Annex III, a platform's own moderation-support tool is not high-risk. It could become so only through a listed use, for example use by or on behalf of law-enforcement authorities (point 6).
- Emotion recognition (Annex III point 1(c)) does not reach text-based inference about a community: Art. 3(39) defines it as "identifying or inferring emotions or intentions of natural persons on the basis of their biometric data".
- Intrusion detection: Annex III point 2 covers "AI systems intended to be used as safety components in the management and operation of critical digital infrastructure". Recital 55: "Components intended to be used solely for cybersecurity purposes should not qualify as safety components." On the recital's reading, a network intrusion detector used solely for cybersecurity is not an Annex III safety component. Recitals guide interpretation and are not operative text.
- Art. 6(3) derogation: an Annex III system "shall not be considered to be high-risk where it does not pose a significant risk of harm to the health, safety or fundamental rights", but it is always high-risk where it "performs profiling of natural persons".
- Bottom line: Arts. 9 to 15, 17 and 72 are **not** obligations that apply to the paper's three pipelines. Cite them only as the legislator's template for what evidence of validity looks like for high-risk systems, and give the application date of 2 December 2027.

### 3.3 NIST

**NIST AI 100-1, Artificial Intelligence Risk Management Framework (AI RMF 1.0), January 2023.** [doi:10.6028/NIST.AI.100-1](https://doi.org/10.6028/NIST.AI.100-1). PDF: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf. The framework describes itself as "voluntary, rights-preserving, non-sector-specific, and use-case agnostic".
- Section 3.1 "Valid and Reliable": "Accuracy measurements should always be paired with clearly defined and realistic test sets – that are representative of conditions of expected use". The same paragraph says accuracy measures should "demonstrate external validity (generalizable beyond the training conditions)".
- TEVV is spelled out as "test, evaluation, verification, and validation (TEVV)".
- MAP 2.2: "Information about the AI system's knowledge limits and how system output may be utilized and overseen by humans is documented."
- MAP 2.3: "Scientific integrity and TEVV considerations are identified and documented, including those related to experimental design, data collection and selection" (the sentence continues to "system trustworthiness, and construct validation").
- MEASURE 1.1 (second sentence): "The risks or trustworthiness characteristics that will not – or cannot – be measured are properly documented."
- MEASURE 2.1: "Test sets, metrics, and details about the tools used during TEVV are documented."
- MEASURE 2.3: "AI system performance or assurance criteria are measured qualitatively or quantitatively and demonstrated for conditions similar to deployment setting(s)."
- MEASURE 2.4: "The functionality and behavior of the AI system and its components – as identified in the MAP function – are monitored when in production."
- MEASURE 2.5: "The AI system to be deployed is demonstrated to be valid and reliable." Second sentence: "Limitations of the generalizability beyond the conditions under which the technology was developed are documented."
- MEASURE 2.13: "Effectiveness of the employed TEVV metrics and processes in the MEASURE function are evaluated and documented."
- MEASURE 3.1: tracking of "existing, unanticipated, and emergent AI risks based on factors such as intended and actual performance in deployed contexts".
- MANAGE 4.1: "Post-deployment AI system monitoring plans are implemented" (continues with user input, appeal and override, decommissioning, incident response, recovery, change management).
- No MEASURE subcategory uses the word "baseline" for model comparison. The only "baseline" in the framework text is the "Human baseline" paragraph. Map "comparison against a trivial baseline" to MEASURE 2.1, 2.3 and 2.5 as your interpretation, not as NIST's wording.

**NIST AI 600-1, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, July 2024.** [doi:10.6028/NIST.AI.600-1](https://doi.org/10.6028/NIST.AI.600-1). Relevant only if the claim-verification pipeline uses a generative model.
- MS-2.5-001: "Avoid extrapolating GAI system performance or capabilities from narrow, non-systematic, and anecdotal assessments."
- MS-2.5-003: "Review and verify sources and citations in GAI system outputs during pre-deployment risk measurement and ongoing monitoring activities."

### 3.4 ISO/IEC (titles and years; ISO pages checked 7 December 2026)

- **ISO/IEC 42001:2023**, Information technology - Artificial intelligence - Management system. Edition 1, published 2023-12-18 (IEC webstore).
- **ISO/IEC 23894:2023**, Information technology - Artificial intelligence - Guidance on risk management. Edition 1, published 2023-02.
- **ISO/IEC TS 4213:2022**, Information technology - Artificial intelligence - Assessment of machine learning classification performance. Edition 1, published 2022-10. ISO's page marks it as to be revised and expected to be replaced by ISO/IEC DIS 4213.
- **ISO/IEC 25059:2023**, Software engineering - Systems and software Quality Requirements and Evaluation (SQuaRE) - Quality model for AI systems. Edition 1, published 2023-06. ISO's page shows a revision (ISO/IEC FDIS 25059) under development.

### 3.5 United Kingdom: Online Safety Act 2023 (2023 c. 50; Royal Assent 26 October 2023)

URL base: https://www.legislation.gov.uk/ukpga/2023/50 (append `/section/9`, `/schedule/4`, and so on). The site states the text is up to date with changes in force on or before 26 November 2026.
- **s. 9 "Illegal content risk assessment duties"** (user-to-user services). s. 9(2): "A duty to carry out a suitable and sufficient illegal content risk assessment at a time set out in, or as provided by, Schedule 3." In force 10 January 2024 (S.I. 2023/1420).
- **s. 11 "Children's risk assessment duties"** and **s. 26 "Illegal content risk assessment duties"** (search services): headings and subsection (2) verified.
- **s. 23 "Record-keeping and review duties"**. s. 23(2): "A duty to make and keep a written record, in an easily understandable form, of all aspects of every risk assessment under section 9 or 11".
- **s. 231 "Proactive technology"**. s. 231(10): proactive technology includes technology "which utilises artificial intelligence or machine learning".
- **Schedule 4, paragraph 13(6)** (Content of codes of practice: proactive technology): "OFCOM must have regard to the degree of accuracy, effectiveness and lack of bias achieved by the technology in question". This duty is addressed to OFCOM when drafting codes of practice, not directly to providers.
- **s. 125(12)** (technology notices under s. 121): technology is "accredited" if accredited "as meeting minimum standards of accuracy in the detection of terrorism content or CSEA content".

### 3.6 Pakistan (gazette-verified statements only)

- **Prevention of Electronic Crimes Act, 2016 (Act No. XL of 2016).** Short title and act number verified from the amending Act's recital: "Prevention of Electronic Crimes Act, 2016 (XL of 2016)".
- **Prevention of Electronic Crimes (Amendment) Act, 2025 (Act No. II of 2025).** Gazette of Pakistan, Extraordinary, Part I, 29 January 2025; assent of the President 29 January 2025; s. 1(2): "It shall come into force at once."
  - URL: https://na.gov.pk/uploads/documents/679b243193585_457.pdf
  - New s. 2A: the Federal Government shall "establish an Authority to be known as the Social Media Protection and Regulatory Authority".
  - New s. 2T: Social Media Complaint Council. New s. 2V: Social Media Protection Tribunals.
  - s. 29 (as amended): "an investigation agency to be called the National Cyber Crime Investigation Agency (NCCIA)".
  - New s. 26A: "Punishment for false and fake information".
- **National Artificial Intelligence Policy 2025.** Radio Pakistan (state broadcaster), 30 July 2025: "The Federal Cabinet has approved Hajj Policy 2026 and Artificial Intelligence Policy 2025." A policy document, not legislation.
  - URL: https://www.radio.gov.pk/30-07-2025/federal-cabinet-approves-hajj-policy-2026-artificial-intelligence-policy-2025
- Personal Data Protection Bill: see UNVERIFIED.

### 3.7 International soft law and treaty

- **OECD, Recommendation of the Council on Artificial Intelligence, OECD/LEGAL/0449.** Adopted 22 May 2019; revised 8 November 2023 (definition of "AI System") and 3 May 2024. URL: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449
- **UNESCO, Recommendation on the Ethics of Artificial Intelligence.** Adopted 23 November 2021 by the General Conference at its 41st session (Paris). URL: https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence
- **Council of Europe Framework Convention on Artificial Intelligence and Human Rights, Democracy and the Rule of Law (CETS No. 225).** Opened for signature in Vilnius on 5 September 2024. Entry into force requires 5 ratifications including at least 3 member States of the Council of Europe. Treaty Office chart, status as of 7 December 2026: no entry-into-force date recorded. Ratifications seen: Bosnia and Herzegovina, 28 October 2026 (Treaty Office); European Union, 15 May 2026 (Netherlands government treaty database). **Not in force as of 7 December 2026.** URL: https://www.coe.int/en/web/conventions/full-list?module=signatures-by-treaty&treatynum=225

### 3.8 IAPP AIGP Body of Knowledge

**AIGP Body of Knowledge, Version 2.1.** Approved 9 September 2025; effective 2 February 2026; supersedes 2.0.1. URL: https://iapp.org/certify/aigp/ (the BoK PDF is linked from that page).
- Domain I - Understanding the foundations of AI governance
- Domain II - Understanding how laws, standards and frameworks apply to AI
- Domain III - Understanding how to govern AI development
- Domain IV - Understanding how to govern AI deployment and use

Performance-indicator wording the paper can borrow:
- Domain III: "Plan and perform training and testing of the AI model and system (e.g., unit, integration, validation, performance, security, bias and interpretability)."
- Domains III and IV: "Conduct periodic activities to assess the AI system's performance, reliability and safety (e.g., audits, red teaming, threat modeling and security testing)."
- Domain III lists "insufficient testing, and model or data drift" among reasons incidents arise.
- Domain IV: "Document incidents, issues, risks and post-market monitoring plans."

---

## 4. GOVERNANCE SCHOLARSHIP VERIFIED

Bibliographic data verified for every entry. Abstracts were not all read in this session, so attribute only at the level of the title unless you have read the text.

**[G1] Mökander, J., & Floridi, L. (2021). Ethics-Based Auditing to Develop Trustworthy AI. Minds and Machines, 31(2), 323-327.** [doi:10.1007/s11023-021-09557-8](https://doi.org/10.1007/s11023-021-09557-8).

**[G2] Mökander, J., Schuett, J., Kirk, H. R., & Floridi, L. (2024). Auditing large language models: a three-layered approach. AI and Ethics, 4(4), 1085-1115.** [doi:10.1007/s43681-023-00289-2](https://doi.org/10.1007/s43681-023-00289-2). Published online 30 May 2023; issue dated November 2024.

**[G3] Raji, I. D., Xu, P., Honigsberg, C., & Ho, D. (2022). Outsider Oversight: Designing a Third Party Audit Ecosystem for AI Governance. Proceedings of the 2022 AAAI/ACM Conference on AI, Ethics, and Society, 557-571.** [doi:10.1145/3514094.3534181](https://doi.org/10.1145/3514094.3534181).

**[G4] Birhane, A., Steed, R., Ojewale, V., Vecchione, B., & Raji, I. D. (2024). AI auditing: The Broken Bus on the Road to AI Accountability. 2024 IEEE Conference on Secure and Trustworthy Machine Learning (SaTML), 612-643.** [doi:10.1109/SaTML59370.2024.00037](https://doi.org/10.1109/SaTML59370.2024.00037).

**[G5] Selbst, A. D., boyd, d., Friedler, S. A., Venkatasubramanian, S., & Vertesi, J. (2019). Fairness and Abstraction in Sociotechnical Systems. Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT* '19), 59-68.** [doi:10.1145/3287560.3287598](https://doi.org/10.1145/3287560.3287598).

**[G6] Wachter, S., Mittelstadt, B., & Russell, C. (2021). Why fairness cannot be automated: Bridging the gap between EU non-discrimination law and AI. Computer Law & Security Review, 41, 105567.** [doi:10.1016/j.clsr.2021.105567](https://doi.org/10.1016/j.clsr.2021.105567).

**[G7] Kaminski, M. E. (2023). Regulating the Risks of AI. Boston University Law Review, 103, 1347-1411.** Verified from the journal's own PDF (running head "[Vol. 103:1347"; last page 1411): https://www.bu.edu/bulawreview/files/2023/11/KAMINSKI.pdf. SSRN version: doi:10.2139/ssrn.4195066.

**[G8] Terzis, P., Veale, M., & Gaumann, N. (2024). Law and the Emerging Political Economy of Algorithmic Audits. The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), 1255-1267.** [doi:10.1145/3630106.3658970](https://doi.org/10.1145/3630106.3658970).

**[G9] Hartmann, D., de Pereira, J. R. L., Streitbörger, C., & Berendt, B. (2025). Addressing the regulatory gap: moving towards an EU AI audit ecosystem beyond the AI Act by including civil society. AI and Ethics, 5(4), 3617-3638.** [doi:10.1007/s43681-024-00595-3](https://doi.org/10.1007/s43681-024-00595-3). Published online 28 November 2024.

**[G10] Keller, D. (2022). The DSA's Industrial Model for Content Moderation. Verfassungsblog, 24 February 2022.** [doi:10.17176/20220224-121133-0](https://doi.org/10.17176/20220224-121133-0). A blog essay with a DOI, not a peer-reviewed article.

**[G11] Kaushal, R., Van De Kerkhof, J., Goanta, C., Spanakis, G., & Iamnitchi, A. (2024). Automated Transparency: A Legal and Empirical Analysis of the Digital Services Act Transparency Database. The 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), 1121-1132.** [doi:10.1145/3630106.3658960](https://doi.org/10.1145/3630106.3658960).

**[G12] Trujillo, A., Fagni, T., & Cresci, S. (2025). The DSA Transparency Database: Auditing Self-reported Moderation Actions by Social Media. Proceedings of the ACM on Human-Computer Interaction, 9(2), 1-28.** [doi:10.1145/3711085](https://doi.org/10.1145/3711085).

**[G13] Drolsbach, C. P., & Pröllochs, N. (2024). Content Moderation on Social Media in the EU: Insights From the DSA Transparency Database. Companion Proceedings of the ACM Web Conference 2024, 939-942.** [doi:10.1145/3589335.3651482](https://doi.org/10.1145/3589335.3651482).

**[G14] Urman, A., & Makhortykh, M. (2023). How transparent are transparency reports? Comparative analysis of transparency reporting across online platforms. Telecommunications Policy, 47(3), 102477.** [doi:10.1016/j.telpol.2022.102477](https://doi.org/10.1016/j.telpol.2022.102477).

**[G15] Gorwa, R., Binns, R., & Katzenbach, C. (2020). Algorithmic content moderation: Technical and political challenges in the automation of platform governance. Big Data & Society, 7(1).** [doi:10.1177/2053951719897945](https://doi.org/10.1177/2053951719897945).

**[G16] Sekwenz, M.-T., Gsenger, R., Dahlgren, S., & Wagner, B. (2025). Doing Audits Right? The Role of Sampling and Legal Content Analysis in Systemic Risk Assessments and Independent Audits in the Digital Services Act. SSRN preprint.** [doi:10.2139/ssrn.5235646](https://doi.org/10.2139/ssrn.5235646). Preprint; the only verified item specifically on DSA Article 37 audit methodology. No peer-reviewed venue confirmed.

---

## 5. UNVERIFIED (do not cite as fact without checking)

1. **Girardi v. Emotiv judgment date.** Rol 105.065-2023 and the holding are verified from the Poder Judicial notice dated 11 August 2023. The judgment date "9 August 2023" appears only in secondary sources.
2. **Pakistan, Personal Data Protection Bill.** No primary source was reached (moitt.gov.pk returned a TLS certificate error). Secondary sources from 2026 (a Chambers practice guide and press) say no comprehensive personal data protection Act has been enacted and the bill remains a draft; they disagree on its parliamentary stage. Safest wording: "Pakistan had not enacted a comprehensive personal data protection statute as of late 2026", flagged as not checked against the National Assembly record.
3. **Pakistan, National AI Policy 2025 approval date.** Radio Pakistan reports cabinet approval on 30 July 2025; a search snippet of the Ministry's own listing gives 31 July 2025. Write "approved by the Federal Cabinet in July 2025".
4. **PECA 2016 assent date (18 August 2016).** Seen only in the National Commission for Human Rights report's reproduction of the 2016 gazette, not in the gazette itself.
5. **UNESCO neurotechnology Recommendation "entry into force on 12 November 2025".** Reported by secondary sources only. UNESCO's page gives adoption on 11 November 2025 and no entry-into-force date. Some press dated the adoption 5 or 12 November; use 11 November.
6. **Council of Europe Convention: Committee of Ministers adoption date** (commonly given as 17 May 2024) was not checked on a primary page.
7. **Colorado HB24-1058 statutory definitions** of "biological data" and "neural data": the bill status page is verified but the bill text was not read. Do not quote the definitions.
8. **Papers specifically on DSA Article 37 audits.** (a) A University of Amsterdam study titled "What Are DSA Audits Good For? Lessons From the First Cycle of Article 37 Reports": only a poster was found, no venue. (b) An article by Zornetta in Rutgers Law Record vol. 53 (2026): the link returned 404 and the title was not confirmed. (c) Holznagel, "Shortcomings of the first DSA Audits - and how to do better", DSA Observatory, 11 June 2025: grey literature, seen only in search results. (d) Messmer and Degeling's Stiftung Neue Verantwortung report on auditing recommender systems: not found in Crossref.
9. **No verified peer-reviewed paper was found that is specifically about the accuracy and error-rate indicators of DSA Art. 15(1)(e).** The nearest verified items are G11, G12 and G14 (transparency database and transparency reports).
10. **DSA corrigendum of 16 March 2026** (listed on EUR-Lex according to search results): content not inspected. The DSA article texts quoted above are from the original OJ publication. No act amending the DSA was found; a Commission proposal COM(2026) 681 was seen in search results only.
11. **The general EU "Digital Omnibus"** (the data, privacy and cookies package) was not checked. Only the AI omnibus, Regulation (EU) 2026/1744, was verified.
12. **Commission guidelines under AI Act Art. 6(5)** on high-risk classification: not checked.
13. **Abstract-level content of B4, B4b, B5 and B7** (TPAMI comments and rebuttal, CVPR 2021) and of most G entries was not read. Only titles and bibliographic data are verified.
14. **EEG-specific accuracy in Défossez et al. (B33)** and the numeric median accuracy gain in Roy et al. (B22) are not available in the deposited abstracts. Do not quote numbers.
15. **A paper showing EMG contamination inflating imagined-speech word or phoneme decoding specifically** was not found. B36 shows it for emotion decoding during imagined vocalisation; B38 and B39 show artefact contamination of high-frequency scalp EEG generally; B37 argues the neural contribution survives denoising.
16. **Whether any 2025 to 2026 act amended DSA Arts. 15, 34, 35, 37, 40 or 42.** None was found, but EUR-Lex's own "amended by" list could not be opened (bot challenge), so this is absence of evidence from search.
17. **Considered and left out of the bibliography** (bibliographic data verified, abstracts not read): Cooney, Folli and Coyle (2018), iScience 8, 103-125, doi:10.1016/j.isci.2018.09.016; Chyzhyk, Varoquaux, Milham and Thirion (2022), GigaScience 11, giac014, doi:10.1093/gigascience/giac014; Griffin (2023), European Law Open 2(1), 30-56, doi:10.1017/elo.2023.7.
