import pandas as pd
from src.common import PROCESSED, FINAL, SEED

N_GROUPS = 10000

en = pd.read_csv(PROCESSED / "english.csv")
ur = pd.read_csv(PROCESSED / "urdu.csv")
ru = pd.read_csv(PROCESSED / "roman_urdu_grouped.csv")
links = pd.read_csv(PROCESSED / "urdu_english_links.csv")

# Prefer the converted row over a Kaggle duplicate
ru["is_kaggle"] = ru.original_id.str.startswith("row_")
ru = ru.sort_values("is_kaggle").drop_duplicates("group_id")

data = (links[["record_id", "fact_check_id"]]
        .merge(ur[["record_id", "claim_text"]].rename(columns={"claim_text": "urdu"}), on="record_id")
        .merge(ru[["group_id", "claim_text"]].rename(columns={"group_id": "record_id", "claim_text": "roman_urdu"}), on="record_id")
        .merge(en[["fact_check_id", "claim_text", "source_url", "published_at"]].rename(columns={"claim_text": "english"}), on="fact_check_id")
        .drop_duplicates("fact_check_id"))
data["publisher"] = data.source_url.str.extract(r"https?://(?:www\.)?([^/]+)")[0].fillna("unknown")
data["year"] = data.published_at.str[:4].fillna("unknown")

# Stratified sample by publisher and year
frac = min(1.0, N_GROUPS / len(data))
sample = data.groupby(["publisher", "year"]).sample(frac=frac, random_state=SEED)
sample = sample.sample(frac=1, random_state=SEED).reset_index(drop=True)
sample["group_id"] = "G" + sample.fact_check_id.astype(str)

# 70 / 15 / 15 split by group
n = len(sample)
n_train, n_dev = int(n * 0.70), int(n * 0.15)
sample["split"] = ["train"] * n_train + ["dev"] * n_dev + ["test"] * (n - n_train - n_dev)

sample.to_csv(FINAL / "groups_wide.csv", index=False, encoding="utf-8-sig")
long = sample.melt(id_vars=["group_id", "split", "publisher", "year"],
                   value_vars=["english", "urdu", "roman_urdu"],
                   var_name="language", value_name="claim_text")
long.to_csv(FINAL / "claims_long.csv", index=False, encoding="utf-8-sig")

print("Groups with all three languages:", len(data))
print("Sampled groups:", n, "| claim rows:", len(long))
print(long.groupby(["split", "language"]).size())