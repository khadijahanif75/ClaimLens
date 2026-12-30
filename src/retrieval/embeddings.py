#Ran on colab
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import FINAL

data = pd.read_csv(FINAL / "claims_long.csv")
model = SentenceTransformer("intfloat/multilingual-e5-base")

claim_vectors = model.encode(["passage: " + t for t in data.claim_text], batch_size=64,
                             normalize_embeddings=True, show_progress_bar=True)
np.save(FINAL / "claim_vectors.npy", claim_vectors)

query_vectors = model.encode(["query: " + t for t in data.claim_text], batch_size=64,
                             normalize_embeddings=True, show_progress_bar=True)
np.save(FINAL / "query_vectors.npy", query_vectors)

print("Rows:", len(data))
print("Claim vectors:", claim_vectors.shape)
print("Query vectors:", query_vectors.shape)