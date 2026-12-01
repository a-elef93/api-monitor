# API Monitor — DevOps Monitoring & CI Project

![CI Pipeline](https://github.com/a-elef93/api-monitor/actions/workflows/ci.yml/badge.svg)

A hands-on DevOps portfolio project demonstrating containerization, application monitoring, observability, automated alerting, incident recovery, and Continuous Integration.

Built with **Python, Flask, Docker, Prometheus, Grafana, Pytest, and GitHub Actions**.

## Overview

API Monitor is a containerized Flask application with an integrated monitoring stack.

The project demonstrates how to:

- Build and run an API using Docker.
- Expose application metrics in Prometheus format.
- Monitor HTTP traffic and application availability.
- Visualize metrics using Grafana dashboards.
- Detect service failures through Prometheus alert rules.
- Simulate incidents and verify service recovery.
- Automatically validate code, run tests, and build Docker images with GitHub Actions.

## Architecture

```text
                    GitHub Repository
                           |
                           v
                    GitHub Actions CI
                  +-------------------+
                  | Python Validation |
                  | Automated Tests   |
                  | Docker Build      |
                  +-------------------+

                     Docker Compose
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
     +-----------+   +------------+   +-----------+
     | Flask API |   | Prometheus |   |  Grafana  |
     |   :5000   |   |   :9090    |   |   :3000   |
     +-----------+   +------------+   +-----------+
          |                ^                |
          |    /metrics    |                |
          +----------------+                |
                           |                |
                           +----------------+
                           PromQL Queries
                           |
                     Alert Rules
                     FlaskAPIDown
```

**How it works:**

1. The Flask API exposes health and metrics endpoints.
2. Prometheus collects application metrics every 15 seconds.
3. Grafana queries Prometheus to display monitoring dashboards.
4. Prometheus evaluates alert rules to detect API downtime.
5. GitHub Actions validates code, runs automated tests, and builds the Docker image whenever changes are pushed to the main branch or included in a pull request.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | REST API |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Prometheus | Metrics collection and alerting |
| Grafana | Monitoring dashboards |
| Pytest | Automated API testing |
| GitHub Actions | Continuous Integration |
| Linux | Development and testing environment |
| Git & GitHub | Version control |

## Project Structure

```text
api-monitor/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   └── app.py
├── docs/
│   └── screenshots/
├── grafana/
│   └── dashboards/
│       └── api-monitor.json
├── tests/
│   └── test_api.py
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── alert_rules.yml
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Docker
- Docker Compose
- Git

### Clone the Repository

```bash
git clone https://github.com/a-elef93/api-monitor.git
cd api-monitor
```

### Start the Monitoring Stack

```bash
docker compose up -d --build
```

Verify the running containers:

```bash
docker compose ps
```

### Test the API

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{"status":"ok"}
```

### Service URLs

| Service | URL |
|---|---|
| Flask Health Check | http://localhost:5000/health |
| Application Metrics | http://localhost:5000/metrics |
| Prometheus | http://localhost:9090 |
| Prometheus Alerts | http://localhost:9090/alerts |
| Grafana | http://localhost:3000 |

## Application Monitoring

The Flask API exposes application metrics through the `/metrics` endpoint using the Python Prometheus client library.

### HTTP Request Counter

```promql
http_requests_total
```

Displays the total number of recorded HTTP requests.

### Request Rate

```promql
rate(http_requests_total[1m])
```

Calculates the average request rate per second over a one-minute window.

### Service Availability

```promql
up{job="flask-api"}
```

- `1` — Prometheus successfully scraped the API.
- `0` — Prometheus could not scrape the API.

Prometheus collects metrics from the API every 15 seconds.

### Prometheus Metrics

![Prometheus Metrics](docs/screenshots/prometheus-metrics.png)

### HTTP Request Rate

![Prometheus Request Rate](docs/screenshots/prometheus-request-rate.png)

## Grafana Dashboard

A custom Grafana dashboard named **API Monitor** visualizes application traffic.

The dashboard includes:

- **HTTP Requests/sec:** Time-series visualization of incoming request traffic.
- **Total HTTP Requests:** Stat panel displaying the current request counter.

### Dashboard Screenshot

![Grafana Dashboard](docs/screenshots/grafana-dashboard.png)

### Dashboard Configuration

The exported dashboard configuration is stored at:

`grafana/dashboards/api-monitor.json`

To use the dashboard in another Grafana installation:

1. Open Grafana.
2. Configure a Prometheus data source.
3. Use `http://prometheus:9090` as the Prometheus URL when running inside the provided Docker Compose network.
4. Import the dashboard JSON.
5. Verify the panel queries and data source mapping.

**Compatibility note:** The dashboard was exported from Grafana 13.3 using the newer dashboard resource format. Importing it into older versions may require conversion. The exported configuration also references the original Prometheus data source UID, which may need to be updated.

## Prometheus Alerting

Prometheus monitors API availability using a custom alert rule.

**Alert:** `FlaskAPIDown`

**Expression:**

```promql
up{job="flask-api"} == 0
```

**Alert configuration:**

- Severity: Critical
- Duration: 1 minute
- Condition: The API cannot be scraped by Prometheus continuously for one minute.

The alert rule is defined in `alert_rules.yml`.

### Alert Lifecycle

```text
API Running
    |
    v
INACTIVE
    |
    | API becomes unavailable
    v
PENDING
    |
    | Condition remains true for 1 minute
    v
FIRING
    |
    | API recovers
    v
INACTIVE
```

### Incident Simulation

A controlled incident was performed to validate monitoring and alerting.

**1. Stop the Flask API:**

```bash
docker compose stop api
```

**2. Verify service unavailability:**

```promql
up{job="flask-api"}
```

Expected result: `0`

**3. Verify alert activation:**

After the condition remains true for one minute, the `FlaskAPIDown` alert transitions to `FIRING`.

![Prometheus Alert Firing](docs/screenshots/prometheus-alert-firing.png)

**4. Recover the application:**

```bash
docker compose start api
```

**5. Verify recovery:**

```promql
up{job="flask-api"}
```

Expected result: `1`

The alert returns to `INACTIVE` after Prometheus detects recovery.

### Incident Detection

![API Down Detection](docs/screenshots/api-down-detection.png)

**Result:** Successfully demonstrated service failure detection, alert activation, manual recovery, and alert resolution.

**Note:** Prometheus evaluates alerts locally in this project. External notifications through Alertmanager and automatic remediation have not been configured.

## Continuous Integration

A GitHub Actions workflow automatically validates the application.

**Workflow:** `.github/workflows/ci.yml`

**Triggers:**

- Push to `main`
- Pull requests targeting `main`

### CI Pipeline

```text
Git Push / Pull Request
          |
          v
   Checkout Repository
          |
          v
     Set Up Python
          |
          v
   Install Dependencies
          |
          v
   Check Python Syntax
          |
          v
   Run Automated Tests
          |
          v
    Build Docker Image
          |
          v
       CI Passed
```

### Automated Testing

Pytest is used to validate the Flask health-check endpoint.

The automated test verifies:

- HTTP response status is `200`.
- The endpoint returns the expected JSON response.

Run the tests locally:

```bash
python -m pytest -v
```

### Docker Build Validation

The CI pipeline builds the application image:

```bash
docker build -t api-monitor:test .
```

This confirms that the Dockerfile and application dependencies can be used to build the image successfully.

### CI Status

The workflow was successfully executed in GitHub Actions.

[View GitHub Actions Runs](https://github.com/a-elef93/api-monitor/actions)

**Note:** The current pipeline performs Continuous Integration. It does not publish images to a container registry or automatically deploy the application.

## Generating Test Traffic

To generate HTTP traffic for monitoring demonstrations:

```bash
for i in {1..100}; do
  curl -s http://localhost:5000/health > /dev/null
  sleep 0.1
done
```

Refresh the Grafana dashboard to observe changes in the request rate and total request counter.

## Useful Commands

| Command | Description |
|---|---|
| `docker compose up -d --build` | Build and start services |
| `docker compose ps` | Show container status |
| `docker compose logs -f api` | View API logs |
| `docker compose stop api` | Simulate API downtime |
| `docker compose start api` | Recover the API |
| `docker compose down` | Stop and remove the Compose stack |
| `python -m pytest -v` | Run automated tests |

## Key DevOps Concepts Demonstrated

- Containerization and multi-container environments
- Application health checks
- Metrics instrumentation
- Prometheus scraping and PromQL
- Grafana dashboards and observability
- Alert rules and incident detection
- Incident response and service recovery
- Git-based configuration management
- Automated testing
- Continuous Integration with GitHub Actions

## Future Improvements

Potential extensions include:

- Alertmanager integration for email or messaging notifications.
- Persistent Grafana storage and dashboard provisioning.
- Additional metrics for request latency and HTTP response codes.
- Docker image publishing to GitHub Container Registry.
- Automated deployment to a cloud environment.

## Author

**Anastasios Eleftheriadis**

Computer Science graduate focused on DevOps, Cloud Infrastructure, Linux, Docker, CI/CD, and Cybersecurity.

[GitHub](https://github.com/a-elef93) | [LinkedIn](https://www.linkedin.com/in/anastasios-eleftheriadis-43a153414/)
