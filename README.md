# CloudMart ☁️

CloudMart is a lightweight e-commerce application designed
to demonstrate end-to-end DevOps practices, from local
development to automated cloud deployment.

## Features

- Product catalogue
- Order placement
- Persistent SQLite storage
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
| GET | /api/products | Retrieve products |
| GET | /api/orders | Retrieve orders |
| POST | /api/orders | Create an order |

## DevOps Roadmap

- [x] Local application development
- [x] Git initialization
- [x] GitHub integration
- [x] Docker containerization
- [x] Docker Compose and PostgreSQL
- [ ] GitHub Actions CI/CD
- [ ] Kubernetes orchestration
- [ ] Terraform infrastructure provisioning
- [ ] AWS deployment
- [ ] Helm and Argo CD
- [ ] Prometheus and Grafana
- [ ] DevSecOps integration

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

