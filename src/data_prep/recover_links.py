import pandas as pd
from sentence_transformers import SentenceTransformer
from src.common import PROCESSED, SEED

en = pd.read_csv(PROCESSED / "english.csv")
links = pd.read_csv(PROCESSED / "urdu_english_links_065.csv")
strong = links[links.score >= 0.75]
weak = links[links.score < 0.75].copy()

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-mpnet-base-v2")
en_vec = model.encode(en.claim_text.tolist(), batch_size=128, normalize_embeddings=True, show_progress_bar=True)
ur_vec = model.encode(weak.urdu_text.tolist(), batch_size=128, normalize_embeddings=True, show_progress_bar=True)

best = []
for start in range(0, len(ur_vec), 500):
    best.extend((ur_vec[start:start + 500] @ en_vec.T).argmax(axis=1))
recovered = weak[en.fact_check_id.values[best] == weak.fact_check_id.values]

# Test the rule on the 200 hand-labelled pairs
checked = pd.read_csv(PROCESSED / "link_check_low_200_checked.csv")
kept = checked.merge(recovered[["record_id", "fact_check_id"]], on=["record_id", "fact_check_id"])
print("Recovered links:", len(recovered))
print("Labelled pairs kept:", len(kept), "| precision:", round(float(kept.correct.mean()), 3))

pd.concat([strong, recovered]).drop_duplicates("fact_check_id").to_csv(
    PROCESSED / "urdu_english_links_expanded.csv", index=False)
recovered.sample(min(100, len(recovered)), random_state=SEED).assign(correct="").to_csv(
    PROCESSED / "recovered_check_100.csv", index=False, encoding="utf-8-sig")