CREATE DATABASE target_db;

\c target_db;

CREATE TABLE products_replicated (
    id INT PRIMARY KEY,
    name VARCHAR(255),
    price_dollars DECIMAL(10,2),
    source_created_at TIMESTAMPTZ
);