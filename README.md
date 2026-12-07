cat > README.md <<'EOF'
# GL-STA | Automated Cloud Anomaly Detection

### Graph-Aware Spatio-Temporal Anomaly Detection and Explainable Root Cause Analysis

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana&logoColor=white)
![Nextcloud](https://img.shields.io/badge/Nextcloud-0082C9?logo=nextcloud&logoColor=white)
![MariaDB](https://img.shields.io/badge/MariaDB-003545?logo=mariadb&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)

## Overview

GL-STA is an automated anomaly detection and explainable root cause analysis framework designed for distributed cloud storage environments.

The framework combines infrastructure metrics and application logs to identify abnormal system behaviour using a Graph Attention Network (GAT) and Long Short-Term Memory (LSTM) autoencoder.

The system is implemented using a containerized Nextcloud testbed that supports workload simulation, controlled fault injection, infrastructure monitoring, data collection, model training, evaluation, and live anomaly detection.

## Table of Contents

- [Problem Statement](#problem-statement)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Infrastructure and Observability](#infrastructure-and-observability)
- [Repository Structure](#repository-structure)
- [Model Architecture](#model-architecture)
- [Model Evaluation](#model-evaluation)
- [Getting Started](#getting-started)
- [Execution Workflow](#execution-workflow)
- [Explainable Root Cause Analysis](#explainable-root-cause-analysis)
- [Testing and Diagnostics](#testing-and-diagnostics)
- [Generated Artifacts](#generated-artifacts)
- [Engineering Considerations](#engineering-considerations)
- [Limitations and Future Scope](#limitations-and-future-scope)

## Problem Statement

Modern cloud applications consist of interconnected services that generate large volumes of operational metrics and logs. Failures in one component can affect multiple dependent services, making manual anomaly detection and root cause identification challenging.

Traditional monitoring approaches often rely on static thresholds or isolated service-level observations, limiting their ability to capture complex spatial and temporal relationships.

GL-STA addresses this problem through unified log-metric fusion, graph-aware feature learning, temporal anomaly detection, and explainable root cause analysis.

## Key Features

- Containerized distributed cloud testbed
- Automated infrastructure metrics and log collection
- Unified log-metric feature engineering
- Controlled fault injection and workload simulation
- Graph-aware spatial dependency modelling
- Temporal sequence learning using LSTM
- Unsupervised anomaly detection using autoencoders
- Live anomaly detection against Prometheus metrics
- Explainable root cause analysis
- Comparative evaluation against RNN, GRU, and LSTM baselines
- Reconstruction-error-based anomaly scoring
- Saved model and preprocessing artifacts

## System Architecture

### End-to-End Pipeline

```mermaid
flowchart TD
    A[Workload Simulation and Fault Injection] --> B

    subgraph B[Containerized Cloud Testbed]
        NC[Nextcloud]
        DB[MariaDB]
        RC[Redis]
        NC --> DB
        NC --> RC
    end

    B --> C[Prometheus Metrics]
    B --> D[Loki and Promtail Logs]

    C --> E[Data Collection]
    D --> E

    E --> F[Log-Metric Fusion]
    F --> G[Feature Engineering and Scaling]
    G --> H[Sliding Window Generation]

    H --> I[GAT-LSTM Autoencoder]
    H --> J[RNN GRU LSTM Baselines]

    I --> K[Reconstruction Error]
    J --> L[Comparative Evaluation]

    K --> M[Anomaly Threshold]
    M --> N[Anomaly Detection]
    N --> O[Explainable Root Cause Analysis]

    C --> P[Live Inference]
    I -. Trained Model .-> P
    P --> Q[Live Anomaly Reports]
```

### GAT-LSTM Architecture

![GAT-LSTM Architecture](GAT.jpeg)

The framework consists of six major stages:

1. Infrastructure deployment and workload generation
2. Metrics and log collection
3. Data preprocessing and feature fusion
4. Spatio-temporal model training
5. Anomaly detection and threshold evaluation
6. Explainable root cause analysis

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python |
| Deep Learning | TensorFlow, Keras |
| Spatial Learning | Graph Attention Network |
| Temporal Learning | LSTM, GRU, RNN |
| Anomaly Detection | Autoencoders |
| Cloud Storage | Nextcloud |
| Containerization | Docker, Docker Compose |
| Database | MariaDB |
| Caching | Redis |
| Metrics Collection | Prometheus |
| Log Aggregation | Loki, Promtail |
| Infrastructure Monitoring | cAdvisor, Node Exporter |
| Visualization | Grafana, Matplotlib |
| Data Processing | NumPy, Pandas, Scikit-learn |
| Log Feature Extraction | TF-IDF, SVD |

## Infrastructure and Observability

The Docker Compose testbed includes the following services:

| Component | Purpose |
|---|---|
| Nextcloud | Cloud storage application |
| MariaDB | Persistent application database |
| Redis | Application caching |
| Prometheus | Infrastructure metric collection |
| cAdvisor | Container resource monitoring |
| Node Exporter | Host-level system metrics |
| MySQL Exporter | Database monitoring |
| Redis Exporter | Cache monitoring |
| Blackbox Exporter | Endpoint availability monitoring |
| Loki | Centralized log aggregation |
| Promtail | Log collection and forwarding |
| Grafana | Infrastructure visualization |

These components provide the infrastructure required to simulate application workloads, collect operational telemetry, and evaluate anomaly detection behaviour.

## Repository Structure

```text
GL-STA-Cloud-Anomaly-Detection/
│
├── nextcloud-ai/
│   ├── docker-compose.yml
│   ├── prometheus.yml
│   ├── loki-config.yml
│   ├── promtail-config.yml
│   ├── data_harvest.py
│   ├── load_simulator.py
│   ├── debug_inference.py
│   ├── diagnose_labels.py
│   └── reprovision_users.ps1
│
├── docs/
│   ├── PROJECT_STRUCTURE.md
│   └── GITHUB_UPLOAD.md
│
├── data_preprocessing.py
├── preprocess_train.py
├── live_inference.py
├── research_evaluation.py
│
├── test_inference_logic.py
├── check_means.py
├── check_stability.py
├── summarize_data.py
│
├── gat_lstm_autoencoder.keras
├── gru_autoencoder.keras
├── lstm_autoencoder.keras
├── rnn_autoencoder.keras
│
├── scaler.pkl
├── scaler_combined.pkl
├── scaler_raw.pkl
├── features.pkl
├── tfidf_vectorizer.pkl
├── log_svd_model.pkl
│
├── eval_artifacts.npz
├── model_thresholds.json
├── anomaly_stats.json
├── threshold.txt
│
├── GAT.jpeg
├── model_comparison.png
├── requirements.txt
├── .gitignore
└── README.md
```

### Core Modules

| Module | Responsibility |
|---|---|
| `data_preprocessing.py` | Log-metric fusion, feature engineering, and dataset generation |
| `preprocess_train.py` | Sliding-window generation, model training, and evaluation |
| `live_inference.py` | Online anomaly detection and root-cause signals |
| `research_evaluation.py` | Threshold analysis and comparative evaluation |
| `data_harvest.py` | Collection of infrastructure metrics and logs |
| `load_simulator.py` | Workload generation and controlled fault injection |
| `test_inference_logic.py` | Inference logic validation |

## Model Architecture

The proposed GAT-LSTM autoencoder combines spatial and temporal learning mechanisms.

### Graph Attention Network (GAT)

Captures spatial dependencies between interconnected cloud services by assigning attention weights to graph-based relationships.

### Long Short-Term Memory (LSTM)

Captures temporal dependencies in sequential infrastructure observations and identifies changes in operational behaviour over time.

### Autoencoder

Learns normal operational patterns and uses reconstruction errors to identify potentially anomalous observations.

### Anomaly Detection

Reconstruction errors are compared against configured anomaly thresholds to identify deviations from learned normal behaviour.

## Model Evaluation

The proposed architecture is evaluated against three recurrent autoencoder baselines:

| Model | Learning Mechanism |
|---|---|
| RNN Autoencoder | Recurrent sequence learning |
| GRU Autoencoder | Gated temporal learning |
| LSTM Autoencoder | Long-term temporal dependency learning |
| GAT-LSTM Autoencoder | Combined spatial and temporal learning |

### Performance Comparison

![Model Performance Comparison](model_comparison.png)

The evaluation pipeline supports:

- Reconstruction-error analysis
- Anomaly threshold selection
- Baseline model comparison
- Accuracy, precision, recall, and F1-score analysis
- ROC-AUC evaluation
- Research evaluation summaries

## Getting Started

### Prerequisites

- Python
- Git
- Docker Desktop or Docker Engine
- Docker Compose
- Sufficient memory for the containerized testbed

### 1. Clone the Repository

```bash
git clone https://github.com/srinithya182/GL-STA-Cloud-Anomaly-Detection.git

cd GL-STA-Cloud-Anomaly-Detection
```

### 2. Set Up the Python Environment

#### macOS / Linux

```bash
python3 -m venv .venv

source .venv/bin/activate

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

#### Windows PowerShell

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

### 3. Start the Infrastructure

Ensure Docker is running before starting the testbed.

Review and configure the local development credentials in the Docker Compose configuration.

```bash
cd nextcloud-ai

docker compose up -d
```

Verify the running containers:

```bash
docker compose ps
```

### Service Endpoints

| Service | Local Endpoint |
|---|---|
| Nextcloud | http://localhost:8080 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Loki | http://localhost:3100 |

These endpoints are based on the local testbed configuration.

Do not expose development credentials or experimental services directly to public networks.

## Execution Workflow

### Step 1: Generate Workloads and Inject Faults

From the `nextcloud-ai` directory:

```bash
python load_simulator.py
```

### Step 2: Collect Metrics and Logs

```bash
python data_harvest.py
```

### Step 3: Preprocess the Collected Data

Return to the project root:

```bash
cd ..

python data_preprocessing.py
```

### Step 4: Train and Evaluate Models

```bash
python preprocess_train.py
```

### Step 5: Generate Research Evaluation Results

```bash
python research_evaluation.py
```

### Step 6: Run Live Anomaly Detection

```bash
python live_inference.py
```

Live inference requires an active Prometheus endpoint and compatible trained model and preprocessing artifacts.

### Stop the Infrastructure

From the project root:

```bash
cd nextcloud-ai

docker compose down
```

## Explainable Root Cause Analysis

Beyond detecting abnormal behaviour, GL-STA provides root-cause signals to support investigation of affected services and operational features.

The objective is to reduce the manual effort involved in correlating infrastructure observations and identifying potential sources of performance degradation.

Root-cause signals are intended to assist diagnosis rather than establish definitive causal relationships.

## Testing and Diagnostics

The repository includes inference validation and diagnostic utilities:

| Script | Purpose |
|---|---|
| `test_inference_logic.py` | Inference logic validation |
| `check_means.py` | Feature distribution inspection |
| `check_stability.py` | Stability analysis |
| `summarize_data.py` | Dataset summaries |
| `nextcloud-ai/debug_inference.py` | Inference diagnostics |
| `nextcloud-ai/diagnose_labels.py` | Data labelling diagnostics |

These utilities support investigation of preprocessing behaviour, model stability, inference logic, and data labelling.

## Generated Artifacts

### Trained Models

- `gat_lstm_autoencoder.keras`
- `rnn_autoencoder.keras`
- `gru_autoencoder.keras`
- `lstm_autoencoder.keras`

### Preprocessing Artifacts

- `scaler.pkl`
- `scaler_combined.pkl`
- `scaler_raw.pkl`
- `features.pkl`
- `tfidf_vectorizer.pkl`
- `log_svd_model.pkl`

### Evaluation Artifacts

- `eval_artifacts.npz`
- `model_thresholds.json`
- `anomaly_stats.json`
- `threshold.txt`
- `model_comparison.png`

Selected trained models and preprocessing artifacts are included to support experimentation and reproducibility.

Raw operational logs, generated training datasets, local database volumes, runtime state, and environment secrets are excluded from version control.

Serialized model and preprocessing artifacts should only be loaded from trusted sources.

## Engineering Considerations

The implementation explores several practical software engineering challenges:

- Correlating heterogeneous infrastructure metrics and logs
- Capturing dependencies between interconnected services
- Automating workload generation and telemetry collection
- Maintaining consistent preprocessing between training and inference
- Selecting anomaly detection thresholds
- Evaluating model performance under controlled fault scenarios
- Providing interpretable anomaly signals
- Managing containerized infrastructure and service dependencies

## Limitations and Future Scope

- Evaluation across larger distributed environments
- Dynamic graph topology inference
- Adaptive anomaly detection thresholds
- Improved model generalization across workloads
- Automated remediation and incident response
- Integration with production-scale observability platforms
- Expanded automated test coverage
- Continuous integration and deployment

## Project Background

GL-STA was developed as a collaborative undergraduate major project exploring automated anomaly detection and explainable root cause analysis in distributed cloud storage systems.

This repository is independently maintained by Nithya.

## Disclaimer

This project is intended for academic research and controlled experimental environments. It is not a production-ready monitoring or automated remediation platform.

EOF