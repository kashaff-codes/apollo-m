# Literature verification and gap search: security / misinformation / phishing strand

Checked on 2026-12-07. Every bibliographic field below was read from a primary record on that date, not recalled:
Crossref DOI records (publisher-deposited), USENIX presentation pages (their own BibTeX), ACL Anthology `.bib` files,
proceedings.neurips.cc, proceedings.mlr.press, Springer landing pages, the RFC Editor index, the arXiv API and the
IJCAI proceedings page. DBLP, IEEE Xplore HTML, ACM DL HTML, MIT Press and ScienceDirect refused automated access,
so for IEEE/ACM/Elsevier items the DOI record at Crossref is the source of record. "Summary" lines are restricted to
what the abstract (or the page itself) states; where an abstract was not read, this is said.

BibTeX for everything in VERIFIED and GAP-SEARCH HITS is in `lit_security.bib` (same keys as shown here).

---

## 0. Corrections and things to know before citing

| Item | What the candidate list had | What the primary record says |
|---|---|---|
| Flood et al. | "check exact title/venue" | Title and venue are right (EuroS&P 2024, pp. 658-675). Authors are **Flood, Engelen, Aspinall, Desmet** (Lieven Desmet; Joosen is not an author). |
| Lanvin et al. | CRiSIS 2022 | Presented at CRiSIS 2022, but the volume (LNCS 13857) was **published in 2023**; cite year 2023, pp. 18-33. |
| Robertson and Zaragoza | "2009" | Correct record is **Found. Trends Inf. Retr., vol. 3, no. 4, pp. 333-389, 2009**, read from the article's own first-page header. The current Crossref record and the new Emerald landing page both show "vol. 4, no. 1-2, pp. 1-174", which is a migration error. Do not auto-import this one from the DOI. |
| RFC 7489 (DMARC) | cite as DMARC | Still citable (Informational, March 2015), but the RFC Editor index now marks it **obsoleted by RFC 9989, RFC 9990 and RFC 9991 (May 2026, Proposed Standard)**. Cite RFC 7489 for what the tool implements and RFC 9989 as the current specification. |
| Quiñonero-Candela et al. | authors, 2009 | It is an **edited** volume (four editors). MIT Press's DOI record gives a release date of 12 Dec 2008; the Library of Congress call number carries imprint year 2009. 2009 is the conventional year; the MIT Press page itself could not be opened. |
| Silva et al. 2021 | "Multimodal" | Published title has "Multi-modal". |
| Ahmed, Traore, Saad 2018 | "2018" | *Security and Privacy* vol. 1 no. 1, article e9; online 29 Dec 2017, issue dated Jan. 2018. |
| Apruzzese et al., "The Role of ML in Cybersecurity" | "2023" | *Digital Threats: Research and Practice* 4(1), pp. 1-38, March 2023; seven authors. Crossref garbles the fifth author as "Brdalo Rapa"; the authors' arXiv record gives "Luis Burdalo Rapa". |
| Cormack, Clarke, Büttcher | | ACM record spells the third author "Stefan Buettcher"; the paper is two pages (758-759). |
| Li et al. | | USENIX prints the title as "Reading the Tea leaves" (lower-case l). |
| "Hoy et al." | uncertain | Real: Hoy and Koulouri, IEEE BigData 2022, plus a 2025 journal follow-up. |
| "Zhou et al." | uncertain | Real: Zhou, Elfardy, Christodoulopoulos, Butler, Bansal, EACL 2021. |
| Feodo Tracker | live feed | The feed's own FAQ states its datasets are **currently empty** following law-enforcement takedowns (Emotet 2021, Operation Endgame 2024). A lookup against it today can only return "not listed". Worth one sentence in the paper. |
| Spamhaus DROP | DROP | Spamhaus states EDROP was merged into DROP on 10 April 2024. |
| CIC-IDS2017 "unseen days" | | D'hooge et al. (2020) note that in CIC-IDS2017/2018 each day carries different attack classes. A cross-day split on this dataset is therefore largely an unseen-attack-class test, not a pure temporal-drift test. Position the 99.7% vs 31% result next to leave-attack-out work (Kus 2022, Zoppi 2023, Zaro 2026) as well as the cross-dataset work. |

---

## 1. VERIFIED (Part A candidates)

Format: IEEE-style citation, DOI/URL, then what can safely be attributed.

### 1.1 Intrusion detection, datasets and evaluation pitfalls

**[sharafaldin2018toward]** I. Sharafaldin, A. Habibi Lashkari, and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in *Proc. 4th Int. Conf. Information Systems Security and Privacy (ICISSP)*, SciTePress, 2018, pp. 108-116. doi: 10.5220/0006639801080116.
Summary: the paper that introduces the CICIDS2017 dataset. Abstract not re-read; attribute only the dataset's introduction to it.

**[engelen2021troubleshooting]** G. Engelen, V. Rimmer, and W. Joosen, "Troubleshooting an intrusion detection dataset: the CICIDS2017 case study," in *2021 IEEE Security and Privacy Workshops (SPW)*, May 2021, pp. 7-12. doi: 10.1109/SPW53761.2021.00009.
Summary: revisits CICIDS2017 and its collection pipeline and reports a series of problems in traffic generation, flow construction and feature extraction that affect the dataset's validity for learning.

**[lanvin2023errors]** M. Lanvin, P.-F. Gimenez, Y. Han, F. Majorczyk, L. Mé, and É. Totel, "Errors in the CICIDS2017 dataset and the significant differences in detection performances it makes," in *Risks and Security of Internet and Systems (CRiSIS 2022)*, S. Kallel, M. Jmaiel, M. Zulkernine, A. Hadj Kacem, F. Cuppens, and N. Cuppens, Eds., LNCS vol. 13857. Cham: Springer, 2023, pp. 18-33. doi: 10.1007/978-3-031-31108-6_2.
Summary: identifies labelling flaws and capture problems in CICIDS2017 (packet misordering, packet duplication, attacks performed but not correctly labelled) and assesses how correcting them changes the evaluation of supervised detectors.

**[liu2022error]** L. Liu, G. Engelen, T. Lynar, D. Essam, and W. Joosen, "Error prevalence in NIDS datasets: A case study on CIC-IDS-2017 and CSE-CIC-IDS-2018," in *2022 IEEE Conf. Communications and Network Security (CNS)*, Oct. 2022, pp. 254-262. doi: 10.1109/CNS56114.2022.9947235.
Summary: reports many previously undocumented errors across the dataset-creation lifecycle of both datasets (attack orchestration, feature generation, documentation, labelling) and shows experimentally that they destabilise published results.

**[sommer2010outside]** R. Sommer and V. Paxson, "Outside the closed world: On using machine learning for network intrusion detection," in *2010 IEEE Symp. Security and Privacy*, 2010, pp. 305-316. doi: 10.1109/SP.2010.25.
Summary: argues that finding attacks is fundamentally different from the tasks where ML succeeds, which is why ML anomaly detection is rarely used operationally, and gives guidelines for future research.

**[arp2022dos]** D. Arp, E. Quiring, F. Pendlebury, A. Warnecke, F. Pierazzi, C. Wressnegger, L. Cavallaro, and K. Rieck, "Dos and don'ts of machine learning in computer security," in *31st USENIX Security Symp. (USENIX Security 22)*, Boston, MA, Aug. 2022, pp. 3971-3988. https://www.usenix.org/conference/usenixsecurity22/presentation/arp
Summary: identifies common pitfalls in the design, implementation and evaluation of learning-based security systems, finds them widespread in a study of 30 top-tier security papers from the preceding ten years, shows empirically how individual pitfalls produce unrealistic performance, and gives recommendations. Journal-style version: [arp2024pitfalls], Section 3.2.

