"""EcoTrack - run this file.

A Class XII Computer Science project: record daily environmental
activity (transport, electricity, water, waste), estimate travel
CO2, and view totals, reports and charts.

GUI : PySide6 (Qt for Python)
DB  : MySQL through mysql-connector-python
"""
import sys
from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QComboBox, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMessageBox, QPushButton, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

import database as db
from csv_file import export_records

TRANSPORTS = ["Walk", "Bicycle", "Bus", "Car"]
HEADERS = ["ID", "Date", "Transport", "Distance",
           "Electricity", "Water", "Waste", "CO2"]
STYLE = """
QWidget { background: #f4f7f4; font-size: 14px; }
QPushButton { background: #2e7d4f; color: white;
    border-radius: 6px; padding: 9px; }
QPushButton:hover { background: #256b43; }
QLineEdit, QComboBox { border: 1px solid #2e7d4f;
    border-radius: 5px; padding: 7px; background: white; }
QTableWidget { background: white; }
"""


def valid_date(text):
    """True only for a real calendar date written as YYYY-MM-DD."""
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return len(text) == 10
    except ValueError:
        return False


class EcoTrack(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EcoTrack")
        self.resize(900, 620)
        self.sidebar = QVBoxLayout()
        title = QLabel("EcoTrack")
        title.setStyleSheet("font-size:24px;font-weight:bold;color:#14532d")
        self.sidebar.addWidget(title)
        for text, action in (
                ("Dashboard", self.show_dashboard),
                ("Add Record", self.show_add),
                ("View Records", self.show_records),
                ("Reports", self.show_reports),
                ("Export CSV", self.export_csv)):
            button = QPushButton(text)  # sidebar button
            button.clicked.connect(action)
            self.sidebar.addWidget(button)
        self.sidebar.addStretch()
        self.content = QVBoxLayout()
        layout = QHBoxLayout()
        layout.addLayout(self.sidebar, 1)
        layout.addLayout(self.content, 4)
        page = QWidget()
        page.setLayout(layout)
        self.setCentralWidget(page)
        self.show_dashboard()

    def clear(self, heading):
        while self.content.count():
            item = self.content.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                while item.layout().count():
                    child = item.layout().takeAt(0)
                    if child.widget():
                        child.widget().deleteLater()
        label = QLabel(heading)
        label.setStyleSheet("font-size:20px;font-weight:bold;color:#14532d")
        self.content.addWidget(label)

    def info(self, title, text):
        QMessageBox.information(self, title, text)

    # ---------- Dashboard ----------
    def show_dashboard(self):
        self.clear("Dashboard")
        total = db.summary()
        text = (f"Records entered: {total[0]}\n"
                f"Total distance: {total[1]} km\n"
                f"Total electricity: {total[2]} units\n"
                f"Total water: {total[3]} litres\n"
                f"Total waste: {total[4]} kg\n"
                f"Estimated CO2 from travel: {total[5]} kg")
        self.content.addWidget(QLabel(text))
        self.content.addStretch()

    # ---------- Add Record ----------
    def show_add(self):
        self.clear("Add Record")
        self.date = QLineEdit()
        self.date.setPlaceholderText("Date (YYYY-MM-DD)")
        self.transport = QComboBox()
        self.transport.addItems(TRANSPORTS)
        self.fields = {}
        self.content.addWidget(QLabel("Date"))
        self.content.addWidget(self.date)
        self.content.addWidget(QLabel("Transport type"))
        self.content.addWidget(self.transport)
        for name in ("Distance (km)", "Electricity (units)",
                     "Water (litres)", "Waste (kg)", "Note"):
            self.content.addWidget(QLabel(name))
            field = QLineEdit()
            self.fields[name] = field
            self.content.addWidget(field)
        save = QPushButton("Save Record")
        save.clicked.connect(self.save_record)
        self.content.addWidget(save)
        self.content.addStretch()

    def save_record(self):
        try:
            distance = float(self.fields["Distance (km)"].text())
            electricity = float(self.fields["Electricity (units)"].text())
            water = float(self.fields["Water (litres)"].text())
            waste = float(self.fields["Waste (kg)"].text())
        except ValueError:
            self.info("Error", "Please enter numbers in the distance, "
                               "electricity, water and waste fields.")
            return
        if min(distance, electricity, water, waste) < 0:
            self.info("Error", "Values cannot be negative.")
            return
        date = self.date.text().strip()
        if not valid_date(date):
            self.info("Error", "Enter the date as YYYY-MM-DD.")
            return
        co2 = db.add_record(date, self.transport.currentText(),
                            distance, electricity, water, waste,
                            self.fields["Note"].text().strip())
        self.info("EcoTrack",
                  f"Record saved successfully.\nEstimated CO2: {co2} kg")
        self.show_records()

    # ---------- View / Search / Delete Records ----------
    def _fill_table(self, rows):
        table = QTableWidget(len(rows), len(HEADERS))
        table.setHorizontalHeaderLabels(HEADERS)
        for r, row in enumerate(rows):
            for c, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                table.setItem(r, c, item)
        table.resizeColumnsToContents()
        return table

    def show_records(self, rows=None):
        self.clear("View Records")
        if rows is None:
            rows = db.get_records()
        # Search row: pick a transport type and filter the table.
        search_row = QHBoxLayout()
        self.search_box = QComboBox()
        self.search_box.addItems(["All"] + TRANSPORTS)
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_records)
        delete_button = QPushButton("Delete Selected")
        delete_button.clicked.connect(self.delete_selected)
        search_row.addWidget(QLabel("Transport:"))
        search_row.addWidget(self.search_box)
        search_row.addWidget(search_button)
        search_row.addWidget(delete_button)
        self.content.addLayout(search_row)
        self.table = self._fill_table(rows)
        self.content.addWidget(self.table)

    def search_records(self):
        choice = self.search_box.currentText()
        if choice == "All":
            self.show_records()
        else:
            self.show_records(db.search_records(choice))

    def delete_selected(self):
        row = self.table.currentRow()
        if row < 0:
            self.info("EcoTrack", "Select a record first.")
            return
        record_id = self.table.item(row, 0).text()
        answer = QMessageBox.question(
            self, "Delete record",
            f"Delete record {record_id}? This cannot be undone.")
        if answer == QMessageBox.Yes:
            db.delete_record(int(record_id))
            self.info("EcoTrack", "Record deleted successfully.")
            self.show_records()

    # ---------- Reports and Charts ----------
    def show_reports(self):
        self.clear("Reports")
        rows = db.transport_totals()
        lines = ["Transport-wise summary:"]
        for transport, count, distance, co2 in rows:
            lines.append(f"{transport}: {count} record(s), "
                         f"{distance} km, {co2} kg CO2")
        if not rows:
            lines.append("No records yet. Add a record first.")
        self.content.addWidget(QLabel("\n".join(lines)))
        chart = QPushButton("Show Transport Chart")
        chart.clicked.connect(self.show_chart)
        self.content.addWidget(chart)
        self.content.addStretch()

    def show_chart(self):
        import matplotlib.pyplot as plt
        rows = db.transport_totals()
        if not rows:
            self.info("EcoTrack", "No records yet. Add a record first.")
            return
        names = [row[0] for row in rows]
        distances = [float(row[2]) for row in rows]
        plt.bar(names, distances, color="#2e7d4f")
        plt.xlabel("Transport type")
        plt.ylabel("Total distance (km)")
        plt.title("EcoTrack: Distance by Transport Type")
        plt.tight_layout()
        plt.show()

    def export_csv(self):
        filename = export_records(db.get_records())
        self.info("EcoTrack", f"Records exported to {filename}")


def show_error(kind, error, trace):
    sys.__excepthook__(kind, error, trace)
    QMessageBox.critical(
        None, "Error",
        f"{error}\n\nCheck that MySQL is running and config.py is correct.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    sys.excepthook = show_error
    try:
        db.setup()
    except Exception as error:
        show_error(type(error), error, error.__traceback__)
        sys.exit(1)
    window = EcoTrack()
    window.show()
    sys.exit(app.exec())
