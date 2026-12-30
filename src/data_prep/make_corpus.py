import pandas as pd
from src.common import FINAL

data = pd.read_csv(FINAL / "groups_wide.csv")
columns = ["group_id", "english", "urdu", "roman_urdu", "split", "publisher", "year", "source_url"]
corpus = data[columns].sort_values("group_id")
corpus.to_csv(FINAL / "claims_corpus.csv", index=False, encoding="utf-8-sig")

print("Groups:", len(corpus))
print("Empty cells:", int(corpus[["english", "urdu", "roman_urdu"]].isna().sum().sum()))
print("Duplicate group ids:", int(corpus.group_id.duplicated().sum()))