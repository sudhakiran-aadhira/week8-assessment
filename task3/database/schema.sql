
CREATE TABLE IF NOT EXISTS shipments (
    id SERIAL PRIMARY KEY,
    external_id VARCHAR(50) UNIQUE NOT NULL,
    customer VARCHAR(100),
    status VARCHAR(50),
    delay_hours INTEGER,
    updated_at TIMESTAMP WITH TIME ZONE,
    record_hash VARCHAR(64)
);

CREATE TABLE IF NOT EXISTS dead_letter (
    id SERIAL PRIMARY KEY,
    external_id VARCHAR(50),
    record_data JSONB,
    error_message TEXT,
    failed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS audit_log (
    id SERIAL PRIMARY KEY,
    action VARCHAR(100),
    details TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);


