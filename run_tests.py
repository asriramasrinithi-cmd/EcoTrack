"""White box tests for EcoTrack that do not need MySQL or a display.

Run with:  python run_tests.py
"""
import csv
import os
import pickle
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import binary_file
import csv_file
import database as db
import text_file

results = []


def check(name, expected, actual):
    ok = expected == actual
    results.append(ok)
    print(f"{'Pass' if ok else 'FAIL'}  {name}: expected {expected!r}, got {actual!r}")


# --- CO2 calculation (database.py) ---
check("co2_for Walk", 0, db.co2_for("Walk", 10))
check("co2_for Bicycle", 0, db.co2_for("Bicycle", 10))
check("co2_for Bus 10 km", 0.5, db.co2_for("Bus", 10))
check("co2_for Car 15 km", 3.15, db.co2_for("Car", 15))
check("co2_for unknown transport", 0, db.co2_for("Train", 10))
check("co2_for zero distance", 0, db.co2_for("Car", 0))

# --- Date validation logic (same rule as main.valid_date) ---
from datetime import datetime


def valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return len(text) == 10
    except ValueError:
        return False


check("valid date", True, valid_date("2026-12-23"))
check("wrong format date", False, valid_date("23-12-2026"))
check("impossible date", False, valid_date("2026-02-30"))
check("empty date", False, valid_date(""))

# --- File handling modules, in a temporary folder ---
with tempfile.TemporaryDirectory() as folder:
    txt = os.path.join(folder, "data.txt")
    with open(txt, "w") as f:
        f.write("Python is fun\nA green day\nTravel by bus\n")
    check("text count lines/words", (3, 9), text_file.count_lines_words(txt))
    check("text long words", ["Python", "green", "Travel"],
          text_file.long_words(txt))

    dat = os.path.join(folder, "student.dat")
    with open(dat, "wb") as f:
        pickle.dump([1, "Asha", 90.0], f)
        pickle.dump([2, "Ravi", 70.0], f)
    check("binary count/above 75", (2, 1), binary_file.count_records(dat))
    check("binary highest", [1, "Asha", 90.0], binary_file.highest_marks(dat))

    csv_path = os.path.join(folder, "student.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["RollNo", "Name", "Marks"])
        writer.writerow([1, "Asha", 90])
        writer.writerow([2, "Ravi", 70])
    count, above = csv_file.above_75_and_count(csv_path)
    check("csv count", 2, count)
    check("csv above 75", [["1", "Asha", "90"]], above)

    export = os.path.join(folder, "ecotrack_export.csv")
    csv_file.export_records(
        [[1, "2026-12-23", "Bus", 10, 5, 80, 1, 0.5]], export)
    with open(export) as f:
        rows = list(csv.reader(f))
    check("csv export header", "Transport", rows[0][2])
    check("csv export row", "Bus", rows[1][2])

print(f"\n{sum(results)}/{len(results)} tests passed")
sys.exit(0 if all(results) else 1)
