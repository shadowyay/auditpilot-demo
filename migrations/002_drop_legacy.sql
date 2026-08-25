-- Remove legacy billing columns ahead of the new orders service.
ALTER TABLE orders DROP COLUMN total_cents;

DROP TABLE customers CASCADE;

CREATE TABLE customers (
    id     BIGSERIAL PRIMARY KEY,
    email  TEXT NOT NULL
);
