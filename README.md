# SWYNEX - Task 2: Build Retrieval Pipeline

## Original-to-Output Workflow
practice-data.csv (24 docs) -> retrieval.py: tokens() + load_docs() + retrieve() -> Top-3 ranked excerpts -> Answer = expected_answer of top doc / Abstain

## How It Works
1. Index: Tokenize text + question + section, remove stopwords.
2. Retrieve: Score by Jaccard overlap + section bonus, rank top-3.
3. Answer: Return top doc's expected_answer. If no overlap > 0, return "No relevant excerpt".

## Assumptions
- Only supplied practice-data.csv is used. No external data / no LLM.
- 24 docs repeat 3 patterns (Access / Billing / Privacy) - system treats each doc independently.
- expected_answer is the gold answer for its doc.

## Decisions
- Pure Python, no sklearn for reproducibility - runs anywhere with Python 3.
- Stopword removal to avoid "how/can/you" dominating score.
- Explicit abstention for privacy/disclose requests instead of retrieving private text.
- Empty input returns structured empty_input status, not crash.

## Validation Evidence
See validation-template.csv - 3 tests: T01 Normal, T02 Missing/Empty, T03 Constraint Violation. All PASS.

## Limitations
- Keyword overlap, not semantic embeddings - paraphrases with no shared words will miss.
- Repeating mock data means high duplicate scores; tie-break by order.
- No real user data; for production use embeddings + access control + audit log.

## How to Run
python retrieval.py

## Author
Sirigowri K U | SWYNEX Internship - Task 2
