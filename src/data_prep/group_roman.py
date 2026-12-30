import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from src.common import PROCESSED, SEED

THRESHOLD = 0.6
URDU = dict(zip("ابپتٹثجچحخدڈذرڑزژسشصضطظعغفقکگلمنںوہھیےۃة",
                ["", "b", "p", "t", "t", "s", "j", "c", "h", "k", "d", "d", "z", "r", "r", "z", "z",
                 "s", "s", "s", "z", "t", "z", "", "g", "f", "k", "k", "g", "l", "m", "n", "n",
                 "", "h", "h", "", "", "t", "t"]))


def skeleton(text, is_urdu):
    text = str(text)
    if is_urdu:
        text = "".join(URDU.get(ch, ch) for ch in text)
    text = text.lower().replace("ch", "c").replace("kh", "k").replace("sh", "s").replace("q", "k")
    text = re.sub(r"[aeiouwy]", "", text)
    text = re.sub(r"[^a-z0-9 ]", " ", text)
    text = re.sub(r"(.)\1+", r"\1", text)
    return " ".join(text.split())


ur = pd.read_csv(PROCESSED / "urdu.csv")
ru = pd.read_csv(PROCESSED / "roman_urdu.csv")
kaggle = ru[ru.original_id.str.startswith("row_")]

vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 4))
ur_matrix = vectorizer.fit_transform([skeleton(t, True) for t in ur.claim_text])
kg_matrix = vectorizer.transform([skeleton(t, False) for t in kaggle.claim_text])

index, score = [], []
for start in range(0, len(kaggle), 1000):
    s = (kg_matrix[start:start + 1000] @ ur_matrix.T).toarray()
    index.extend(s.argmax(axis=1))
    score.extend(s.max(axis=1))

matches = kaggle[["fact_check_id", "claim_text"]].copy()
matches["urdu_id"] = ur.record_id.values[index]
matches["urdu_text"] = ur.claim_text.values[index]
matches["score"] = np.round(score, 3)

ru["group_id"] = ru.original_id
good = matches.score >= THRESHOLD
ru.loc[matches[good].index, "group_id"] = matches[good].urdu_id
ru.to_csv(PROCESSED / "roman_urdu_grouped.csv", index=False)

review = matches[(matches.score >= 0.5) & (matches.score < THRESHOLD)]
review.to_csv(PROCESSED / "review_roman_matches.csv", index=False, encoding="utf-8-sig")
matches[good].sample(50, random_state=SEED).assign(correct="").to_csv(
    PROCESSED / "match_check_50.csv", index=False, encoding="utf-8-sig")

print("Kaggle claims:", len(matches))
print("Matched to an Urdu claim:", int(good.sum()))
print("Left for manual review:", len(review))
print("Unique Roman Urdu groups:", ru.group_id.nunique())