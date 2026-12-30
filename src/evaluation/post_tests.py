import sys
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import FINAL, EVAL, ROOT, SEED, metrics

path = EVAL / "handmade_posts.csv"
if not path.exists():
    wide = pd.read_csv(FINAL / "groups_wide.csv")
    sample = wide[wide.split == "test"].sample(90, random_state=SEED)[["group_id", "english"]]
    sample["language"] = ["english", "urdu", "roman_urdu"] * 30
    sample.assign(post="").to_csv(path, index=False, encoding="utf-8-sig")
    sys.exit("Fill the 'post' column in evaluation/handmade_posts.csv, then run again.")

posts = pd.read_csv(path).dropna(subset=["post"])
data = pd.read_csv(FINAL / "claims_long.csv")
vectors = np.load(FINAL / "claim_vectors_ft.npy")
model = SentenceTransformer(str(ROOT / "models" / "e5-claimlens"))
queries = model.encode(["query: " + t for t in posts.post], normalize_embeddings=True)

ranked = []
for q in queries:
    scores = pd.Series(vectors @ q).groupby(data.group_id).max()
    ranked.append(scores.nlargest(10).index.tolist())

for language, part in posts.reset_index(drop=True).groupby("language"):
    print(language, metrics([ranked[i] for i in part.index], part.group_id))