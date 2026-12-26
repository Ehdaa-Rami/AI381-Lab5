# AI381 Lab 5 starter · a working Lab 3 service

Need an Azure account, or trouble creating one? See the page "Getting Azure access for the labs" on e-learning.

Dr. Tariq Al-Omari · AI381 Machine Learning Operations · JUST · Fall 2026/27

Use this only if your own Lab 3 repository is not working. It contains a complete Lab 3 solution for the
churn model: the tested FastAPI service and container from Lab 2, MLflow tracking with three candidates
(`src/train/experiment.py`), the promotion gate (`src/train/promote.py`), Docker Compose with MLflow, and the
training workflow that deploys to Azure Container Apps with OIDC. The full Lab 5 instructions, checkpoints
and rubric are on e-learning. If you use this starter, say so in your video.

## Run it
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt -r requirements-mlops.txt
python -m src.train.train && pytest -q
docker build -t churn-api:local .
```
For Lab 5 you need the image in GHCR: push to `main` once and let the `ci` workflow publish it, then make
the package public (GitHub → Packages → Package settings → Change visibility).

## What Lab 5 adds (your work)
- minikube with metrics-server; a `deploy/` folder: Deployment with probes, requests and limits, Service, HPA,
  Gateway API `HTTPRoute`, a restricted non-root security context
- Argo CD syncing `deploy/`; CI updates the image tag by commit; a bad rollout and a rollback
- `/metrics`, Prometheus and Grafana (install settings for minikube are in `monitoring/values.yaml`) with four panels, one SLO with an alert, a k6 or Locust load test
- An Evidently drift report and `COST.md` for the same setup on AKS

---

# Lab 5 – MLOps Deployment and Monitoring

## Project Overview

This project extends the provided Lab 3 churn prediction service with a complete MLOps deployment, automation, monitoring, and reliability workflow.

The application uses FastAPI to serve a machine learning model that predicts customer churn.

The Lab 5 work focuses on deploying the service to Kubernetes, automating CI/CD, monitoring application performance, detecting data drift, and testing release recovery.

## 1. Containerization and Kubernetes

Docker is used to package the application and its dependencies into a container image.

Minikube is used as the local Kubernetes environment.

The Kubernetes deployment includes:

- Deployment to manage application Pods.
- Service to expose the application internally.
- Readiness and Liveness Probes.
- CPU and memory resource requests and limits.
- Non-root security context.
- Horizontal Pod Autoscaler (HPA) to scale replicas based on CPU utilization.
- Gateway API resources for external access.

## 2. CI/CD and GitOps

GitHub Actions automates the CI/CD workflow.

The pipeline performs application checks and builds the Docker image, which is published to GitHub Container Registry (GHCR).

Image tags are associated with Git commits to support version tracking.

Argo CD is used to implement GitOps by continuously monitoring the Kubernetes deployment configuration stored in GitHub.

The application synchronization and health status are monitored through the Argo CD dashboard.

## 3. Monitoring and Observability

Prometheus and Grafana are used to monitor the application and Kubernetes environment.

The FastAPI application exposes metrics through the `/metrics` endpoint.

Prometheus collects the metrics, while Grafana visualizes them through a dashboard.

The monitoring setup includes:

- CPU utilization.
- Request monitoring.
- Application error monitoring.
- Service performance metrics.
- Service Level Objective (SLO).
- Alerting rules.

A load-testing workflow is also used to evaluate application behavior under traffic.

## 4. Data Drift Detection

Evidently is used to detect changes in the input data.

The project compares two datasets:

- `data/churn_v1.csv`
- `data/churn_v2.csv`

A Data Drift Report is generated to identify changes in feature distributions between the two dataset versions.

This helps identify potential changes in the data that could affect model reliability and prediction quality.

## 5. Bad Release and Rollback

A bad release scenario is tested to evaluate the system's ability to handle an unsuccessful deployment.

The deployment and application health are monitored during the release.

A rollback is then performed to restore the previous stable version.

This verifies the recovery process and demonstrates how deployment problems can be handled without permanently affecting the service.

## 6. Cost Estimation

The `COST.md` file documents the estimated infrastructure costs for running the same deployment setup on Azure Kubernetes Service (AKS).

It provides a reference for understanding the cost of moving the local Minikube environment to a cloud-based Kubernetes environment.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application and ML development |
| FastAPI | Prediction API |
| Docker | Containerization |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| GitHub Actions | CI/CD automation |
| GHCR | Container image registry |
| Argo CD | GitOps deployment |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Evidently | Data drift detection |
| Gateway API | Application traffic routing |

## Conclusion

Lab 5 demonstrates an end-to-end MLOps workflow, covering model serving, containerization, Kubernetes deployment, CI/CD automation, monitoring, data drift detection, and deployment recovery.

The project demonstrates how a machine learning service can be deployed, monitored, and maintained in a reliable environment.
