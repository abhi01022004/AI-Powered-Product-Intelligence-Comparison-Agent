# API Service (FastAPI)

- Endpoints:
  - `GET /health`
  - `POST /products`
  - `GET /products/{id}`
  - `GET /search?q=...`
  - `POST /compare`
  - `POST /reviews`

- Uses PostgreSQL via `shared/db.py` utilities.
- Designed to integrate with Matching & Sentiment services via future async jobs or webhooks.
