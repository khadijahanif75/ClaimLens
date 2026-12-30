
import numpy as np
import pandas as pd
from sentence_transformers import CrossEncoder
from src.common import FINAL, EVAL, load_split, language_pairs, metrics

data, queries = load_split("dev")
claim_vec = np.load(FINAL / "claim_vectors_ft.npy")
query_vec = np.load(FINAL / "query_vectors_ft.npy")
model = CrossEncoder("BAAI/bge-reranker-v2-m3", max_length=256)

rows = []
for q_lang, c_lang in language_pairs():
    q = queries[queries.language == q_lang]
    corpus = data[data.language == c_lang]
    ids = corpus.group_id.values
    texts = corpus.claim_text.values

    sims = query_vec[q.index] @ claim_vec[corpus.index].T
    top = np.argsort(-sims, axis=1)[:, :20]
    pairs = [[query, texts[i]] for query, hits in zip(q.claim_text, top) for i in hits]
    scores = model.predict(pairs, batch_size=64, show_progress_bar=True).reshape(len(q), 20)
    reranked = [hits[np.argsort(-s)] for hits, s in zip(top, scores)]

    for name, ranked in [("dense", top), ("reranked", reranked)]:
        rows.append({"method": name, "query": q_lang, "corpus": c_lang,
                     **metrics([ids[r] for r in ranked], q.group_id)})

report = pd.DataFrame(rows)
report.to_csv(EVAL / "rerank_dev_ft.csv", index=False)
print(report.to_string(index=False))