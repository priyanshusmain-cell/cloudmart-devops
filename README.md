# CloudMart ☁️

CloudMart is a lightweight e-commerce application designed
to demonstrate end-to-end DevOps practices, from local
development to automated cloud deployment.

## Features

- Product catalogue
- Order placement
- Persistent PostgreSQL storage with local SQLite fallback
- REST API endpoints
- Application health monitoring endpoint

## Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| Database | PostgreSQL and SQLite |
| Version Control | Git and GitHub |
| Development Environment | Ubuntu WSL2 |
| Containerization | Docker and Docker Compose |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Security Scanning | Trivy |
| Orchestration | Kubernetes (Kind) |
| Autoscaling | HPA and Metrics Server |

## Getting Started

### Prerequisites

- Python 3.10+
- Git

### Run Locally

```bash
python3 app.py
```

Open http://localhost:8000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Homepage |
| GET | /health | Application health |
| GET | /ready | Database connectivity and readiness |
| GET | /api/products | Retrieve products |
| GET | /api/orders | Retrieve orders |
| POST | /api/orders | Create an order |

## DevOps Roadmap

- [x] Local application development
- [x] Git initialization
- [x] GitHub integration
- [x] Docker containerization
- [x] Docker Compose and PostgreSQL
- [x] GitHub Actions CI and automated image publishing
- [x] Kubernetes orchestration
- [x] Horizontal Pod Autoscaling
- [x] Application resilience and health probes
- [ ] Terraform infrastructure provisioning
- [ ] AWS deployment
- [x] Helm chart development and deployment
- [ ] Argo CD and GitOps
- [ ] Prometheus and Grafana
- [x] DevSecOps integration with Trivy

## Author

Priyanshu Soni

## Docker Compose Deployment

### Architecture

- Python application container
- PostgreSQL 17 database container
- Private Docker bridge network
- Persistent named database volume
- Container health checks
- Environment-based configuration

### Environment Setup

```bash
cp .env.example .env
```

Replace the placeholder database password in .env
with a strong password before starting the services.

### Build and Start

```bash
docker compose up -d --build --wait
```

### Verify Services

```bash
docker compose ps
curl http://localhost:8000/health
curl http://localhost:8000/api/orders
```

### Stop Services

```bash
docker compose down
```

### Verified Functionality

- PostgreSQL database connectivity
- REST API order creation and retrieval
- Persistent storage across container recreation
- Docker service discovery
- Non-root application execution
- Application and database health checks



## CI/CD Pipeline

GitHub Actions automates application validation and container
image publishing.

- Python syntax validation and linting
- Automated API integration testing
- Docker image build
- PostgreSQL integration testing
- Application health verification
- Trivy vulnerability scanning
- Security gates for fixable HIGH and CRITICAL vulnerabilities
- Automated image publishing to GitHub Container Registry
- Commit-based image versioning

## Kubernetes Deployment

CloudMart was deployed and tested on a local three-node
Kind Kubernetes cluster running on ARM64.

### Cluster Architecture

| Component | Configuration |
|-----------|---------------|
| Control plane | 1 node |
| Worker nodes | 2 nodes |
| Namespace | cloudmart |
| Application | Kubernetes Deployment |
| Database | PostgreSQL StatefulSet |
| Storage | 1 GiB PersistentVolumeClaim |
| Service | NodePort |
| External access | http://localhost:8080 |
| Configuration | ConfigMap and Secret |

### Kubernetes Features

- Rolling updates and rollback
- Automatic pod replacement
- Service discovery and load balancing
- Persistent database storage
- CPU and memory resource requests and limits
- Non-root container execution
- Preferred pod anti-affinity
- Horizontal Pod Autoscaling

### Application Resilience

The application uses exponential backoff when establishing
its initial PostgreSQL connection.

| Probe | Endpoint | Purpose |
|-------|----------|---------|
| Startup | /health | Verify application startup |
| Readiness | /ready | Verify database connectivity |
| Liveness | /health | Detect application failures |

## Horizontal Pod Autoscaling

The Kubernetes HPA dynamically adjusts application replicas
based on CPU utilization reported by Metrics Server.

