# ClaimLens — Official Project and Resource Audit

## 1. Project Requirements

ClaimLens aims to retrieve relevant fact-check articles for English, Urdu, and Roman Urdu claims.

Core requirements:

- Multilingual and crosslingual retrieval.
- BM25 and multilingual embedding comparison.
- Hybrid retrieval and reranking.
- LLM-based verification and explanations.
- Multi-claim decomposition and evidence graph.
- MRR, Recall@K, Macro-F1, Success@10, and explanation faithfulness evaluation.
- Screenshot OCR as an additional capability.

## 2. Available Resources

### A. SemEval-2025 Task 7 Dataset

Original dataset structure:

```text
semeval2025_task7_data/
├── train_dev_sets/
│   ├── fact_checks.csv
│   ├── posts.csv
│   ├── pairs.csv
│   ├── pairs_dev_monolingual.csv
│   ├── pairs_dev_crosslingual.csv
│   ├── monolingual_reference.json
│   ├── crosslingual_reference.json
│   └── tasks.json
├── test_set/
│   ├── fact_checks.csv
│   ├── posts.csv
│   ├── pairs_test_monolingual.csv
│   ├── pairs_test_crosslingual.csv
│   ├── monolingual_reference.json
│   ├── crosslingual_reference.json
│   └── tasks.json
├── baselines/
├── scripts/
└── README.md
```

Original files are preserved and must not be modified.

## 3. Fact-Check Data Audit

### Train/Development Pool

| Language | Records |
|---|---:|
| English | 85,734 |
| Portuguese | 21,569 |
| Arabic | 14,201 |
| Spanish | 14,082 |
| Malay | 8,424 |
| German | 4,996 |
| French | 4,355 |
| Thai | 382 |
| Urdu | 0 |
| **Total language entries** | **153,743** |

### Test Pool

| Language | Records |
|---|---:|
| English | 145,606 |
| Portuguese | 32,598 |
| Spanish | 25,440 |
| Arabic | 21,153 |
| Turkish | 12,536 |
| Hindi | 11,242 |
| Polish | 8,796 |
| German | 7,485 |
| French | 6,316 |
| Malay | 686 |
| Thai | 583 |
| Hindi Latin | 6 |
| Urdu | 0 |
| **Total language entries** | **272,447** |

### Extracted English Data

| File | Rows |
|---|---:|
| `fact_checks_english_train_dev_sets.csv` | 85,734 |
| `fact_checks_english_test_set.csv` | 145,606 |
| `fact_checks_english_unique.csv` | 146,212 |

The canonical unique file contains 146,212 unique fact-check IDs, with official train/dev and test availability recorded.

These are benchmark-derived claim records, not 146,212 independently collected fact-check articles.

## 4. Social Media Post Audit

Original `posts.csv` columns:

- `post_id`
- `instances`
- `ocr`
- `verdicts`
- `text`

The nested `ocr` and `text` fields contain original text, translations, and language metadata.

Extracted subsets:

| File | Rows |
|---|---:|
| `posts_english_train_dev.csv` | 11,254 |
| `posts_english_test.csv` | 2,058 |
| `posts_urdu_train_dev.csv` | 407 |
| `posts_urdu_test.csv` | 147 |
| `official_posts.csv` | 9,669 |

The extracted subsets are available, but official split and task-pool assignments require validation before benchmark evaluation.

The 60,000-post project target is currently paused pending supervisor instructions.

## 5. Relevance Data

The official resources provide:

- Training relevance pairs.
- Monolingual development pairs.
- Crosslingual development pairs.
- Monolingual test pairs.
- Crosslingual test pairs.
- Reference JSON files linking posts to relevant fact-check IDs.

A missing pair must not automatically be treated as a negative example because relevance annotations may be incomplete.

## 6. Research Code

The original GitHub implementation is preserved in:

`archive/Multilingual_Crosslingual_github/`

The working copies are located in:

- `src/`
- `config/`

The working copies were compared with the archived originals and found identical.

The code includes:

- BM25 retrieval.
- Dense retrieval utilities.
- Encoder and model utilities.
- Reranking.
- Preprocessing.
- Pipeline and ensemble components.

The implementation still requires adaptation and end-to-end testing. Configuration model identifiers do not mean that model weights are already downloaded.

## 7. Data Gaps

| Requirement | Current status |
|---|---|
| English fact-checks | Extracted |
| Urdu fact-checks | Not available in SemEval |
| Roman Urdu fact-checks | Additional collection required |
| English posts | Extracted |
| Urdu posts | Extracted; split validation pending |
| Roman Urdu posts | Additional validated data required |
| Relevance connections | Official pairs available; additional connections required |
| Social-media post target | Paused |
| Separate 25,000-record test target | Pending construction |

## 8. Critical Handling Rules

1. Preserve original benchmark files and official splits.
2. Retain original IDs, URLs, and relevance associations.
3. Do not classify Hindi or Hindi Latin as Urdu or Roman Urdu.
4. Do not count ordinary news articles as verified fact-checks.
5. Track translations and paraphrases using original claim IDs.
6. Prevent duplicates and cross-split leakage.
7. Keep raw datasets, archives, and large generated files out of GitHub.
8. Report actual validated counts rather than target counts.

## 9. Audit Status

- Research paper audit: Completed.
- Official dataset structure: Inspected.
- English fact-check extraction: Completed.
- Canonical English IDs: Generated.
- English and Urdu post extraction: Completed; split validation pending.
- Urdu fact-check collection: Pending.
- Roman Urdu data collection: Pending.
- Full pipeline compatibility: Not yet validated.
