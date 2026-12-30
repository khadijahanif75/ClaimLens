# Run on a GPU (Google Colab). Finds candidate English claims for every Urdu claim.
import re
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import PROCESSED, SEED

THRESHOLD = 0.65
OUTPUT = "urdu_english_links_065.csv"

en = pd.read_csv(PROCESSED / "english.csv")
ur = pd.read_csv(PROCESSED / "urdu.csv")

model = SentenceTransformer("sentence-transformers/LaBSE")
en_vec = model.encode(en.claim_text.tolist(), batch_size=128,
                      normalize_embeddings=True, show_progress_bar=True)
ur_vec = model.encode(ur.claim_text.tolist(), batch_size=128,
                      normalize_embeddings=True, show_progress_bar=True)

# Best English match for every Urdu claim
index, score = [], []
for start in range(0, len(ur_vec), 1000):
    s = ur_vec[start:start + 1000] @ en_vec.T
    index.extend(s.argmax(axis=1))
    score.extend(s.max(axis=1))


def numbers(text):
    return {n.replace(",", "") for n in re.findall(r"\d[\d,]*\d", str(text))}


links = pd.DataFrame({
    "record_id": ur.record_id,
    "urdu_text": ur.claim_text,
    "fact_check_id": en.fact_check_id.values[index],
    "english_text": en.claim_text.values[index],
    "score": np.round(score, 3),
})

has_number = links.urdu_text.map(lambda t: bool(numbers(t)))
same_number = np.array([bool(numbers(u) & numbers(e))
                        for u, e in zip(links.urdu_text, links.english_text)])
print("Number match before filtering:", round(float(same_number[has_number].mean()), 3))

# If both claims contain numbers, at least one number must be the same
ok_numbers = [not numbers(u) or not numbers(e) or bool(numbers(u) & numbers(e))
              for u, e in zip(links.urdu_text, links.english_text)]
links = links[(links.score >= THRESHOLD) & np.array(ok_numbers)]
links = links.sort_values("score", ascending=False).drop_duplicates("fact_check_id")

links.to_csv(PROCESSED / OUTPUT, index=False, encoding="utf-8-sig")
print("Urdu claims:", len(ur), "| accepted links:", len(links))