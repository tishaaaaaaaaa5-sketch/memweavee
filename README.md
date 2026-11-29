# MemWeave

<p align="center">
  <strong>Evidence-aware memory for long-horizon conversational systems</strong><br>
  Preserve the conversational evidence that makes future questions answerable — under an explicit memory budget.
</p>

<p align="center">
  <a href="https://tishaaaaaaaaa5-sketch.github.io/memweavee/">Live project</a> ·
  <a href="https://tishaaaaaaaaa5-sketch.github.io/memweavee/research.html">Research portal</a> ·
  <a href="https://tishaaaaaaaaa5-sketch.github.io/memweavee/workspace.html">Interactive workspace</a> ·
  <a href="MemWeave/README.md">Technical guide</a>
</p>

<p align="center">
  <a href="https://github.com/tishaaaaaaaaa5-sketch/memweavee/actions/workflows/memweave-platform-ci.yml"><img src="https://github.com/tishaaaaaaaaa5-sketch/memweavee/actions/workflows/memweave-platform-ci.yml/badge.svg" alt="MemWeave platform CI"></a>
  <a href="https://github.com/tishaaaaaaaaa5-sketch/memweavee/actions/workflows/pages.yml"><img src="https://github.com/tishaaaaaaaaa5-sketch/memweavee/actions/workflows/pages.yml/badge.svg" alt="GitHub Pages deployment"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10 or newer">
  <img src="https://img.shields.io/badge/Research-Active-6f42c1" alt="Active research">
</p>

---

## Overview

Long-running conversations contain more information than a system can keep in its active context indefinitely. Summarizing everything is not enough: a memory system must decide **which evidence to preserve**, retrieve the right evidence for a later question, and respect a finite storage budget.

**MemWeave** is a research project investigating evidence-aware memory retention and retrieval for long-horizon conversational systems. It studies session-level retention policies, conversational and message-role features, budget-constrained selection, retrieval, and downstream reader performance.

The central research question is:

> **When a conversational system cannot retain its entire history, which evidence should it preserve so that future questions remain answerable?**


The repository combines a notebook-led experimental record with an installable Python research package, audit utilities, automated tests, and a static browser-based research workspace.

> **Scope note:** MemWeave is a research platform and prototype, not a production-ready hosted memory service. The browser workspace uses transparent heuristics; it is not the trained selector used in the benchmark experiments.

## Research results

The results below come from distinct experimental stages and endpoints. They should not be pooled into one score or interpreted as independent replications.

### LongMemEval-S — role-aware evidence retention

<details open>
<summary><strong>Stage C: regenerated evaluation</strong></summary>

The repository combines a notebook-led experimental record with an installable Python research package, audit utilities, automated tests, and a static browser-based research workspace.

> **Scope note:** MemWeave is a research platform and prototype, not a production-ready hosted memory service. The browser workspace uses transparent heuristics; it is not the trained selector used in the benchmark experiments.

## Research results

The results below come from distinct experimental stages and endpoints. They should not be pooled into one score or interpreted as independent replications.


### LongMemEval-S — historical question-conditioned scoring results


- **Absolute improvement:** +41.65 percentage points.
- **Evaluation:** 235 held-out TEST questions; 235 DEV questions.
- **Selector:** logistic regression, C = 0.3.
- **Budget:** 10% of candidate-pool word count (a proxy, not exact tokenizer accounting).
- **Paired question-bootstrap 95% CI for the gain:** +35.87 to +47.42 percentage points.
- **Dataset provenance:** pinned LongMemEval-S cleaned revision and SHA-256 are recorded in the [follow-up report](MemWeave/results/followup_2026/README.md).

This is a regenerated run, not an independent replication. It is kept separate from Stage B because the two runs produced different role-aware scores.

</details>

<details>
<summary><strong>Stage B: earlier locked-test audit</strong></summary>

| Measure | Baseline | Role-aware |
|---|---:|---:|
| Budgeted evidence recall | 40.42% | **70.94%** |

- **Absolute improvement:** +30.52 percentage points.
- **Evaluation:** 235 held-out TEST questions from the same LongMemEval-S evaluation setting.
- **Paired question-bootstrap 95% CI for the gain:** +25.30 to +35.96 percentage points.
- **Audit:** out-of-fold score reconstruction matched exactly before locked-test scoring.

