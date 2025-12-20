#!/bin/bash
set -e

echo "Deploying Redis..."
kubectl apply -f k8s/redis-deployment.yaml
kubectl apply -f k8s/redis-service.yaml

echo "Deploying FastAPI..."
kubectl apply -f k8s/fastapi-deployment.yaml
kubectl apply -f k8s/fastapi-service.yaml
minikube addons enable ingress
kubectl apply -f k8s/ingress.yaml

echo "Deploying Prometheus..."
kubectl apply -f k8s/prometheus-deployment.yaml
kubectl apply -f k8s/prometheus-service.yaml

echo "Deploying Grafana..."
kubectl apply -f k8s/grafana-deployment.yaml
kubectl apply -f k8s/grafana-service.yaml

echo "All resources applied successfully!"

echo "Starting port-forwarding..."
kubectl port-forward service/ip-app-service 8888:80 &
kubectl port-forward service/prometheus 9090:9090 &
kubectl port-forward service/grafana 3000:3000 &

echo "Port-forwarding applied successfully:"
echo "FastAPI -> http://localhost:8888"
echo "Prometheus -> http://localhost:9090"
echo "Grafana -> http://localhost:3000"

wait