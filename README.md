# AI-Powered Product Intelligence & Comparison Agent (Skeleton)

Production-grade **project skeleton** implementing the core architecture from the assessment:
- **Services**: API (FastAPI), Crawler, Matching, Sentiment
- **Database**: PostgreSQL
- **Orchestration**: Docker Compose
- **Frontend**: Minimal React app to visualize product search & comparisons

This is a runnable scaffold that you can extend to full functionality. It includes:
- Clean microservice boundaries
- Shared models and schemas
- Basic ETL flow from crawler → DB → API → frontend
- Stubs for review sentiment, product matching, and price tracking
- Unit test scaffolding

> ⚠️ **Compliance note**: Web scraping must respect each site's Terms of Service, robots.txt, and applicable laws. This skeleton ships a simple HTML fetcher + extractor for demonstration only. Replace with approved data sources or authorized APIs.

## Quick Start

### 1) Prerequisites
- Docker + Docker Compose

### 2) Environment
Copy `.env.example` to `.env` and adjust values if needed.

```bash
cp .env.example .env
```

### 3) Run
```bash
docker compose up --build
```
- API: http://localhost:8000/docs
- Frontend: http://localhost:5173

### 4) Develop
- Each service has its own `README.md` and `Dockerfile`.
- Edit code, hot-reload is enabled for API and services.

## Architecture (High-level)
```
[Frontend] ──> [API (FastAPI)] ──> [PostgreSQL]
                       │
                       ├──> [Crawler Service]  (ingests product pages → normalized product records)
                       ├──> [Matching Service] (dedupe across retailers, canonical product IDs)
                       └──> [Sentiment Service] (review analysis → pros/cons summary)
```

### Data Flow (MVP)
1. API enqueues/schedules a crawl for a URL.
2. Crawler fetches and extracts `title`, `price`, and `specs` (heuristics/stubs).
3. API persists to Postgres; Matching & Sentiment services can be triggered.
4. Frontend queries API to show products and comparisons.

## Roadmap to Full Spec
- Rotating proxies + Playwright clusters
- ElasticSearch for full-text & similarity
- Price history & forecasting (LSTM/Transformer)
- Review summarization with LLMs + source citations
- GNN-based product similarity
- Monitoring & Observability (Prometheus/Grafana, OpenTelemetry)
- Airflow for orchestration; Kafka for streaming

---

MIT License.
# AI-Powered-Product-Intelligence-Comparison-Agent
