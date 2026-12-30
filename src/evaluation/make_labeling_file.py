import sys
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import FINAL, EVAL, ROOT, SEED

out = EVAL / "post_labeling.csv"
if out.exists():
    sys.exit("post_labeling.csv already exists. Not overwriting your labels.")

# Clean: remove duplicates and very short posts
posts = pd.read_csv(EVAL / "post_matches.csv")[["post_id", "language", "text_clean"]]
posts = posts.drop_duplicates(subset="text_clean")
posts = posts[posts.text_clean.str.split().str.len() >= 8]

# Random sample: 67 posts per language (201 total)
posts = posts.groupby("language").sample(67, random_state=SEED)

data = pd.read_csv(FINAL / "claims_long.csv")
english = pd.read_csv(FINAL / "groups_wide.csv").set_index("group_id")["english"]
vectors = np.load(FINAL / "claim_vectors_ft.npy")
model = SentenceTransformer(str(ROOT / "models" / "e5-claimlens"))
queries = model.encode(["query: " + t for t in posts.text_clean], normalize_embeddings=True)

rows = []
for post, q in zip(posts.itertuples(), queries):
    scores = pd.Series(vectors @ q).groupby(data.group_id).max().nlargest(10)
    for rank, (group_id, score) in enumerate(scores.items(), start=1):
        rows.append({"post_id": post.post_id, "language": post.language,
                     "post": post.text_clean, "rank": rank, "group_id": group_id,
                     "claim": english[group_id], "score": round(float(score), 3),
                     "is_match": "", "note": ""})

pd.DataFrame(rows).to_csv(out, index=False, encoding="utf-8-sig")
print(f"Saved {len(posts)} posts to {out}")
