# HotpotQA-MeMo

Experiments comparing RAG and MeMo on HotpotQA.

## Dataset

[HotpotQA](https://hotpotqa.github.io/) in the distractor setting (`train` and `validation`). The download script loads [`hotpotqa/hotpot_qa`](https://huggingface.co/datasets/hotpotqa/hotpot_qa) from the Hugging Face Hub. The dataset is described in [Yang et al., HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering (EMNLP 2018)](https://arxiv.org/abs/1809.09600).

The repository currently provides the local runtime: a Python environment (`uv`, Python 3.13) and an MLflow stack (PostgreSQL, S3-compatible artifact storage, MLflow server).

## Requirements

- Docker with Compose
- [uv](https://docs.astral.sh/uv/)
- Python 3.13 (pinned in `.python-version`; `uv` installs it if needed)
- NVIDIA GPU and CUDA 13.x on Windows — PyTorch is resolved from the `cu130` index

## Python environment

```bash
cp .env.example .env
```

Set `HF_TOKEN` in `.env` before pulling gated Hugging Face models.

```bash
uv sync
```

`uv sync` installs the project dependencies and the `dev` group (pytest, ruff, ipykernel).

## MLflow stack

`docker-compose.yml` starts four services:

| Service | Role | Host address |
| --- | --- | --- |
| `postgres` | MLflow backend store | `localhost:5432` |
| `storage` | RustFS, S3-compatible artifact store | API `localhost:9000`, console `localhost:9001` |
| `create-bucket` | Creates the `mlflow` bucket, then exits | — |
| `mlflow` | Tracking server and artifact proxy | http://localhost:5000 |

Defaults live in `.env.example` (`mlflow` / `mlflow` for Postgres, `s3admin` / `s3admin` for RustFS). Compose reads `.env` from the project root.

```bash
docker compose up -d
docker compose ps
```

Wait until `postgres`, `storage`, and `mlflow` are healthy and `create-bucket` has exited with code 0. The UI is at http://localhost:5000. The RustFS console is at http://localhost:9001.

The training client reads `MLFLOW_TRACKING_URI` from `.env`. It points at the Docker server, `http://localhost:5000`, the same address as the UI.

Stop the stack, or stop it and delete volumes:

```bash
docker compose down
docker compose down -v
```
