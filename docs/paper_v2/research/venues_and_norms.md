# Venues and writing norms for the audit / negative-results paper

Compiled 7 December 2026. Every fact below was read on the linked page on that date unless it is marked **UNVERIFIED**. "UNVERIFIED" means the official page could not be reached (bot wall, 404, 503) or the page does not state the fact; nothing marked that way should be relied on without checking. Fees are in USD and exclude taxes.

Method note: pages were fetched directly and quoted from the page text. Three sites refused automated access and are flagged where relevant: `dl.acm.org` (ACM journal author-guideline pages), `hjrs.hec.gov.pk` (HTTP 503), `crosscheck.ieee.org` (no response).

---

## 0. Bottom line

### Ranked recommendation

| Rank | Venue | Why | Cost to a Pakistan-based author team | Main catch |
|---|---|---|---|---|
| 1 | **IEEE Transactions on Technology and Society (TTS)** | IEEE style; scope explicitly covers "regulation and public policy" and stresses "empirical studies"; a second article type covers "technology impact assessments"; Web of Science JIF 5.9 (Q1) and Scopus CiteScore 10.5 | $0 if 10 pages or fewer on the subscription route; $200 per page for pages 11 to 20 | Word (.DOC) template only, LaTeX not accepted; review model and time to decision are not stated on the journal's pages (UNVERIFIED) |
| 2 | **Journal of Online Trust and Safety (JOTS)** | The only venue whose scope is literally trust and safety; methodological contributions and replications are named article types; no word limit, so 8,000 to 10,000 words fits untouched; first decision about 36 days | $0 ("JOTS charges no fees of any kind") | Not IEEE style (Chicago author-date at revision stage); double-anonymous review, so the manuscript must be anonymized; the 1 Dec 2026 deadline has passed and the next peer-review deadline is not yet posted; Scopus/WoS indexing UNVERIFIED |
| 3 | **IEEE Transactions on Computational Social Systems (TCSS)** | IEEE style; single-anonymous review (confirmed), so the non-anonymous Zenodo preprint is no obstacle; review target about ten weeks | $0 if 10 pages or fewer; $175 per page over 10, with a hard cap of 2 extra pages (so 12 pages maximum, $350 maximum) | 12-page ceiling forces the paper down to roughly 8,000 words including references (my estimate, not an IEEE figure); scope is social systems, so the network-intrusion case study is a weak fit |

Paid fallback with the best editorial fit: **IEEE Access**. It has named article types "Negative Result" and "Methods", single-anonymized review, no page limit, a decision in about 4 weeks, and SCIE indexing. The APC is $2,160; Pakistan is in IEEE's Group C (25% discount), giving **$1,620** if every author is at a Pakistani institution. That is the only reason it is not ranked first.

Conference option with a near deadline: **ICWSM 2027**, full papers due **15 January 2027**. Double-blind, but the call says the anonymity requirement "does not extend outside the review process (e.g., you can distribute your papers on the Web)". No APC. AAAI format, 11 pages including references. Papers that get a revise-and-resubmit in the January round are presented at ICWSM 2028 at the earliest.

Deadlines already missed: **ACM FAccT 2027** (papers were due 3 November 2026), **IEEE SaTML 2027** (29 September 2026), **JOTS Spring 2027** (1 December 2026), **IEEE BigData 2026** (21 August 2026).

### The two biggest policy constraints

1. **Preprint and anonymity.** A non-anonymous Zenodo preprint exists.
   - IEEE lets authors keep preprints on "arXiv.org, TechRxiv.org, or any not-for-profit preprint server approved by the Publication Services and Products Board (PSPB)", the employer's site or institutional repository, or a personal website, and says "IEEE does not consider this to be a form of prior publication." Zenodo is not named. Whether Zenodo is a PSPB-approved server is **UNVERIFIED**. The same page says "once the article has been published by IEEE, preprints on locations not specified above should be removed if possible." Safe course: also post to arXiv or TechRxiv, disclose the Zenodo record at submission, and ask the editor. Source: https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/post-publication-policies/
   - On submission to IEEE the preprint's first screen must carry: "This work has been submitted to the IEEE for possible publication. Copyright may be transferred without notice, after which this version may no longer be accessible." Source: https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/
   - Single-anonymous venues (TCSS, IEEE Access, EPJ Data Science, IEEE BigData, DMLR) have no anonymity conflict. Double-anonymous venues (IEEE TAI, JOTS, JQD:DM, ICWSM, FAccT, TMLR) need an anonymized manuscript that does not cite or link the preprint as the authors' own.
2. **AI-use disclosure.** IEEE's current wording (Author Center, same submission-policies page): "The use of content generated by artificial intelligence (AI) in an article (including but not limited to text, figures, images, and code) shall be disclosed in the acknowledgments section of any article submitted to an IEEE publication. The AI system used shall be identified, and specific sections of the article that use AI-generated content shall be identified and accompanied by a brief explanation regarding the level at which the AI system was used to generate the content." For editing and grammar only, "disclosure as noted above is not required, but recommended." Other venues differ and some are stricter: FAccT requires a Generative AI Usage Statement even when no AI was used; JQD:DM rejects letters of inquiry it suspects were written by an LLM. See section 3.

---

## 1. Venue-by-venue findings

### 1.1 IEEE Transactions on Computational Social Systems (TCSS)

- **Scope (quote):** "IEEE Transactions on Computational Social Systems focuses on such topics as modeling, simulation, analysis and understanding of social systems from the quantitative and/or computational perspective." It also lists "social media structures and their dynamics". Source: https://ieeesmc.org/publications/transactions-on-computational-social-systems/
- **Fit:** the Reddit community-health and forecasting audit fits; the network-intrusion detector does not obviously fit. Recent issues are dominated by new-model papers; there is no negative-result article type.
- **Article types and length:** "Regular papers are normally about 10 TRANSACTIONS pages in length, or shorter. Technical correspondences are generally no more than 5 TRANSACTIONS pages in length." Source: https://ieeesmc.org/publications/transactions-on-computational-social-systems/information-for-authors/
- **Overlength:** "A mandatory over length page charge of $175 is required for each page in excess of 10 pages for a regular paper, 5 pages for technical correspondences. There is now a MAXIMUM cap of 2 over length pages." Same page. The IEEE 2026 APC list confirms $175 per page and the 10/5 page allowances: https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/2026-07-30-IEEE-Article-Processing-Charges-List.pdf
- **Fees:** hybrid journal. Traditional (subscription) route: "No OA payment is required for Traditional submission." A voluntary $110 per page charge is "not obligatory". Open access is optional: the journal page says "discounted $2,150 OA fee", the IEEE 2026 APC list says $2,800. The two official sources disagree; treat the OA fee as **UNVERIFIED** and avoid the OA route.
- **Waiver for Pakistan:** none on the hybrid route. IEEE: "Our waiver policy does not apply to hybrid journals as authors publishing in hybrid journals are already able to publish under the subscription-based model at no cost." Source: https://open.ieee.org/for-authors/ieee-low-and-lower-middle-income-country-open-access-discount-program/
- **Review model:** "reviewed by a minimum of two independent reviewers using a single-anonymous peer review process, where the identities of the reviewers are not known to the authors, but the reviewers know the identities of the authors. Articles will be screened for plagiarism before acceptance." Source: journal home page above.
- **Preprints:** "Authors should disclose postings on approved preprint services when submitting papers to SMCS Journals." The IEEE notice (section 0) must be added, and "Upon acceptance of the article by IEEE, the preprint article must be replaced with the accepted version".
- **Time to first decision:** "Our goal is to provide review results in approximately ten weeks."
- **Format:** "Use IEEE TRANSACTIONS (two-column) format for all submissions." Abstract: "Provide an informative 100–250 word abstract". ORCID required for all authors.
- **Indexing:** Scopus and Web of Science status is not stated on the pages reached: **UNVERIFIED**. HEC HJRS category: **UNVERIFIED**.
- **Acceptance rate:** not published on the pages reached.

### 1.2 IEEE Transactions on Technology and Society (TTS)

