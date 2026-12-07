# Project Structure

This repository keeps the research pipeline and the local Nextcloud testbed together while excluding generated runtime state.

## Testbed And Fault Injection

- `nextcloud-ai/docker-compose.yml` starts the Nextcloud, MariaDB, Redis, Prometheus, Loki, Promtail, Grafana, and exporter stack.
- `nextcloud-ai/prometheus.yml` defines metric scrape targets.
- `nextcloud-ai/loki-config.yml` configures local Loki storage.
- `nextcloud-ai/promtail-config.yml` ships Docker container logs to Loki.
- `nextcloud-ai/load_simulator.py` generates user activity and injects resource, network, availability, I/O, security, and cascade faults.
- `nextcloud-ai/reprovision_users.ps1` helps recreate local Nextcloud test users.

## Collection

- `nextcloud-ai/data_harvest.py` queries Prometheus, reads log streams/raw logs, and writes harvested datasets for preprocessing.
- `nextcloud-ai/diagnose_labels.py` and `nextcloud-ai/debug_inference.py` are diagnostic helpers for Prometheus labels and inference behavior.

## Preprocessing

- `data_preprocessing.py` combines metrics, logs, and injection labels into healthy training data and mixed test data.
- `summarize_data.py`, `check_means.py`, and `check_stability.py` provide quick sanity checks over generated datasets and model behavior.

## Model Training

- `preprocess_train.py` defines the custom graph attention layer, prepares sliding windows, trains the proposed GAT-LSTM autoencoder, trains recurrent baselines, computes thresholds, and writes evaluation artifacts.

## Live Inference And XRCA

- `live_inference.py` polls Prometheus, maintains recent windows, scores anomalies with the trained model, smooths decisions, and reports root-cause indicators by service and feature group.

## Evaluation

- `research_evaluation.py` reads saved evaluation artifacts and produces threshold sensitivity, baseline comparison, and fault-type metrics.
- `test_inference_logic.py` contains focused inference logic checks.

## Included Research Artifacts

The repository includes selected artifacts from the original
research experiments:

- Trained GAT-LSTM, RNN, GRU, and LSTM autoencoders.
- Fitted preprocessing scalers.
- Feature definitions.
- TF-IDF vectorizer and SVD model.
- Evaluation arrays and anomaly thresholds.
- Architecture and model comparison visualizations.

## Excluded Runtime State

The following are excluded from version control:

- Docker database and Nextcloud runtime directories.
- Harvested operational logs and metrics.
- Generated training and testing datasets.
- Virtual environments and Python caches.
- Environment secrets and temporary files.

## Reproducibility

The original experiments were conducted in a controlled
Nextcloud testbed. Full experimental reproduction requires
the corresponding datasets, infrastructure configuration,
and compatible dependency versions.

Saved research artifacts are provided for reference and
further experimentation.
