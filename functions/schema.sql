-- Run once against the D1 database: one row per page with its running total.
CREATE TABLE IF NOT EXISTS views (
  page  TEXT PRIMARY KEY,
  total INTEGER NOT NULL DEFAULT 0
);
