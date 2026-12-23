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
| Database | SQLite |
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
- [ ] GitHub integration
- [ ] Docker containerization
- [ ] Docker Compose and PostgreSQL
- [ ] GitHub Actions CI/CD
- [ ] Kubernetes orchestration
- [ ] Terraform infrastructure provisioning
- [ ] AWS deployment
- [ ] Helm and Argo CD
- [ ] Prometheus and Grafana
- [ ] DevSecOps integration

## Author

Priyanshu Soni
