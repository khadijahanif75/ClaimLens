import shutil
import pandas as pd
from src.common import PROCESSED

links = pd.read_csv(PROCESSED / "urdu_english_links_expanded.csv")

# Remove every pair that was marked wrong during manual checks
wrong = set()
for name in ["link_check_low_200_checked.csv", "recovered_check_100_checked.csv"]:
    checked = pd.read_csv(PROCESSED / name)
    bad = checked[checked.correct == 0]
    wrong |= set(zip(bad.record_id, bad.fact_check_id))

keep = [(r, f) not in wrong for r, f in zip(links.record_id, links.fact_check_id)]
final = links[keep]

old = PROCESSED / "urdu_english_links.csv"
backup = PROCESSED / "urdu_english_links_075.csv"
if old.exists() and not backup.exists():
    shutil.copy(old, backup)
final.to_csv(old, index=False, encoding="utf-8-sig")
print("Before:", len(links), "| removed:", len(links) - len(final), "| final:", len(final))