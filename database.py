"""All MySQL work for EcoTrack: setup, insert, search and reports."""
from pathlib import Path

try:
    import mysql.connector
except ImportError:  # allows the CO2 logic/tests to run without MySQL installed
    mysql = None

from config import DB, DB_NAME

# Approximate CO2 in kg per km, for estimation only.
FACTORS = {"Walk": 0.0, "Bicycle": 0.0, "Bus": 0.05, "Car": 0.21}
TRANSPORTS = list(FACTORS)


def _connect(database=None):
    if mysql is None:
        raise RuntimeError(
            "mysql-connector-python is not installed. "
            "Run: pip install -r requirements.txt"
        )
    if database:
        return mysql.connector.connect(**DB, database=database)
    return mysql.connector.connect(**DB)


def run(sql, values=(), fetch=False):
    """Run one SQL statement with values passed separately.

    Passing values separately (instead of joining them into the SQL
    string) prevents SQL injection.
    """
    con = _connect(DB_NAME)
    try:
        cur = con.cursor()
        cur.execute(sql, values)
        if fetch:
            return cur.fetchall()
        con.commit()
        return cur.lastrowid
    finally:
        con.close()


def setup():
    """Create the database and table if they do not exist."""
    con = _connect()
    try:
        cur = con.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cur.execute(f"USE {DB_NAME}")
        sql = Path(__file__).with_name("database.sql").read_text()
        for statement in sql.split(";"):
            if statement.strip():
                cur.execute(statement)
        con.commit()
    finally:
        con.close()


def co2_for(transport, distance_km):
    """Estimated CO2 (kg) for a journey. Unknown transport gives 0."""
    return round(FACTORS.get(transport, 0) * float(distance_km), 3)


def add_record(date, transport, distance, electricity, water, waste, note=""):
    co2 = co2_for(transport, distance)
    run(
        "INSERT INTO activities(activity_date, transport,"
        "distance_km, electricity_units, water_litres,"
        "waste_kg, co2_kg, note) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",
        (date, transport, distance, electricity, water, waste, co2, note),
    )
    return co2


def get_records():
    return run(
        "SELECT id, activity_date, transport,"
        "distance_km, electricity_units, water_litres,"
        "waste_kg, co2_kg FROM activities"
        " ORDER BY activity_date, id",
        fetch=True,
    )


def search_records(transport):
    return run(
        "SELECT id, activity_date, transport,"
        "distance_km, electricity_units, water_litres,"
        "waste_kg, co2_kg FROM activities"
        " WHERE transport=%s ORDER BY activity_date, id",
        (transport,),
        True,
    )


def delete_record(record_id):
    run("DELETE FROM activities WHERE id=%s", (record_id,))


def summary():
    rows = run(
        "SELECT COUNT(*), COALESCE(SUM(distance_km),0),"
        "COALESCE(SUM(electricity_units),0),"
        "COALESCE(SUM(water_litres),0),"
        "COALESCE(SUM(waste_kg),0),"
        "COALESCE(SUM(co2_kg),0) FROM activities",
        fetch=True,
    )
    return rows[0]


def transport_totals():
    return run(
        "SELECT transport, COUNT(*),"
        "COALESCE(SUM(distance_km),0),"
        "COALESCE(SUM(co2_kg),0) FROM activities"
        " GROUP BY transport ORDER BY transport",
        fetch=True,
    )
