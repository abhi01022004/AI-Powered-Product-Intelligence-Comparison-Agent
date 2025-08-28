from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from shared.db import connection

app = FastAPI(title="Sentiment Service", version="0.1.0")

class AnalyzeIn(BaseModel):
    review_id: int

@app.post("/analyze")
async def analyze(inb: AnalyzeIn):
    # Placeholder: keyword-based sentiment
    async with connection() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, body FROM reviews WHERE id=%s", (inb.review_id,))
            row = await cur.fetchone()
            if not row:
                return {"status": "not_found"}
            body = (row[1] or "").lower()
            score = 0.0
            if "great" in body or "excellent" in body or "love" in body:
                score = 0.9
                label = "POSITIVE"
            elif "bad" in body or "terrible" in body or "hate" in body:
                score = 0.1
                label = "NEGATIVE"
            else:
                score = 0.5
                label = "NEUTRAL"
            await cur.execute("UPDATE reviews SET sentiment_label=%s, sentiment_score=%s WHERE id=%s", (label, score, inb.review_id))
            return {"id": inb.review_id, "sentiment_label": label, "sentiment_score": score}
