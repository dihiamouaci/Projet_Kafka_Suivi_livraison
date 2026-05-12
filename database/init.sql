CREATE TABLE IF NOT EXISTS drivers (
    driver_id INTEGER PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    phone VARCHAR(40),
    role VARCHAR(40) DEFAULT 'driver',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS vehicles (
    vehicle_id INTEGER PRIMARY KEY,
    plate_number VARCHAR(40) UNIQUE NOT NULL,
    model VARCHAR(120),
    max_speed_kmh INTEGER DEFAULT 110,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS deliveries (
    delivery_id INTEGER PRIMARY KEY,
    customer_name VARCHAR(120),
    destination_city VARCHAR(120),
    expected_delivery_ts TIMESTAMP,
    status VARCHAR(40) DEFAULT 'CREATED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS delivery_events (
    id BIGSERIAL PRIMARY KEY,
    event_id UUID UNIQUE NOT NULL,
    delivery_id INTEGER REFERENCES deliveries(delivery_id),
    vehicle_id INTEGER REFERENCES vehicles(vehicle_id),
    driver_id INTEGER REFERENCES drivers(driver_id),
    latitude NUMERIC(9,6) NOT NULL,
    longitude NUMERIC(9,6) NOT NULL,
    speed_kmh INTEGER NOT NULL,
    fuel_level INTEGER NOT NULL,
    temperature_c NUMERIC(5,2),
    status VARCHAR(40) NOT NULL,
    event_ts TIMESTAMP NOT NULL,
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alerts (
    alert_id BIGSERIAL PRIMARY KEY,
    event_id UUID,
    delivery_id INTEGER,
    vehicle_id INTEGER,
    alert_type VARCHAR(80) NOT NULL,
    severity VARCHAR(30) NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved BOOLEAN DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS processing_errors (
    id BIGSERIAL PRIMARY KEY,
    raw_payload TEXT NOT NULL,
    error_message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_delivery_events_delivery_id ON delivery_events(delivery_id);
CREATE INDEX IF NOT EXISTS idx_delivery_events_vehicle_id ON delivery_events(vehicle_id);
CREATE INDEX IF NOT EXISTS idx_delivery_events_event_ts ON delivery_events(event_ts DESC);
CREATE INDEX IF NOT EXISTS idx_alerts_created_at ON alerts(created_at DESC);

INSERT INTO drivers(driver_id, full_name, phone)
SELECT i, 'Driver ' || i, '+33 6000000' || i FROM generate_series(1, 20) AS i
ON CONFLICT (driver_id) DO NOTHING;

INSERT INTO vehicles(vehicle_id, plate_number, model, max_speed_kmh)
SELECT i, 'FR-LIV-' || LPAD(i::text, 3, '0'), 'Renault Master', 110 FROM generate_series(1, 20) AS i
ON CONFLICT (vehicle_id) DO NOTHING;

INSERT INTO deliveries(delivery_id, customer_name, destination_city, expected_delivery_ts, status)
SELECT i, 'Client ' || i, 'Paris', NOW() + INTERVAL '2 hours', 'IN_TRANSIT'
FROM generate_series(1001, 1050) AS i
ON CONFLICT (delivery_id) DO NOTHING;
