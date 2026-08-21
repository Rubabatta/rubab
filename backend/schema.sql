-- SQLite schema for inventory
CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    category TEXT,
    qty INTEGER DEFAULT 0,
    unit TEXT,
    unit_price REAL DEFAULT 0.0,
    last_updated TEXT
);

-- example insert
INSERT OR IGNORE INTO inventory (sku, name, category, qty, unit, unit_price, last_updated) VALUES
('CF-001','Arabica Beans (1kg)','Beans',12,'kg',14.50,'2026-08-18'),
('CF-002','Robusta Beans (1kg)','Beans',8,'kg',11.00,'2026-08-17');