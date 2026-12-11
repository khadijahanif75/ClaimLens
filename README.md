# ClaimLens
### Cross-Language Fact-Check Matcher

## Overview
ClaimLens is a multilingual fact-check retrieval system designed to identify relevant fact-check articles for claims written in English, Urdu, or Roman Urdu.

It aims to retrieve fact-checks across languages, rank them by relevance, and provide evidence-based explanations for their connections to the submitted claims.

## Problem Statement
The same misleading or disputed claim can circulate across different languages and platforms. Existing fact-check articles may use different wording or languages, making relevant information difficult to find.

ClaimLens addresses this challenge through multilingual retrieval and evidence-based matching.

## Key Features
- Multilingual claim retrieval (English, Urdu, and Roman Urdu).
- Cross-language fact-check matching.
- Hybrid retrieval using BM25 and multilingual embeddings.
- Reranking of retrieved fact-checks.
- Multi-part claim decomposition.
- LLM-based claim verification.
- Evidence extraction and evidence graph construction.
- Relevance explanations supported by retrieved sources.
- Retrieval and explanation evaluation.

## System Workflow
1. **Claim Input:** Accept a claim in English, Urdu, or Roman Urdu.
2. **Preprocessing:** Normalize and prepare the input.
3. **Claim Decomposition:** Identify individual subclaims where necessary.
4. **Candidate Retrieval:** Retrieve potentially relevant fact-checks.
5. **Reranking:** Improve the relevance ranking.
6. **Verification:** Analyze the relationship between the claim and retrieved evidence.
7. **Evidence Graph:** Represent claims and supporting or contradicting evidence.
8. **Explanation:** Present relevant sources and explain their connection to the input claim.

## Evaluation
The system will be evaluated using:
- Recall@K
- Mean Reciprocal Rank (MRR)
- Macro-F1
- Success@10
- Explanation faithfulness

Language-pair performance and potential dataset biases will also be examined.

## Technology Stack
Planned technologies include:
- Python
- Pandas and NumPy
- BM25
- Multilingual embedding models
- Cross-encoder rerankers
- Large Language Models (LLMs)
- Streamlit
- FastAPI

## Project Structure

```text
ClaimLens/
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── final/
├── docs/
├── evaluation/
├── src/
├── app.py
├── requirements.txt
└── README.md
```

## Development Status
**Current stage:** Project preparation and dataset auditing.

Research paper analysis, official dataset inspection, methodology documentation, and implementation planning are underway.

The retrieval pipeline, verification components, evaluation system, and user interface are planned for implementation.

## Project Goal
To develop a reliable multilingual system that connects claims with relevant fact-checking evidence, even when the claim and its supporting fact-check article are written in different languages.