import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.feature_extraction.text import CountVectorizer

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FINAL = ROOT / "data" / "final"
EVAL = ROOT / "evaluation"
for folder in (PROCESSED, FINAL, EVAL):
    folder.mkdir(parents=True, exist_ok=True)

LANGS = ["english", "urdu", "roman_urdu"]
SEED = 42


def normalize(text):
    return re.sub(r"\s+", " ", str(text)).strip()


def match_key(text):
    return re.sub(r"[\W_]+", "", str(text).lower())


def bm25_matrix(corpus, k1=1.5, b=0.75):
    vectorizer = CountVectorizer(token_pattern=r"(?u)\b\w+\b")
    tf = vectorizer.fit_transform(corpus).astype(np.float32).tocsr()
    lengths = np.asarray(tf.sum(axis=1)).ravel()
    df = np.bincount(tf.indices, minlength=tf.shape[1])
    idf = np.log(1 + (tf.shape[0] - df + 0.5) / (df + 0.5))
    rows = np.repeat(np.arange(tf.shape[0]), np.diff(tf.indptr))
    norm = k1 * (1 - b + b * lengths[rows] / lengths.mean())
    tf.data = tf.data * (k1 + 1) / (tf.data + norm)
    return vectorizer, (tf @ sparse.diags(idf)).tocsr()


def bm25_search(corpus, queries, top_k=100):
    vectorizer, matrix = bm25_matrix(corpus)
    query_matrix = vectorizer.transform(queries)
    query_matrix.data[:] = 1
    ranked = []
    for start in range(0, len(queries), 500):
        scores = (query_matrix[start:start + 500] @ matrix.T).toarray()
        for row in scores:
            order = np.argsort(-row, kind="stable")[:top_k]
            ranked.append(order[row[order] > 0])  # zero score means no match
    return ranked


def metrics(ranked_ids, gold_ids):
    ranks = []
    for ids, gold in zip(ranked_ids, gold_ids):
        ids = list(ids)[:10]
        ranks.append(ids.index(gold) + 1 if gold in ids else 0)
    ranks = np.array(ranks)
    return {
        "queries": len(ranks),
        "recall@1": round(float(np.mean(ranks == 1)), 3),
        "recall@5": round(float(np.mean((ranks > 0) & (ranks <= 5))), 3),
        "recall@10": round(float(np.mean(ranks > 0)), 3),
        "mrr@10": round(float(np.mean([1 / r if r else 0 for r in ranks])), 3),
    }


def load_split(split):
    data = pd.read_csv(FINAL / "claims_long.csv")
    return data, data[data.split == split]


def language_pairs():
    return [(q, c) for q in LANGS for c in LANGS if q != c]