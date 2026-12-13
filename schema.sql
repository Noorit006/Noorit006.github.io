-- knoortools.com admin dashboard settings (run once in the knoor-stats D1 database)
CREATE TABLE IF NOT EXISTS site_config (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
