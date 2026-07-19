#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "==> Build Django image (load into local cluster runtime)"
docker build -t hw31-django:latest "$ROOT"

echo "==> Apply manifests"
kubectl apply -k "$ROOT/k8s"

echo "==> Wait for core services"
kubectl -n hw31 rollout status deployment/mysql-primary --timeout=180s || true
kubectl -n hw31 rollout status statefulset/postgres --timeout=300s || true
kubectl -n hw31 rollout status deployment/django --timeout=300s || true

echo "==> Done"
echo "Django NodePort:    http://localhost:30080/"
echo "Prometheus:         http://localhost:30090/"
echo "Grafana (admin/admin): http://localhost:30300/"
