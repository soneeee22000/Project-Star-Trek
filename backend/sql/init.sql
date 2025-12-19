CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS documents (
  id BIGSERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  source TEXT,
  meta JSONB DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS chunks (
  id BIGSERIAL PRIMARY KEY,
  document_id BIGINT REFERENCES documents(id) ON DELETE CASCADE,
  chunk_index INT NOT NULL,
  text TEXT NOT NULL,
  meta JSONB DEFAULT '{}'::jsonb
);

-- 384 dims default (MiniLM-style); configurable in app, but keep schema fixed for MVP
CREATE TABLE IF NOT EXISTS embeddings (
  chunk_id BIGINT PRIMARY KEY REFERENCES chunks(id) ON DELETE CASCADE,
  embedding vector(384) NOT NULL
);

CREATE TABLE IF NOT EXISTS canon_entities (
  id BIGSERIAL PRIMARY KEY,
  type TEXT NOT NULL,          -- character/location/object/rule
  name TEXT NOT NULL,
  aliases TEXT[] DEFAULT '{}',
  attributes JSONB DEFAULT '{}'::jsonb,
  status TEXT NOT NULL DEFAULT 'candidate', -- candidate/current/superseded
  version INT NOT NULL DEFAULT 1,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS canon_facts (
  id BIGSERIAL PRIMARY KEY,
  subject_entity_id BIGINT REFERENCES canon_entities(id) ON DELETE CASCADE,
  predicate TEXT NOT NULL,
  object_value TEXT NOT NULL,
  confidence REAL DEFAULT 0.7,
  status TEXT NOT NULL DEFAULT 'candidate',
  version INT NOT NULL DEFAULT 1,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS fact_sources (
  id BIGSERIAL PRIMARY KEY,
  fact_id BIGINT REFERENCES canon_facts(id) ON DELETE CASCADE,
  chunk_id BIGINT REFERENCES chunks(id) ON DELETE CASCADE,
  quote TEXT
);

CREATE INDEX IF NOT EXISTS idx_chunks_doc ON chunks(document_id);