- **Scope (quote):** "publishes research papers on the interactions among technology, science, and society; on the impact of such interactions on individuals and society; and on the ethical, professional and social responsibility in the practice of science, technology, engineering and mathematics." Topics include "regulation and public policy". "Emphasis is on high quality research and empirical studies, applications and technological issues, and theoretical arguments supported by evidence or proof." Source: https://technologyandsociety.org/transactions/scope/
- **Article types:** two. "Original Research- Regular: An article using the IEEE transactions template may be up to 10 pages, inclusive of content, references, acknowledgements, biographies, images and tables." "Other Original Works- Regular" covers, among others, "technology impact assessments, other assessments (privacy impact, risk, child rights, fundamental rights impact); practice notes and industry and government perspectives". Source: https://technologyandsociety.org/transactions/tts-author-information/
- **Overlength:** "Authors can write up to an additional 10 pages but will incur a page charge of $200 per page, beginning with page number 11 and ending with page number 20 as a maximum total." Maximum length 20 pages.
- **Fees:** hybrid. Subscription route free within 10 pages. Open access: the journal page says "APC US$2995 for articles submitted in 2027"; the IEEE 2026 APC list shows $2,800. No waiver on the hybrid route (see 1.1).
- **Template:** "The publication does not accept LATEX documents for the Transactions. Please submit all work in .DOC format. The IEEE referencing format MUST BE used in all article submissions."
- **Review model:** not stated on the journal pages: **UNVERIFIED**. IEEE says "most IEEE publications use the single-anonymous format" (https://journals.ieeeauthorcenter.ieee.org/submit-your-article-for-peer-review/about-the-peer-review-process/).
- **Preprints:** IEEE-wide policy applies (section 0).
- **Time to first decision; acceptance rate:** not stated: **UNVERIFIED**.
- **Schedule:** rolling submissions; quarterly issues (March, June, September, December).
- **Indexing:** "achieved a Clarivate Web of Science Journal Impact Factor of 5.9, placing the journal firmly in the Journal Citation Records (JCR) first quartile (Q1)" and "a Scopus CiteScore of 10.5". Source: https://technologyandsociety.org/ieee-transactions-on-technology-and-society-achieves-top-tier-global-metrics/ . Scopus confirmation: https://technologyandsociety.org/ieee-transactions-on-technology-and-society-elsevier-scopus-indexing-confirmed/ . Which Web of Science index (ESCI versus SSCI/SCIE) is **UNVERIFIED**, and that decides the HJRS category (section 1.19).

### 1.3 IEEE Access

- **Scope (quote):** "IEEE Access publishes articles that are of high interest to readers: original, technically correct, and clearly presented." The scope list includes "Applied engineering articles discussing new experiments or measurement techniques, interesting solutions to engineering, including negative results." Source: https://ieeeaccess.ieee.org/about/
- **Article types:** Research Article, Topical Review, Theory, Survey, Perspective, Applied Research, Negative Result, Methods, Tutorial, Standards, Debate, Exposition, Meta-Analysis, Unsolved Problem. **Negative Result:** "This is a non-trivial theoretical or experimental negative or null result that does not support a hypothesis. Provided that the research question posed is meaningful and the study is rigorously conducted, this type of article has value to the engineering community." Source: https://ieeeaccess.ieee.org/authors/submission-guidelines/
- **Length:** "There is no page limit for articles and therefore no over-length article charge." "Submissions over 20 pages undergo initial editorial review and may be returned as a draft for length reduction or a written justification."
- **APC:** "The APC is $2,160 per article (plus applicable local taxes) without page limits." IEEE members 5% off; IEEE plus Society members 20% off; not for student members; discounts cannot be combined. Source: https://ieeeaccess.ieee.org/about/article-processing-charges/
- **Pakistan:** IEEE's 2026 list puts Pakistan in "Country Group C", headed "Lower-Middle-Income Countries (25% Discount)". Source: https://open.ieee.org/wp-content/uploads/2026-GEO-Countries-Updated.pdf . Conditions: "25% APC discount: The corresponding author and co-authors must all be from a Group C country institution"; "If one of the authors is not located in one of the countries eligible for a discount, no discount will be given"; "Membership discounts cannot be combined or applied." Result: $1,620. Source: https://open.ieee.org/for-authors/ieee-low-and-lower-middle-income-country-open-access-discount-program/
- **Review model:** "reviewed by a minimum of 2 independent reviewers, using a single-anonymized peer review process". Binary accept/reject; one resubmission allowed. Source: https://ieeeaccess.ieee.org/reviewers/reviewer-guidelines/
- **Preprints:** eligible. "Results reported must not have been submitted or published elsewhere (although expanded versions of conference publications and preprints of the article are eligible for submission)." Source: https://ieeeaccess.ieee.org/authors/preparing-your-article/
- **Time:** "On average, the IEEE Access peer review process takes 4 weeks from submission to an accept/reject decision notification." Source: https://ieeeaccess.ieee.org/about/rapid-peer-review/
- **Acceptance rate:** "IEEE Access has a typical acceptance rate of about 20%". Source: https://ieeeaccess.ieee.org/authors/stages-of-peer-review/
- **Indexing:** Science Citation Index Expanded and Journal Citation Reports are listed; Scopus CiteScore is reported; impact factor shown as 4.2. Source: https://ieeeaccess.ieee.org/about/bibliometrics/ . SCIE indexing meets HEC's stated W-category rule (section 1.19), but the actual HJRS entry is **UNVERIFIED**.
- **Extras:** biographies required for all authors; submitting author needs a public, populated ORCID; 3 to 10 keywords; reproducibility badges for code. Sources: submission guidelines above and https://ieeeaccess.ieee.org/authors/reproducibility/

### 1.4 IEEE Transactions on Artificial Intelligence (TAI)

- **Scope (quote):** "a multidisciplinary journal publishing papers on theories and methodologies of Artificial Intelligence. Applications of Artificial Intelligence are also considered." Source: https://cis.ieee.org/publications/ieee-transactions-on-artificial-intelligence/information-for-authors-tai
- **Review model:** "Note: IEEE TAI has switched to Double Anonymous Review Policy. Authors must exclude any author-identifying information in their PDF files." Authors must remove names, acknowledgements, funding, and identifying links "such as GitHub".
- **Length and charges:** "mandatory over-length page charge for pages in excess of 10 pages for a regular paper, 15 pages for a review paper, 6 pages for a brief paper"; "$200 (per page)". Hybrid; OA fee $2,800 on the IEEE 2026 list.
- **Extras:** abstract "should not exceed 250 words"; "each paper must include a 100-150 words impact statement following the abstract"; "Similarity index does not exceed 25% excluding bibliography and preprints of the same paper" (stated for extended conference papers); 3 to 6 keywords from a dropdown.
- **Fit:** weak. The journal expects methodological novelty and warns that a thin impact statement leads to return without review. The double-anonymous rule also clashes with the public preprint.
- **Time to decision; acceptance rate; indexing:** **UNVERIFIED**.

### 1.5 IEEE Open Journal of the Computer Society (OJ-CS)

- **APC:** $2,160, fully open access (IEEE 2026 APC list, link in 1.1). As a gold OA journal it falls under the Group C 25% discount: $1,620.
- **Scope, review model, time to decision:** the Computer Society pages did not render (403 and an empty page): **UNVERIFIED**. Start from https://www.computer.org/csdl/journal/oj
- **Verdict:** same cost as IEEE Access without the named negative-result article type. No reason to prefer it.

### 1.6 IEEE/ACM ASONAM 2027

- **When and where:** "ASONAM 2027 is scheduled to take place from 23-26 August 2027 at Athens, Greece." Source: https://asonam.cpsc.ucalgary.ca/2027/
- **Deadlines:** research-track paper submission "To be announced later". Workshop papers due 7 June 2027. Source: https://asonam.cpsc.ucalgary.ca/2027/dates . For reference, the 2026 research deadline was 10 May 2026 (https://asonam.cpsc.ucalgary.ca/2026/CFP.php, seen via a search listing).
- **Format:** "Full paper manuscripts must be in English with a maximum length of 15 pages or short paper 8 pages (using Springer conference format)." This is Springer format, not IEEE. Source: https://asonam.cpsc.ucalgary.ca/2027/cfp/research
- **Review model:** the call asks for authors and affiliations on the first page, which implies single-blind; not stated outright: **UNVERIFIED**.
- **Fees:** author registration is required; amounts are not posted: **UNVERIFIED**. Acceptance rate: **UNVERIFIED**.

### 1.7 IEEE BigData 2027

- **Status:** no 2027 page exists yet (https://bigdataieee.org/BigData2027/ returned 404 on 7 Dec 2026). Deadline **UNVERIFIED**.
- **2026 edition as a guide:** 14 to 17 December 2026, Phoenix; full papers were due 21 August 2026; "up to 10 page IEEE 2-column format, reference pages counted in the 10 pages"; "No appendix is allowed"; "The conference adopts a single-blind review policy"; regular-paper acceptance rate 18% (2025) and 18.4% (2024). Source: https://bigdataieee.org/BigData2026/calls/papers/
- **Fees:** conference registration (amount **UNVERIFIED**) plus travel.

### 1.8 ICWSM 2027 (AAAI)

- **Scope (quote):** "a forum for researchers from multiple disciplines ... with the common theme of investigating the interplay of web and society." Warning: "papers focusing solely on the advancement of algorithmic components, or which use Web data only as an artifact (for instance, in method evaluation) are out of scope." Source: https://www.icwsm.org/2027/
- **Deadlines:** three rounds. 15 May 2026 and 15 Sep 2026 have passed. **Next: 15 January 2027, notification 15 March 2027.** "papers receiving an R&R in January 2027 will not be presented at ICWSM 2027, but have a chance of being presented at ICWSM 2028." Source: https://www.icwsm.org/2027/submit/
- **Paper types and limits:** full papers "Initial submission: Up to 11 pages (8 recommended)", R&R and camera-ready up to 12; "Page limits are inclusive of references". Posters up to 5 pages; dataset papers 2 to 10 pages (single-blind).
- **Review model:** "Double-blind peer review". "The anonymity requirement does not extend outside the review process (e.g., you can distribute your papers on the Web)."
- **Mandatory checklist:** "Papers without a completed checklist will be desk-rejected". It goes after the references and does not count toward the page limit.
- **AI disclosure:** "Any use of generative AI tools must be disclosed in the Acknowledgements section."
- **Duplicate submissions:** not accepted if under review or published elsewhere, except non-archival workshops and the Social Science and Sociophysics Track.
- **Resubmission rule:** a paper rejected at any peer-reviewed venue must be submitted with a summary of changes and the original reviews.
- **Fees:** no APC is mentioned; registration fee not yet posted: **UNVERIFIED**. Location: Edinburgh, Scotland.
- **Acceptance rate:** "approximately 20 to 30% for full-length research papers".
- **Format:** AAAI two-column (AAAI Author Kit: https://aaai.org/authorkit27/).

### 1.9 ACM FAccT 2027

- **Scope fit (quote):** the "Evaluations and evaluation practices" focus area "includes papers that describe audits or evaluations of data, algorithms, models, systems, and applications". Topics include "Audits of data, algorithms, models, systems, and applications". Source: https://facctconference.org/2027/cfp.html
- **Deadlines:** "Abstract submission deadline: October 27, 2026"; "Paper submission deadline: November 3, 2026". **Closed.** Conference 21 to 24 June 2027, Vila Nova de Gaia, Portugal. The next chance is FAccT 2028 (date **UNVERIFIED**).
- **Length:** "no longer than 14 pages, excluding references", plus an endmatter page.
- **Review:** "mutually anonymous". Preprints: "FAccT welcomes work that is already available without peer review as a technical report (e.g., in SSRN, arXiv, or similar). In this case, the authors should not cite the report, to preserve anonymity." Source: https://facctconference.org/2027/authorguide.html
- **Fees:** ACM became fully open access on 1 January 2026. Authors outside ACM Open institutions pay an APC. 2026 subsidized conference rate: $250 (ACM/SIG member) or $350; list price $700 or $1,000. Pakistan gets a 50% discount. 2027 subsidy not announced. Sources in 1.10.
- **Acceptance rate:** not on the pages read: **UNVERIFIED**.

### 1.10 ACM fees common to FAccT, CSCW, TSC and JRC

- **Open access:** "ACM has transitioned to a fully Open Access (OA) publishing model, as of January 1, 2026." Source: https://www.acm.org/publications/openaccess
- **Journal APC:** "the subsidized rate is $950/article (down from the list price $1,300)" with an ACM or SIG member among the authors, otherwise "$1,450/article (down from the list price of $1,800)" for 2026. Conference and PACM: $250 or $350 subsidized, list $700 or $1,000. Source: https://www.acm.org/publications/policies/policy-on-geographic-apc-waivers-and-discounts
- **Pakistan:** listed in the column "World Bank Lower-Middle Income Country 50% Discount". Source: https://www.acm.org/publications/policies/waiver-countries . "For articles eligible for 50% geographic discounts, the discount will be applied to the applicable subsidized rate." So a 2026 journal article costs $475 (member) or $725; a conference or PACM paper $125 or $175. 2027 prices are **UNVERIFIED**; without a renewed subsidy the 50% applies to list prices ($650 or $900 for journals).
- **Bahria University membership of ACM Open** (which would make the APC zero): **UNVERIFIED**.

### 1.11 ACM CSCW (PACM HCI)

- "To present a paper at the ACM CSCW conference, you must have a paper accepted at one of two journals: PACM HCI/CSCW [or] ToCHI". "Submissions to the Proceedings of the ACM on Human-Computer Interaction - CSCW are now open." "There is no secret deadline! If your paper is accepted before the program is set, you'll be invited to present at CSCW 2027." CSCW 2027: Philadelphia, 16 to 20 October 2027. Sources: https://cscw.acm.org/2027/ and https://cscw.acm.org/2027/submit/
- Page limits, anonymity rule and review timing live on `dl.acm.org`, which refused access: **UNVERIFIED**.
- Fees: PACM rates in 1.10.
- Fit: moderate. CSCW favours human-centred studies of moderation; a purely computational audit is a harder sell.

### 1.12 ACM Transactions on Social Computing (TSC) and ACM Journal on Responsible Computing (JRC)

- Author-guideline pages (https://dl.acm.org/journal/tsc/author-guidelines and https://dl.acm.org/journal/jrc/author-guidelines) are behind a bot check: scope wording, article types, length, review model and time to decision are **UNVERIFIED**.
- JRC scope as reported in ACM's launch release (seen only as a search snippet, so treat as unverified): "high-quality original research at the intersection of computing, ethics, information, law, policy, responsible innovation, and social responsibility". https://www.acm.org/media-center/2022/july/jrc-launch
- Fees: ACM journal rates in 1.10. Format: `acmart` with the `acmsmall` journal option (https://www.acm.org/publications/proceedings-template).

### 1.13 Journal of Online Trust and Safety (JOTS)

- **Scope (quote):** "JOTS publishes research on the harms that arise on online platforms and the policies, products, and interventions used to address them." Priority areas: child exploitation, suicide and self-harm, incitement and terrorism, hate speech and harassment, spam and fraud, misinformation. Source: https://tsjournal.org/index.php/jots/about
- **Article types:** "Peer-reviewed research articles — original empirical, theoretical, or methodological contributions." "Peer-reviewed research notes — shorter manuscripts presenting preliminary findings, novel datasets, replications, or focused methodological contributions." Commentaries (editor-reviewed).
- **Length:** "There is no word-count minimum or maximum." First submission: "The journal has no bibliographic or formatting requirements at first submission". Final style: "JOTS uses Chicago Author-Date style". Source: https://tsjournal.org/index.php/jots/about/submissions
- **Fees:** "JOTS charges no fees of any kind. There is no submission fee, no article processing charge (APC), no publication fee". Source: https://tsjournal.org/index.php/jots/oaandfee
- **Review:** "Research articles and research notes undergo double-anonymous peer review". Submission checklist: "The manuscript is anonymized for blind peer review."
- **Preprints:** the submission checklist requires that the work "has not been previously published, nor is it before another journal for consideration (or an explanation has been provided in Comments to the Editor)". No explicit preprint clause was found: **UNVERIFIED**. Explain the Zenodo record in Comments to the Editor, or send a letter of inquiry first (up to 500 words, trustandsafetyjournal@stanford.edu).
- **Timing:** "typical first decision in approximately 36 days and an average submission-to-publication time of about five months".
- **Deadline:** "The next deadline for peer-reviewed submissions is December 1, 2026. Papers submitted by this deadline will be considered for Spring 2027 Issue." That has passed; the following deadline is not posted. Two issues a year (Spring; Fall/conference proceedings).
- **Acceptance:** for the 2026 conference-proceedings issue, 29 inquiries or submissions, 9 accepted ("31% acceptance rate").
- **Data:** a Data Availability Statement is required on acceptance.
- **Indexing (Scopus/WoS) and HJRS:** **UNVERIFIED**. Check before choosing it if HEC recognition matters.

### 1.14 EPJ Data Science

- **Scope (quote):** "the focus of the journal is on analyzing and synthesizing massive data sets and models learning from them to achieve new insights into societal phenomena and behavior." Caution: submissions "must provide new insight into human or social behavior or systems". Source: https://link.springer.com/journal/13688/aims-and-scope
- **APC:** "The current APC for EPJ Data Science is £1340.00 GBP / $1990.00 USD / €1690.00 EUR." Source: https://link.springer.com/journal/13688/submission-guidelines
- **Pakistan:** Springer Nature gives a 50% discount only to "lower-middle-income economies and with a 2025 gross domestic product (GDP) of less than 200 billion US dollars"; Pakistan is not on that list. Source: https://www.springernature.com/gp/open-science/policies/journal-policies/apc-waiver-countries . Case-by-case requests are possible. Expect to pay the full $1,990.
- **Review:** "EPJ Data Science operates a single-anonymous peer review system".
- **Time:** "Submission to first decision (median) 10 days" (this figure includes desk rejections). Journal Impact Factor 3.1 (2025). Source: https://link.springer.com/journal/13688
- **Preprint policy; Scopus status; acceptance rate:** not read on the journal pages: **UNVERIFIED**.

### 1.15 PeerJ Computer Science

- **APC:** "PeerJ Computer Science $2,370 + local taxes". Alternative: lifetime membership per author, Basic $830 (one publication a year); "All authors must have a membership". The page lists "30-35 Days to First Decision" and "Indexing in Leading Databases, including Web of Science, Scopus". Source: https://peerj.com/pricing/
- **Waivers:** "we offer a no questions asked fee waiver, on request, to anyone from countries that are classified by the World Bank as Low-income economies." Pakistan is lower-middle-income, so this does not apply. Also: "any co-author who was an undergraduate at the time of the research may request a membership waiver (provided the paper has senior co-author(s) who have at least a Basic publishing plan...)". With an undergraduate first author and one supervisor, the membership route could cost $830 in total; confirm with PeerJ.
- **Scope, review model, preprint policy:** the author-instruction pages returned a script challenge: **UNVERIFIED**.

### 1.16 Journal of Quantitative Description: Digital Media (JQD:DM)

- **Scope (quote):** "The journal publishes quantitative descriptive social science. It does not publish research that makes causal claims." Also: "relying on digital media as a source of data does not in and of itself make a paper relevant". Sources: https://journalqd.org/about and https://journalqd.org/about/submissions
- **Process:** mandatory letter of inquiry first. "LOIs must be written by hand, without an LLM, and be no more than 500 words long. LOIs which we suspect are LLM-generated will be rejected with no further explanation."
- **Fees:** "diamond access"; "We do not require article processing charges (APCs)".
- **Review:** "double-blind"; LOI decision "within two weeks"; "initial decisions within two months".
- **Format:** abstract "max 500 words"; APA 7th.
- **Fit:** poor. An audit methodology with a forecasting comparison is not descriptive social science.

### 1.17 TMLR (Transactions on Machine Learning Research)

- **Scope fit (quote):** acceptance turns on two questions: "Are the claims made in the submission supported by accurate and convincing evidence?" and "Would some individuals in TMLR's audience be interested in the findings of this paper". "novelty of the studied method is not a necessary criterion for acceptance". A reproducibility report that "lays out actionable lessons" is given as acceptable. Source: https://jmlr.org/tmlr/acceptance-criteria.html
- **Fees:** "TMLR imposes no fees or payments to authors". Source: https://jmlr.org/tmlr/editorial-policies.html
- **Review:** "TMLR uses a double blind review process and submissions must be anonymized." Preprints: "Authors are also allowed to upload their submissions to arXiv or other preprint servers at any time, either anonymously or including their identity, though double blind of the TMLR submission itself must be maintained by not linking to another version that includes the authors' names." Source: https://jmlr.org/tmlr/author-guide.html
- **Length and speed:** any length, but "reviews must be submitted within 2 weeks of their assignment by the AE for submissions up to 12 pages (of main content, before references), and 4 weeks for submissions over 12 pages." Source: https://jmlr.org/tmlr/reviewer-guide.html
- **Availability:** "TMLR is on its annual December break. Submissions will reopen on January 4, 2027." Source: https://jmlr.org/tmlr/
- **AI:** "LLMs may be used as general-purpose assistive tools ... LLMs are not eligible for authorship."
- **Indexing:** ISSN 2835-8856; Scopus/WoS status **UNVERIFIED**. Format is the TMLR LaTeX template, not IEEE.

### 1.18 Workshops and other candidates

- **"I Can't Believe It's Not Better" (ICBINB):** the latest edition was at ICLR 2026 and limited to LLM failures; 4 pages, double-blind, LLM use must be disclosed, archival status unsettled. Source: https://sites.google.com/view/icbinb-2026/submit . No 2027 call found: **UNVERIFIED**. A workshop paper is a poor target for a 9,000-word study but a reasonable outlet for one negative result (the forecaster losing to a 14-day mean).
- **NeurIPS 2026 main track** has a contribution type "Negative Results: The main contribution is in understanding a negative result. (The significance and originality bar for these contributions is high.)" Source: https://neurips.cc/Conferences/2026/ReviewerGuidelines . The 2027 deadline is not posted.
- **DMLR (Journal of Data-centric Machine Learning Research)** — added candidate. Scope includes "Experimental design, registered experiments, methodology of empirical evaluations, including design of competitions and benchmarks" and "Systematic analyses of existing systems on novel datasets or benchmarks that yield important new insight." "The DMLR employs a single-blind review system in which authors' identities are not anonymized." JMLR family; "International Standard Serial Number (ISSN) is currently pending", so it is not indexed. Fees are not stated on the pages read: **UNVERIFIED**. Sources: https://data.mlr.press/ and https://data.mlr.press/submissions.html
- **IEEE SaTML 2027** — a natural IEEE home for the intrusion-detection result, but the paper deadline was 29 September 2026. Source: https://satml.org/
- **AAAI/ACM AIES 2027:** no call found: **UNVERIFIED** (the 2026 deadline was 21 May 2026, per a search listing of aies-conference.com).

### 1.19 Pakistan HEC HJRS

- The HJRS lookup site (https://hjrs.hec.gov.pk/) returned HTTP 503. **No journal's HJRS category could be verified.**
- HEC's stated rule: "W Category: Indexed in Web of Science Core Collections (SCIE, SSCI, AHCI)." "X Category: Indexed in ESCI or Scopus with additional quality conditions". "Y Category: Meets HEC basic criteria or indexed in Scopus, MEDLINE/PubMed, CNKI, and DOAJ." Source: https://www.hec.gov.pk/english/services/faculty/journals/Pages/FAQs.aspx
- Applying the rule (inference, not a lookup): IEEE Access is SCIE-indexed, so W-eligible. TTS has a Web of Science impact factor; W if it is in SSCI or SCIE, X if only ESCI. Conference papers (ICWSM, FAccT, BigData, ASONAM) are outside HJRS, which covers journals.

### 1.20 Comparison table

| Venue | Format | Free route? | Review | Length limit | First decision | Status on 7 Dec 2026 |
|---|---|---|---|---|---|---|
| IEEE TCSS | IEEE 2-col | Yes, 10 pp | Single-anonymous | 10 pp, 12 max | about 10 weeks | Open, rolling |
| IEEE TTS | IEEE, Word only | Yes, 10 pp | UNVERIFIED | 10 pp, 20 max | UNVERIFIED | Open, rolling |
| IEEE Access | IEEE Access template | No, $1,620 after discount | Single-anonymized | None (under 20 advised) | about 4 weeks | Open, rolling |
| IEEE TAI | IEEE 2-col | Yes, 10 pp | Double-anonymous | 10 pp | UNVERIFIED | Open, rolling |
| IEEE OJ-CS | IEEE | No, $1,620 after discount | UNVERIFIED | UNVERIFIED | UNVERIFIED | Open |
| ASONAM 2027 | Springer | Registration | Likely single-blind | 15 pp | n/a | Deadline TBA |
| IEEE BigData 2027 | IEEE 2-col | Registration | Single-blind (2026) | 10 pp incl. refs (2026) | n/a | No call yet |
| ICWSM 2027 | AAAI 2-col | No APC; registration | Double-blind, public preprint allowed | 11 pp incl. refs | 2 months | Due 15 Jan 2027 |
| FAccT 2027 | ACM acmart | APC, 50% off | Mutually anonymous | 14 pp + refs | n/a | Closed |
| CSCW / PACM HCI | ACM acmart | APC, 50% off | UNVERIFIED | UNVERIFIED | UNVERIFIED | Open |
| ACM TSC, JRC | ACM acmsmall | APC, 50% off | UNVERIFIED | UNVERIFIED | UNVERIFIED | Open |
| JOTS | Free-form, then Chicago | Yes | Double-anonymous | None | about 36 days | Next deadline not posted |
| EPJ Data Science | Springer | No, $1,990 | Single-anonymous | UNVERIFIED | 10 days median | Open |
| PeerJ CS | PeerJ | No, $2,370 or membership | UNVERIFIED | UNVERIFIED | 30 to 35 days | Open |
| JQD:DM | APA 7 | Yes | Double-blind, LOI first | 500-word abstract | 2 months | Open |
| TMLR | TMLR LaTeX | Yes | Double-blind | None (12 pp is faster) | reviews in 2 to 4 weeks | Reopens 4 Jan 2027 |
| DMLR | JMLR style | UNVERIFIED | Single-blind | UNVERIFIED | UNVERIFIED | Open |

---

## 2. IEEE writing norms

Main source for 2.1 to 2.4: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-the-text-of-your-article/structure-your-article/

### 2.1 Abstract (exact IEEE wording)

"Your abstract should provide a brief summary of the research conducted, the conclusions reached, and the potential implications of those conclusions. A strong abstract will also:
- Consist of a single paragraph up to 250 words, with correct grammar and unambiguous terminology
- Be self-contained; without abbreviations, footnotes, references, or mathematical equations
- Highlight what is novel in your work
- Include 3-5 keywords or phrases that describe the research, with any abbreviations clearly defined, to help readers find your article"

Also: "IEEE recommends that you do not include mathematical symbols in your article title or abstract because they may not display properly."

Journal-specific ranges: TCSS "100–250 word abstract"; TAI "should not exceed 250 words". Working target: one paragraph, 150 to 250 words, no citations, no undefined abbreviations, no symbols. Write "about 99.7%" and "about 31%" as plain numbers; spell out "Temporal Fusion Transformer" rather than "TFT".

### 2.2 Title

"The article's title should be specific, concise, and descriptive to help readers decide if they should read the full article. Use keywords and short phrases to describe the article's content in as few words as possible. Avoid terms such as "new" or "novel" since the reader already knows that your research is new and worthy of publication." TAI repeats this: avoid "a novel methodology", "a new algorithm".

### 2.3 Keywords / Index Terms

"For best results, define any abbreviations and, where possible, strive to use standardized keywords. Using the IEEE Thesaurus can help you find the best standardized keywords to fit your article." Counts by venue: Author Center says 3 to 5; IEEE Access requires "a minimum of 3 (and a maximum of 10)" at submission; TAI requires 3 to 6 from a dropdown list. In IEEEtran the block is `\begin{IEEEkeywords}` and prints as "Index Terms", listed alphabetically (template convention; **UNVERIFIED** on a policy page).

### 2.4 Section order

The Author Center lists: Title, Authors, Abstract, Keywords, First Footnote, Introduction, Methodology, Equations, Results, Discussion, Conclusion, References, Acknowledgments. Guidance per section:
- Introduction: "includes a review of the existing literature to position your research within the broader scientific field and to show the novelty of your work" and "the question you're trying to answer with your research and why that question is important".
- Methodology: "A detailed methodology section will make your article reproducible by other researchers".
- Results: "Figures can show data trends or other visual information. Tables are best to use when the exact values are important."
- Conclusion: "Be careful not to inflate your findings."
- References: "Inflating citations by adding unnecessary references is considered a breach of publishing ethics."

Variants seen in practice: a TCSS paper (Di Marco et al., 2024, arXiv version) uses I. Introduction, II. Related Works, III. Materials and Methods, IV. Results and Discussions, V. Conclusions. TAI requires a "Conclusion and Future Work" section and an impact statement after the abstract. Sections are numbered with Roman numerals and subsections with capital letters in the IEEE Transactions templates (template convention).

First footnote: "The first footnote is not numbered." It carries the manuscript dates, the corresponding author, and "author-provided full financial support for the work in the article (listed here and not in the Acknowledgment)". If part of a thesis, "this should be noted in the last sentence of the first paragraph". Affiliations must include country and the corresponding author's e-mail.

Human-subjects statement: articles "reporting on research involving human subjects or animals" need a statement of review-board approval or of exemption. The Reddit corpora are public comment data; decide with the supervisor whether an exemption statement is needed and record the reason.

### 2.5 References

- TCSS wording: "References should appear in a separate section at the end of the paper ... with items referred to by numerals in square brackets. References must be complete and in IEEE style: Style for papers: Author, first initials followed by last name, title in quotations, periodical, volume, page numbers, month, year. Style for books: Author, title. Location: publisher, year, chapter, and page numbers".
- IEEE Editorial Style Manual, IEEE Reference Guide and IEEE Mathematics Guide are linked from https://journals.ieeeauthorcenter.ieee.org/your-role-in-article-production/ieee-editorial-style-manual/ . Reference Guide PDF: https://ieeeauthorcenter.ieee.org/wp-content/uploads/IEEE-Reference-Guide.pdf (reachable; contents not re-read today).
- "For spelling reference, IEEE uses The Merriam-Webster Dictionary. For guidance on grammar and usage not included in the IEEE Editorial Style Manual, consult The Chicago Manual of Style".
- IEEE Access checks references: "carefully check each reference for accuracy and ensure that they have not been retracted".
- With IEEEtran use `\bibliographystyle{IEEEtran}`.

### 2.6 Figures and tables

- Formats: "IEEE accepts PS, EPS, PDF, PNG, or TIFF formats for graphics submission." Not GIF, BMP or VSD. Source: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/file-formatting/
- Resolution: "IEEE standards for non-vector graphics for color and grayscale images are >300dpi. IEEE standards for black and white line art are >600dpi." Vector (PDF or EPS) preferred. Source: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/
- Size: "One column width: 3.5 inches, 88.9 millimeters, or 21 picas. Two columns width: 7.16 inches, 182 millimeters, or 43 picas".
- File names: first five letters of the first author's surname plus a number (`gonza1.pdf`); tables use `.t` (`gonza.t1.pdf`).
- Accessibility: "Use both color and shape to convey the same meaning"; check that graphs read correctly in greyscale. Source: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/
- Colour: "Online publication of your graphics in color is always free at IEEE"; colour in print costs $275 per graphic. Source: https://journals.ieeeauthorcenter.ieee.org/your-role-in-article-production/about-potential-article-processing-charges/
- TCSS: "On graphs, show only the coordinate axes, or at most the major grid lines".
- Table captions above the table and figure captions below the figure is the template convention (**UNVERIFIED** on a policy page).

### 2.7 Templates

- IEEE Template Selector (Word and LaTeX for each journal): https://template-selector.ieee.org/ , described at https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/authoring-tools-and-templates/tools-for-ieee-authors/ieee-article-templates/
- IEEEtran LaTeX class: https://ctan.org/pkg/ieeetran . Journal mode: `\documentclass[journal]{IEEEtran}`; conference mode: `\documentclass[conference]{IEEEtran}`.
- IEEE Access has its own template (Word and LaTeX) linked from https://ieeeaccess.ieee.org/authors/submission-guidelines/ : "A Word or LaTex file and a PDF file are both required upon submission."
- TTS: Word (.DOC) only.
- IEEE conference templates: https://www.ieee.org/conferences/publishing/templates.html

### 2.8 ORCID

"All IEEE journals require an Open Researcher and Contributor ID (ORCID) for all authors. ... The author will need a registered ORCID in order to submit a manuscript or review a proof in this journal." (TCSS author page.) IEEE Access: "The ORCID profile must be publicly visible and populated."

### 2.9 Data and code availability

- IEEE Open Research Statement: "All IEEE authors are encouraged to share their data, code, and other research outputs to facilitate verification and reproducibility of experiments and their conclusions." Data: "hosting it in an easily accessible repository such as figshare, Zenodo, or Dryad." Code: Code Ocean. Source: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/research-reproducibility/
- IEEE encourages but does not require a data availability statement on the pages read. IEEE DataPort: https://ieee-dataport.org/ . IEEE Access awards reproducibility badges after publication.
- JOTS requires a Data Availability Statement. ICWSM asks, through its checklist, for "the code, data, and instructions needed to reproduce the main experimental results".
- Advice: add a short "Data and Code Availability" paragraph before the references in any venue, with the Zenodo DOI for code and the provenance and licence of each Reddit corpus.

### 2.10 Authorship and CRediT

- IEEE authorship test: an author has "made a significant intellectual contribution to the theoretical development, system or experimental design, prototype development, and/or the analysis and interpretation of data associated with the work contained in the article"; "contributed to drafting the article or reviewing and/or revising it for intellectual content"; and approved the final version. "Contributors who do not meet all of the above criteria may be included in the Acknowledgment section". Source: https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/ethical-requirements/
- CRediT: no IEEE-wide requirement was found on the Author Center pages read. Whether TCSS or TTS ask for CRediT roles in the submission system is **UNVERIFIED**. FAccT allows an "author contributions" endmatter section (camera-ready only).

### 2.11 AI-generated content (IEEE)

Current Author Center text (quoted in full in section 0): disclose in the acknowledgments; name the AI system; identify the sections; explain the level of use. Scope is "text, figures, images, and code". Editing and grammar use: "disclosure as noted above is not required, but recommended." Practical tip from the same page: "If using an AI system for editing and grammar, exclude the reference section". Reviewers may not put manuscripts into public AI tools. Source: https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/ ("IEEE Principles of Ethical Use of Artificial Intelligence in Publishing", PSPB Operations Manual).

An older, narrower wording still appears on the IEEE Access and TAI pages: "The use of artificial intelligence (AI)–generated text in an article shall be disclosed in the acknowledgements section ... The sections of the paper that use AI-generated text shall have a citation to the AI system used to generate the text." To satisfy both: disclose in the acknowledgments, name the tool and version, list the sections, state the level of use, and cite the tool in the reference list.

### 2.12 Plagiarism and similarity screening

- "IEEE defines plagiarism as the use of someone else's work (for example, use of text, prior ideas, processes, results, or algorithms) without explicitly acknowledging the original author and/or source." (PSPB Operations Manual 8.2.1, quoted on the submission-policies page.)
- TCSS: "Articles will be screened for plagiarism before acceptance." IEEE Access: "Each article submitted to IEEE Access is scanned for plagiarism, including similarity to an author's own work."
- **CrossCheck threshold:** no IEEE-wide percentage is published on the pages read, and crosscheck.ieee.org did not respond: **UNVERIFIED**. The only official number found is TAI's: "Similarity index does not exceed 25% excluding bibliography and preprints of the same paper". A 30% overall and 10% single-source figure is quoted by individual IEEE conference sites; treat it as informal.
- Consequence for this paper: the Zenodo preprint will match strongly. Disclose it in the cover letter and at submission ("Authors submitting articles must disclose whether there are prior publications ... They must also include information that very clearly states how the new submission differs").

---

## 3. ACM and AAAI/ICWSM norms

### 3.1 ACM

- **Template:** "acmart.cls, the official ACM Primary article template for LaTeX" (version 2.22, updated 2 December 2026). Journals use `acmsmall`; conferences use `sigconf`. Source: https://www.acm.org/publications/proceedings-template . FAccT review format: `\documentclass[manuscript,screen,review,anonymous]{acmart}`, single column.
- **CCS concepts:** ACM papers carry CCS concepts and keywords generated with the ACM Computing Classification System tool at https://dl.acm.org/ccs (page not reachable today; requirement stated from the template, **UNVERIFIED** on a policy page).
- **Generative AI (ACM Policy on Authorship FAQ):** "Yes, the use of such tools is permitted". Research use: "the specific use(s) of AI tools must be described in detail in the methods section of the Work." Writing use: "When using Artificial Intelligence to assist with writing an ACM submission, ACM no longer requires the disclosure of information regarding the use of AI". "generative AI software tools cannot be listed as authors on ACM Works under any conditions." Source: https://www.acm.org/publications/policies/frequently-asked-questions
- **Individual ACM venues are stricter.** FAccT 2027: "All authors must include a Generative AI Usage Statement"; "If you did not use generative AI in the writing of the paper, you must still include this statement in the Endmatter"; "Failure to disclose the use of generative AI tools is grounds for desk rejection." Source: https://facctconference.org/2027/authorguide.html
- **FAccT endmatter:** Generative AI Usage Statement (required), and optionally author contributions, acknowledgements, conflicts of interest, ethical considerations and adverse impacts statement, positionality statement. "These sections are not meant for the discussion of limitations of your methodology, which should be addressed in the main body of the paper."

### 3.2 AAAI / ICWSM

- **Format:** AAAI two-column, US Letter; AAAI Author Kit https://aaai.org/authorkit27/ . Author-date citations in AAAI style.
- **Paper checklist (mandatory):** placed after the references and before appendices, unaltered. Template: https://drive.google.com/file/d/1ELt0Y2SDNMGQrXjJCBx5PTO9zbpbDakt/view . Items the paper must be able to answer "Yes" to, with a section pointer:
  - 1(b) "Do your main claims in the abstract and introduction accurately reflect the paper's contributions and scope?"
  - 1(c) "Do you clarify how the proposed methodological approach is appropriate for the claims made?"
  - 1(d) "Do you clarify what are possible artifacts in the data used, given population-specific distributions?"
  - 1(e) "Did you describe the limitations of your work?"
  - 1(f), 1(g) negative societal impacts and potential misuse.
  - 4(a) code, data and instructions to reproduce; 4(b) training details and splits; 4(c) "Did you report error bars"; 4(d) compute; 4(e) "Do you justify how the proposed evaluation is sufficient and appropriate to the claims made?"; 4(f) "Do you discuss what is "the cost" of misclassification and fault (in)tolerance?"
  - 5(a) to 5(g) on existing assets: cite creators, state licences, consent, personally identifiable information, FAIR, datasheet.
- **Ethics:** the checklist doubles as the broader-impact and ethics statement; authors "may supplement the checklist with a brief discussion". Funding and competing interests go in the Acknowledgments of the camera-ready only.
- **AI:** disclose any generative AI use in the Acknowledgements; spell-check, translation and reference managers are exempt; "When in doubt, disclose".

---

## 4. How reviewers score

### 4.1 IEEE journals

Generic IEEE criteria ("What are editors and reviewers looking for?"):
- "Scope: Is the article appropriate for this publication?"
- "Novelty: Is this original material distinct from previous publications?"
- "Validity: Is the study well designed and executed?"
- "Data: Are the data reported, analyzed, and interpreted correctly?"
- "Clarity: Are the ideas expressed clearly, concisely, and logically?"
- "Compliance: Are all ethical and journal requirements met?"
- "Advancement: Is this a significant contribution to the field?"

Source: https://journals.ieeeauthorcenter.ieee.org/submit-your-article-for-peer-review/about-the-peer-review-process/

IEEE Access reviewer form questions:
- "Does the paper contribute to the body of knowledge?"
- "Is the subject matter presented in a comprehensive manner?"
- "Are the references provided applicable and sufficient?"
- "Are there references that are not appropriate for the topic being discussed?"

Reviewers also "Judge if the study is well-designed and executed, and if the data provided is sufficient to support the conclusion." Useful for this paper: "IEEE Access articles are not necessarily expected to have a high level of novelty, but they should be distinct from previous publications and technically sound." Source: https://ieeeaccess.ieee.org/reviewers/reviewer-guidelines/

The TCSS-specific review form sits inside the submission system and was not found on a public page: **UNVERIFIED**. TAI's guidance to authors shows what its reviewers check: "A clear hypothesis needs to be established"; "Appropriate statistical tests of significance should be used before making any claim"; "Claims should be scientifically sound, driven from the analysis, and should not exaggerate the findings."

### 4.2 ICWSM

No public reviewer form was found for 2027: **UNVERIFIED**. The mandatory paper checklist (3.2) is the best available proxy, together with the scope test that work must "speak to research questions of societal relevance".

### 4.3 FAccT

Sample reviewer form (2025): https://facctconference.org/2025/rform.html . Fields: Summary of Contribution; Quality; Clarity; Originality; Significance and Impact; Relevance (5-point); Overall Merit (7-point, "must reject" to "must accept"); Confidence; Ethical Issues.
- Quality: "The claims are well and clearly supported by theoretical analysis, evidence, argument, and/or experimental results." "The authors are careful and transparent about evaluating both the strengths and limitations of their work." "The research holistically considers the sociotechnical nature of the studied systems."
- Clarity: "The submission adequately informs the reader about both the research results and how the research was conducted."
- Originality: "A submission does not need to be novel along every dimension as long as the primary contribution is original."
- Significance: "provide insights relevant to practitioners, policy makers, and/or academia."

The 2027 reviewer guide adds "Potential for impact: potential to influence academic disciplines, public discourse, policy, or real-world systems." Source: https://facctconference.org/2027/rguide.html

### 4.4 NeurIPS (reference standard)

Source: https://neurips.cc/Conferences/2026/ReviewerGuidelines . Four criteria:
- **Quality:** "Is the submission technically sound? Are claims well supported (e.g., by theoretical analysis or experimental results)? ... Are the authors careful and honest about evaluating both the strengths and weaknesses of their work?"
- **Clarity:** "A superbly written paper provides enough information for an expert reader to reproduce its results."
- **Significance:** "Does it advance our understanding/knowledge on the topic in a demonstrable way? Does it provide unique data, unique conclusions about existing data, or a unique theoretical or experimental approach?"
- **Originality:** "originality does not necessarily require introducing an entirely new method. Rather, a work that provides novel insights by evaluating existing methods ... is also equally valuable."

Negative-results guidance, which applies directly to the forecaster and intrusion-detector findings:
- "it is important that the negative result not be simply an empirical observation that some experiment did not turn out as expected or hoped. It is important that a negative result be grounded in deeper analysis".
- "The negative result should be informative in changing how the community addresses a question".
- "The negative result must be surprising or unexpected in some way - that is, it should run counter to a popularly held understanding."
- "A Negative Results paper need not identify a path to mitigate the negative finding".

NeurIPS paper checklist items worth meeting in any venue (https://neurips.cc/public/guides/PaperChecklist): Claims; Limitations ("The authors are encouraged to create a separate "Limitations" section"); Experimental Result Reproducibility; Open Access to Data and Code; Experimental Setting/Details; Experiment Statistical Significance ("error bars, confidence intervals, or statistical significance tests, at least for the experiments that support the main claims"); Compute Resources; Code of Ethics; Broader Impacts; Licenses; Declaration of LLM usage.

### 4.5 TMLR

Reviewer form: "Summary of contributions"; "Are the claims made in the submission supported by accurate, convincing and clear evidence?"; "Would at least some individuals in TMLR's audience be interested in knowing the findings of this paper?"; "Requested changes"; "Broader impact concerns". Source: https://jmlr.org/tmlr/reviewer-guide.html

### 4.6 What this means for the manuscript

| Criterion | Where it must be visible |
|---|---|
| Scope | First paragraph: state the audience (trust and safety engineers, auditors, regulators) and tie it to the venue's scope words |
| Novelty / originality | A paragraph on what the known-answer audit adds beyond the earlier preprint and beyond Kapoor and Narayanan, Arp et al. |
| Validity / soundness | Planted-answer benchmark, per-component tests, trivial baselines, bootstrap intervals, the prospective forward test |
| Data | Corpus table (sizes 0.1M to 1.1M comments, dates, licences), split definitions, leakage checks |
| Clarity | One running example, one summary table of findings per system |
| Limitations | Separate section; two systems only; one platform; forward-test duration |
| Significance | The checklist, plus the mapping to EU DSA, EU AI Act and NIST AI RMF audit duties |
| Reproducibility | Code and data statement with DOIs; seeds; compute |
| Ethics / compliance | Public-data statement, privacy handling, AI-use disclosure, preprint disclosure |

---

## 5. What accepted papers of this type look like

Abstract word counts and section headings come from the arXiv versions (HTML renderings at ar5iv.labs.arxiv.org); page ranges and published reference counts come from Crossref or the publisher page. Where the published version may differ from the arXiv version, that is noted.

### 5.1 Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science" (Patterns, 2023)

- Source: arXiv 2207.07048 (https://arxiv.org/abs/2207.07048); Patterns 4(9), article 100804, DOI 10.1016/j.patter.2023.100804.
- Abstract: 266 words (arXiv).
- Sections: 1 Overview; 2 Evidence of a reproducibility crisis; 3 Model info sheets for detecting and preventing leakage; 4 A case study of civil war prediction; 5 Beyond leakage: enhancing the reproducibility of ML-based science; 6 Conclusion. Appendices A to C (terminology, materials and methods, the model info sheet).
- References: 104 (published, Crossref); 113 entries in the arXiv version.
- Pages: single article number in Patterns; page count **UNVERIFIED**.
- Contributions: stated as a numbered list in the overview: "We make three main contributions: 1) A survey and taxonomy of reproducibility issues due to leakage."
- Limitations: a dedicated subsection, "Limitations of model info sheets".
- Pattern to copy: survey of the problem, then an artefact (the info sheet), then one deep case study.

### 5.2 Arp et al., "Dos and Don'ts of Machine Learning in Computer Security" (USENIX Security 2022)

- Source: arXiv 2010.09470 (https://arxiv.org/abs/2010.09470); proceedings pages 3971 to 3988 (18 pages), https://www.usenix.org/conference/usenixsecurity22/presentation/arp
- Abstract: 195 words.
- Sections: 1 Introduction; 2 Pitfalls in Machine Learning; 3 Prevalence Analysis; 4 Impact Analysis; 5 Limitations and Threats to Validity; 6 Related Work; 7 Conclusion. Appendices on pitfalls and prevalence.
- References: 147 (arXiv version).
- Contributions: numbered list ending the introduction: "In summary, we make the following contributions:".
- Limitations: its own numbered section, "Limitations and Threats to Validity".
- Pattern to copy: named pitfalls, how common they are, then experiments showing how much each one changes results. Closest model for the intrusion-detection case (99.7% in-distribution versus 31% on unseen days).

### 5.3 Ferrari Dacrema, Cremonesi and Jannach, "Are we really making much progress? A worrying analysis of recent neural recommendation approaches" (RecSys 2019)

- Source: arXiv 1907.06902 (https://arxiv.org/abs/1907.06902); DOI 10.1145/3298689.3347058; pages 101 to 109 (9 pages).
- Abstract: 214 words (arXiv API count).
- Sections: 1 Introduction; 2 Research Method; 3 Validation Against Baselines; 4 Discussion; 5 Summary.
- References: 53.
- Contributions: in prose: "A first contribution of our work is therefore an assessment of the reproducibility level of current research in the area." "Our second contribution therefore lies in the identification of a potentially more far-reaching problem".
- Limitations: no separate section; handled in the Discussion.
- Pattern to copy: very short structure; the result (simple baselines win) is in the title and abstract.

### 5.4 Zeng, Chen, Zhang and Xu, "Are Transformers Effective for Time Series Forecasting?" (AAAI 2023)

- Source: arXiv 2205.13504 (https://arxiv.org/abs/2205.13504); DOI 10.1609/aaai.v37i9.26317; pages 11121 to 11128 (8 pages).
- Abstract: 213 words.
- Sections: 1 Introduction; 2 Preliminaries: TSF Problem Formulation; 3 Transformer-Based LTSF Solutions; 4 An Embarrassingly Simple Baseline; 5 Experiments; 6 Conclusion and Future Work. Appendices A to D.
- References: 31 (arXiv version).
- Contributions: bulleted list: "To sum up, the contributions of this work include:".
- Limitations: none as a section; future work in the conclusion.
- Pattern to copy: the direct precedent for "a Temporal Fusion Transformer loses to a 14-day mean". Cite it and frame the forward test as a deployment-side confirmation.

### 5.5 Ribeiro, Wu, Guestrin and Singh, "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList" (ACL 2020)

- Source: arXiv 2005.04118 (https://arxiv.org/abs/2005.04118); DOI 10.18653/v1/2020.acl-main.442; pages 4902 to 4912 (11 pages).
- Abstract: 155 words.
- Sections: 1 Introduction; 2 CheckList; 3 Testing SOTA models with CheckList; 4 User Evaluation; 5 Related Work; 6 Conclusion.
- References: 27 (arXiv version).
- Contributions: stated in prose in the introduction; no bulleted list and no limitations section were found in the arXiv text.
- Pattern to copy: a methodology named in the title, shown on deployed commercial systems, with a matrix of capabilities by test types as the organising figure.

### 5.6 Di Marco, Cinelli, Alipour and Quattrociocchi, "Users Volatility on Reddit and Voat" (IEEE TCSS, 2024)

- Source: arXiv 2304.10827 (https://arxiv.org/abs/2304.10827); DOI 10.1109/TCSS.2024.3379318; IEEE TCSS 11(5), pages 5871 to 5879 (9 pages).
- Abstract: 155 words (arXiv).
- Sections: I. Introduction; II. Related Works; III. Materials and Methods; IV. Results and Discussions; V. Conclusions.
- References: 71 (published, Crossref); 48 in the arXiv v1.
- Contributions: framed as three research questions (RQ1 to RQ3) in the introduction, not as a bullet list. No limitations section in the arXiv version.
- Pattern to copy: this is what a TCSS Reddit measurement paper looks like: 9 pages, five sections, research questions up front, about 215 million comments.

### 5.7 Botzer, Gu and Weninger, "Analysis of Moral Judgment on Reddit" (IEEE TCSS, 2023)

- Source: arXiv 2101.07664 (https://arxiv.org/abs/2101.07664); DOI 10.1109/TCSS.2022.3160677; IEEE TCSS 10(3), pages 947 to 957 (11 pages).
- Abstract: 135 words (arXiv).
- Sections: 1 Introduction; 2 Methodology; 3 Analysis of Moral Judgement; 4 Assigning Judgements to Users; 5 Conclusions.
- References: 44 (published, Crossref); 29 in the arXiv version.
- Contributions: four research questions (RQ1 to RQ4) followed by "In summary, we find that ...".

### 5.8 IEEE TTS example

Nagpal, Singh, Singh, Vatsa and Ratha, "In-Group Bias in Deep Learning-Based Face Recognition Models Due to Ethnicity and Age", IEEE TTS 4(1), pages 54 to 67 (14 pages), 2023, 69 references (Crossref, DOI 10.1109/TTS.2023.3241010). This is an empirical audit of deployed-style models. The abstract and headings of the published version were not accessible: **UNVERIFIED**. An earlier preprint by the same group (arXiv 1904.01219, "Deep Learning for Face Recognition: Pride or Prejudiced?") has a 217-word abstract and sections 1 Introduction; 2 Experiments and Protocols; 3 Does Deep Learning Encode Race-specific Information?; 4 Does Deep Learning Encode Age-specific Information?; 5 Conclusion, with a "Research Contributions" subsection. Whether that preprint is the same paper is an inference.

### 5.9 Summary of the pattern

| Paper | Abstract words | Top-level sections | References | Pages | Contributions | Limitations |
|---|---|---|---|---|---|---|
| Kapoor and Narayanan 2023 | 266 | 6 + 3 appendices | 104 | UNVERIFIED | Numbered list | Dedicated subsection |
| Arp et al. 2022 | 195 | 7 + 2 appendices | 147 | 18 | Numbered list | Dedicated section |
| Dacrema et al. 2019 | 214 | 5 | 53 | 9 | Prose | In Discussion |
| Zeng et al. 2023 | 213 | 6 + 4 appendices | 31 | 8 | Bulleted list | None |
| Ribeiro et al. 2020 | 155 | 6 | 27 | 11 | Prose | None |
| Di Marco et al. 2024 (TCSS) | 155 | 5 | 71 | 9 | Research questions | None |
| Botzer et al. 2023 (TCSS) | 135 | 5 | 44 | 11 | Research questions | None |

Takeaways: abstracts run 135 to 266 words; five to seven top-level sections; the finding is stated in the abstract with numbers; contributions are listed explicitly in the two papers closest to this one (Kapoor and Narayanan; Arp et al.), and both give limitations their own heading. Reference counts range from 27 to 147; the two IEEE TCSS papers have 44 and 71.

---

## 6. Format rules the manuscript must follow (IEEE target)

1. Template: IEEE two-column. For TCSS use `\documentclass[journal]{IEEEtran}` from the IEEE Template Selector. For TTS use the journal's Word template (LaTeX is refused). For IEEE Access use the IEEE Access template and submit source plus PDF.
2. Length: 10 pages including references, biographies, figures and tables for a free submission to TCSS or TTS. TCSS hard maximum 12 pages. TTS maximum 20 pages at $200 per extra page. The current 8,000 to 10,000 words will not fit in 10 IEEE pages with figures; plan a cut to about 7,000 words of body text or move detail to supplementary material (my estimate; check by compiling in the template).
3. Title: specific, no "novel" or "new", no symbols.
4. Abstract: one paragraph, 150 to 250 words, self-contained, no abbreviations, footnotes, references or equations; state both headline numbers in words and digits.
5. Index Terms: 3 to 5 terms, standard IEEE Thesaurus terms where possible.
6. Sections: I. Introduction (ending with a numbered contribution list); II. Related Work; III. Audit Method; IV. Case Study A (Reddit pipeline); V. Case Study B (intrusion detector); VI. Discussion (lessons, regulatory mapping); VII. Limitations and Threats to Validity; VIII. Conclusion; Acknowledgment; References; biographies.
7. References: numbered in square brackets in order of first citation, IEEE style, `IEEEtran.bst`; check none are retracted.
8. Figures: vector PDF or EPS, or PNG/TIFF at more than 300 dpi (600 dpi for line art); 3.5 in or 7.16 in wide; readable in greyscale; colour is free online.
9. First footnote: funding (or "no funding"), corresponding author, thesis note if the work is part of a final-year project.
10. Acknowledgment: AI-use disclosure naming the tool, the sections and the level of use.
11. ORCID for every author; public and populated for IEEE Access.
12. Data and code availability paragraph with DOIs.
13. Preprint: disclose the Zenodo record at submission and in the cover letter; add the IEEE notice to the preprint's first page; explain how the submission differs from the preprint.
14. Cover letter: prior posting, differences from the preprint, any prior rejections.

If the target is ICWSM instead: AAAI two-column, 11 pages including references, anonymized, completed paper checklist after the references, AI disclosure in Acknowledgements, do not cite the Zenodo preprint as your own.

If the target is JOTS instead: any format at first submission, anonymized, no word limit; Chicago author-date and the journal template at revision; Data Availability Statement on acceptance.

---

## 7. Items that could not be verified

- HEC HJRS category of every journal (site returned 503).
- Whether Zenodo counts as an IEEE PSPB-approved preprint server.
- TTS: review model, time to first decision, acceptance rate, and which Web of Science index it is in.
- TCSS: Scopus/WoS indexing, acceptance rate, the journal's own review form, and the open-access fee (two official figures: $2,150 and $2,800).
- TAI: time to decision, acceptance rate, indexing.
- IEEE OJ-CS: scope, review model, time to decision.
- IEEE CrossCheck similarity thresholds.
- IEEE CRediT requirements per journal.
- ACM TSC and ACM JRC: all journal-specific rules. ACM CSCW/PACM HCI: page limits, anonymity, timing. ACM APC prices for 2027. Whether Bahria University is in ACM Open.
- ASONAM 2027 research deadline and fees; IEEE BigData 2027 (no call yet); ICWSM 2027 registration fee; FAccT 2028 dates; AIES 2027; ICBINB 2027.
- JOTS: next peer-review deadline, explicit preprint policy, indexing.
- EPJ Data Science: preprint policy, acceptance rate. PeerJ Computer Science: scope, review model, preprint policy.
- TMLR and DMLR: indexing; DMLR fees.
- Page count of Kapoor and Narayanan in Patterns; abstract and headings of the published IEEE TTS example.
