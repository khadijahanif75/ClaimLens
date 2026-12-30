# ClaimLens

## Project overview

ClaimLens is a research prototype for finding previously fact-checked claims related to a new claim or social post. It focuses on English, Urdu, and Roman Urdu and explores same-language and cross-language retrieval. The current executable path is a retrieval and ranking pipeline. LLM verification, evidence-grounded explanations, subclaim decomposition, evidence graphs, OCR, and a user-facing application remain downstream work.

A retrieval result means that a stored fact-check claim may be relevant. A similarity score is not a truth judgment, and the publisher's original verdict must remain attributed to that publisher.

## Current status

Implemented work includes source-data auditing and cleaning, Urdu-to-English and Urdu-to-Roman-Urdu alignment, a grouped three-language corpus, sparse BM25 retrieval, multilingual dense retrieval, contrastive fine-tuning, reciprocal-rank-fusion experiments, cross-encoder reranking, a command-line nearest-neighbor search, threshold exploration, and an initial social-post matching/review workflow.

The most effective saved retrieval experiment is the fine-tuned multilingual E5 dense encoder. Its test report averages Recall@10 **0.993** and MRR@10 **0.973** across the six directions among English, Urdu, and Roman Urdu. These are project-corpus results, not official SemEval scores. The project-built groups supply the matching relationship, and the evaluation corpus includes the held-out query's corresponding claim in the target language. Treat the figures as an internal retrieval check on this aligned corpus, not evidence of general real-world accuracy.

The repo does not yet provide an integrated service, LLM verifier, evidence passage extraction, or user interface. No end-to-end claim-to-verdict capability is complete.

## Scope and task definition

Given a claim, retrieve and rank candidate fact-check claims. The three internal language labels are `english`, `urdu`, and `roman_urdu`. A query may be compared against a corpus in a different language. At present the final corpus represents records joined into three-language groups. This supports controlled alignment experiments. It does not represent broad, independently collected coverage of all fact-checking sources.

The project audit of SemEval-2025 Task 7 / MultiClaim found no Urdu fact-check claims in the inspected official candidate pools. SemEval remains useful background and a source of English claims and posts, but the current three-language evaluation was constructed separately. Hindi and Hindi written in Latin script must not be relabeled as Urdu or Roman Urdu.

## Architecture and data flow

```text
raw source files
    -> audit and normalize
    -> English / Urdu / Roman Urdu cleaned tables
    -> Urdu-English candidate links and Roman Urdu-Urdu grouping
    -> manually reviewed link filtering
    -> grouped three-language corpus and train/dev/test partitions
    -> sparse, dense, hybrid, or reranked retrieval
    -> ranked claim IDs, text, source metadata, and scores
    -> planned verifier and evidence modules
```

### Retrieval and ranking approaches

| Approach | Implementation | Observed behavior in saved runs |
|---|---|---|
| BM25 | `src/retrieval/bm25.py`, custom sparse implementation in `src/common.py` | Useful lexical baseline. On the saved test run, direction-level Recall@10 ranges from 0.176 to 0.343 and MRR@10 from 0.104 to 0.212. It is notably weaker where scripts differ. |
| Multilingual E5 dense retrieval | `src/retrieval/embeddings.py`, cosine similarity over normalized vectors | Pre-fine-tuning dense results in `evaluation/hybrid_dev.csv` vary sharply by direction. For example, English-to-Urdu Recall@10 is 0.997 while English-to-Roman-Urdu is 0.428. |
| Fine-tuned E5 dense retrieval | `src/retrieval/finetune.py`, `MultipleNegativesRankingLoss`, two epochs over aligned training groups and three language pairings | Best saved approach. Fine-tuned dev and test direction-level Recall@10 is 0.975�1.000 and 0.977�1.000 respectively. The test mean is 0.993 Recall@10 and 0.973 MRR@10. These high values reflect the constructed aligned corpus and candidate setup described above. |
| BM25 + dense RRF | `src/retrieval/hybrid.py` | The saved fine-tuned test hybrid report averages about 0.966 Recall@10 and 0.837 MRR@10, below fine-tuned dense retrieval in this experiment. RRF remains useful to compare sparse and semantic evidence and may behave differently on an independently collected corpus. |
| Cross-encoder reranking | `src/retrieval/rerank.py`, `BAAI/bge-reranker-v2-m3` on dense top 20 | The saved fine-tuned dev run decreases mean MRR@10 from about 0.968 to 0.865 after reranking. It strongly degrades Roman Urdu-to-English. It should not be enabled as the default without language-specific validation or a better reranker. |
| Similarity threshold | `src/retrieval/search.py`, `src/retrieval/thresholds.py` | Search uses provisional 0.55 and 0.65 bands. These are exploratory values and are not calibrated confidence or probability thresholds. |

The fine-tuning script uses positive cross-language pairs from the training partition. In-batch examples serve as negatives through the selected loss. It does not currently mine hard negatives. The RRF implementation uses the conventional rank constant of 60 and keeps up to 20 fused candidates. The reranker only orders the top 20 dense candidates, so it cannot recover a relevant record missing from that set.

