import os, re, json, httpx
from bs4 import BeautifulSoup
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from shared.db import connection

USER_AGENT = os.getenv("CRAWLER_USER_AGENT", "ProductIntelBot/0.1")

class CrawlIn(BaseModel):
    url: HttpUrl

app = FastAPI(title="Crawler Service", version="0.1.0")

@app.post("/crawl")
async def crawl(inb: CrawlIn):
    headers = {"User-Agent": USER_AGENT}
    try:
        async with httpx.AsyncClient(headers=headers, timeout=10) as client:
            resp = await client.get(str(inb.url))
            html = resp.text
    except Exception as e:
        raise HTTPException(502, f"Fetch failed: {e}")

    soup = BeautifulSoup(html, "html.parser")
    title = (soup.title.text.strip() if soup.title else None)

    # naive price extractor (examples: $1,299.99 or 1299.99)
    text = soup.get_text(" ", strip=True)
    price_cents = None
    currency = "USD"
    m = re.search(r"(?:\$|USD\s*)([0-9,.]+)", text)
    if m:
        num = m.group(1).replace(",", "")
        try:
            price_cents = int(round(float(num) * 100))
        except:
            price_cents = None

    # Basic spec extraction stub
    specs = {"raw_length": len(text)}
    payload = {
        "source_url": str(inb.url),
        "title": title,
        "price_cents": price_cents,
        "currency": currency,
        "specs": specs
    }

    # Write to DB via API table directly
    async with connection() as conn:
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
                ",
                (payload["source_url"], payload["title"], payload["price_cents"], payload["currency"], json.dumps(payload["specs"])),
            )
            row = await cur.fetchone()
    return {"id": row[0], "title": title, "price_cents": price_cents, "currency": currency}
