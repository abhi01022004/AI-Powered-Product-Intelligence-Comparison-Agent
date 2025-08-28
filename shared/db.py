import os
import psycopg
from contextlib import asynccontextmanager

DB_DSN = (
    f"postgresql://{os.getenv('POSTGRES_USER')}:"
    f"{os.getenv('POSTGRES_PASSWORD')}@"
    f"{os.getenv('POSTGRES_HOST')}:"
    f"{os.getenv('POSTGRES_PORT')}/"
    f"{os.getenv('POSTGRES_DB')}"
)

async def get_conn():
    return await psycopg.AsyncConnection.connect(DB_DSN)

@asynccontextmanager
async def connection():
    conn = await get_conn()
    try:
        yield conn
    finally:
        await conn.close()
