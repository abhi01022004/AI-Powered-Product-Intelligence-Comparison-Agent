-- Basic schema for products & reviews
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    source_url TEXT UNIQUE,
    title TEXT,
    price_cents BIGINT,
    currency VARCHAR(8),
    specs JSONB,
    canonical_product_id TEXT, -- assigned by matching
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS reviews (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES products(id) ON DELETE CASCADE,
    author TEXT,
    rating NUMERIC(3,2),
    body TEXT,
    sentiment_label TEXT,
    sentiment_score NUMERIC(4,3),
    created_at TIMESTAMP DEFAULT NOW()
);
