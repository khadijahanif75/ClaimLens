import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import RAW, FINAL, EVAL, ROOT, SEED

posts = pd.read_csv(RAW / "posts.csv", encoding="utf-8-sig")
text = posts.text_clean.fillna("").astype(str)
broken = text.str.count(r"\?") / text.str.len().clip(lower=1) > 0.2
posts = posts[~broken & (text.str.split().str.len() >= 8)]
# Random sample of up to 2000 posts per language (CPU run)
posts = posts.sample(frac=1, random_state=SEED).groupby("language").head(2000).reset_index(drop=True)
print(posts.language.value_counts())

claims = pd.read_csv(FINAL / "claims_long.csv")
vectors = np.load(FINAL / "claim_vectors_ft.npy")
model = SentenceTransformer(str(ROOT / "models" / "e5-claimlens"))
post_vec = model.encode(["query: " + t for t in posts.text_clean], batch_size=32,
                        normalize_embeddings=True, show_progress_bar=True)

best, score = [], []
for start in range(0, len(post_vec), 1000):
    s = post_vec[start:start + 1000] @ vectors.T
    best.extend(s.argmax(axis=1))
    score.extend(s.max(axis=1))

english = claims[claims.language == "english"].set_index("group_id").claim_text
posts["group_id"] = claims.group_id.values[best]
posts["matched_claim"] = english.loc[posts.group_id].values
posts["score"] = np.round(score, 3)
out = posts[["post_id", "language", "text_clean", "group_id", "matched_claim", "score"]]
out.to_csv(EVAL / "post_matches.csv", index=False, encoding="utf-8-sig")

review = out[out.score >= 0.55].copy()
review["band"] = np.where(review.score >= 0.65, "match", "possible")
sample = review.sample(frac=1, random_state=SEED).groupby(["language", "band"]).head(50)
sample.assign(correct="").to_csv(EVAL / "post_check.csv", index=False, encoding="utf-8-sig")
print(review.groupby(["language", "band"]).size())