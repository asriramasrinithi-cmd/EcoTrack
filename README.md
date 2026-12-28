# EcoTrack — Carbon and Activity Tracker

A Class XII Computer Science (CBSE) desktop project that records everyday
environmental activity and shows it through tables, totals and charts.
Each day the user enters how they travelled and how much electricity,
water and waste were used. EcoTrack stores the record in MySQL, estimates
the carbon dioxide (CO2) produced by the travel, and makes it easy to
compare one day or one transport type with another.

> A habit can be improved only when it is measured.

## Features

- Add a daily record: date, transport type (Walk, Bicycle, Bus, Car),
  distance, electricity units, water used and waste generated
- Automatic CO2 estimate using a fixed factor per transport type
  (Walk/Bicycle 0, Bus 0.05, Car 0.21 kg per km — approximate, for
  estimation only)
- Records saved in MySQL and shown in a table; search by transport
  type and delete records
- Dashboard with totals, transport-wise summary report, and a
  Matplotlib bar chart of distance by transport type
- Export records to a CSV file
- Supporting Class XII file-handling modules: text files, binary files
  with `pickle`, and CSV files

## Technology Used

| Item | Used |
|---|---|
| Language | Python 3 |
| GUI | PySide6 (Qt for Python) |
| Database | MySQL, through `mysql-connector-python` |
| Charts | Matplotlib |
| File handling | Text files, `pickle` (binary), `csv` module |

Widgets used: `QMainWindow` (main window), `QPushButton` (sidebar),
`QLabel` (headings), `QLineEdit` (input), `QComboBox` (transport type),
`QTableWidget` (records), `QMessageBox` (messages).

## System Requirements

- Windows 10 or later (also works on Linux and macOS)
- Python 3.10 or later
- MySQL 8 server (a free installation is enough)
- Screen at least 1024 × 768, 4 GB RAM or more

## Installation and Running

1. Install Python 3 and MySQL Server, and make sure the MySQL service
   is running.
2. Clone or extract this project and open `config.py`. Set your MySQL
   password through the `ECOTRACK_DB_PASSWORD` environment variable,
   or replace `YOUR_PASSWORD` locally. **Never commit a real password.**
3. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the program:

   ```bash
   python main.py
   ```

   On Windows you can also use `py main.py`. On the first start the
   program creates the `ecotrack` database and its `activities` table
   automatically.

## Database Design

One table, `activities` — one row stores one day's record:

| Column | Type | Meaning |
|---|---|---|
| `id` | INT, AUTO_INCREMENT, PRIMARY KEY | Unique record number |
| `activity_date` | DATE, NOT NULL | Date (YYYY-MM-DD) |
| `transport` | VARCHAR(20), NOT NULL | Walk, Bicycle, Bus or Car |
| `distance_km` | DECIMAL(6,2) | Distance travelled (km) |
| `electricity_units` | DECIMAL(6,2) | Electricity used (kWh) |
| `water_litres` | DECIMAL(7,2) | Water used (litres) |
| `waste_kg` | DECIMAL(6,2) | Waste generated (kg) |
| `co2_kg` | DECIMAL(7,3) | Estimated travel CO2 (kg) |
| `note` | VARCHAR(100) | Optional short note |

## Program Structure

| File | Purpose |
|---|---|
| `main.py` | Main window, sidebar, screens, charts, entry point |
| `database.py` | Connection, setup, insert, search, delete, summary queries |
| `database.sql` | Table definition |
| `config.py` | Database login details (placeholder only) |
| `text_file.py` | Text file programs: write, read, count, copy lines |
| `binary_file.py` | Binary file programs using `pickle` |
| `csv_file.py` | CSV programs: create, read, search, update, delete, export |
| `run_tests.py` | White box tests that run without MySQL |

The file-handling modules can also be run on their own, for example
`python binary_file.py`, and show a small menu.

## Testing

```bash
python run_tests.py
```

This checks the CO2 calculation, date validation, and the text, binary
and CSV file modules in a temporary folder. The GUI and MySQL parts are
tested through the running application (add, search, delete, export).

## Sample Data

`sample_records.csv` contains five sample records in the export format,
for example a 10 km Bus journey gives an estimated
10 × 0.05 = 0.500 kg CO2.

## Limitations and Future Scope

- Single user, no login or network feature
- CO2 is an estimate from fixed factors, not a scientific measurement
- Records are entered by hand; charts cover all stored records

Future scope: month-wise filters, electricity/water charts, user
accounts, and importing records from CSV.

## Bibliography

1. NCERT, *Computer Science, Textbook for Class XII*
2. Python 3 Documentation — https://docs.python.org/3/
3. Qt for Python (PySide6) Documentation — https://doc.qt.io/qtforpython-6/
4. MySQL Reference Manual — https://dev.mysql.com/doc/
5. Matplotlib Documentation — https://matplotlib.org/stable/
