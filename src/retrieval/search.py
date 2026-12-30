import sys
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import FINAL, ROOT

query = sys.argv[1]
data = pd.read_csv(FINAL / "claims_long.csv")
groups = pd.read_csv(FINAL / "groups_wide.csv").set_index("group_id")
vectors = np.load(FINAL / "claim_vectors_ft.npy")
model = SentenceTransformer(str(ROOT / "models" / "e5-claimlens"))

data["score"] = vectors @ model.encode("query: " + query, normalize_embeddings=True)
top = data.groupby("group_id").score.max().nlargest(5)

if top.iloc[0] < 0.55:
    print("No matching fact-check found.")
    sys.exit()
print("Closest fact-check found, please verify." if top.iloc[0] >= 0.65 else "Possible match, please verify.")

for rank, (group_id, score) in enumerate(top.items(), 1):
    row = groups.loc[group_id]
    print(f"\n{rank}. score={score:.3f} | {group_id}")
    print("   Claim:", row.english)
    print("   Article:", row.source_url)