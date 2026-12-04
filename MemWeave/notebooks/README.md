# Notebook index

This directory contains the canonical notebook sequence for MemWeave. The project has two related but distinct result stages; consult the corresponding result documentation before comparing metrics.

| Order | Canonical file | Role | Output status |
|---|---|---|---|
| 00 | `00_MemWeave_2_0.ipynb` | Initial real-data pipeline and early comparisons | Historical notebook |
| 01 | `01_MemWeave_2_1.ipynb` | Fair-baseline and benchmark-structure audit | Executed copy with saved outputs |
| 02 | `02_MemWeave_2_2.ipynb` | Revised model selection, tuning, external and QA analyses | Source notebook; outputs preserved separately under `../results/v2_2/` |
| 03 | `03_memweave_v2_3_addendum.ipynb` | Corrected inference and component/evidence-limit audit | Addendum; reads saved outputs |
| 04 | `04_MemWeave_Final.ipynb` | Leak-controlled evaluation workflow and role-aware locked-test follow-up | Source notebook |
| 04e | `04_MemWeave_Final_Executed.ipynb` | Executed record of the final locked-test and paired statistical audit | 94 executed code cells; final audit outputs retained; debug conversation outputs removed |

## Research follow-up notebooks (separate from the canonical sequence)

- `05_MemWeave_Kaggle_Followup.ipynb` — Stage C question-conditioned follow-up, feature ablations and frozen LoCoMo transfer. This repository copy has saved outputs cleared for privacy; aggregate results and the 54 PASS / 3 WARNING / 0 FAIL artifact-audit summary are documented separately. Rerun only with the exact datasets and environment recorded in its manifest.
- `06_Stage_BC_Controlled_Reconciliation.ipynb` — controlled Stage B/C reconciliation workflow and provenance checks. It does not retroactively make Stage B and Stage C results interchangeable.

These are supplemental research notebooks and do not replace notebooks 00–04 or claim independent replication. The Stage B/C role-aware follow-up uses question-conditioned question-to-message similarity; comparisons against a question-blind baseline do not isolate the contribution of speaker-role separation. The Stage C result is a separate historical run, not an independent replication.

## Current role-aware evaluation

The final follow-up compares a baseline feature set with the same baseline plus six message-role-aware features. It uses `same_pipeline`, logistic regression (`C=0.3`), a 10% word-count budget proxy, 235 DEV questions and 235 held-out TEST questions. Exact OOF score reconstruction passed for both variants before test evaluation.

The held-out budgeted evidence recall was 0.4042 (baseline) and 0.7094 (role-aware), a paired gain of 0.3052 (95% question-level bootstrap CI [0.252979, 0.359574]). See [the full audit summary](../results/final_locked_test/README.md) and [aggregated category table](../results/final_locked_test/question_type_breakdown.csv).

The executed notebook is a record of the run, not a guarantee that its external dataset can still be fetched unchanged. See [`data_provenance.md`](../results/final_locked_test/data_provenance.md) for the missing per-question export and checksum limitations.

## Recommended execution

1. Read the [project guide](../README.md) and the relevant result notes.
2. Run historical v2.0–v2.2 notebooks only when reproducing those stages.
3. Run the v2.3 addendum against its saved artifacts; it is not a fresh training run.
4. Run the final notebook from a clean kernel and preserve its complete outputs, configuration, dataset checksums and per-question CSVs.
5. Before reporting the role-aware result, verify OOF reconstruction and confirm that no test data are used for tuning.

## Reproducibility and limitations

The role-aware audit used 50,000 paired bootstrap resamples and 200,000 sign-flip permutations. Inference resamples questions rather than conversation clusters. The research process was iterative, not preregistered; the held-out test split is not an independent benchmark. Evidence recall does not establish improved LLM answer accuracy.

Benchmark JSONs, feature caches and raw per-question exports are not stored in this directory. Store large artifacts in Git LFS or an external artifact store after checking dataset terms.


## Archive

Executed snapshots and superseded runners are kept under [archive/](archive/). The consolidated Kaggle snapshot is archive-only and does not replace canonical Notebook 06. An uploaded notebook whose contents have not yet been reviewed is preserved as [unclassified_notebook529e9395ae_3.ipynb](archive/unclassified_notebook529e9395ae_3.ipynb); do not cite it as a canonical experiment until its provenance and contents are checked.