**[pendlebury2019tesseract]** F. Pendlebury, F. Pierazzi, R. Jordaney, J. Kinder, and L. Cavallaro, "TESSERACT: Eliminating experimental bias in malware classification across space and time," in *28th USENIX Security Symp. (USENIX Security 19)*, Santa Clara, CA, Aug. 2019, pp. 729-746. https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury
Summary: argues that published Android-malware F1 scores (up to 0.99) are inflated by "spatial bias" (unrepresentative train/test distributions) and "temporal bias" (impossible time splits); proposes space and time constraints for experiment design and a new robustness metric; evaluated on 129K apps spanning three years.

**[apruzzese2023sok]** G. Apruzzese, P. Laskov, and J. Schneider, "SoK: Pragmatic assessment of machine learning for network intrusion detection," in *2023 IEEE 8th European Symp. Security and Privacy (EuroS&P)*, Jul. 2023, pp. 592-614. doi: 10.1109/EuroSP57164.2023.00042.
Summary: argues that research evaluations do not let practitioners estimate the operational value of ML for NID, introduces "pragmatic assessment" covering deployment factors such as hardware, and re-assesses existing methods under it.

**[apruzzese2023role]** G. Apruzzese, P. Laskov, E. Montes de Oca, W. Mallouli, L. Burdalo Rapa, A. V. Grammatopoulos, and F. Di Franco, "The role of machine learning in cybersecurity," *Digital Threats: Research and Practice*, vol. 4, no. 1, pp. 1-38, Mar. 2023. doi: 10.1145/3545574.
Summary: a broad account of where ML helps in cybersecurity and of the intrinsic problems affecting real deployments; states that deployment is still at an early stage, with a significant discrepancy between research and practice.

**[flood2024bad]** R. Flood, G. Engelen, D. Aspinall, and L. Desmet, "Bad design smells in benchmark NIDS datasets," in *2024 IEEE 9th European Symp. Security and Privacy (EuroS&P)*, Jul. 2024, pp. 658-675. doi: 10.1109/EuroSP60621.2024.00042.
Summary: manual analysis of seven highly cited benchmark datasets finds six suspect design patterns ("data design smells"), with heuristics to measure them and four concrete examples of the experimental bias they cause; links them to poor data diversity, murky labelling and poorly defined generalisation criteria.