| Parameter | Configuration |
|-----------|---------------|
| Minimum replicas | 2 |
| Maximum replicas | 5 |
| CPU utilization target | 60% |
| CPU request per pod | 100m |
| CPU limit per pod | 500m |
| Scale-up policy | 2 pods per 15 seconds |
| Scale-down policy | 1 pod per 30 seconds |
| Scale-down stabilization | 60 seconds |

### Load Testing Results

An internal BusyBox load generator sent HTTP requests to
the product catalogue endpoint for 120 seconds.

| Metric | Observed result |
|--------|-----------------|
| Concurrent workers | 4 |
| Successful requests | 113,883 |
| Failed requests | 0 |
| Average throughput | Approximately 949 requests/sec |
| Peak CPU utilization relative to requests | 274% |
| Initial replicas | 2 |
| Maximum observed replicas | 5 |
| Final replicas | 2 |

Verified automatic scaling sequence:

**2 → 4 → 5 → 4 → 3 → 2**

These results were collected in a local Kind environment
and represent internal HTTP traffic to the product endpoint.

### Monitoring Commands

```bash
kubectl get pods -n cloudmart -o wide
kubectl get hpa -n cloudmart
kubectl describe hpa cloudmart-hpa -n cloudmart
kubectl top pods -n cloudmart
kubectl top nodes
```

### Automated API Testing

```bash
BASE_URL=http://127.0.0.1:8080 python3 -m unittest discover -s tests -v
```

### Security Considerations

- Database credentials are managed separately using Kubernetes Secrets.
- Sensitive environment files are excluded from Git.
- Application containers run as a non-root user.
- Container images are scanned using Trivy.
- The local Kind setup uses --kubelet-insecure-tls for Metrics Server.
  Production clusters should use trusted kubelet serving certificates.


## Helm Chart Deployment

CloudMart includes a custom Helm chart for configurable
Kubernetes deployments.

### Helm Features

- Reusable Kubernetes resource templates
- Environment-specific configuration
- Configurable Horizontal Pod Autoscaling
- PostgreSQL StatefulSet with persistent storage
- External Kubernetes Secret references
- ConfigMap checksum-based application rollouts
- Deployment upgrades and rollbacks
- Automated Helm chart validation and packaging in CI

### Prerequisites

- Kubernetes cluster
- Helm CLI
- Metrics Server when autoscaling is enabled
- Application image available on worker nodes
- Kubernetes Secret containing POSTGRES_USER and POSTGRES_PASSWORD
- Compatible storage class

### Validate Chart

```bash
helm lint ./helm/cloudmart -f helm/cloudmart/values-dev.yaml
```

### Render Templates

```bash
helm template dev ./helm/cloudmart   --namespace cloudmart-helm   -f helm/cloudmart/values-dev.yaml
```

### Install Release

Create the cloudmart-helm namespace and cloudmart-secret
Secret before installation.

```bash
helm install dev ./helm/cloudmart   --namespace cloudmart-helm   -f helm/cloudmart/values-dev.yaml   --wait --timeout 5m
```

### Access Application

```bash
kubectl port-forward -n cloudmart-helm svc/dev-cloudmart 8081:80
```

Open http://localhost:8081

### Release Management

```bash
helm list -A
helm history dev -n cloudmart-helm
helm status dev -n cloudmart-helm
```

### Package Chart

```bash
helm package ./helm/cloudmart --destination /tmp
```

### Verified Deployment Results

| Test | Result |
|------|--------|
| Chart version | 0.1.0 |
| Application version | v4 |
| Generated Kubernetes resources | 6 |
| Integration tests | 7/7 passed |
| Database isolation | Verified |
| Helm upgrade | Successful |
| Helm rollback | Successful |
| Persistent volume retention | Verified |

### Helm CI Pipeline

GitHub Actions is configured to validate the Helm chart
alongside application testing.

- Chart linting
- Kubernetes manifest rendering
- Conditional autoscaling validation
- Chart packaging
- Packaged manifest comparison
- Workflow artifact upload

Docker image publishing requires both application and
Helm validation jobs to succeed.
