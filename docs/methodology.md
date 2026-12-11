# ClaimLens — Methodology

## 1. Task Formulation

Given a claim in English, Urdu, or Roman Urdu, retrieve and rank relevant fact-check articles, including articles written in other supported languages.

The system should identify relevant evidence and explain why each result matches the input claim.

## 2. Data Sources and Preparation

The project uses:
- SemEval-2025 Task 7 / MultiClaim resources as the research benchmark.
- Additional public fact-check sources for language coverage gaps.
- Project-created, human-validated translations and paraphrases where appropriate.

Preserve original datasets unchanged. Store project-specific processed data separately.

For each record, retain where available:
- Record ID and original text.
- Normalized text.
- Language.
- Source URL and publisher.
- Original publisher verdict.
- Dataset source and split.
- Original claim ID and translation/paraphrase provenance.

**Important:** News articles are not automatically fact-check articles. Only verified fact-check records should count toward the fact-check dataset target.

Do not treat Hindi (`hin`) or Hindi written in Latin script (`hi-Latn`) as Urdu or Roman Urdu.

## 3. Language Handling

Supported languages:

| Language | Internal label |
|---|---|
| English | `eng` |
| Urdu | `urd` |
| Roman Urdu | `roman_urdu` |

Use reliable metadata where available. Validate ambiguous language assignments manually or with language identification.

Preserve original text and script. Store normalized text separately.

## 4. Retrieval Pipeline

1. Accept the user's claim.
2. Identify its language.
3. Apply conservative normalization.
4. Decompose compound claims when necessary.
5. Generate candidates using BM25 and multilingual embeddings.
6. Combine candidate rankings through hybrid retrieval.
7. Rerank candidates using a multilingual cross-encoder.
8. Compare retrieved evidence with the input claim.
9. Return ranked fact-checks and evidence-grounded explanations.

BM25 handles lexical matching, multilingual embeddings support semantic cross-language matching, and reranking improves candidate ordering.

## 5. Verification and Explanations

The verification component should distinguish:

- Whether the article discusses the same claim.
- What evidence the article provides.
- Which verdict the publisher originally assigned.
- Whether the retrieved evidence is sufficient.

The system must not invent evidence or change the publisher's verdict. If evidence is insufficient or conflicting, it should communicate uncertainty.

## 6. Subclaims and Evidence Graph

For compound claims:

1. Decompose the input into smaller factual statements.
2. Retrieve relevant evidence for each subclaim.
3. Create graph nodes for the overall claim, subclaims, fact-check articles, and evidence passages.
4. Add relevance, support, or refutation relationships only when justified by evidence.
5. Preserve conflicting evidence and uncertainty.

## 7. Evaluation

**Retrieval**
- MRR
- Recall@K
- Success@10

**Pair classification**
- Macro-F1

**Explanation faithfulness**
- Human review of whether each factual statement is supported by the linked source or evidence passage.
- Record unsupported, contradictory, and overconfident statements.

Report results separately for each evaluated language pair, together with dataset sizes and label availability.

## 8. Split Integrity and Data Leakage

- Preserve official SemEval train/dev/test splits and candidate-pool constraints.
- Keep project-created splits separate from official benchmark results.
- Keep duplicate, translated, and paraphrased variants of the same underlying claim within the same split where necessary.
- Do not treat unlabelled pairs as negative examples automatically.
- Prevent test-set information from influencing training or model selection.

## 9. Limitations

- The inspected SemEval fact-check metadata contains no Urdu (`urd`) fact-check claims in the train/dev or test pools.
- Roman Urdu fact-check coverage also requires additional validated sources.
- External news datasets cannot automatically be counted as verified fact-check records.
- Post-language extraction and official split assignments require validation.
- Results must reflect the actual available and validated data, not the project's target counts.
