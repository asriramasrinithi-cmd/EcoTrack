CREATE TABLE IF NOT EXISTS activities(
    id INT AUTO_INCREMENT PRIMARY KEY,
    activity_date DATE NOT NULL,
    transport VARCHAR(20) NOT NULL,
    distance_km DECIMAL(6,2) DEFAULT 0,
    electricity_units DECIMAL(6,2) DEFAULT 0,
    water_litres DECIMAL(7,2) DEFAULT 0,
    waste_kg DECIMAL(6,2) DEFAULT 0,
    co2_kg DECIMAL(7,3) DEFAULT 0,
    note VARCHAR(100));
