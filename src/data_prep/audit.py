import pandas as pd
from src.common import RAW, EVAL, LANGS, match_key

rows = []
for lang in LANGS:
    df = pd.read_csv(RAW / f"fact_checks_{lang}.csv")
    rows.append({
        "language": lang,
        "rows": len(df),
        "duplicate_claims": int(df.claim_text.map(match_key).duplicated().sum()),
        "empty_claims": int(df.claim_text.isna().sum()),
    })

report = pd.DataFrame(rows)
report.to_csv(EVAL / "audit.csv", index=False)
print(report.to_string(index=False))