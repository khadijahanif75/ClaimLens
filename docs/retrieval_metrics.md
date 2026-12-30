# Retrieval and evaluation metrics ledger

This file records the metrics currently available for each implemented project stage. It is the running comparison table for ClaimLens. Add a dated run entry and keep the raw output CSV when another experiment is run. Values below are copied from saved evaluation CSVs unless marked as a manual review sample or a newly generated threshold run.

## How to read these results

Recall@K is the share of queries with the known relevant group in the first K results. MRR@10 is the mean reciprocal rank when the known group appears in the top 10, and zero when it does not. The six directions are English-to-Urdu, English-to-Roman Urdu, Urdu-to-English, Urdu-to-Roman Urdu, Roman Urdu-to-English, and Roman Urdu-to-Urdu.

The final corpus is built from linked English, Urdu, and Roman Urdu records. Held-out groups are excluded from fine-tuning, while the related target-language record remains searchable. These scores measure retrieval on this constructed corpus. They do not measure open-world matching, independent claim verification, or explanation quality.

## Summary by experiment

Macro means below average the six language directions equally.

| Step / experiment | Split | Queries per direction | Recall@1 | Recall@5 | Recall@10 | MRR@10 | Source file |
|---|---:|---:|---:|---:|---:|---:|---|
| BM25 sparse - dev | dev | 1180 | 0.134 | 0.226 | 0.261 | 0.173 | `evaluation/bm25_dev.csv` |
| BM25 sparse - test | test | 1182 | 0.131 | 0.216 | 0.252 | 0.167 | `evaluation/bm25_test.csv` |
| Dense pretrained - dev | dev | 1180 | 0.496 | 0.600 | 0.641 | 0.542 | `evaluation/hybrid_dev.csv` |
| BM25 + pretrained dense RRF - dev | dev | 1180 | 0.458 | 0.614 | 0.661 | 0.525 | `evaluation/hybrid_dev.csv` |
| Dense fine-tuned - dev | dev | 1180 | 0.952 | 0.986 | 0.992 | 0.968 | `evaluation/hybrid_dev_ft.csv` |
| BM25 + dense RRF fine-tuned - dev | dev | 1180 | 0.756 | 0.931 | 0.964 | 0.830 | `evaluation/hybrid_dev_ft.csv` |
| Dense fine-tuned - test | test | 1182 | 0.961 | 0.988 | 0.993 | 0.973 | `evaluation/hybrid_test_ft.csv` |
| BM25 + dense RRF fine-tuned - test | test | 1182 | 0.766 | 0.933 | 0.966 | 0.837 | `evaluation/hybrid_test_ft.csv` |
| Dense fine-tuned baseline - dev | dev | 1180 | 0.952 | 0.986 | 0.992 | 0.968 | `evaluation/rerank_dev_ft.csv` |
| Cross-encoder reranked - dev | dev | 1180 | 0.821 | 0.923 | 0.956 | 0.865 | `evaluation/rerank_dev_ft.csv` |

## Direction-level retrieval results

All values are Recall@1, Recall@5, Recall@10, and MRR@10 from the saved run.

### BM25 sparse - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.075 | 0.160 | 0.186 | 0.110 |
| english to roman_urdu | 1180 | 0.136 | 0.253 | 0.300 | 0.189 |
| urdu to english | 1180 | 0.129 | 0.207 | 0.236 | 0.161 |
| urdu to roman_urdu | 1180 | 0.164 | 0.234 | 0.262 | 0.194 |
| roman_urdu to english | 1180 | 0.145 | 0.274 | 0.325 | 0.201 |
| roman_urdu to urdu | 1180 | 0.155 | 0.227 | 0.256 | 0.186 |

Raw report: `evaluation/bm25_dev.csv`.

### BM25 sparse - test

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1182 | 0.075 | 0.142 | 0.176 | 0.104 |
| english to roman_urdu | 1182 | 0.135 | 0.255 | 0.298 | 0.186 |
| urdu to english | 1182 | 0.140 | 0.194 | 0.219 | 0.162 |
| urdu to roman_urdu | 1182 | 0.143 | 0.213 | 0.239 | 0.172 |
| roman_urdu to english | 1182 | 0.157 | 0.284 | 0.343 | 0.212 |
| roman_urdu to urdu | 1182 | 0.136 | 0.206 | 0.238 | 0.166 |

Raw report: `evaluation/bm25_test.csv`.

