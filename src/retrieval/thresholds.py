import numpy as np
import pandas as pd
from src.common import FINAL

data = pd.read_csv(FINAL / "claims_long.csv")
claim_vec = np.load(FINAL / "claim_vectors_ft.npy")
query_vec = np.load(FINAL / "query_vectors_ft.npy")
groups = data.group_id.values

found, missing = [], []
for i in data.index[data.split == "dev"]:
    scores = claim_vec @ query_vec[i]
    same = groups == groups[i]
    others = same.copy()
    others[i] = False                       # exclude the query itself
    found.append(scores[others].max())      # correct claim is in the data
    missing.append(scores[~same].max())     # as if the claim were not in the data

found, missing = np.array(found), np.array(missing)
for t in [0.45, 0.50, 0.55, 0.60, 0.65, 0.70]:
    print(f"threshold {t:.2f} | correct kept: {np.mean(found >= t):.3f}"
          f" | unknown rejected: {np.mean(missing < t):.3f}")