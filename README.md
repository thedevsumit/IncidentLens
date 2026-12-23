# IncidentLens

An intelligent production log monitoring and anomaly detection
system that learns execution patterns from system logs to
identify abnormal behavior and assist engineers in investigating
potential incidents.

## Project Objectives

- Parse unstructured system logs into structured events.
- Construct ordered execution sequences.
- Compare classical machine learning and deep learning models.
- Detect anomalous execution patterns.
- Support real-time log ingestion and inference.
- Visualize incidents through an interactive dashboard.

## Planned Architecture

```mermaid
flowchart TD
    A[Log Producer] --> B[Message Broker]
    B --> C[Log Parser]
    C --> D[Session Builder]
    D --> E[ML Inference Worker]
    E --> F[(PostgreSQL)]
    F --> G[FastAPI]
    G --> H[React Dashboard]
```

## Planned Technology Stack

| Layer | Technologies |
|---|---|
| Data Processing | Python, NumPy, Pandas, PyArrow |
| Machine Learning | Scikit-learn, XGBoost |
| Deep Learning | PyTorch |
| Backend | FastAPI |
| Streaming | Kafka-compatible broker |
| Database | PostgreSQL |
| Frontend | React, Tailwind CSS |
| Infrastructure | Docker Compose, GitHub Actions |
| Testing | Pytest, Ruff |

## Dataset

[Loghub HDFS v1](https://github.com/logpai/loghub/blob/master/HDFS/README.md)

The initial dataset will be used for block-level anomaly
detection from distributed file system logs.

## Local Development

### Prerequisites

- Python 3.13
- Git

### Clone Repository

```powershell
git clone https://github.com/thedevsumit/IncidentLens.git
cd IncidentLens
```

### Create Virtual Environment

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Run Tests

```powershell
python -m pytest -v
```

### Code Quality

```powershell
python -m ruff check incidentlens tests
python -m ruff format --check incidentlens tests
```

## Project Roadmap

- [x] Development environment and repository setup
- [ ] Data ingestion and preprocessing
- [ ] Classical machine learning baselines
- [ ] Deep learning sequence models
- [ ] Streaming inference pipeline
- [ ] Real-time incident dashboard
- [ ] Testing and failure recovery
- [ ] Deployment and benchmarking

## Project Status

Under active development.

Current milestone — HDFS data ingestion and preprocessing.