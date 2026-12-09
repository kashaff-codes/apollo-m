"""
Check C5 with human labels: draw the labelling sample and build the offline labelling page.

Population: the comments of the blind forward test (1-5 September 2026, 39 communities), already scored by the deployed
classifier (data/forward_test/scored_comments.csv). The design mirrors scripts/local/torrent_2026_08/label_sample.py:
three score bands (low < 0.1 <= mid < 0.6 <= high), 100 comments each, spread evenly over communities with a seeded
draw, the remainder of each band drawn at random. The labeller sees the first 512 characters, which is what the model
scored, and the community name. The page never contains a score or a band, and the order is shuffled.

Writes
  data/label_study/sample_scored.csv   id, subreddit, band, toxicity_score, body        (gitignored: comment text)
  data/label_study/label_tool.html     the labelling page: id, subreddit, body only      (gitignored: comment text)
  docs/paper_v2/labelling/design.json  seed, band populations and sample sizes           (committed; no text, no ids)

    py scripts/label_study/make_label_tool.py
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "forward_test"
OUT = ROOT / "data" / "label_study"
PUB = ROOT / "docs" / "paper_v2" / "labelling"
CORPUS = "rc_2026_08"
SEED = 20261209
N = 300
BANDS = ((0.0, 0.1, "low"), (0.1, 0.6, "mid"), (0.6, 1.0000001, "high"))
CHARS = 512


def band_of(s: float) -> str:
    for lo, hi, name in BANDS:
        if lo <= s < hi:
            return name
    raise ValueError(s)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    PUB.mkdir(parents=True, exist_ok=True)
    if (OUT / "sample_scored.csv").exists() and "--redraw" not in sys.argv:
        smp = pd.read_csv(OUT / "sample_scored.csv", dtype={"id": str}, keep_default_na=False)
        print("reusing the existing sample (pass --redraw to draw again; labels already made would no longer match)")
    else:
        pool = pd.read_csv(RAW / "scored_comments.csv", dtype={"id": str})
        pool = pool[pool["corpus"] == CORPUS].drop_duplicates("id").reset_index(drop=True)
        pool["band"] = pool["toxicity_score"].map(band_of)
        rng = np.random.default_rng(SEED)
        per_band = N // len(BANDS)
        picks: list[int] = []
        for _, _, name in BANDS:
            b = pool[pool["band"] == name]
            subs = sorted(b["subreddit"].unique())
            k = per_band // len(subs)
            chosen: list[int] = []
            for s in subs:
                ids = b.index[b["subreddit"] == s].to_numpy()
                chosen.extend(rng.choice(ids, size=min(k, len(ids)), replace=False).tolist())
            rest = np.setdiff1d(b.index.to_numpy(), np.array(chosen, dtype=b.index.dtype))
            chosen.extend(rng.choice(rest, size=per_band - len(chosen), replace=False).tolist())
            picks.extend(chosen)
        smp = pool.loc[picks].copy()
        want = set(smp["id"])
        text: dict[str, str] = {}
        for p in sorted((RAW / "raw" / CORPUS).glob("*.json")):
            for c in json.loads(p.read_text(encoding="utf-8")):
                if c["id"] in want and c["id"] not in text:
                    text[c["id"]] = str(c.get("body") or "").strip()[:CHARS]
        smp["body"] = smp["id"].map(text)
        assert smp["body"].notna().all() and (smp["body"].str.len() > 0).all(), "text missing for sampled ids"
        assert len(smp) == N and smp["id"].is_unique
        smp[["id", "subreddit", "band", "toxicity_score", "body"]].to_csv(OUT / "sample_scored.csv", index=False)
        design = {"corpus": CORPUS, "days": sorted(pool["date"].unique().tolist()), "seed": SEED, "n": N,
                  "bands": [list(b) for b in BANDS], "chars_shown": CHARS,
                  "population": int(len(pool)), "population_per_band": pool["band"].value_counts().to_dict(),
                  "sample_per_band": smp["band"].value_counts().to_dict(),
                  "subreddits_in_sample": int(smp["subreddit"].nunique()),
                  "sample_sha256": hashlib.sha256("\n".join(sorted(smp["id"])).encode()).hexdigest()}
        (PUB / "design.json").write_text(json.dumps(design, indent=2), encoding="utf-8")
        print(json.dumps(design, indent=2))

    blind = smp[["id", "subreddit", "body"]].sample(frac=1, random_state=SEED).to_dict("records")
    sample_id = hashlib.sha256("\n".join(sorted(smp["id"])).encode()).hexdigest()[:12]
    html = (Path(__file__).with_name("label_tool_template.html").read_text(encoding="utf-8")
            .replace("/*DATA*/[]", json.dumps(blind, ensure_ascii=False).replace("</", "<\\/"))
            .replace("SAMPLE_ID_HERE", sample_id))
    (OUT / "label_tool.html").write_text(html, encoding="utf-8")
    print(f"wrote {OUT / 'label_tool.html'} ({len(blind)} comments, sample {sample_id})")


if __name__ == "__main__":
    main()