Stage B is a separate historical result, not a value to average with Stage C. Its exact source-dataset checksum and privacy-safe per-question export were not preserved in the committed release; see the [Stage B provenance report](MemWeave/results/final_locked_test/data_provenance.md).

</details>


<badge>Mechanism not isolated</badge>

**Important correction:** the later “role-aware” feature bundle is question-conditioned. The executed notebook computes TF-IDF cosine similarity between each evaluation question and individual candidate-session messages, then aggregates the similarities separately for user and assistant messages. The reported comparisons therefore pit a question-blind baseline against an augmented scorer that can see the question. They do not isolate the incremental value of role separation, and they are not evidence for query-agnostic memory construction.

<details open>
<summary><strong>Stage C: regenerated historical evaluation</strong></summary>

| Measure | Question-blind baseline | Question-conditioned augmented scorer |
|---|---:|---:|
| Budgeted evidence recall | 40.42% | **82.06%** |

- **Observed difference:** +41.65 percentage points; not an estimate of the role-separation effect.
- **Evaluation:** 235 TEST questions; 235 DEV questions.
- **Model:** logistic regression, C = 0.3.
- **Budget:** 10% of candidate-pool word count, not exact tokenizer accounting.
- **Paired question-bootstrap 95% CI:** +35.87 to +47.42 percentage points for this historical comparison.
- **Provenance:** pinned revision and SHA-256 in the [follow-up report](MemWeave/results/followup_2026/README.md).

This is a regenerated historical run, not independent replication. Stage B and Stage C remain separate records.

</details>

<details>
<summary><strong>Stage B: earlier locked-test audit</strong></summary>

| Measure | Question-blind baseline | Question-conditioned augmented scorer |
|---|---:|---:|
| Budgeted evidence recall | 40.42% | **70.94%** |

- **Observed difference:** +30.52 percentage points; not an estimate of the role-separation effect.
- **Evaluation:** 235 TEST questions in the same LongMemEval-S setting.
- **Paired question-bootstrap 95% CI:** +25.30 to +35.96 percentage points.
- **Audit:** out-of-fold score reconstruction matched exactly before locked-test scoring.

Stage B is a separate historical record. Its exact source-dataset checksum and privacy-safe per-question export were not preserved; see the [Stage B provenance report](MemWeave/results/final_locked_test/data_provenance.md).

</details>

**Required next comparison:** role-partitioned question-to-message similarity must be compared against (1) the same question similarity aggregated over all messages without role splits, and (2) direct question-to-session TF-IDF and BM25 retrieval. The existing LongMemEval test split has already been examined under multiple configurations and should remain exploratory, not be reused for confirmatory tuning. See the [matched-control protocol](MemWeave/docs/research/QUESTION_CONDITIONED_CONTROL_PROTOCOL.md).


### LoCoMo — frozen cross-dataset transfer

| Speaker-role orientation | Baseline macro recall | Role-aware macro recall |
|---|---:|---:|
| speaker_a as user | 9.35% | **61.69%** |
| speaker_b as user | 9.35% | **61.65%** |

- **Scope:** 10 conversation clusters and 1,536 questions per orientation.
- The selectors were trained on LongMemEval and frozen before LoCoMo evaluation; LoCoMo was not used for fitting or tuning.
- Conversation-cluster bootstrap intervals were positive in both orientations.

This is encouraging transfer evidence, but ten conversation clusters are not enough to establish broad generalization. The two role orientations are sensitivity analyses, not independent replications. See the [Stage C follow-up report](MemWeave/results/followup_2026/README.md).

### LoCoMo — exploratory downstream reader evaluation

A corrected FLAN-T5-small evaluation tested whether selected memory also helps a fixed reader answer questions.

| Measure | Baseline | Role-aware |
|---|---:|---:|
| Token F1 | 0.1015 | **0.2057** |
| Exact match | 0.035 | **0.080** |

- **Scope:** 200 questions across 10 conversation clusters.
- **Paired conversation-cluster bootstrap CI for token-F1 improvement:** +0.0507 to +0.1586.
- The corrected prompt audit verified that all 800 generated method prompts preserved the full question and remained within the 512-token input limit.

This is exploratory evidence for one reader, one sample, and one context-packing configuration. All memory-method contexts were shortened to fit the reader window; later packing-policy diagnostics show that answer quality is sensitive to how retrieved sessions are packed. It is not a general claim about answer quality across models or datasets. See the [corrected reader-QA report](MemWeave/results/followup_2026/LOCOMO_END_TO_END_READER_QA_INITIAL_RESULTS.md).