### Dense pretrained - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.940 | 0.993 | 0.997 | 0.965 |
| english to roman_urdu | 1180 | 0.247 | 0.374 | 0.428 | 0.303 |
| urdu to english | 1180 | 0.882 | 0.966 | 0.982 | 0.921 |
| urdu to roman_urdu | 1180 | 0.378 | 0.515 | 0.578 | 0.437 |
| roman_urdu to english | 1180 | 0.121 | 0.217 | 0.267 | 0.164 |
| roman_urdu to urdu | 1180 | 0.409 | 0.535 | 0.593 | 0.465 |

Raw report: `evaluation/hybrid_dev.csv`.

### BM25 + pretrained dense RRF - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.709 | 0.945 | 0.971 | 0.811 |
| english to roman_urdu | 1180 | 0.275 | 0.415 | 0.453 | 0.333 |
| urdu to english | 1180 | 0.817 | 0.944 | 0.972 | 0.873 |
| urdu to roman_urdu | 1180 | 0.373 | 0.521 | 0.587 | 0.437 |
| roman_urdu to english | 1180 | 0.196 | 0.325 | 0.385 | 0.253 |
| roman_urdu to urdu | 1180 | 0.375 | 0.536 | 0.599 | 0.441 |

Raw report: `evaluation/hybrid_dev.csv`.

### Dense fine-tuned - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.968 | 0.997 | 1.000 | 0.982 |
| english to roman_urdu | 1180 | 0.889 | 0.961 | 0.975 | 0.921 |
| urdu to english | 1180 | 0.981 | 1.000 | 1.000 | 0.989 |
| urdu to roman_urdu | 1180 | 0.992 | 1.000 | 1.000 | 0.996 |
| roman_urdu to english | 1180 | 0.887 | 0.960 | 0.979 | 0.919 |
| roman_urdu to urdu | 1180 | 0.996 | 1.000 | 1.000 | 0.998 |

Raw report: `evaluation/hybrid_dev_ft.csv`.

### BM25 + dense RRF fine-tuned - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.687 | 0.930 | 0.960 | 0.791 |
| english to roman_urdu | 1180 | 0.539 | 0.851 | 0.926 | 0.671 |
| urdu to english | 1180 | 0.875 | 0.973 | 0.986 | 0.915 |
| urdu to roman_urdu | 1180 | 0.910 | 0.977 | 0.994 | 0.940 |
| roman_urdu to english | 1180 | 0.652 | 0.875 | 0.925 | 0.743 |
| roman_urdu to urdu | 1180 | 0.874 | 0.979 | 0.994 | 0.919 |

Raw report: `evaluation/hybrid_dev_ft.csv`.

### Dense fine-tuned - test

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1182 | 0.980 | 0.996 | 1.000 | 0.987 |
| english to roman_urdu | 1182 | 0.910 | 0.964 | 0.977 | 0.934 |
| urdu to english | 1182 | 0.984 | 0.998 | 0.999 | 0.990 |
| urdu to roman_urdu | 1182 | 0.993 | 1.000 | 1.000 | 0.996 |
| roman_urdu to english | 1182 | 0.903 | 0.968 | 0.981 | 0.931 |
| roman_urdu to urdu | 1182 | 0.997 | 1.000 | 1.000 | 0.999 |

Raw report: `evaluation/hybrid_test_ft.csv`.

### BM25 + dense RRF fine-tuned - test

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1182 | 0.675 | 0.935 | 0.964 | 0.788 |
| english to roman_urdu | 1182 | 0.550 | 0.856 | 0.925 | 0.676 |
| urdu to english | 1182 | 0.894 | 0.970 | 0.986 | 0.926 |
| urdu to roman_urdu | 1182 | 0.920 | 0.980 | 0.995 | 0.945 |
| roman_urdu to english | 1182 | 0.677 | 0.882 | 0.935 | 0.764 |
| roman_urdu to urdu | 1182 | 0.882 | 0.976 | 0.993 | 0.921 |

Raw report: `evaluation/hybrid_test_ft.csv`.

### Dense fine-tuned baseline - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.968 | 0.997 | 1.000 | 0.982 |
| english to roman_urdu | 1180 | 0.889 | 0.961 | 0.975 | 0.921 |
| urdu to english | 1180 | 0.981 | 1.000 | 1.000 | 0.989 |
| urdu to roman_urdu | 1180 | 0.992 | 1.000 | 1.000 | 0.996 |
| roman_urdu to english | 1180 | 0.887 | 0.960 | 0.979 | 0.919 |
| roman_urdu to urdu | 1180 | 0.996 | 1.000 | 1.000 | 0.998 |

