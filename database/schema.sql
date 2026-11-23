-- ІАС «ОБЛІК» | PostgreSQL 16
CREATE TABLE IF NOT EXISTS users (
 id SERIAL PRIMARY KEY, username VARCHAR(80) UNIQUE NOT NULL, full_name VARCHAR(160) NOT NULL,
 password_hash VARCHAR(255) NOT NULL, role VARCHAR(20) NOT NULL DEFAULT 'operator'
 CHECK (role IN ('admin','operator','viewer')), is_active_user BOOLEAN NOT NULL DEFAULT TRUE,
 created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS documents (
 id SERIAL PRIMARY KEY, reg_number VARCHAR(60) UNIQUE NOT NULL, title VARCHAR(250) NOT NULL,
 doc_type VARCHAR(80) NOT NULL, received_date DATE NOT NULL DEFAULT CURRENT_DATE,
 sender VARCHAR(180) NOT NULL, executor_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
 summary TEXT NOT NULL, due_date DATE,
 status VARCHAR(30) NOT NULL DEFAULT 'На опрацюванні'
 CHECK (status IN ('Зареєстровано','На опрацюванні','На контролі','Виконано','Архів')),
 priority VARCHAR(20) NOT NULL DEFAULT 'Звичайний'
 CHECK (priority IN ('Низький','Звичайний','Високий','Терміновий')),
 created_by INTEGER NOT NULL REFERENCES users(id), created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS audit_logs (
 id SERIAL PRIMARY KEY, user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
 action VARCHAR(80) NOT NULL, entity VARCHAR(80) NOT NULL, entity_id INTEGER,
 details TEXT, created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_docs_received ON documents(received_date);
CREATE INDEX IF NOT EXISTS idx_docs_status ON documents(status);
CREATE INDEX IF NOT EXISTS idx_docs_type ON documents(doc_type);
CREATE INDEX IF NOT EXISTS idx_docs_executor ON documents(executor_id);
CREATE INDEX IF NOT EXISTS idx_docs_due ON documents(due_date);
CREATE INDEX IF NOT EXISTS idx_audit_time ON audit_logs(created_at DESC);
-- Адміністратора створюйте окремою командою python seed_admin.py.