### How to interpret these metrics

- **Evidence recall** measures whether annotated evidence is retained or recovered. It is not answer accuracy.
- **Reader token F1 and exact match** measure lexical overlap with reference answers. They do not fully measure semantic correctness, grounding, or hallucination.
- **Word-count budgets** are proxies for token budgets unless a report explicitly specifies tokenizer-based accounting.
- **Stage B and Stage C** are separate runs on the same benchmark setting, not independent replications.

For the complete experimental record, start with the [results index](MemWeave/results/README.md).

## Method and system design

MemWeave separates the memory pipeline into stages so that each outcome can be measured and audited independently.

~~~mermaid
flowchart TD
    A["Conversation history"] --> B["Message and session processing"]
    B --> C["Candidate evidence representation"]
    C --> D["Feature extraction and relevance scoring"]
    D --> E["Budget-constrained retention"]
    E --> F["Question-conditioned retrieval"]
    F --> G["Context selection and packing"]
    G --> H["Fixed downstream reader"]
    H --> I["Evaluation and audit"]
    I --> J["Evidence retention / recall"]
    I --> K["Reader answer quality"]
    I --> L["Budget utilization"]
    I --> M["Provenance and error analysis"]
~~~

### Evaluation layers

1. **Candidate construction:** transform conversation history into auditable candidate units.
2. **Retention:** choose which sessions or evidence units survive a declared budget.
3. **Retrieval:** recover evidence relevant to a later question from retained memory.
4. **Context construction:** fit selected evidence into a reader's input window.
5. **Downstream answering:** evaluate a fixed reader separately from retrieval metrics.
6. **Audit:** connect results to code, data provenance, configuration, and derived artifacts.


A result at one stage does not automatically establish an improvement at later stages.

## What is implemented

| Component | Current capability | Research status |
|---|---|---|
| Notebook experiments | Historical query-agnostic studies, role-aware evaluation, ablations, transfer and reader analyses | Executed studies with stage-specific limitations |
| Python package | Installable package, CLI, configuration loading, experiment runner and run registry | Research tooling; extracted pipeline is not a full replacement for the canonical notebooks |
| Evaluation utilities | Aggregate-artifact validation, metric helpers, provenance checks and browser annotation audits | Component-level validation |
| Streamlit dashboard | Read-only aggregate results and local run-history inspection | Research dashboard |
| FastAPI endpoints | Read-only research-result endpoints and optional local workspace API | Local-development capability; not deployed as a public backend |
| Browser workspace | Transcript ingestion, heuristic retention, lexical retrieval, local persistence and JSON backup/import | Application prototype; not the trained research selector |
| MFAR | Failure taxonomy, trace schema, retention adapter and runtime instrumentation components | Proposed framework with partial tooling; not validated end-to-end |
| MW-ECS | Evidence-coverage selection objective and research specification | Proposed objective; implementation and empirical validation remain pending |

The [technical guide](MemWeave/README.md), [platform guide](MemWeave/PLATFORM_GUIDE.md), and [web application guide](MemWeave/WEB_APP_GUIDE.md) document the exact scope of each component.

## Quick start

### Requirements

- Python 3.10 or newer.
- Git.
- Optional: Streamlit for the dashboard; FastAPI and Uvicorn for the API.

### Install the research package

From the repository root:

~~~bash
python -m pip install -e "MemWeave[dev,research]"
~~~

Run the package tests:

~~~bash
pytest MemWeave/tests
~~~

Check the installed command:

~~~bash
memweave --version
~~~

### Validate the committed aggregate results

~~~bash
python MemWeave/scripts/validate_release.py
~~~

Or use the CLI configuration:

~~~bash
memweave evaluate --config MemWeave/configs/role_aware.yaml
~~~

**Important:** this command audits the consistency of committed aggregate artifacts. It does not retrain the selector, download benchmark data, recreate missing per-question predictions, or constitute an independent reproduction.

### Launch the optional dashboard

~~~bash
python -m pip install -e "MemWeave[dev,dashboard,research]"
memweave serve
~~~

### Run the optional local API

~~~bash
python -m pip install -e "MemWeave[api]"
uvicorn api.app:app --app-dir MemWeave --reload
~~~

