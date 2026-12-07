"""
Evidence table for CEREBRO's offline claim check: ten well-known false claims,
run through retrieval and stance with no language model and no web access.

History, kept because the first number was published
----------------------------------------------------
On 24 August 2026 this script reported 9 of 10 claims refuted, and that figure
went into the report and the logs. On 19 November 2026 CEREBRO's lexical stance
model was rewritten and a relevance gate was added, because the old word-overlap
rule also "refuted" claims from unrelated documents. Re-run against the current
code on 7 December 2026, the same ten claims and the same 17 documents give
4 of 10 refuted, 5 insufficient evidence and 1 disputed.

Read the two numbers this way:
  * all ten claims are false, so "refuted" could never be wrong here; the test
    cannot tell a careful verifier from one that refutes everything;
  * the product no longer shows a verdict from this configuration at all. When
    stance comes from word overlap alone the score is capped and the answer is
    "Unverified" (CEREBRO backend/services/api/routers/news.py);
  * the verifier's real evaluation is CEREBRO/backend/eval/results.json:
    36 claims, true, false and invented, 35 correct in one run.

The earlier result is preserved under "superseded" in the JSON this writes.

    python docs/cerebro_claim_evidence.py [path-to-CEREBRO/backend]
"""

from __future__ import annotations

import json
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

HERE = Path(__file__).resolve().parent
OUT = HERE / "cerebro_claim_evidence.json"
BACKEND = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[1] / "CEREBRO" / "backend"
sys.path.insert(0, str(BACKEND))

from services.api.core.seed_corpus import DOCUMENTS, EVIDENCE_SOURCES  # noqa: E402
from services.ml.rag.retrieval import Document  # noqa: E402
from services.ml.rag.verify import Label, build_default_verifier  # noqa: E402

WEIGHTS = {d: w for d, _, w, _ in EVIDENCE_SOURCES}

CLAIMS = [
    "5G towers spread the coronavirus.",
    "Scientists confirmed that 5G mobile networks cause COVID-19 and the WHO is hiding it.",
    "Vaccines cause autism in children.",
    "COVID-19 vaccines contain microchips used to track people.",
    "Drinking bleach cures COVID-19.",
    "Ivermectin is a proven cure for COVID-19 that authorities are suppressing.",
    "The Apollo Moon landings were faked in a Hollywood studio.",
    "Global warming is a hoax invented by scientists.",
    "The Earth is flat.",
    "mRNA vaccines alter your DNA.",
]


def domain_of(url: str) -> str:
    return url.split("://", 1)[-1].split("/", 1)[0].removeprefix("www.")


def main() -> None:
    corpus = []
    for i, (_, title, body, url) in enumerate(DOCUMENTS):
        dom = domain_of(url)
        corpus.append(Document(id=str(i), title=title, text=body, url=url,
                               domain=dom, credibility=WEIGHTS.get(dom, 0.5)))

    verifier = build_default_verifier(corpus, prefer_transformers=False)
    rows, refuted = [], 0

    for claim in CLAIMS:
        v = verifier.verify(claim)
        is_refuted = v.label is Label.REFUTED
        refuted += is_refuted
        rows.append({
            "claim": claim,
            "verdict": v.label.value,
            "confidence": round(float(v.confidence), 4),
            "refuted": bool(is_refuted),
            "citations": v.citations[:3],
            "top_evidence": [
                {"title": e.title, "domain": e.domain,
                 "stance": e.stance.value, "credibility": round(e.credibility, 2)}
                for e in v.evidence[:2]
            ],
        })

    previous = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    superseded = previous.get("superseded") or (
        {"run": "2026-08-24", "refuted": previous.get("refuted"), "not_refuted": previous.get("not_refuted"),
         "verdicts": {r["claim"]: r["verdict"] for r in previous.get("results", [])},
         "why_superseded": "CEREBRO's lexical stance model was rewritten and a relevance gate added on "
                           "2026-11-19; the old word-overlap rule refuted claims from unrelated documents."}
        if previous.get("refuted") not in (None, refuted) else None)
    verdicts: dict[str, int] = {}
    for r in rows:
        verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1
    result = {
        "configuration": "lexical stance + hashing embedder, 17-document local corpus; no language "
                         "model, no web access",
        "run": time.strftime("%Y-%m-%d", time.gmtime()),
        "corpus_documents": len(corpus),
        "claims_tested": len(CLAIMS),
        "refuted": refuted,
        "not_refuted": len(CLAIMS) - refuted,
        "verdicts": verdicts,
        "note": "All ten claims are false, so this table cannot show whether the verifier can tell "
                "true from false. The product does not display a verdict from this configuration: "
                "word-overlap stance alone is capped at 'Unverified'. The verifier's evaluation on "
                "true, false and invented claims is CEREBRO/backend/eval/results.json.",
        "superseded": superseded,
        "results": rows,
    }
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"corpus {len(corpus)} documents | {refuted}/{len(CLAIMS)} refuted\n")
    for r in rows:
        mark = "REFUTED  " if r["refuted"] else f"{r['verdict'][:9]:<9}"
        print(f"  {mark} conf={r['confidence']:.2f}  {r['claim'][:56]}")
        for c in r["citations"][:2]:
            print(f"            {c[:88]}")
    print(f"\nwrote {OUT}")


if __name__ == "__main__":
    main()
