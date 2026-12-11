# ClaimLens — Research Paper Audit

**Reference Paper:** SemEval-2025 Task 7: Multilingual and Crosslingual Fact-Checked Claim Retrieval

## 1. Research Problem

The paper addresses the problem of retrieving previously fact-checked claims related to new social media posts, even when the post and fact-check are written in different languages.

**Importance:**
- Disinformation spreads rapidly across languages.
- Manual fact-checking is expensive and time-consuming.
- Claim retrieval helps identify previously verified claims and reduces duplicated work.

**Input:** Social media post containing text and, where available, OCR-extracted image text, original language, and English translation.

**Output:** A ranked list of the top 10 relevant fact-checked claims.

## 2. Research Objective

Develop and evaluate multilingual and crosslingual information retrieval systems, including systems for low-resource and unseen languages.

This is primarily an **Information Retrieval task**, not a truth-classification task. The objective is to retrieve relevant fact-checks, not independently determine whether a claim is true or false.

## 3. Dataset Overview

**Original dataset:** MultiClaim (Pikuliak et al., 2023).

| Dataset statistic | Original MultiClaim |
|---|---:|
| Fact-checked claims | 205,751 |
| Social media posts | 28,092 |
| Fact-checking organizations | 142 |
| Languages | 27 |
| Original relevance pairs | 31,305 |
| Additional transitive pairs | 3,351 |

The shared task also introduced additional data collected using the same methodology.

### Official Task Data

| Track | Train | Development | Test |
|---|---:|---:|---:|
| Monolingual posts | 17,016 | 1,891 | 4,276 |
| Crosslingual posts | 4,972 | 552 | 4,000 |
| Monolingual relevance pairs | 19,956 | 2,259 | 4,959 |
| Crosslingual relevance pairs | 5,787 | 651 | 5,322 |

*Original MultiClaim statistics and official task statistics represent different dataset collections and must not be combined.*

### Languages

- **Monolingual train/dev:** English, Arabic, French, German, Malay, Portuguese, Spanish, and Thai.
- **Monolingual test:** Includes unseen Polish and Turkish.
- **Crosslingual train/dev:** 14 post languages and 8 claim languages.
- **Crosslingual test:** 14 post languages and 11 claim languages.

Urdu is represented in the crosslingual post data, but the inspected official fact-check claim pools contain no Urdu (`urd`) claims.

Roman Urdu is not a dedicated language category in the benchmark.

### Sources

- Social media: Facebook, Instagram, Twitter, and Telegram in the additional test collection.
- Fact-checking organizations: 142 in the original MultiClaim dataset, with additional organizations in the shared-task collection.

## 4. Dataset Structure

The official dataset contains:

- `fact_checks.csv`: Fact-check IDs, multilingual claims, instances, and article titles.
- `posts.csv`: Post IDs, text, OCR, verdicts, and instances.
- `pairs.csv`: Relevant post–fact-check associations.
- Development and test pair files.
- Reference JSON files containing relevance information.
- `tasks.json`: Official task candidate pools and split definitions.

A post can have multiple relevant fact-checks.

### Data Splits

- **Training:** Filtered MultiClaim data.
- **Development:** Separate 10% holdout for the two tracks.
- **Test:** Newly collected posts and fact-check claims, including unseen languages.

Official splits and candidate pools must be preserved during benchmark reproduction.

## 5. Task Tracks

### Monolingual Retrieval
- Post and relevant fact-check are in the same language.
- Retrieval is restricted to a language-specific candidate pool.
- Polish and Turkish test examples evaluate zero-shot generalization.

### Crosslingual Retrieval
- Posts and fact-check claims may be in different languages.
- Retrieval uses the multilingual candidate pool.
- Approximately 10% monolingual pairs are included to prevent language mismatch from becoming an easy shortcut.

## 6. Data Preparation

The paper describes the following process:

- **Collection:** Social media posts were collected through ClaimReview links and platform fact-check warning labels.
- **Language identification:** Language labels and confidence information were included.
- **Translation:** Google Translate API was used for English translations.
- **OCR:** Google Vision API extracted text from post images.
- **Relevance pairs:** Direct associations and additional transitive associations were used.
- **Manual validation:** A sample of 100 pairs was manually checked, with no false positives reported.

Approximately 15% of relevance pairs depend on visual information.

## 7. Baseline Models

| Model | Retrieval type | Input |
|---|---|---|
| BM25 | Sparse lexical retrieval | English translations |
| GTR-T5-Large | Dense retrieval | English translations |
| Multilingual MPNet | Multilingual dense retrieval | Original multilingual text |
| Multilingual-E5-Large | Multilingual dense retrieval | Original multilingual text |

The models were used as pretrained baselines.

### Techniques Used by Participants

- Contrastive fine-tuning.
- In-batch negatives and hard-negative mining.
- LoRA fine-tuning.
- LLM-based reranking.
- Reciprocal Rank Fusion (RRF).
- Weighted ensembles.
- Machine translation.

## 8. Evaluation Metric

**Primary metric: Success@10**

\[
Success@10 = \frac{1}{N}\sum_{i=1}^{N} I(R_i \cap Top10_i \neq \emptyset)
\]

A post receives a score of 1 if at least one relevant fact-check appears in its top 10 results; otherwise, it receives 0.

The metric does not measure the exact ranking position within the top 10.

## 9. Experimental Results

### Baseline Results

| Model | Monolingual | Crosslingual |
|---|---:|---:|
| BM25 | 0.8123 | 0.60275 |
| GTR-T5-Large | 0.7299 | 0.70525 |
| Multilingual MPNet | 0.5683 | 0.41075 |
| Multilingual-E5-Large | **0.8589** | 0.63725 |

### Best Participating Systems

- PINGAN AI: 0.9601 monolingual, 0.85875 crosslingual.
- TIFIN India: 0.9383 monolingual.
- RACAI: 0.8245 crosslingual.

### Key Findings

- Multilingual retrieval is more challenging than monolingual retrieval.
- Hard-negative mining and reranking improved several systems.
- Combining original text and translations sometimes improved results but was not consistently beneficial.
- Unseen languages generally had lower performance.
- Hybrid and ensemble methods were useful in several participating systems.

## 10. Limitations and Research Gaps

- English-oriented fact-check coverage.
- No dedicated Roman Urdu coverage.
- No Urdu fact-check claims in the inspected official candidate pools.
- Visual information is important for some posts.
- Crosslingual relevance labels may be incomplete.
- Success@10 does not evaluate detailed ranking quality.
- The task focuses on retrieval rather than independent verdict prediction or evidence explanation.

## 11. Implications for ClaimLens

### Reuse
- SemEval data structure and relevance associations.
- Original baseline implementation.
- BM25 and multilingual embedding approaches.
- Official benchmark splits and Success@10 evaluation.

### Extend
- Urdu and Roman Urdu fact-check collection.
- Language identification and normalization.
- Hybrid retrieval and reranking.
- MRR, Recall@K, and Macro-F1 evaluation.
- LLM-based verification and explanations.
- Subclaim decomposition and evidence graphs.

### Adapt
- Use open-source alternatives where paid translation or OCR APIs are unsuitable.
- Investigate hard-negative mining and ranking fusion.
- Reduce language and source imbalance.
- Compare original-text and translated-text retrieval.

## 12. References

1. SemEval-2025 Task 7 Overview, ACL Anthology, pp. 2498–2511.
2. Official dataset: https://doi.org/10.5281/zenodo.14989176
3. Original MultiClaim dataset paper: Pikuliak et al. (2023), EMNLP.
4. MTEB Leaderboard: https://huggingface.co/spaces/mteb/leaderboard
