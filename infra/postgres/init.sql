CREATE DATABASE ori_langfuse;

\c ori_main;

CREATE SCHEMA IF NOT EXISTS ori;

CREATE TABLE IF NOT EXISTS ori.tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    api_key VARCHAR(255) UNIQUE NOT NULL DEFAULT encode(gen_random_bytes(32), 'hex'),
    telegram_chat_ids BIGINT[] DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS ori.documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID REFERENCES ori.tenants(id) ON DELETE CASCADE,
    filename VARCHAR(500) NOT NULL,
    source VARCHAR(50) NOT NULL,
    file_size_bytes BIGINT,
    status VARCHAR(20) DEFAULT 'queued',
    episode_ids TEXT[] DEFAULT '{}',
    error_message TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS ori.telegram_sessions (
    chat_id BIGINT PRIMARY KEY,
    tenant_id UUID REFERENCES ori.tenants(id) ON DELETE CASCADE,
    username VARCHAR(255),
    last_active TIMESTAMPTZ DEFAULT NOW(),
    session_data JSONB DEFAULT '{}'
);

INSERT INTO ori.tenants (name, slug) VALUES ('Pilot Client', 'pilot_001')
ON CONFLICT (slug) DO NOTHING;
