# DDD + Django NetFlow Learning Project

A reference implementation for learning **Domain-Driven Design** with Django. The domain is **NetFlow** traffic records; data is accessed through **swappable repositories** (CSV files or Elasticsearch).

## What you'll learn

- Where business logic lives (domain) vs orchestration (application) vs adapters (infrastructure/interfaces)
- Repository pattern with a single interface and multiple implementations
- How to swap data backends via configuration without changing use cases

## Prerequisites

- Python 3.11+
- Optional: Docker (for local Elasticsearch)

## Quick start

```bash
# Create and activate venv (uv)
uv venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate

# Install dependencies
uv pip install -e ".[dev]"

# Run with CSV backend (default, no ES needed)
python manage.py query_flows --limit 5

# Start Elasticsearch (optional)
docker compose up -d

# Load sample data into ES, then query
python manage.py load_sample_csv_to_es
set FLOW_REPOSITORY_BACKEND=elasticsearch
python manage.py query_flows --src-ip 10.0.0.1

# Run API server
python manage.py runserver
# GET http://127.0.0.1:8000/api/flows/
# GET http://127.0.0.1:8000/api/flows/top-talkers/
```

On Linux/macOS, use `export FLOW_REPOSITORY_BACKEND=elasticsearch` instead of `set`.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `FLOW_REPOSITORY_BACKEND` | `csv` | `csv` or `elasticsearch` |
| `NETFLOW_CSV_PATH` | `sample_data/netflow_sample.csv` | Path to CSV file |
| `ELASTICSEARCH_URL` | `http://localhost:9200` | ES cluster URL |
| `ELASTICSEARCH_INDEX` | `netflow-flows` | Index name |

## Project structure

```
netflow/
├── domain/           # Pure Python — no Django, no ES
├── application/      # Use cases and DTOs
├── infrastructure/   # CSV repo, ES repo, factory
└── interfaces/       # DRF views, management commands
```

See [LEARNING.md](LEARNING.md) for guided exercises.

## Tests

```bash
pytest
```

## Learning path

1. Read `netflow/domain/` — value objects, `FlowRecord`, `FlowRepository` protocol
2. Read `netflow/application/use_cases/` — how use cases depend on the interface
3. Compare `csv_flow_repository.py` and `elasticsearch_flow_repository.py`
4. Complete **Exercise B** in LEARNING.md (`GetTopTalkers`)