## Dataset preparation and review

The repository contains raw and processed CSVs for English, Urdu, and Roman Urdu. The visible pipeline does the following:

1. `src/data_prep/audit.py` records row counts, duplicate normalized claims, and empty claims.
2. `src/data_prep/clean.py` removes empty text, normalizes whitespace, and deduplicates English and Urdu claims.
3. `src/data_prep/group_roman.py` transliterates Urdu and Roman Urdu into a simplified consonant skeleton, matches character n-gram TF-IDF vectors, accepts matches at 0.6, and exports a sample for manual review. This is a heuristic grouping method and can create false matches.
4. `src/data_prep/link_urdu_english.py` uses LaBSE nearest neighbors, a 0.65 similarity floor, and a numeric-consistency filter to propose Urdu-English links.
5. `src/data_prep/recover_links.py` tests a second multilingual MPNet nearest-neighbor agreement rule on weaker links and compares a labeled sample.
6. `src/data_prep/finalize_links.py` removes pairs marked incorrect in review files and writes the final link table.
7. `src/data_prep/build_dataset.py` joins English, Urdu, and Roman Urdu records by their shared IDs, samples by publisher and year, assigns group IDs, and creates a 70/15/15 train/dev/test split.

The current final files have 7,872 groups and 23,616 long-form claim rows, with one row per group per language. The processed link table has 7,883 Urdu-English links. The 11-link difference is consistent with downstream de-duplication and joins, so use the final grouped dataset as the retrieval corpus. Review artifacts are not automatically ground truth unless the `correct` field has been completed and audited.

## Evaluation and interpretation

`src/common.py` provides Recall@1, Recall@5, Recall@10, and MRR@10. Current saved reports include:

- `evaluation/bm25_dev.csv` and `evaluation/bm25_test.csv`
- `evaluation/hybrid_dev.csv` and `evaluation/hybrid_dev_ft.csv`
- `evaluation/hybrid_test_ft.csv`
- `evaluation/rerank_dev_ft.csv`
- Candidate lists for the hybrid runs

Each saved BM25 or dense/hybrid direction has 1,180 development queries or 1,182 test queries. The six directions are English?Urdu, English?Roman Urdu, Urdu?English, Urdu?Roman Urdu, Roman Urdu?English, and Roman Urdu?Urdu.

The benchmark in `data/final` is produced from linked records. A held-out group is excluded from fine-tuning, while its associated claim in the target language remains in the retrieval corpus so the known group ID can be retrieved. This is a useful retrieval-system smoke test but not a strict external test of translation discovery, verifier accuracy, or unseen-source generalization. Some generated artifacts have several historical variants. For comparisons, check filenames and the script that produced each result. The *_ft files use fine-tuned embeddings; the un-suffixed `hybrid_dev.csv` uses the original pretrained embeddings.

Other evaluation work includes `src/evaluation/match_posts.py`, which samples up to 2,000 posts per language, retrieves their nearest claims, and writes a review sheet, and `src/evaluation/post_tests.py`, which can score manually written posts. The checked-in post matches are exploratory. The handmade post sheet contains 90 examples, but a filled sheet alone does not establish a validated score. `evaluation/post_labeling.csv` and `evaluation/post_check.csv` are human-review work files, not published metrics. No Macro-F1 or explanation-faithfulness result is currently reported.

The maintained, direction-level results table is in [docs/retrieval_metrics.md](docs/retrieval_metrics.md). It records the saved BM25, dense, hybrid, reranking, threshold, dataset-audit, and manual link-review results, and marks evaluation steps that do not yet have scored labels.

## Connecting retrieval to the LLM verifier

The clean integration boundary is the ranked candidate list. Retrieval should return structured records rather than a generated verdict. A downstream module can consume one object per candidate with fields equivalent to:

```json
{
  "query": {"text": "input claim", "language": "urdu"},
  "candidates": [
    {
      "group_id": "G123",
      "claim_text": "stored fact-check claim",
      "language": "english",
      "retrieval_score": 0.82,
      "retrieval_method": "e5_dense",
      "source_url": "https://publisher.example/fact-check",
      "publisher": "publisher.example",
      "published_at": "2020-01-01",
      "publisher_verdict": "original stored label"
    }
  ]
}
```

This is an integration contract recommendation, not an existing API. Preserve original source text, language, URL, publisher verdict, and provenance. Store retrieval score and method as retrieval metadata. Do not convert cosine similarity into truth confidence. The verifier should assess whether the candidate discusses the same factual proposition, inspect article text or cited evidence when available, and return supported, contradicted, mixed, or insufficient-evidence states with citations to source passages. It must keep the publisher's verdict distinct from its own assessment and abstain when evidence is missing or conflicting.

A practical next module sequence is:

