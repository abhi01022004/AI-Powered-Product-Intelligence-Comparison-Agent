import os
import asyncio
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl

from shared.models import ProductIn, Product, CompareRequest, ReviewIn
from shared.db import connection

app = FastAPI(title="Product Intelligence API", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/products", response_model=dict)
async def create_product(p: ProductIn):
    async with connection() as conn:
        try:
            async with conn.cursor() as cur:
                await cur.execute(
                    """
                    INSERT INTO products (source_url, title, price_cents, currency, specs)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (source_url) DO UPDATE SET
                        title = EXCLUDED.title,
                        price_cents = EXCLUDED.price_cents,
                        currency = EXCLUDED.currency,
                        specs = EXCLUDED.specs,
                        updated_at = NOW()
                    RETURNING id;
                    """,
                    (str(p.source_url), p.title, p.price_cents, p.currency, p.specs),
                )
                row = await cur.fetchone()
                return {"id": row[0]}
        except Exception as e:
            raise HTTPException(500, str(e))

@app.get("/products/{product_id}")
async def get_product(product_id: int):
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, source_url, title, price_cents, currency, specs, canonical_product_id FROM products WHERE id=%s", (product_id,))
            row = await cur.fetchone()
            if not row:
                raise HTTPException(404, "Product not found")
            return {
                "id": row[0],
                "source_url": row[1],
                "title": row[2],
                "price_cents": row[3],
                "currency": row[4],
                "specs": row[5],
                "canonical_product_id": row[6],
            }

@app.get("/search")
async def search_products(q: str):
    # naive search by title substring
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, title, price_cents, currency FROM products WHERE title ILIKE %s LIMIT 50", (f"%{q}%",))
            rows = await cur.fetchall()
            return [{"id": r[0], "title": r[1], "price_cents": r[2], "currency": r[3]} for r in rows]

@app.post("/compare")
async def compare(req: CompareRequest):
    if len(req.product_ids) < 2:
        raise HTTPException(400, "Need at least 2 products to compare")
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "SELECT id, title, price_cents, currency, specs FROM products WHERE id = ANY(%s)",
                (req.product_ids,),
            )
            rows = await cur.fetchall()
            return [{"id": r[0], "title": r[1], "price_cents": r[2], "currency": r[3], "specs": r[4]} for r in rows]

@app.post("/reviews", response_model=dict)
async def create_review(r: ReviewIn):
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO reviews (product_id, author, rating, body) VALUES (%s, %s, %s, %s) RETURNING id",
                (r.product_id, r.author, r.rating, r.body),
            )
            row = await cur.fetchone()
            return {"id": row[0]}
