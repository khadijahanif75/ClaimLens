import sys
import pandas as pd
from src.common import EVAL, load_split, language_pairs, bm25_search, metrics

split = sys.argv[1] if len(sys.argv) > 1 else "dev"
data, queries = load_split(split)

rows = []
for q_lang, c_lang in language_pairs():
    q = queries[queries.language == q_lang]
    corpus = data[data.language == c_lang]
    ids = corpus.group_id.values
    ranked = bm25_search(corpus.claim_text.tolist(), q.claim_text.tolist(), top_k=10)
    rows.append({"query": q_lang, "corpus": c_lang,
                 **metrics([ids[r] for r in ranked], q.group_id)})

report = pd.DataFrame(rows)
report.to_csv(EVAL / f"bm25_{split}.csv", index=False)
print(report.to_string(index=False))