1. Wrap retrieval in a stable function that accepts text, language, and top-k, and returns structured candidate records with source metadata.
2. Add language-aware text and article passage retrieval. Current top-level claim matching does not extract or rank supporting passages.
3. Build the verifier around a bounded candidate set and require evidence-span references for every factual statement.
4. Add claim decomposition and verify each subclaim separately when a post contains multiple propositions.
5. Build an evidence graph from the original claim, subclaims, candidate fact-checks, passages, and attributed verdicts.
6. Evaluate candidate relevance, verifier labels, abstention, and explanation faithfulness separately, using manually checked data and leakage-safe splits.

## Repository map

`src` is a Python package. Run its modules from the repository root with `python -m` so imports and project paths resolve consistently.

```text
src/
  common.py                 Shared paths, text helpers, BM25, and metrics
  data_prep/
    audit.py                Audit input tables
    clean.py                Normalize and deduplicate
    group_roman.py          Roman Urdu–Urdu grouping
    link_urdu_english.py    Urdu–English link proposals
    recover_links.py        Recover and validate weaker links
    finalize_links.py       Apply reviewed link decisions
    build_dataset.py        Build grouped corpus and splits
    make_corpus.py          Export compact corpus view
  retrieval/
    bm25.py                 BM25 evaluation
    embeddings.py           Pretrained multilingual E5 embeddings
    finetune.py             Fine-tune E5 and save vectors
    hybrid.py               Dense + BM25 RRF evaluation/candidates
    rerank.py               Cross-encoder reranking evaluation
    search.py               Command-line dense search
    thresholds.py           Similarity threshold exploration
  evaluation/
    match_posts.py          Exploratory post-to-claim matching
    post_tests.py           Handmade post retrieval evaluation
    make_labeling_file.py   Prepare a post review sheet
    evaluate_labels.py      Summarize reviewed matches
config/
data/
  raw/                      Source CSVs, local inputs
  processed/                Cleaned records, links, and review tables
  final/                    Grouped wide/long corpus and local vectors
docs/
evaluation/                 Result and human-review artifacts
models/                     Local fine-tuned E5 checkpoint
```

## Running the pipeline

The scripts are standalone Python programs and expect project CSV inputs in the paths defined in `src/common.py`. The repository does not currently contain a dependency lockfile or a single orchestrator. Install compatible versions of the libraries imported by the scripts, including pandas, NumPy, SciPy, scikit-learn, sentence-transformers, and PyTorch. Some preparation and training steps may require substantial memory or an accelerator. The embedding script notes that it was run in Colab.

Run from the repository root, in pipeline order where inputs are being regenerated:

```powershell
python -m src.data_prep.audit
python -m src.data_prep.clean
python -m src.data_prep.group_roman
python -m src.data_prep.link_urdu_english
python -m src.data_prep.recover_links
# Review the generated link sheet before applying reviewed decisions
python -m src.data_prep.finalize_links
python -m src.data_prep.build_dataset
python -m src.retrieval.bm25 dev
python -m src.retrieval.bm25 test
python -m src.retrieval.embeddings
python -m src.retrieval.hybrid dev
python -m src.retrieval.finetune
python -m src.retrieval.hybrid dev --fine-tuned
python -m src.retrieval.hybrid test --fine-tuned
python -m src.retrieval.rerank
python -m src.retrieval.search "claim text to search"
```

The link proposal and recovery scripts use intermediate filenames and manual review files. Review and complete the expected checked files before running finalization. `python -m src.retrieval.hybrid dev --fine-tuned` and its test equivalent select the fine-tuned vectors and write `_ft` result files. `python -m src.retrieval.finetune` creates the local model checkpoint and fine-tuned vectors. The checked-in results were produced in a mixed local/Colab workflow, so exact runtimes and package versions are not recorded here.

## Limitations and next work

- Expand and validate Urdu and Roman Urdu fact-check coverage with source provenance.
- Keep news reports distinct from fact-check records and retain original publisher labels.
- Strengthen transliteration and cross-language link validation with blinded manual samples.
- Add an independently labeled retrieval test set and isolate it from corpus construction and model selection.
- Compare top-k quality and coverage by direction, publisher, source, and query type.
- Calibrate unknown-claim rejection on labeled in-corpus and out-of-corpus examples.
- Decide whether translation, sparse/dense fusion, or another multilingual reranker helps on external data.
- Implement the verifier, passage-level evidence retrieval, abstention, decomposition, evidence graph, API/UI, and faithfulness evaluation.
- Add reproducible dependency pins, run configuration, and result provenance.

## Data and model handling

Raw datasets, human review material, generated vectors, and model checkpoints may contain large or licensed data. Review provenance and redistribution terms before publishing them. The root `.gitignore` excludes raw data, generated vectors, local model weights, and generated evaluation outputs by default while allowing explicit small review files to be tracked. Existing tracked files remain tracked until deliberately removed from Git.

## Project documentation

See [docs/methodology.md](docs/methodology.md) for design principles, [docs/retrieval_metrics.md](docs/retrieval_metrics.md) for the maintained results table, [docs/official_project_audit.md](docs/official_project_audit.md) for the resource audit, and [docs/paper_audit.md](docs/paper_audit.md) for SemEval task findings.
