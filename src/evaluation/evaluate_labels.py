import pandas as pd
from src.common import EVAL

df = pd.read_csv(EVAL / "post_labeling.csv", encoding="utf-8-sig")
df["is_match"] = pd.to_numeric(df["is_match"], errors="coerce").fillna(0)
matched = df[df.is_match == 1]

for language, part in matched.groupby("language"):
    best_rank = part.groupby("post_id")["rank"].min()
    # Rows added by hand have an empty rank, so they count as a miss
    print(language,
          "| matched posts:", part.post_id.nunique(),
          "| Recall@1:", round((best_rank == 1).sum() / len(best_rank), 3),
          "| Recall@10:", round((best_rank <= 10).sum() / len(best_rank), 3))

print("Total matched posts:", matched.post_id.nunique(), "of", df.post_id.nunique())
