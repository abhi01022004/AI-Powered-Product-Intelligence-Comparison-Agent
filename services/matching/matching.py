from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from shared.db import connection

app = FastAPI(title="Matching Service", version="0.1.0")

class MatchIn(BaseModel):
    product_ids: List[int]

@app.post("/match")
async def match(inb: MatchIn):
    # Placeholder: naive title-based canonical ID assignment
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, title FROM products WHERE id = ANY(%s)", (inb.product_ids,))
            rows = await cur.fetchall()
            if not rows:
                raise HTTPException(404, "No products found")
            # Create a canonical id by simple normalized title of the first
            base_title = (rows[0][1] or "product").lower().strip().replace(" ", "-")[:60]
            canonical = f"canon-{base_title}"
            await cur.execute("UPDATE products SET canonical_product_id=%s WHERE id = ANY(%s)", (canonical, inb.product_ids))
            return {"canonical_product_id": canonical, "updated": len(inb.product_ids)}