Raw report: `evaluation/rerank_dev_ft.csv`.

### Cross-encoder reranked - dev

| Query to corpus | Queries | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| english to urdu | 1180 | 0.948 | 0.998 | 1.000 | 0.971 |
| english to roman_urdu | 1180 | 0.496 | 0.764 | 0.878 | 0.610 |
| urdu to english | 1180 | 0.972 | 0.997 | 0.999 | 0.984 |
| urdu to roman_urdu | 1180 | 0.979 | 0.994 | 1.000 | 0.986 |
| roman_urdu to english | 1180 | 0.547 | 0.787 | 0.860 | 0.647 |
| roman_urdu to urdu | 1180 | 0.981 | 0.999 | 1.000 | 0.989 |

Raw report: `evaluation/rerank_dev_ft.csv`.

## Similarity threshold experiment

Generated by `python -m src.retrieval.thresholds`. “Correct kept” is the fraction of dev queries for which the best other-language member of the same group clears the threshold. “Unknown rejected” is the fraction for which the best claim outside the group falls below it. This is a constructed known-group versus non-group test, not a calibrated production confidence measure.

| Threshold | Correct kept | Unknown rejected |
|---:|---:|---:|
| 0.45 | 0.999 | 0.097 |
| 0.50 | 0.994 | 0.315 |
| 0.55 | 0.985 | 0.555 |
| 0.60 | 0.964 | 0.759 |
| 0.65 | 0.917 | 0.884 |
| 0.70 | 0.813 | 0.941 |

The current command prints results but does not write a report file. Preserve future threshold outputs here with the date, model and corpus version.

## Dataset and manual link checks

| Stage | Sample / language | Reviewed outcome | Metric or count | Source / limitation |
|---|---|---|---:|---|
| Input audit | English | 85,734 rows; 724 duplicate normalized claims; 0 empty | audit counts | `evaluation/audit.csv` |
| Input audit | Urdu | 29,109 rows; 0 duplicate normalized claims; 0 empty | audit counts | `evaluation/audit.csv` |
| Input audit | Roman Urdu | 41,938 rows; 1 duplicate normalized claim; 0 empty | audit counts | `evaluation/audit.csv` |
| Urdu-English low-score review | 200 manually reviewed proposed links | 145 accepted, 55 rejected | 72.5% accepted in this sample | `data/processed/link_check_low_200_checked.csv`. This is the sample's correctness rate, not precision of the recovery filter. |
| Recovered Urdu-English links | 100 manually reviewed recovered links | 92 accepted, 8 rejected | 92.0% sample precision | `data/processed/recovered_check_100_checked.csv`. Sample result, not a full-corpus estimate. |
| Roman Urdu grouping | 50 proposed matches | labels blank | not scored | `data/processed/match_check_50.csv` |

## Implemented evaluations without saved numeric results

| Step | Existing artifact or code | Current metric status |
|---|---|---|
| Cross-encoder reranker | `evaluation/rerank_dev_ft.csv` | Direction-level retrieval metrics are included above. No test split report is present. |
| Social post matching | `evaluation/post_matches.csv`, `src/evaluation/match_posts.py` | Candidate matches and similarity scores exist. The checked review sheet has no completed labels, so no precision or recall is reported. |
| Handmade multilingual posts | `evaluation/handmade_posts.csv`, `src/evaluation/post_tests.py` | 90 input examples exist, but no saved metric output is present in the repository. |
| Human-labeled post retrieval | `evaluation/post_labeling.csv`, `src/evaluation/evaluate_labels.py` | The label column is blank in the current file, so no Recall@1 or Recall@10 result is available. |
| Success@10 | Not separately logged by the current metric helper. With one known gold group per query here, it has the same hit condition as Recall@10. |
| Macro-F1 and explanation faithfulness | Planned verifier evaluation | Not implemented or scored yet. |

## Updating this ledger

For each new run, add its configuration and results here and retain the raw report. Record the model/checkpoint, corpus version, split, query count per direction, candidate-pool definition, metrics, date, and command. Do not compare results across different corpus or candidate-pool definitions as if they were the same benchmark.
