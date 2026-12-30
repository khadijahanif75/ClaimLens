import argparse
import numpy as np
import pandas as pd
from src.common import FINAL, EVAL, load_split, language_pairs, bm25_search, metrics

parser = argparse.ArgumentParser(description="Evaluate dense and BM25 reciprocal-rank fusion retrieval.")
parser.add_argument("split", nargs="?", default="dev", choices=("dev", "test"))
parser.add_argument("--fine-tuned", action="store_true", help="Use the fine-tuned E5 vectors.")
args = parser.parse_args()
split = args.split
suffix = "_ft" if args.fine_tuned else ""
claim_name = "claim_vectors_ft.npy" if args.fine_tuned else "claim_vectors.npy"
query_name = "query_vectors_ft.npy" if args.fine_tuned else "query_vectors.npy"
data, queries = load_split(split)
claim_vec = np.load(FINAL / claim_name)
query_vec = np.load(FINAL / query_name)
assert len(data) == len(claim_vec) == len(query_vec), "Vectors do not match claims_long.csv"

rows, candidates = [], []
for q_lang, c_lang in language_pairs():
    q = queries[queries.language == q_lang]
    corpus = data[data.language == c_lang]
    ids = corpus.group_id.values

    sims = query_vec[q.index] @ claim_vec[corpus.index].T
    dense = [np.argsort(-s, kind="stable")[:100] for s in sims]
    sparse_hits = bm25_search(corpus.claim_text.tolist(), q.claim_text.tolist(), top_k=100)

    # Reciprocal Rank Fusion
    hybrid = []
    for d, s in zip(dense, sparse_hits):
        fused = {}
        for hits in (d, s):
            for rank, i in enumerate(hits):
                fused[i] = fused.get(i, 0) + 1 / (60 + rank + 1)
        hybrid.append(sorted(fused, key=fused.get, reverse=True)[:20])

    for name, ranked in [("dense", dense), ("hybrid", hybrid)]:
        rows.append({"method": name, "query": q_lang, "corpus": c_lang,
                     **metrics([ids[list(r)] for r in ranked], q.group_id)})

    for (_, row), hits in zip(q.iterrows(), hybrid):
        for i in hits:
            candidates.append((row.group_id, q_lang, c_lang, row.claim_text,
                               ids[i], corpus.claim_text.values[i]))

report = pd.DataFrame(rows)
report.to_csv(EVAL / f"hybrid_{split}{suffix}.csv", index=False)
pd.DataFrame(candidates, columns=["gold_id", "q_lang", "c_lang", "query", "cand_id", "cand_text"]).to_csv(
    EVAL / f"candidates_{split}{suffix}.csv", index=False, encoding="utf-8-sig")
print(report.to_string(index=False))
