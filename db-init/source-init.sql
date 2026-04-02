CREATE DATABASE source_db;

\c source_db;

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    price_cents INT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

INSERT INTO products (name, price_cents)
VALUES ('Sample Product', 1000);