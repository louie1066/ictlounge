-- Run once against the D1 database: one row per page with its running total.
CREATE TABLE IF NOT EXISTS views (
  page  TEXT PRIMARY KEY,
  total INTEGER NOT NULL DEFAULT 0
);

-- Blast Off Quiz: the teacher's own saved quizzes (worker/teacher.js). "data" is the questions as JSON, with each picture
-- replaced by its hash. "updated" and "deleted" are times in milliseconds; a deleted quiz is kept for a day, so it can be brought back.
CREATE TABLE IF NOT EXISTS quizzes (
  id        TEXT PRIMARY KEY,
  title     TEXT NOT NULL,
  questions INTEGER NOT NULL,
  data      TEXT NOT NULL,
  updated   INTEGER NOT NULL,
  deleted   INTEGER
);

-- One row per picture, because a D1 row can hold 2 MB at most.
CREATE TABLE IF NOT EXISTS quiz_pictures (
  quiz  TEXT NOT NULL,
  hash  TEXT NOT NULL,
  data  TEXT NOT NULL,
  added INTEGER NOT NULL,
  PRIMARY KEY (quiz, hash)
);

-- Flash cards (worker/flash-ai.js): Workers AI Neurons used each day (UTC), for the daily cap. Nothing about who or what.
CREATE TABLE IF NOT EXISTS flash_use (
  day     TEXT PRIMARY KEY,
  neurons INTEGER NOT NULL
);
