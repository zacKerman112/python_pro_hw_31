$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

Write-Host "==> Build Django image"
docker build -t hw31-django:latest $Root

Write-Host "==> Apply manifests"
kubectl apply -k "$Root\k8s"

Write-Host "==> Wait for rollouts (best-effort)"
kubectl -n hw31 rollout status deployment/mysql-primary --timeout=180s
kubectl -n hw31 rollout status statefulset/postgres --timeout=300s
kubectl -n hw31 rollout status deployment/django --timeout=300s

Write-Host "Django:      http://localhost:30080/"
Write-Host "Prometheus:  http://localhost:30090/"
Write-Host "Grafana:     http://localhost:30300/  (admin/admin)"
