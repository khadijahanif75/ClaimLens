import pandas as pd
from src.common import RAW, PROCESSED, LANGS, normalize, match_key

for lang in LANGS:
    df = pd.read_csv(RAW / f"fact_checks_{lang}.csv")
    before = len(df)
    df = df.dropna(subset=["claim_text"])
    df["claim_text"] = df.claim_text.map(normalize)
    df = df[df.claim_text.str.len() > 0]
    # Roman Urdu rows are linked through original_id, so they are de-duplicated in step 03
    if lang != "roman_urdu":
        df = df[~df.claim_text.map(match_key).duplicated()]
    df.to_csv(PROCESSED / f"{lang}.csv", index=False)
    print(f"{lang}: {before} -> {len(df)}")