**[jacobs2022aiml]** A. S. Jacobs, R. Beltiukov, W. Willinger, R. A. Ferreira, A. Gupta, and L. Z. Granville, "AI/ML for network security: The emperor has no clothes," in *Proc. 2022 ACM SIGSAC Conf. Computer and Communications Security (CCS '22)*, Nov. 2022, pp. 1537-1551. doi: 10.1145/3548606.3560609.
Summary: argues that ML models for network security are prone to underspecification, which shows up as unexpectedly poor behaviour when deployed, and addresses it by synthesising interpretable decision-tree explanations of black-box models.

**[ring2019survey]** M. Ring, S. Wunderlich, D. Scheuring, D. Landes, and A. Hotho, "A survey of network-based intrusion detection data sets," *Computers & Security*, vol. 86, pp. 147-167, Sep. 2019. doi: 10.1016/j.cose.2019.06.005.
Summary: literature survey of packet- and flow-based NIDS datasets assessed against 15 properties, with recommendations for using and creating datasets.

**[tavallaee2009detailed]** M. Tavallaee, E. Bagheri, W. Lu, and A. A. Ghorbani, "A detailed analysis of the KDD CUP 99 data set," in *2009 IEEE Symp. Computational Intelligence for Security and Defense Applications (CISDA)*, Jul. 2009, pp. 1-6. doi: 10.1109/CISDA.2009.5356528.
Summary: statistical analysis finds two issues in KDD CUP 99 that badly distort the evaluation of anomaly detectors; proposes NSL-KDD, a selected subset without those issues.

**[liu2008isolation]** F. T. Liu, K. M. Ting, and Z.-H. Zhou, "Isolation forest," in *2008 Eighth IEEE Int. Conf. Data Mining (ICDM)*, Dec. 2008, pp. 413-422. doi: 10.1109/ICDM.2008.17.
Summary: original Isolation Forest paper. Cite for the method only.

**[breiman2001random]** L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5-32, Oct. 2001. doi: 10.1023/A:1010933404324.
Summary: original Random Forests paper. Cite for the method only.

**[quinonero2009dataset]** J. Quiñonero-Candela, M. Sugiyama, A. Schwaighofer, and N. D. Lawrence, Eds., *Dataset Shift in Machine Learning*. Cambridge, MA: MIT Press, 2009. doi: 10.7551/mitpress/9780262170055.001.0001. ISBN 978-0-262-17005-5.
Summary: edited volume on learning when training and test distributions differ. Year caveat in Section 0.

**[koh2021wilds]** P. W. Koh, S. Sagawa, H. Marklund, S. M. Xie, M. Zhang, A. Balsubramani, W. Hu, M. Yasunaga, R. L. Phillips, I. Gao, T. Lee, E. David, I. Stavness, W. Guo, B. Earnshaw, I. Haque, S. M. Beery, J. Leskovec, A. Kundaje, E. Pierson, S. Levine, C. Finn, and P. Liang, "WILDS: A benchmark of in-the-wild distribution shifts," in *Proc. Int. Conf. Machine Learning (ICML)*, PMLR vol. 139, Jul. 2021, pp. 5637-5664. https://proceedings.mlr.press/v139/koh21a.html
Summary: curated benchmark of real-world distribution shifts. Abstract not re-read; attribute only the benchmark and its motivation.

**[geirhos2020shortcut]** R. Geirhos, J.-H. Jacobsen, C. Michaelis, R. Zemel, W. Brendel, M. Bethge, and F. A. Wichmann, "Shortcut learning in deep neural networks," *Nature Machine Intelligence*, vol. 2, no. 11, pp. 665-673, Nov. 2020. doi: 10.1038/s42256-020-00257-z.
Summary: perspective article on models learning shortcut decision rules. Abstract not re-read; cite for the concept only.

### 1.2 Fact-checking, retrieval, NLI and misinformation

**[thorne2018fever]** J. Thorne, A. Vlachos, C. Christodoulopoulos, and A. Mittal, "FEVER: a large-scale dataset for fact extraction and VERification," in *Proc. 2018 Conf. North American Chapter of the ACL: Human Language Technologies (NAACL-HLT), Vol. 1 (Long Papers)*, New Orleans, LA, Jun. 2018, pp. 809-819. doi: 10.18653/v1/N18-1074.
Summary: introduces the FEVER claim-verification dataset built from Wikipedia, with a "not enough info" class alongside supported and refuted.

**[guo2022survey]** Z. Guo, M. Schlichtkrull, and A. Vlachos, "A survey on automated fact-checking," *Trans. Assoc. Computational Linguistics*, vol. 10, pp. 178-206, 2022. doi: 10.1162/tacl_a_00454.
Summary: survey of automated fact-checking datasets and models. Abstract not re-read; cite as the standard survey.

**[lewis2020retrieval]** P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Advances in Neural Information Processing Systems*, vol. 33, 2020, pp. 9459-9474. https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html
Summary: introduces RAG. Cite for the architecture only.

**[robertson2009probabilistic]** S. Robertson and H. Zaragoza, "The probabilistic relevance framework: BM25 and beyond," *Foundations and Trends in Information Retrieval*, vol. 3, no. 4, pp. 333-389, 2009. doi: 10.1561/1500000019.
Summary: the standard reference for BM25. Volume/pages caveat in Section 0.

**[cormack2009reciprocal]** G. V. Cormack, C. L. A. Clarke, and S. Buettcher, "Reciprocal rank fusion outperforms Condorcet and individual rank learning methods," in *Proc. 32nd Int. ACM SIGIR Conf. Research and Development in Information Retrieval (SIGIR '09)*, Jul. 2009, pp. 758-759. doi: 10.1145/1571941.1572114.
Summary: two-page paper introducing Reciprocal Rank Fusion.

**[karpukhin2020dense]** V. Karpukhin, B. Oguz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W. Yih, "Dense passage retrieval for open-domain question answering," in *Proc. 2020 Conf. Empirical Methods in Natural Language Processing (EMNLP)*, Online, Nov. 2020, pp. 6769-6781. doi: 10.18653/v1/2020.emnlp-main.550.

**[reimers2019sentence]** N. Reimers and I. Gurevych, "Sentence-BERT: Sentence embeddings using Siamese BERT-networks," in *Proc. 2019 Conf. Empirical Methods in Natural Language Processing and 9th Int. Joint Conf. Natural Language Processing (EMNLP-IJCNLP)*, Hong Kong, China, Nov. 2019, pp. 3982-3992. doi: 10.18653/v1/D19-1410.

**[williams2018broad]** A. Williams, N. Nangia, and S. R. Bowman, "A broad-coverage challenge corpus for sentence understanding through inference," in *Proc. NAACL-HLT 2018, Vol. 1 (Long Papers)*, New Orleans, LA, Jun. 2018, pp. 1112-1122. doi: 10.18653/v1/N18-1101. (MultiNLI.)

**[lewis2020bart]** M. Lewis, Y. Liu, N. Goyal, M. Ghazvininejad, A. Mohamed, O. Levy, V. Stoyanov, and L. Zettlemoyer, "BART: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension," in *Proc. 58th Annu. Meeting of the ACL*, Online, Jul. 2020, pp. 7871-7880. doi: 10.18653/v1/2020.acl-main.703.

**[yin2019benchmarking]** W. Yin, J. Hay, and D. Roth, "Benchmarking zero-shot text classification: Datasets, evaluation and entailment approach," in *Proc. EMNLP-IJCNLP 2019*, Hong Kong, China, Nov. 2019, pp. 3914-3923. doi: 10.18653/v1/D19-1404.

Summary for the five method papers above: cite each for the component it introduces (dense retrieval, sentence embeddings, MultiNLI, BART, entailment as zero-shot classification). None is evidence about fact-checking accuracy.

**[vosoughi2018spread]** S. Vosoughi, D. Roy, and S. Aral, "The spread of true and false news online," *Science*, vol. 359, no. 6380, pp. 1146-1151, Mar. 2018. doi: 10.1126/science.aap9559.

**[lazer2018science]** D. M. J. Lazer, M. A. Baum, Y. Benkler, A. J. Berinsky, K. M. Greenhill, F. Menczer, M. J. Metzger, B. Nyhan, G. Pennycook, D. Rothschild, M. Schudson, S. A. Sloman, C. R. Sunstein, E. A. Thorson, D. J. Watts, and J. L. Zittrain, "The science of fake news," *Science*, vol. 359, no. 6380, pp. 1094-1096, Mar. 2018. doi: 10.1126/science.aao2998.

**[shu2017fake]** K. Shu, A. Sliva, S. Wang, J. Tang, and H. Liu, "Fake news detection on social media: A data mining perspective," *ACM SIGKDD Explorations Newsletter*, vol. 19, no. 1, pp. 22-36, Sep. 2017. doi: 10.1145/3137597.3137600.

Summary for the three items above: motivation and background only. Abstracts not re-read.

**[ahmed2017detection]** H. Ahmed, I. Traore, and S. Saad, "Detection of online fake news using n-gram analysis and machine learning techniques," in *Intelligent, Secure, and Dependable Systems in Distributed and Cloud Environments (ISDDC 2017)*, I. Traore, I. Woungang, and A. Awad, Eds., LNCS vol. 10618. Cham: Springer, 2017, pp. 127-138. doi: 10.1007/978-3-319-69155-8_9.
Summary: n-gram features with two feature-extraction techniques and six classifiers; best result is TF-IDF with a linear SVM at 92% accuracy.

**[ahmed2018detecting]** H. Ahmed, I. Traore, and S. Saad, "Detecting opinion spams and fake news using text classification," *Security and Privacy*, vol. 1, no. 1, Art. no. e9, Jan. 2018. doi: 10.1002/spy2.9.
Summary: applies an n-gram text-classification model to both fake reviews and fake news. These two papers are the ones customarily cited for the ISOT Fake News dataset; confirm the required citation wording on the dataset's own page.

**[schlichtkrull2023averitec]** M. Schlichtkrull, Z. Guo, and A. Vlachos, "AVeriTeC: A dataset for real-world claim verification with evidence from the web," in *Advances in Neural Information Processing Systems*, vol. 36 (Datasets and Benchmarks Track), 2023, pp. 65128-65167. doi: 10.52202/075280-2842.
Summary: real-world fact-checked claims annotated with web evidence; the label set includes "not enough evidence" and "conflicting evidence/cherry-picking" alongside supported and refuted. This is the closest published precedent for a four-verdict scheme.

**[augenstein2019multifc]** I. Augenstein, C. Lioma, D. Wang, L. Chaves Lima, C. Hansen, C. Hansen, and J. G. Simonsen, "MultiFC: A real-world multi-domain dataset for evidence-based fact checking of claims," in *Proc. EMNLP-IJCNLP 2019*, Hong Kong, China, Nov. 2019, pp. 4685-4697. doi: 10.18653/v1/D19-1475.
Summary: multi-domain dataset of real claims from fact-checking sites. Abstract not re-read.

**[nakov2021automated]** P. Nakov, D. Corney, M. Hasanain, F. Alam, T. Elsayed, A. Barrón-Cedeño, P. Papotti, S. Shaar, and G. Da San Martino, "Automated fact-checking for assisting human fact-checkers," in *Proc. 30th Int. Joint Conf. Artificial Intelligence (IJCAI-21)*, Aug. 2021, pp. 4551-4558. doi: 10.24963/ijcai.2021/619.
Summary: survey of technology supporting each step of a human fact-checker's work (claims worth checking, previously fact-checked claims, evidence retrieval, verification), with attention to real-world challenges.

**[glockner2022missing]** M. Glockner, Y. Hou, and I. Gurevych, "Missing counter-evidence renders NLP fact-checking unrealistic for misinformation," in *Proc. 2022 Conf. Empirical Methods in Natural Language Processing (EMNLP)*, Abu Dhabi, UAE, Dec. 2022, pp. 5916-5936. doi: 10.18653/v1/2022.emnlp-main.397.
Summary: argues existing NLP task definitions cannot refute real misinformation as professionals do; sets two requirements for evidence (sufficient to refute, and not leaked from fact-checking articles) and finds that the surveyed datasets fail to satisfy both.

**[bozarth2020toward]** L. Bozarth and C. Budak, "Toward a better performance evaluation framework for fake news classification," in *Proc. Int. AAAI Conf. Web and Social Media (ICWSM)*, vol. 14, May 2020, pp. 60-71. doi: 10.1609/icwsm.v14i1.7279.
Summary: fake-news classifier performance varies considerably with dataset, evaluation archetype and metric, and with external events and topics; classifiers show a potential bias against small and conservative-leaning credible sites.

**[silva2021embracing]** A. Silva, L. Luo, S. Karunasekera, and C. Leckie, "Embracing domain differences in fake news: Cross-domain fake news detection using multi-modal data," in *Proc. AAAI Conf. Artificial Intelligence*, vol. 35, no. 1, May 2021, pp. 557-565. doi: 10.1609/aaai.v35i1.16134.
Summary: notes that supervised detectors generally lose performance on domains unseen or rare in training, and proposes a framework that preserves domain-specific and cross-domain knowledge.

### 1.3 Phishing and email authentication

**[rfc7208]** S. Kitterman, "Sender Policy Framework (SPF) for authorizing use of domains in email, version 1," RFC 7208, Apr. 2014. doi: 10.17487/RFC7208. (Proposed Standard.)

**[rfc6376]** D. Crocker, T. Hansen, and M. Kucherawy, Eds., "DomainKeys Identified Mail (DKIM) signatures," RFC 6376 (STD 76), Sep. 2011. doi: 10.17487/RFC6376. (Internet Standard.)

**[rfc7489]** M. Kucherawy and E. Zwicky, Eds., "Domain-based Message Authentication, Reporting, and Conformance (DMARC)," RFC 7489, Mar. 2015. doi: 10.17487/RFC7489. (Informational; obsoleted by RFC 9989, 9990 and 9991.)

**[rfc9989]** T. Herr and J. Levine, Eds., "Domain-based Message Authentication, Reporting, and Conformance (DMARC)," RFC 9989, May 2026. doi: 10.17487/RFC9989. (Proposed Standard; obsoletes RFC 7489 and RFC 9091.) Added because it supersedes the candidate.

**[gabrilovich2002homograph]** E. Gabrilovich and A. Gontmakher, "The homograph attack," *Communications of the ACM*, vol. 45, no. 2, p. 128, Feb. 2002. doi: 10.1145/503124.503156.
Summary: one-page article that named the homograph attack. Cite for the concept only.

**[khonji2013phishing]** M. Khonji, Y. Iraqi, and A. Jones, "Phishing detection: A literature survey," *IEEE Communications Surveys & Tutorials*, vol. 15, no. 4, pp. 2091-2121, 2013. doi: 10.1109/SURV.2013.032213.00009.
Summary: surveys phishing mitigation techniques (detection, offensive defence, correction, prevention); states that no single solution mitigates all the vulnerabilities.

**[das2020sok]** A. Das, S. Baki, A. El Aassal, R. Verma, and A. Dunbar, "SoK: A comprehensive reexamination of phishing research from the security perspective," *IEEE Communications Surveys & Tutorials*, vol. 22, no. 1, pp. 671-708, 2020. doi: 10.1109/COMST.2019.2957750.
Summary: re-examines phishing research against four "security challenges": real-time detection, active attacker, dataset quality and base-rate fallacy. Directly supports the in-distribution-metrics theme for phishing.

**[ho2019detecting]** G. Ho, A. Cidon, L. Gavish, M. Schweighauser, V. Paxson, S. Savage, G. M. Voelker, and D. Wagner, "Detecting and characterizing lateral phishing at scale," in *28th USENIX Security Symp. (USENIX Security 19)*, Santa Clara, CA, Aug. 2019, pp. 1273-1290. https://www.usenix.org/conference/usenixsecurity19/presentation/ho
Summary: characterises lateral phishing on 113 million employee-sent emails from 92 organisations; their classifier generates under four false positives per million employee-sent emails.

**[hu2018endtoend]** H. Hu and G. Wang, "End-to-end measurements of email spoofing attacks," in *27th USENIX Security Symp. (USENIX Security 18)*, Baltimore, MD, Aug. 2018, pp. 1095-1112. https://www.usenix.org/conference/usenixsecurity18/presentation/hu
Summary: measures 35 popular email providers; most have the protocols needed to detect spoofing yet still let forged email reach the inbox, and most give users no warning. Supports surfacing SPF/DKIM/DMARC results to the user.

### 1.4 Threat-intelligence feeds

**[li2019reading]** V. G. Li, M. Dunn, P. Pearce, D. McCoy, G. M. Voelker, and S. Savage, "Reading the tea leaves: A comparative analysis of threat intelligence," in *28th USENIX Security Symp. (USENIX Security 19)*, Santa Clara, CA, Aug. 2019, pp. 851-867. https://www.usenix.org/conference/usenixsecurity19/presentation/li
Summary: defines metrics for threat-intelligence feeds, applies them to public and commercial sources, and concludes there are significant limitations in using the data for its purported goals, including coverage and accuracy.

**[bouwman2020different]** X. Bouwman, H. Griffioen, J. Egbers, C. Doerr, B. Klievink, and M. van Eeten, "A different cup of TI? The added value of commercial threat intelligence," in *29th USENIX Security Symp. (USENIX Security 20)*, Aug. 2020, pp. 433-450. https://www.usenix.org/conference/usenixsecurity20/presentation/bouwman
Summary: two leading commercial vendors show almost no indicator overlap with each other or with four large open feeds; for 22 threat actors both claim to track, average overlap is only 2.5% to 4.0%.

**[abusech_feodo]** abuse.ch, "Feodo Tracker." [Online]. Available: https://feodotracker.abuse.ch/ (accessed Dec. 7, 2026).
Summary: abuse.ch project sharing botnet C2 servers associated with Dridex, Emotet/Heodo, TrickBot, QakBot and BazarLoader. Its FAQ (https://feodotracker.abuse.ch/faq/) states the datasets are currently empty after law-enforcement takedowns.

**[spamhaus_drop]** The Spamhaus Project, "Don't Route Or Peer lists (DROP)." [Online]. Available: https://www.spamhaus.org/blocklists/do-not-route-or-peer/ (accessed Dec. 7, 2026).
Summary: advisory "drop all traffic" list of netblocks leased or stolen by professional spam or cyber-crime operations; EDROP was merged into DROP on 10 April 2024; credit to Spamhaus is required and automated fetches are limited to once per hour.

**[torproject_exitlist]** The Tor Project, "Tor bulk exit list." [Online]. Available: https://check.torproject.org/torbulkexitlist (accessed Dec. 7, 2026). Archive: Tor Metrics, "CollecTor," https://metrics.torproject.org/collector.html (accessed Dec. 7, 2026).
Summary: plain-text list of Tor exit addresses served by the Tor Project. There is no paper for it; cite as a web resource.

---

## 2. UNVERIFIED

Nothing in the Part A candidate list failed verification outright. The first group below is verified except for one field. The second group are leads that were not confirmed on a primary page; do not cite them without checking.

Verified, with one unconfirmed field:
- **Quiñonero-Candela et al.**: year (12 Dec 2008 release per the MIT Press DOI record; 2009 imprint per the Library of Congress call number). MIT Press pages returned HTTP 403.
- **Janicka, Pszona, Wawer (2019)**: authors, title, journal, volume, issue, year and DOI confirmed on the journal page; the **page range is not shown** on the landing page or in Crossref. Cite with the DOI and no pages.
- **Singhal et al. (ICWSM 2023)**: Crossref's title ends "Zoom's Threat"; the authors' arXiv record ends "Zoom's Threats". The AAAI page was not reachable; check the PDF before finalising.
- **Layeghy and Portmann (2023)**: journal record confirmed; the only abstract that could be read is that of the arXiv preprint (2205.04112), which has a different title ("On Generalisability of Machine Learning-based Network Intrusion Detection Systems").
- **Nakano et al., TIBlender**: arXiv record confirmed; its comment field says "accepted at ACSAC 2026" but no proceedings record exists yet. Cite as arXiv.
- Article numbers for ACM journal items (Digital Threats, PACM HCI, TIST) are not in the Crossref records; pages are given as deposited (for example "1-38").

Leads seen only in search snippets, not verified and not in the .bib:
- A *Sinkron* (Politeknik Ganesha) journal article comparing random, single temporal and rolling temporal splits on CIC-IDS2017. Authors, year and DOI not confirmed.
- Berjawi et al., INISTA 2025 (IEEE), cross-dataset NIDS generalisation. Not confirmed.
- Hoes, Altay, and Bermeo, ChatGPT as a fact-checker (preprint). Not checked.
- Taori et al. (NeurIPS 2020), Miller et al. "Accuracy on the line" (ICML 2021), D'Amour et al. "Underspecification" (JMLR 2022), Recht et al. (ICML 2019): general distribution-shift background. Not looked up on their proceedings pages; Crossref holds no DOI records for them.
- ToE (arXiv 2606.27736), "Contradiction to Consensus" (arXiv 2602.18693) and CoVer (arXiv 2609.00508): evidence-aggregation preprints surfaced by search. CoVer's arXiv record was read; the other two were not.

---

## 3. GAP-SEARCH HITS

"We" below means the paper as described: a multi-case audit of a deployed product that reports about 99.7% on held-out flows from training days against about 31% on days never seen, shows the lower number in the interface, replaces a ~99% ISOT classifier with retrieval plus NLI and an explicit "insufficient evidence" verdict, and uses transparent rules for phishing. Entries marked *preprint* are arXiv-only and not peer reviewed.

### 3.1 Generalisation collapse of ML NIDS (claim 1)

**G1 [dhooge2020interdataset]** L. D'hooge, T. Wauters, B. Volckaert, and F. De Turck, "Inter-dataset generalization strength of supervised machine learning methods for intrusion detection," *J. Information Security and Applications*, vol. 54, Art. no. 102564, Oct. 2020. doi: 10.1016/j.jisa.2020.102564.
What they did: twelve supervised algorithms on CIC-IDS2017 and CSE-CIC-IDS2018; models that classify DoS and botnet classes well within one dataset do not hold up on the same classes in the other. They state they know of no earlier work validating supervised ML IDS outside its training dataset.
How we differ: they cross datasets in a research pipeline; we hold the dataset fixed and cross days, and the result comes from a shipped product that shows the shifted number to users. Do not claim to be first to show the collapse.

**G2 [apruzzese2022crossevaluation]** G. Apruzzese, L. Pajola, and M. Conti, "The cross-evaluation of machine learning-based network intrusion detection systems," *IEEE Trans. Network and Service Management*, vol. 19, no. 4, pp. 5152-5169, Dec. 2022. doi: 10.1109/TNSM.2022.3157344.
What they did: propose the first model for cross-evaluating ML-NIDS across labelled datasets and describe the use cases such evaluation can assess.
How we differ: theirs is a methodology; ours is an applied case reporting one concrete cross-condition number. Cite them as the methodological frame for our split.

**G3 [verkerken2022towards]** M. Verkerken, L. D'hooge, T. Wauters, B. Volckaert, and F. De Turck, "Towards model generalization for intrusion detection: Unsupervised machine learning techniques," *J. Network and Systems Management*, vol. 30, no. 1, Art. no. 12, Jan. 2022. doi: 10.1007/s10922-021-09615-7.
What they did: four unsupervised methods on two datasets; accuracy drops on average 25.63% in an inter-dataset setting.
How we differ: relevant to our Isolation Forest component. Their drop is across datasets; ours is across days within a dataset and is larger.

**G4 [catillo2022transferability]** M. Catillo, A. Del Vecchio, A. Pecchia, and U. Villano, "Transferability of machine learning models learned from public intrusion detection datasets: the CICIDS2017 case study," *Software Quality Journal*, vol. 30, no. 4, pp. 955-981, Dec. 2022. doi: 10.1007/s11219-022-09587-0.
What they did: detectors trained on CICIDS2017 denial-of-service traffic are tested on an unseen but closely related dataset with the same attack mixture plus variants; the near-perfect figures do not transfer.
How we differ: DoS only, with a purpose-built test set; we split the whole dataset by day and tie the result to a deployed interface.

**G5 [layeghy2023explainable]** S. Layeghy and M. Portmann, "Explainable cross-domain evaluation of ML-based network intrusion detection systems," *Computers and Electrical Engineering*, vol. 108, Art. no. 108692, May 2023. doi: 10.1016/j.compeleceng.2023.108692.
What they did (per the preprint abstract): seven supervised and unsupervised models on four benchmark datasets; none generalises across all; generalisation is asymmetric; unsupervised methods generalise better; SHAP attributes the failure to feature/label correspondences present in one dataset and absent in others.
How we differ: we do not explain the failure with attribution methods; we document its consequence for a product and the reporting choice.

**G6 [cantone2024crossdataset]** M. Cantone, C. Marrocco, and A. Bria, "Machine learning in network intrusion detection: A cross-dataset generalization study," *IEEE Access*, vol. 12, pp. 144489-144508, 2024. doi: 10.1109/ACCESS.2024.3472907.
What they did: four classifiers across CIC-IDS-2017, CSE-CIC-IDS2018 and their corrected LycoS versions; nearly perfect within a dataset, largely commensurate with chance across datasets.
How we differ: closest quantitative analogue to our 99.7% vs 31%. Ours is a single-dataset cross-day split and one case within a wider audit; theirs is the more thorough cross-dataset study.

**G7 [alriyami2018reevaluation]** S. Al-Riyami, F. Coenen, and A. Lisitsa, "A re-evaluation of intrusion detection accuracy: Alternative evaluation strategy," in *Proc. 2018 ACM SIGSAC Conf. Computer and Communications Security (CCS '18)*, Oct. 2018, pp. 2195-2197. doi: 10.1145/3243734.3278490. Follow-up: **[alriyami2022crossdatasets]** S. Al-Riyami, A. Lisitsa, and F. Coenen, "Cross-datasets evaluation of machine learning models for intrusion detection systems," in *Proc. Sixth Int. Congress on Information and Communication Technology*, LNNS vol. 217. Singapore: Springer, 2022, pp. 815-828. doi: 10.1007/978-981-16-2102-4_73.
What they did: very high accuracy under same-dataset evaluation and very poor performance when training and testing on different datasets with compatible features; the follow-up traces a main cause to inconsistent feature definitions and finds learning normality more robust than learning intrusions.
How we differ: the earliest short statement of the same critique. We add a deployed system and a disclosure practice.

**G8 [kus2022false]** D. Kus, E. Wagner, J. Pennekamp, K. Wolsing, I. B. Fink, M. Dahlmanns, K. Wehrle, and M. Henze, "A false sense of security? Revisiting the state of machine learning-based industrial intrusion detection," in *Proc. 8th ACM Cyber-Physical System Security Workshop (CPSS '22)*, May 2022, pp. 73-84. doi: 10.1145/3494107.3522773.
What they did: industrial IDS reporting detection rates upwards of 99% are trained and tested on the same attack types; on attacks excluded from training, detection falls to between 3.2% and 14.7% for some attack types.
How we differ: industrial control traffic and a leave-attack-out design. Because CIC-IDS2017 days carry different attacks, our cross-day drop is partly the same phenomenon, and the paper should say so.

**G9 [zoppi2023which]** T. Zoppi, A. Ceccarelli, T. Puccetti, and A. Bondavalli, "Which algorithm can detect unknown attacks? Comparison of supervised, unsupervised and meta-learning algorithms for intrusion detection," *Computers & Security*, vol. 127, Art. no. 103107, Apr. 2023. doi: 10.1016/j.cose.2023.103107.
What they did: 47 algorithms on 11 attack datasets with a methodology simulating unknown attacks; unsupervised meta-learning algorithms detect unknowns better.
How we differ: an algorithm comparison; we report what one IF+RF product does and how it tells the user.

**G10 [andresini2021insomnia]** G. Andresini, F. Pendlebury, F. Pierazzi, C. Loglisci, A. Appice, and L. Cavallaro, "INSOMNIA: Towards concept-drift robustness in network intrusion detection," in *Proc. 14th ACM Workshop on Artificial Intelligence and Security (AISec '21)*, Nov. 2021, pp. 111-122. doi: 10.1145/3474369.3486864.
What they did: semi-supervised NIDS that keeps updating under concept drift, evaluated by extending TESSERACT's time-aware evaluation to network intrusion detection.
How we differ: they mitigate drift by continual updating; we do not retrain, we disclose. This is the closest time-aware NIDS evaluation and belongs where we describe the cross-day split.

**G11 [flood2024bad]**, with **[engelen2021troubleshooting]**, **[liu2022error]** and **[lanvin2023errors]** (Section 1.1).
How we differ: these show the benchmark itself is flawed, so even our 99.7% in-distribution figure rests on defective labels. State whether the original or a corrected CIC-IDS2017 release was used.

**G12 [zaro2026adversarial]** *preprint.* A. Zaro, "Adversarial robustness is not zero-day generalization: A controlled evaluation of flow-based intrusion detectors on corrected CIC-IDS2017," arXiv:2611.00713, Oct. 2026.
What they did: on the corrected CIC-IDS2017, at a fixed 1% false-positive rate, mean detection of attack families held out of training falls to 76.2% (Random Forest), 40.2% (XGBoost), 25.8% (1D-CNN) and 22.8% (FT-Transformer); a temporal split leaves the gap in place; the gap recurs on CSE-CIC-IDS2018.
How we differ: the most recent and most similar measurement on the same dataset. Single-author preprint, so cite as such. Our metric and split differ (days, not families), so the numbers are not directly comparable.

**G13 [moczkodan2026transformers]** *preprint.* Z. Moczkodan and H. Ragab, "Do Transformers actually help intrusion detection? A temporal sequence evaluation on CIC-IDS2017," arXiv:2606.11098, Jun. 2026.
What they did: nine classical and deep models under a random split and two leakage-free splits; a class-balanced Random Forest is the most robust model overall, and leakage-free evaluation exposes a false-alarm increase that the random split hides.
How we differ: supports our "simple methods" theme on the same dataset. They benchmark architectures; we audit a product.

**G14 [schraven2026mawiflow]** J. Schraven, A. Windmann, and O. Niggemann, "MAWIFlow benchmark: Realistic flow-based evaluation for network intrusion detection," in *Proc. 12th Int. Conf. Information Systems Security and Privacy (ICISSP)*, 2026, pp. 549-556. doi: 10.5220/0014463900004061.
What they did: flow benchmark from real backbone traffic with temporally distinct samples (January 2011, 2016, 2021) in CICFlowMeter format, built because synthetic benchmarks do not reflect temporal drift.
How we differ: a route to a stronger test than ours; name it as future work.

Also verified in this strand: **[corsini2021evaluation]** (ARES 2021; sequential models on NetFlows), **[rosay2022network]** (ICISSP 2022, pp. 25-36; LYCOS-IDS2017), **[pekar2024evaluating]** (Computer Networks 251, 110617; Random Forest stays high across original and refined CICIDS-2017 versions), **[goldschmidt2025network]** (Computers & Security 156, 104510; systematic review of 89 NIDS datasets), **[hossain2026assessing]** (*preprint*, arXiv:2605.04407; Random Forest at 95.08% and 99.79% within UNSW-NB15 and TON_IoT, below 40% across them).

### 3.2 Guidance on reporting shifted performance for security ML (claim 2)

**G15 [arp2022dos]** (Section 1.1) and **[arp2024pitfalls]** D. Arp, E. Quiring, F. Pendlebury, A. Warnecke, F. Pierazzi, C. Wressnegger, L. Cavallaro, and K. Rieck, "Pitfalls in machine learning for computer security," *Communications of the ACM*, vol. 67, no. 11, pp. 104-112, Nov. 2024. doi: 10.1145/3643456.
How we differ: they prescribe to researchers; we show one deployed system carrying the prescription through to its user interface. Frame our contribution as an instance of their recommendations, not as new guidance.

**G16 [pendlebury2019tesseract]** (Section 1.1) and its extended version **[kan2024tesseract]** *preprint*: Z. Kan, S. McFadden, D. Arp, F. Pendlebury, R. Jordaney, J. Kinder, F. Pierazzi, and L. Cavallaro, "TESSERACT: Eliminating experimental bias in malware classification across space and time (extended version)," arXiv:2402.01359, Feb. 2024 (259,230 samples over five years; names the metric AUT).
How we differ: malware, with a time-decay metric over many periods; we report two points (seen days, unseen days) for NIDS. Describe our split as a coarse version of their constraint.

**G17 [apruzzese2023sok]** (Section 1.1).
How we differ: they define what practitioners need from an evaluation; we are a practitioner-side report of what one product actually discloses.

**G18 [mitchell2019model]** M. Mitchell, S. Wu, A. Zaldivar, P. Barnes, L. Vasserman, B. Hutchinson, E. Spitzer, I. D. Raji, and T. Gebru, "Model cards for model reporting," in *Proc. Conf. Fairness, Accountability, and Transparency (FAT\* '19)*, Jan. 2019, pp. 220-229. doi: 10.1145/3287560.3287596.
What they did: recommend that released models ship with documentation of intended use and of benchmarked performance under a variety of conditions.
How we differ: model cards are documents accompanying a model; our disclosure sits in the end-user view at the point of decision. This is the general-ML precedent to cite for "report the shifted number".

**G19 [kapoor2023leakage]** S. Kapoor and A. Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns*, vol. 4, no. 9, Art. no. 100804, Sep. 2023. doi: 10.1016/j.patter.2023.100804. With **[kapoor2024reforms]** S. Kapoor et al. (19 authors), "REFORMS: Consensus-based recommendations for machine-learning-based science," *Science Advances*, vol. 10, no. 18, Art. no. eadk3452, May 2024. doi: 10.1126/sciadv.adk3452.
What they did: leakage found in 17 fields, affecting 294 papers, with a taxonomy of eight leakage types and "model info sheets"; REFORMS is a 32-question reporting checklist.
How we differ: science-wide reporting standards; we are a security case study that could be mapped onto their taxonomy.

**G20 [barbero2022transcending]** F. Barbero, F. Pendlebury, F. Pierazzi, and L. Cavallaro, "Transcending TRANSCEND: Revisiting malware classification in the presence of concept drift," in *2022 IEEE Symp. Security and Privacy (SP)*, May 2022, pp. 805-823. doi: 10.1109/SP46214.2022.9833659. Related: **[jordaney2017transcend]** (USENIX Security 2017, pp. 625-642), **[yang2021cade]** (USENIX Security 2021, pp. 2327-2344), **[chen2023continuous]** (USENIX Security 2023, pp. 1127-1144).
What they did: classification with rejection under drift, where examples likely to be misclassified are quarantined for expert analysis instead of being classified.
How we differ: this is the security-ML counterpart of our "insufficient evidence" verdict. We abstain in the fact-checking pipeline but not in the intrusion detector; the paper should say so and cite this line as the principled alternative.

Also verified: **[dambra2023decoding]** (CCS 2023, pp. 60-74; asks how far near-perfect malware-classification results are tied to dataset composition), **[ceschin2024machine]** (Digital Threats 5(1), pp. 1-32; concept drift and evaluation challenges in security ML), **[alahmadi2022falsepositives]** (USENIX Security 2022, pp. 2783-2800; SOC analysts' views on alarm quality).

### 3.3 Retrieval plus NLI or LLM fact-checking in realistic conditions; abstention; source credibility (claim 3)

**G21 [chen2024complex]** J. Chen, G. Kim, A. Sriram, G. Durrett, and E. Choi, "Complex claim verification with evidence retrieved in the wild," in *Proc. 2024 Conf. North American Chapter of the ACL: Human Language Technologies (Vol. 1: Long Papers)*, 2024, pp. 3569-3587. doi: 10.18653/v1/2024.naacl-long.196.
What they did: present what they describe as the first realistic pipeline that checks real claims using raw web evidence restricted to documents available before the claim was made; five components, from claim decomposition to veracity judgement.
How we differ: they control for temporal leakage of evidence. Our evaluation on known-false claims very likely retrieves existing debunks, which is the leak Glockner et al. warn about. State this as a limitation.

**G22 [schlichtkrull2023averitec]** (Section 1.2) and **[schlichtkrull2024averitec]** M. Schlichtkrull, Y. Chen, C. Whitehouse, Z. Deng, M. Akhtar, R. Aly, Z. Guo, C. Christodoulopoulos, O. Cocarascu, A. Mittal, J. Thorne, and A. Vlachos, "The automated verification of textual claims (AVeriTeC) shared task," in *Proc. Seventh Fact Extraction and VERification Workshop (FEVER)*, Nov. 2024, pp. 1-26. doi: 10.18653/v1/2024.fever-1.1.
How we differ: AVeriTeC is the reference benchmark with a "not enough evidence" label; we evaluate on a small hand-picked set of known-false claims. Either run on AVeriTeC or say plainly that our numbers are not comparable to it.

**G23 [atanasova2022fact]** P. Atanasova, J. G. Simonsen, C. Lioma, and I. Augenstein, "Fact checking with insufficient evidence," *Trans. Assoc. Computational Linguistics*, vol. 10, pp. 746-763, 2022. doi: 10.1162/tacl_a_00486.
What they did: study when models treat evidence as sufficient; models are least successful at detecting missing evidence when adverbial modifiers are omitted (21% accuracy) and best when date modifiers are omitted (63%).
How we differ: they show models are poor at knowing when evidence is insufficient. Our pipeline has such a verdict, but an evaluation on only known-false claims cannot test whether it fires correctly.

**G24 [glockner2022missing]** (Section 1.2).
How we differ: their critique applies to us directly (evidence leaked from fact-checking articles). Cite it as the reason our small-set accuracy overstates performance on new misinformation, which fits the paper's own theme.

**G25 [quelle2024perils]** D. Quelle and A. Bovet, "The perils and promises of fact-checking with large language models," *Frontiers in Artificial Intelligence*, vol. 7, Art. no. 1341697, Feb. 2024. doi: 10.3389/frai.2024.1341697.
What they did: LLM agents that phrase queries, retrieve context and decide, citing sources; context helps, but accuracy varies with query language and claim veracity.
How we differ: LLM agents versus our NLI stance model over RRF retrieval; we issue no LLM verdicts.

**G26 [ge2025resolving]** Z. Ge, Y. Wu, D. W. K. Chin, R. K.-W. Lee, and R. Cao, "Resolving conflicting evidence in automated fact-checking: A study on retrieval-augmented LLMs," in *Proc. 34th Int. Joint Conf. Artificial Intelligence (IJCAI-25)*, 2025, pp. 9656-9664. doi: 10.24963/ijcai.2025/1073.
What they did: introduce the CONFACT dataset; retrieval-augmented fact-checking is vulnerable when sources of differing credibility conflict.
How we differ: they evaluate conflict and credibility systematically; our source-credibility weighting is a fixed heuristic with no ablation. Closest prior work for that component.

**G27 [schlichtkrull2024generating]** M. S. Schlichtkrull, "Generating media background checks for automated source critical reasoning," in *Findings of the ACL: EMNLP 2024*, 2024, pp. 4927-4947. doi: 10.18653/v1/2024.findings-emnlp.283. Related source-level work: **[baly2018predicting]** (EMNLP 2018, pp. 3528-3539), **[popat2018declare]** (EMNLP 2018, pp. 22-32), **[lin2023high]** (PNAS Nexus 2(9), pgad286), **[yang2025accuracy]** (ACM Web Science 2025, pp. 127-137).
How we differ: these learn, generate or audit source-reliability signals; we use a static credibility table. Lin et al. is the citation for six expert domain-rating sets correlating highly with one another.

**G28 [narayanan2026experimental]** *preprint.* Lakshmi Narayanan P, Narenkarthik K, and Naren Kumar C, "An experimental study of hybrid retrieval, NLI and open-source LLMs for scientific claim verification," arXiv:2611.03093, Nov. 2026.
What they did: hybrid semantic plus BM25 retrieval feeding a DeBERTa NLI baseline and three open LLMs on 2,035 SciFact/CliniFact claims with a Not-Enough-Evidence class; the NLI baseline reaches only 0.3157 macro-F1, against 0.64 to 0.79 for the LLMs.
How we differ: architecturally the nearest thing to our pipeline, on scientific claims with a three-way benchmark. Their NLI result is a warning for our stance component. We evaluate on general news claims, and only false ones.

**G29 [deng2026evaluating]** X. Deng, M. Cao, N. Aletras, X. Wang, and M. Stevenson, "Evaluating and improving evidence-grounded fact-checking in LLMs via multi-round evidence ablation," in *Proc. 35th ACM Int. Conf. Information and Knowledge Management (CIKM)*, Nov. 2026, pp. 967-978. doi: 10.1145/3799682.3841076. With **[wulu2026hindsight]** *preprint*: K.-H. Wu Lu and Y. A. Setiawan, "No hindsight for LLM fact-checkers: Measuring leakage channels in misinformation detection," arXiv:2610.04888, Oct. 2026.
What they did: off-the-shelf LLM fact-checkers rely more on parametric knowledge than on supplied evidence; memorised outcomes and post-claim evidence inflate fact-checking scores.
How we differ: the same "benchmark score overstates" message, for LLM fact-checkers. We make the argument across three security tasks with non-LLM components.

**G30 [thakur2021beir]** N. Thakur, N. Reimers, A. Rücklé, A. Srivastava, and I. Gurevych, "BEIR: A heterogeneous benchmark for zero-shot evaluation of information retrieval models," in *Proc. Neural Information Processing Systems Track on Datasets and Benchmarks*, vol. 1, 2021. https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/65b9eea6e1cc6bb9f0cd2a47751a186f-Abstract-round2.html
What they did: across 18 datasets, BM25 is a robust zero-shot baseline, while dense and sparse retrieval models often underperform other approaches out of distribution.
How we differ: this is the evidence for keeping BM25 in a hybrid retriever and the retrieval-side instance of our theme. We contribute no retrieval evaluation of our own.

**G31 [kamath2020selective]** A. Kamath, R. Jia, and P. Liang, "Selective question answering under domain shift," in *Proc. 58th Annu. Meeting of the ACL*, Jul. 2020, pp. 5684-5696. doi: 10.18653/v1/2020.acl-main.503.
What they did: abstention policies based only on softmax probabilities fare poorly under domain shift because models are overconfident on out-of-domain inputs.
How we differ: links our two themes, abstention and shift. If our "insufficient evidence" verdict is thresholded on NLI confidence, this paper predicts it will under-abstain out of domain.

Also verified: **[schlichtkrull2023intended]** (Findings of EMNLP 2023, pp. 8618-8642; analysis of 100 highly cited fact-checking papers finds vague intended uses, which encourages overclaiming), **[deverna2024factchecking]** (PNAS 121(50), e2322823121; an LLM that correctly identifies 90% of false headlines still does not significantly improve participants' discernment), **[glockner2024ambifc]** (TACL 12, pp. 1-18), **[hanselowski2019richly]** (CoNLL 2019, pp. 493-503), **[warren2025show]** (CHI 2025, pp. 1-21), **[das2023state]** (IPM 60(2), 103219), **[augenstein2024factuality]** (Nature Machine Intelligence 6(8), pp. 852-863), **[thorne2018automated]** (COLING 2018, pp. 3346-3359), **[zhang2023towards]** (IJCNLP-AACL 2023, pp. 996-1011), **[vykopal2024generative]** (*preprint*, arXiv:2407.02351; survey of 199 papers). Abstracts for the last seven were not read beyond the title record.

### 3.4 Cross-domain failure of supervised fake-news detectors (claim 4)

**G32 [hoy2022exploring]** N. Hoy and T. Koulouri, "Exploring the generalisability of fake news detection models," in *2022 IEEE Int. Conf. Big Data (Big Data)*, Dec. 2022, pp. 5731-5740. doi: 10.1109/BigData55660.2022.10020583. Follow-up: **[hoy2025exploration]** N. Hoy and T. Koulouri, "An exploration of features to improve the generalisability of fake news detection models," *Expert Systems with Applications*, vol. 275, Art. no. 126949, May 2025. doi: 10.1016/j.eswa.2025.126949.
What they did: popular models score highly on an unseen portion of the same dataset but suffer accuracy drops of around 50% on different datasets of the same topic and period; the follow-up attributes this to publisher-level labels that token-based models such as TF-IDF and BERT are sensitive to.
How we differ: this is the same finding as our ISOT collapse, established more carefully. Ours is a single replication inside a product; what we add is the decision to replace the classifier, not the finding.

**G33 [blackledge2021transforming]** C. Blackledge and A. Atapour-Abarghouei, "Transforming fake news: Robust generalisable news classification using transformers," in *2021 IEEE Int. Conf. Big Data (Big Data)*, Dec. 2021, pp. 3960-3968. doi: 10.1109/BigData52589.2021.9671970.
What they did: using ISOT and a combined corpus, examine generalisation to unseen datasets with different styles, topics and class distributions; propose a two-step pipeline that removes opinion articles.
How we differ: the directly relevant ISOT citation. They try to improve generalisation with transformers; we abandoned supervised classification in favour of evidence retrieval.

**G34 [zhou2021hidden]** X. Zhou, H. Elfardy, C. Christodoulopoulos, T. Butler, and M. Bansal, "Hidden biases in unreliable news detection datasets," in *Proc. 16th Conf. European Chapter of the ACL: Main Volume*, 2021, pp. 2482-2492. doi: 10.18653/v1/2021.eacl-main.211.
What they did: source overlap between train and test lets models memorise the site-to-label mapping; accuracy drops by more than 10% on a clean split with no source overlap; they recommend a simple model as a bias probe and non-overlapping site and date splits.
How we differ: supplies the likely mechanism behind our ~99% TF-IDF result. Cite for the mechanism only, unless the paper actually ran a source-disjoint split on ISOT. (Whether ISOT's real-news class comes from a single outlet should be confirmed on the dataset description before it is stated.)

**G35 [janicka2019cross]** M. Janicka, M. Pszona, and A. Wawer, "Cross-domain failures of fake news detection," *Computación y Sistemas*, vol. 23, no. 3, 2019. doi: 10.13053/cys-23-3-3281.
What they did: four English corpora, in-domain versus cross-domain; cross-domain performance degrades by 20% and the important features differ between domains.

**G36 [suprem2022exploring]** A. Suprem, S. Vaidya, and C. Pu, "Exploring generalizability of fine-tuned models for fake news detection," in *2022 IEEE 8th Int. Conf. Collaboration and Internet Computing (CIC)*, Dec. 2022, pp. 82-88. doi: 10.1109/CIC56439.2022.00022.
What they did: across nine fake-news datasets, fine-tuned detectors often overfit their training dataset and perform poorly on unseen data.

**G37 [horne2019robust]** B. D. Horne, J. Nørregaard, and S. Adali, "Robust fake news detection over time and attack," *ACM Trans. Intelligent Systems and Technology*, vol. 11, no. 1, pp. 1-23, Dec. 2019 (issue dated Feb. 2020). doi: 10.1145/3363818.
What they did: performance of news-veracity classifiers degrades over time, but more slowly than expected for hand-crafted content features.

How we differ (G35 to G37): with G32 to G34 these make cross-domain failure a settled result, so it should be presented as confirmation. A counterpoint to cite honestly: Horne et al. find degradation over time is slow, so our collapse is better described as dataset shift than as rapid temporal decay.

Also verified in this strand: **[bozarth2020toward]** and **[silva2021embracing]** (Section 1.2), **[perezrosas2018automatic]** (COLING 2018, pp. 3391-3401), **[potthast2018stylometric]** (ACL 2018, pp. 231-240; style-based fake-news detection reaches only F1 = 0.46), **[przybyla2020capturing]** (AAAI 34(01), pp. 490-497), **[castelo2019topic]** (WWW '19 Companion, pp. 975-980), **[kochkina2023evaluating]** (IPM 60(1), 103116; rumour-verification models with accuracy above 90% assessed for topic and temporal robustness), **[nan2021mdfend]** (CIKM '21, pp. 3343-3347), **[wang2017liar]** (ACL 2017 short papers, pp. 422-426).

### 3.5 Platforms combining community-level social-media risk monitoring with security or misinformation tooling (claim 5)

No paper was found that places community-level instability forecasting, network intrusion detection, claim verification and phishing forensics in one platform, or that audits such a pair of systems together. The nearest neighbours each cover two of the pieces. On this evidence the combination is unusual; write "we are not aware of" and not "the first".

**G38 [singhal2023cybersecurity]** M. Singhal, N. Kumarswamy, S. Kinhekar, and S. Nilizadeh, "Cybersecurity misinformation detection on social media: Case studies on phishing reports and Zoom's threats," in *Proc. Int. AAAI Conf. Web and Social Media (ICWSM)*, vol. 17, Jun. 2023, pp. 796-807. doi: 10.1609/icwsm.v17i1.22189.
What they did: detect misinformation about security and privacy threats on social media, motivated by threat-intelligence systems that ingest social posts and can therefore be poisoned.
How we differ: misinformation about security, inside one classifier; we run misinformation tooling beside security tooling and audit each.

**G39 [nakano2026tiblender]** *preprint.* H. Nakano, T. Koide, and D. Chiba, "TIBlender: Early-warning threat intelligence from cross-platform social media evidence," arXiv:2606.04580, Jun. 2026.
What they did: multi-agent LLM system monitoring X, Reddit, Telegram and Discord to produce threat-intelligence reports, with a real-world deployment.
How we differ: social media as a source for cyber threat intelligence. We monitor community health, not indicators of compromise, and use no LLM agents.

**G40 [sanchez2025disinfox]** *preprint.* F. Sánchez González, J. Pastor-Galindo, and J. A. Ruipérez-Valiente, "DISINFOX: an open-source threat exchange platform serving intelligence on disinformation and influence operations," arXiv:2504.01803, Apr. 2025.
What they did: models disinformation incidents with DISARM techniques so they can flow through cyber-threat-intelligence workflows, for a unified view of cybersecurity and disinformation events.
How we differ: an incident-sharing platform with no detection models and no generalisation evaluation; we evaluate detectors.

**G41 [mirza2023tactics]** S. Mirza, L. Begum, L. Niu, S. Pardo, A. Abouzied, P. Papotti, and C. Pöpper, "Tactics, threats & targets: Modeling disinformation and its mitigation," in *Proc. Network and Distributed System Security Symp. (NDSS)*, 2023. doi: 10.14722/ndss.2023.23657.
What they did: interviews with fact-checkers, journalists, trust-and-safety specialists and others, leading to a cybersecurity-inspired framework for characterising the disinformation threat.
How we differ: a conceptual bridge between the two fields; we are an empirical audit of tools.

**G42 [habib2022proactive]** H. Habib, M. B. Musa, M. F. Zaffar, and R. Nithyanand, "Are proactive interventions for Reddit communities feasible?" in *Proc. Int. AAAI Conf. Web and Social Media (ICWSM)*, vol. 16, May 2022, pp. 264-274. doi: 10.1609/icwsm.v16i1.19290.
What they did: investigate the feasibility of tools that proactively identify problematic Reddit communities before administrators act.
How we differ: community-level risk prediction on its own, with no security tooling. Nearest prior work to the community-monitoring system in our pair.

**G43 [hanley2025substandards]** H. W. A. Hanley and Z. Durumeric, "Sub-standards and mal-practices: Misinformation's role in insular, polarized, and toxic interactions on Reddit," *Proc. ACM on Human-Computer Interaction*, vol. 9, no. 7, pp. 1-35, Oct. 2025. doi: 10.1145/3757661.
What they did: within individual subreddits, comments on articles from unreliable news sites are on average 32% relatively more likely to be toxic than comments on reliable-news articles.
How we differ: an empirical link between misinformation and community toxicity, which motivates having both systems; a measurement study with no tooling.

Also verified: **[shao2016hoaxy]** (WWW '16 Companion, pp. 745-750; platform for collecting and analysing online misinformation and related fact-checking), **[alves2021processing]** (Information Systems 95, 101586; abstract not read), **[chandrasekharan2019crossmod]** (PACM HCI 3(CSCW), pp. 1-30; cross-community moderation system for Reddit).

---

## 4. Counts

- Part A: 52 candidate items checked, 52 verified (two needed a conflict resolved: the Dataset Shift year and the Robertson/Zaragoza volume and pages; see Section 0). One item added (RFC 9989).
- Gap search: 43 numbered hits. Counting companion and "also verified" papers, 79 works beyond the Part A list have verified records in the .bib, of which 9 are arXiv-only preprints.
- Leads left unverified and kept out of the .bib: 10 (Section 2).
