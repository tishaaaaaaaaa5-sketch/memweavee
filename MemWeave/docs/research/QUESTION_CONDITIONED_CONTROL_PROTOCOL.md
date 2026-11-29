# Question-conditioned scoring: claim correction and control protocol

**Status:** protocol specification only. The controls below have not been run. No new benchmark result is claimed.

## Why the claim is being narrowed

The executed final notebook's `message_features(qi)` starts its TF-IDF corpus with the evaluation question, appends candidate-session messages, and computes cosine similarity between the question vector and each message vector. It then aggregates those similarities separately for user and assistant messages:

- maximum and top-three mean similarity for user messages;
- maximum and top-three mean similarity for assistant messages;
- log user-message count and log assistant-message count.

These are query-conditioned candidate-scoring features. They cannot be described as query-agnostic memory construction or evidence that role-aware storage improves future-question retention.

The existing 0.709433 Stage B and 0.820638 Stage C scores are historical outcomes of distinct configurations. They compare an original baseline feature set against an augmented bundle that includes question-conditioned lexical signals. They do **not** isolate the incremental effect of splitting message similarity by role.

The follow-up group ablation reports a +0.42071 full-minus-ablated difference for the message-similarity group, while message-count ablation reports 0.00000. This is consistent with similarity features explaining most of the measured lift. It does not establish that role partitioning is responsible.

## Corrected reporting language

Use:

> A question-conditioned TF-IDF message-scoring experiment added role-partitioned question-to-message similarity aggregates to the baseline candidate scorer. On the reported LongMemEval-S split, the augmented bundle outperformed the question-blind baseline. Because the comparison does not include matched unpartitioned question-similarity and lexical retrieval controls, the result does not establish an incremental benefit from role separation.

Do not use:
- “query-agnostic role-aware memory retention” for this experiment;
- “role-awareness caused the improvement”;
- “role-aware memory improves retention by 30.52/41.65 percentage points” without the query-conditioned qualification;
- “independent replication” for Stage B versus Stage C.

## Required matched controls

The next experiment should compare the following conditions on identical candidate pools and splits:

| ID | Condition | Definition |
|---|---|---|
| C0 | Baseline | Existing ten-feature baseline scorer; no evaluation-question feature |
| C1 | All-message TF-IDF | Compute question-to-message TF-IDF cosine for every message; aggregate per session without role partition (predeclare max and top-3 mean) |
| C2 | Role-partitioned TF-IDF | Existing user/assistant max and top-3 mean features; message counts reported separately |
| C3 | Session TF-IDF | Concatenate candidate-session text and rank candidates by question-to-session TF-IDF cosine |
| C4 | BM25 | Rank candidate sessions using a fixed, documented BM25 implementation and parameters |

C1 vs C2 is the primary mechanism comparison. C3 and C4 establish whether the learned augmented scorer adds value over ordinary lexical retrieval. C0 is a historical reference only; because it is question-blind, C0 vs C1/C2 is not a fair test of role-specific value.

## Experimental controls

1. Freeze the same question IDs, candidate pool, gold mapping, DEV/TEST split, and candidate order across conditions.
2. Fit TF-IDF vocabulary/IDF only on permitted training/development text for each query's candidate pool according to one predeclared procedure. Do not allow test labels or gold evidence to affect features.
3. Use identical training folds, model class, regularization, tuning budget, and random seeds for learned C0-C2 conditions.
4. Evaluate C3-C4 as direct lexical retrieval baselines, not as learned models, and apply the same candidate eligibility and storage/retrieval budget rules.
5. Use exact tokenizer-derived costs for any claim about token budgets. If only word counts are available, label the budget as a word-count proxy.
6. Report evidence recall, Recall@k, MRR, selected cost, and per-question paired outcomes separately. Evidence recall is not answer accuracy.
7. Use conversation-clustered uncertainty where questions share conversations. A question-level bootstrap alone may overstate precision.
8. Keep the previously inspected LongMemEval test split exploratory. It must not be used to choose features, thresholds, scaling, or hyperparameters. A new confirmatory split or independently sampled benchmark is required for a confirmatory claim.
9. Publish privacy-safe per-question aggregates, run manifests, dataset revision and SHA-256, source commit, environment lock, and checksums. Never export raw questions, answers, or conversation text.

## Decision rule

The role-separation hypothesis receives support only if C2 improves over C1 on a predeclared primary metric, with uncertainty intervals that exclude a practically negligible effect, and the result is confirmed on data not used for feature selection. C2 beating C0 alone is insufficient. If C1 and C2 are equivalent, report that lexical question similarity helps but role partitioning adds no demonstrated value. If C3/C4 match C2, describe the result as ordinary lexical retrieval rather than a novel role-aware mechanism.

## Current execution constraints

No rerun is represented by this document. If the dataset is unavailable, the environment has no network, or dependencies cannot be installed, record the experiment as **not executed**. Agreement among aggregate CSVs, sign tests, and Holm-adjusted p-values is an internal consistency check, not a computational rerun or independent reproduction.