The API and dashboard run locally; GitHub Pages hosts only the static website. See the [platform guide](MemWeave/PLATFORM_GUIDE.md) for commands, endpoints, and run-registry details.

## Interactive project

The public website provides two complementary entry points:

- **[Research portal](https://tishaaaaaaaaa5-sketch.github.io/memweavee/research.html):** research overview, experiment history, results, limitations, and an interactive selection-mechanism explorer.
- **[Browser workspace](https://tishaaaaaaaaa5-sketch.github.io/memweavee/workspace.html):** paste a transcript, inspect heuristic retention decisions, search retained evidence, and export or import a JSON backup.

The workspace stores its data in the visitor's browser. It does not upload conversation content to a MemWeave server. Its scoring and retrieval are transparent heuristics, not the trained logistic-regression selector or the benchmark evaluation pipeline. Browser storage is local to the browser profile and device; export backups that need to be preserved.

## Reproducibility and data handling

Reproducibility is treated as an explicit engineering requirement, not inferred from a passing test or notebook execution.

### What is available

- Versioned notebooks and result reports.
- A Python package with unit tests and continuous-integration workflows.
- Run manifests, checksums, configuration records, and a local SQLite run registry for supported pipeline runs.
- Aggregate result artifacts and validation scripts.
- A Stage C follow-up with pinned dataset revisions and SHA-256 records.
- A Stage C artifact audit reporting **54 PASS, 3 WARNING, 0 FAIL**.

### What is not yet complete

- Stage B's exact source-dataset checksum and privacy-safe per-question export are absent from the committed release.
- The Stage C artifact audit is not an independent rerun; its remaining warnings include independent budget reconstruction and end-to-end evidence-mapping checks.
- A clean, independently executed reproduction has not been established.
- Some reported experiments use a word-count proxy rather than exact tokenizer accounting.
- Conversation-level dependence remains a concern where inference resamples questions rather than conversations.

See the [reproducibility audit](MemWeave/docs/reproducibility/REPRODUCIBILITY_AUDIT.md), [Stage B provenance inventory](MemWeave/results/final_locked_test/data_provenance.md), and [Stage C follow-up report](MemWeave/results/followup_2026/README.md).

### Privacy and licensing

Raw benchmark conversations, questions, answers, and text-bearing intermediate outputs must not be committed or redistributed unless dataset terms, attribution, and privacy requirements have been reviewed. The repository previously withdrew a text-bearing research archive from the current branch; removal from the current tree does not erase earlier Git history or copies already downloaded. See the [research archive content audit](MemWeave/docs/reproducibility/RESEARCH_ARCHIVE_CONTENT_AUDIT_2026-11-27.md).

## Limitations and open research questions

The current evidence supports continued investigation, not a claim that every component is solved.

1. **Stage B/C reconciliation:** explain the difference between the 70.94% and 82.06% LongMemEval role-aware results without conflating runs.
2. **Mechanism isolation:** the Stage C ablation attributes most of the observed gain to the message-similarity feature group; the independent contribution of every role feature is not established.


A result at one stage does not automatically establish an improvement at later stages.

## What is implemented

| Component | Current capability | Research status |
|---|---|---|
| Notebook experiments | Historical query-agnostic studies, role-aware evaluation, ablations, transfer and reader analyses | Executed studies with stage-specific limitations |
| Python package | Installable package, CLI, configuration loading, experiment runner and run registry | Research tooling; extracted pipeline is not a full replacement for the canonical notebooks |
| Evaluation utilities | Aggregate-artifact validation, metric helpers, provenance checks and browser annotation audits | Component-level validation |
| Streamlit dashboard | Read-only aggregate results and local run-history inspection | Research dashboard |
| FastAPI endpoints | Read-only research-result endpoints and optional local workspace API | Local-development capability; not deployed as a public backend |
| Browser workspace | Transcript ingestion, heuristic retention, lexical retrieval, local persistence and JSON backup/import | Application prototype; not the trained research selector |
| MFAR | Failure taxonomy, trace schema, retention adapter and runtime instrumentation components | Proposed framework with partial tooling; not validated end-to-end |
| MW-ECS | Evidence-coverage selection objective and research specification | Proposed objective; implementation and empirical validation remain pending |

The [technical guide](MemWeave/README.md), [platform guide](MemWeave/PLATFORM_GUIDE.md), and [web application guide](MemWeave/WEB_APP_GUIDE.md) document the exact scope of each component.

## Quick start

### Requirements

- Python 3.10 or newer.
- Git.
- Optional: Streamlit for the dashboard; FastAPI and Uvicorn for the API.

### Install the research package

From the repository root:

~~~bash
python -m pip install -e "MemWeave[dev,research]"
~~~

Run the package tests:

~~~bash
pytest MemWeave/tests
~~~

Check the installed command:

~~~bash
memweave --version
~~~

### Validate the committed aggregate results

~~~bash
python MemWeave/scripts/validate_release.py
~~~

Or use the CLI configuration:

~~~bash
memweave evaluate --config MemWeave/configs/role_aware.yaml
~~~

**Important:** this command audits the consistency of committed aggregate artifacts. It does not retrain the selector, download benchmark data, recreate missing per-question predictions, or constitute an independent reproduction.

### Launch the optional dashboard

~~~bash
python -m pip install -e "MemWeave[dev,dashboard,research]"
memweave serve
~~~

### Run the optional local API

~~~bash
python -m pip install -e "MemWeave[api]"
uvicorn api.app:app --app-dir MemWeave --reload
~~~

The API and dashboard run locally; GitHub Pages hosts only the static website. See the [platform guide](MemWeave/PLATFORM_GUIDE.md) for commands, endpoints, and run-registry details.

## Interactive project

The public website provides two complementary entry points:

- **[Research portal](https://tishaaaaaaaaa5-sketch.github.io/memweavee/research.html):** research overview, experiment history, results, limitations, and an interactive selection-mechanism explorer.
- **[Browser workspace](https://tishaaaaaaaaa5-sketch.github.io/memweavee/workspace.html):** paste a transcript, inspect heuristic retention decisions, search retained evidence, and export or import a JSON backup.

The workspace stores its data in the visitor's browser. It does not upload conversation content to a MemWeave server. Its scoring and retrieval are transparent heuristics, not the trained logistic-regression selector or the benchmark evaluation pipeline. Browser storage is local to the browser profile and device; export backups that need to be preserved.

## Reproducibility and data handling

Reproducibility is treated as an explicit engineering requirement, not inferred from a passing test or notebook execution.

### What is available

- Versioned notebooks and result reports.
- A Python package with unit tests and continuous-integration workflows.
- Run manifests, checksums, configuration records, and a local SQLite run registry for supported pipeline runs.
- Aggregate result artifacts and validation scripts.
- A Stage C follow-up with pinned dataset revisions and SHA-256 records.
- A Stage C artifact audit reporting **54 PASS, 3 WARNING, 0 FAIL**.

### What is not yet complete

- Stage B's exact source-dataset checksum and privacy-safe per-question export are absent from the committed release.
- The Stage C artifact audit is not an independent rerun; its remaining warnings include independent budget reconstruction and end-to-end evidence-mapping checks.
- A clean, independently executed reproduction has not been established.
- Some reported experiments use a word-count proxy rather than exact tokenizer accounting.
- Conversation-level dependence remains a concern where inference resamples questions rather than conversations.

See the [reproducibility audit](MemWeave/docs/reproducibility/REPRODUCIBILITY_AUDIT.md), [Stage B provenance inventory](MemWeave/results/final_locked_test/data_provenance.md), and [Stage C follow-up report](MemWeave/results/followup_2026/README.md).

### Privacy and licensing

Raw benchmark conversations, questions, answers, and text-bearing intermediate outputs must not be committed or redistributed unless dataset terms, attribution, and privacy requirements have been reviewed. The repository previously withdrew a text-bearing research archive from the current branch; removal from the current tree does not erase earlier Git history or copies already downloaded. See the [research archive content audit](MemWeave/docs/reproducibility/RESEARCH_ARCHIVE_CONTENT_AUDIT_2026-11-27.md).

## Limitations and open research questions

The current evidence supports continued investigation, not a claim that every component is solved.

1. **Stage B/C reconciliation:** explain the difference between the 70.94% and 82.06% LongMemEval role-aware results without conflating runs.
2. **Mechanism isolation:** the final notebook uses question-conditioned TF-IDF similarity to individual messages, split by user/assistant role. The original comparison is against a question-blind baseline, so it does not isolate the benefit of role separation. Matched all-message TF-IDF, session TF-IDF, and BM25 controls remain required.

3. **External validation:** LoCoMo transfer is promising but covers only ten conversation clusters.
4. **Reader robustness:** the corrected reader study is exploratory and sensitive to context-packing choices.
5. **Budget fidelity:** replace word-count proxies with exact tokenizer-based accounting where still used.
6. **Cluster-aware inference:** use more independent conversations and cluster-level uncertainty estimates.
7. **MFAR validation:** instrument construction, retention, retrieval, and answering in one real pipeline before claiming lifecycle diagnosis.
8. **MW-ECS implementation:** turn the proposed evidence-coverage objective into a tested selector and evaluate it against aligned baselines.


## Repository structure

~~~text
.
├── MemWeave/
│   ├── notebooks/       # Canonical and follow-up experiment notebooks
│   ├── src/memweave/    # Python package and research tooling
│   ├── tests/           # Package and audit tests
│   ├── configs/         # Experiment and pipeline configurations
│   ├── results/         # Reports, manifests, and aggregate outputs
│   ├── docs/            # Method, instrumentation, and reproducibility docs
│   ├── dashboard/       # Streamlit research dashboard
│   └── api/             # Optional FastAPI application
├── site/                # Static GitHub Pages research portal and workspace
├── tests/               # Browser evidence-engine tests
└── .github/workflows/   # CI, artifact validation, and Pages deployment
~~~

## Key research documents



## Repository structure

~~~text
.
├── MemWeave/
│   ├── notebooks/       # Canonical and follow-up experiment notebooks
│   ├── src/memweave/    # Python package and research tooling
│   ├── tests/           # Package and audit tests
│   ├── configs/         # Experiment and pipeline configurations
│   ├── results/         # Reports, manifests, and aggregate outputs
│   ├── docs/            # Method, instrumentation, and reproducibility docs
│   ├── dashboard/       # Streamlit research dashboard
│   └── api/             # Optional FastAPI application
├── site/                # Static GitHub Pages research portal and workspace
├── tests/               # Browser evidence-engine tests
└── .github/workflows/   # CI, artifact validation, and Pages deployment
~~~

## Key research documents


| Resource | Description |
|---|---|
| [Project guide](MemWeave/README.md) | Research stages, notebooks, package commands and browser audit bridge |
| [Notebook index](MemWeave/notebooks/README.md) | Canonical notebook sequence and execution guidance |
| [Results index](MemWeave/results/README.md) | Directory of experimental reports and artifacts |
| [Stage B locked-test report](MemWeave/results/final_locked_test/README.md) | Earlier 70.94% LongMemEval result and statistical audit |
| [Stage C follow-up report](MemWeave/results/followup_2026/README.md) | Regenerated 82.06% result, ablations and LoCoMo transfer |
| [Corrected reader-QA report](MemWeave/results/followup_2026/LOCOMO_END_TO_END_READER_QA_INITIAL_RESULTS.md) | Exploratory FLAN-T5-small downstream evaluation |
| [Stage B/C reconciliation](MemWeave/results/stage_bc_2026-11-26/README.md) | Controlled reconstruction and implementation contrasts |
| [Reproducibility audit](MemWeave/docs/reproducibility/REPRODUCIBILITY_AUDIT.md) | Missing provenance and requirements for a clean rerun |
| [MFAR design](MemWeave/docs/research/MFAR_ALGORITHM_DESIGN.md) | Proposed memory-failure diagnosis framework |
| [Platform guide](MemWeave/PLATFORM_GUIDE.md) | CLI, dashboard, API, run registry and browser audit |
| [Web application guide](MemWeave/WEB_APP_GUIDE.md) | Browser workspace behavior, privacy and deployment boundaries |

## Citation

MemWeave is an ongoing research project and does not yet have a finalized publication citation. Until a manuscript and author list are finalized, cite the repository and identify the work as an ongoing research project.

**Repository:** https://github.com/tishaaaaaaaaa5-sketch/memweavee

**Current claim status:** the historical question-conditioned score is descriptive and exploratory; incremental role-awareness benefit is unestablished. See the [control protocol](MemWeave/docs/research/QUESTION_CONDITIONED_CONTROL_PROTOCOL.md).

---

<p align="center">
  <strong>MemWeave — Preserve the evidence that makes future conversations answerable.</strong>
</p>
