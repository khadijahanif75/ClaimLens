import os
import numpy as np
import pandas as pd
from torch.utils.data import DataLoader
from sentence_transformers import SentenceTransformer, InputExample, losses
from src.common import FINAL, ROOT, SEED

os.environ["WANDB_DISABLED"] = "true"
data = pd.read_csv(FINAL / "claims_long.csv")
wide = data[data.split == "train"].pivot(index="group_id", columns="language", values="claim_text")

examples = []
for a, b in [("english", "urdu"), ("english", "roman_urdu"), ("urdu", "roman_urdu")]:
    for x, y in zip(wide[a], wide[b]):
        if np.random.default_rng(len(examples) + SEED).random() < 0.5:
            x, y = y, x
        examples.append(InputExample(texts=["query: " + x, "passage: " + y]))

model = SentenceTransformer("intfloat/multilingual-e5-base")
loader = DataLoader(examples, shuffle=True, batch_size=32)
model.fit(train_objectives=[(loader, losses.MultipleNegativesRankingLoss(model))],
          epochs=2, warmup_steps=100, show_progress_bar=True)
model.save(str(ROOT / "models" / "e5-claimlens"))

for name, prefix in [("claim", "passage: "), ("query", "query: ")]:
    vectors = model.encode([prefix + t for t in data.claim_text], batch_size=64,
                           normalize_embeddings=True, show_progress_bar=True)
    np.save(FINAL / f"{name}_vectors_ft.npy", vectors)
    print(name, vectors.shape)