# Reproducibility audit

## Current state

The role-aware locked-test report records LongMemEval-S cleaned and the expected file name, but the exact dataset revision and SHA-256 for the evaluated file were not preserved in the supplied run outputs. The raw per-question export and audit manifest described by the notebook are also absent from the repository snapshot.

The repository supports inspection of the notebook and aggregate findings, but is not yet a complete end-to-end reproduction package.

## Committed artifact consistency check

From the repository root, run `python MemWeave/scripts/validate_release.py`. This checks internal agreement among the committed run manifest, paired audit JSON, and question-type aggregate CSV using only the Python standard library. A successful check does not rerun training/evaluation, recover missing per-question rows, verify the source dataset, or establish independent generalization. The current release is expected to warn that the dataset SHA-256 and privacy-safe per-question export are absent.

## Required additions for the next rerun

- [ ] Pin the LongMemEval dataset revision or immutable download URL.
- [ ] Save SHA-256 of the exact source dataset file before preprocessing.
- [ ] Record Python, OS, package versions, and a full dependency lock.
- [ ] Record preprocessing configuration and hash the processed dataset.
- [ ] Record git commit SHA, random seeds, feature schema, hyperparameters, and split IDs.
- [ ] Save a run manifest with exact commands and timestamps.
- [ ] Export per-example identifiers, ranks, recall values, and paired differences without conversation text or answers.
- [ ] Hash each result export and link it to source data and code commit.
- [ ] Provide a clean-kernel reproduction command or notebook sequence.
- [ ] Verify a clean rerun reproduces aggregate tables within a stated tolerance.

## Privacy and licensing

Do not commit raw conversation histories, answers, or session text merely to make the experiment reproducible. Use benchmark-provided access routes and publish only minimal derived audit data allowed by the dataset terms. Include license and attribution for every dataset.

## Stage C — Regenerated follow-up (separate historical record)

The later Kaggle follow-up records a separate LongMemEval-S run and frozen LoCoMo transfer evaluation. It reports baseline evidence recall 0.404184 and question-conditioned augmented-scorer recall 0.820638 (paired gain +0.416454; question-bootstrap 95% CI [0.358723, 0.474184]). The augmented feature bundle uses question-to-message similarity partitioned by speaker role; the comparison against a question-blind baseline does not isolate the incremental value of role separation. The group ablation attributes most of the observed gain to message similarity. Do not present this as proof that role-awareness alone caused the gain.

The run records LongMemEval revision `98d7416c24c778c2fee6e6f3006e7a073259d48f` (SHA-256 `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`) and LoCoMo revision `cbfbc1dba6bc53d00625212a0f22d55ffee7c1fc` (SHA-256 `79fa87e90f04081343b8c8debecb80a9a6842b76a7aa537dc9fdf651ea698ff4`). The notebook's artifact audit reported 54 PASS, 3 WARNING, 0 FAIL. The warnings remain material: independent word-budget reconstruction, end-to-end evidence mapping, and independent replication.

The Stage C notebook source is committed with saved outputs cleared for privacy. Its six generated CSV/JSON exports are not committed here. This repository therefore preserves the source and aggregate report, not a complete independently reproducible artifact bundle. Stage B (0.709433) and Stage C (0.820638) remain separate historical records until their discrepancy is explained.
## Claims

Until missing provenance and exports are restored, describe the result as an aggregate result documented by the saved notebook, not as a fully independently reproducible artifact. See [INDEPENDENT_VALIDATION_PLAN.md](INDEPENDENT_VALIDATION_PLAN.md).
