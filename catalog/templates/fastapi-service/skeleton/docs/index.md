# ${{ values.serviceName }}

${{ values.description }}

## Overview

This is a containerized Python FastAPI service generated from the Platform Engineering portal.

## Endpoints

| Endpoint  | Method | Description      |
|-----------|--------|------------------|
| `/`       | GET    | Service info     |
| `/health` | GET    | Health check     |
| `/docs`   | GET    | OpenAPI UI       |

## Running Locally

```bash
docker build -t ${{ values.serviceName }} .
docker run -p ${{ values.port }}:${{ values.port }} ${{ values.serviceName }}
```

## Configuration

| Variable | Default             | Description                   |
|----------|---------------------|-------------------------------|
| PORT     | ${{ values.port }}  | Port the service listens on   |
