#!/usr/bin/env bash

set -euo pipefail

kubectl port-forward svc/db 5432:5432 -n notes-app
kubectl port-forward svc/backend 8000:8000 -n notes-app
kubectl port-forward svc/frontend 3000:3000 -n notes-app