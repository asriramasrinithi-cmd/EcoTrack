"""CSV file handling with the csv module.

Values read by csv.reader() are strings, so numeric fields are
converted with int() or float() before any numerical comparison.
"""
import csv


def create_csv(filename="student.csv"):
    f = open(filename, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["RollNo", "Name", "Marks"])
    n = int(input("Enter number of students: "))
    for i in range(n):
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        writer.writerow([roll, name, marks])
    f.close()
    print("Records saved successfully")


def read_csv(filename="student.csv"):
    rows = []
    f = open(filename, "r")
    reader = csv.reader(f)
    for row in reader:
        print(row)
        rows.append(row)
    f.close()
    return rows


def above_75_and_count(filename="student.csv"):
    f = open(filename, "r")
    reader = csv.reader(f)
    next(reader)  # skip the header row
    count = 0
    result = []
    for row in reader:
        count += 1
        if float(row[2]) > 75:
            print(row)
            result.append(row)
    f.close()
    print("Number of records:", count)
    return count, result


def search_by_roll(filename="student.csv"):
    f = open(filename, "r")
    reader = csv.reader(f)
    next(reader)
    roll = input("Enter Roll No to search: ")
    found = None
    for row in reader:
        if row[0] == roll:
            print(row)
            found = row
            break
    f.close()
    if not found:
        print("Record not found")
    return found


def highest_marks(filename="student.csv"):
    f = open(filename, "r")
    reader = csv.reader(f)
    next(reader)
    highest = -1
    student = None
    for row in reader:
        marks = float(row[2])
        if marks > highest:
            highest = marks
            student = row
    f.close()
    print("Student with highest marks:")
    print(student)
    return student


def append_record(filename="student.csv"):
    f = open(filename, "a", newline="")
    writer = csv.writer(f)
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    writer.writerow([roll, name, marks])
    f.close()
    print("Record added successfully")


def update_record(filename="student.csv"):
    f = open(filename, "r")
    rows = list(csv.reader(f))
    f.close()
    roll = input("Enter Roll No: ")
    new_marks = input("Enter new marks: ")
    for row in rows[1:]:
        if row[0] == roll:
            row[2] = new_marks
    f = open(filename, "w", newline="")
    csv.writer(f).writerows(rows)
    f.close()
    print("Record updated successfully")


def delete_record(filename="student.csv"):
    f = open(filename, "r")
    rows = list(csv.reader(f))
    f.close()
    roll = input("Enter Roll No to delete: ")
    new_rows = [rows[0]]
    for row in rows[1:]:
        if row[0] != roll:
            new_rows.append(row)
    f = open(filename, "w", newline="")
    csv.writer(f).writerows(new_rows)
    f.close()
    print("Record deleted successfully")


def add_product(filename="product.csv"):
    f = open(filename, "a", newline="")
    writer = csv.writer(f)
    pid = int(input("Enter Product ID: "))
    name = input("Enter Product Name: ")
    rate = float(input("Enter Rate: "))
    qty = int(input("Enter Quantity: "))
    writer.writerow([pid, name, rate, qty])
    f.close()


def search_product(filename="product.csv"):
    f = open(filename, "r")
    reader = csv.reader(f)
    pid = input("Enter Product ID: ")
    found = None
    for row in reader:
        if row[0] == pid:
            print(row)
            found = row
            break
    f.close()
    if not found:
        print("Product not found")
    return found


def export_records(rows, filename="ecotrack_export.csv"):
    """Used by EcoTrack to export database records."""
    f = open(filename, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["ID", "Date", "Transport", "Distance",
                     "Electricity", "Water", "Waste", "CO2"])
    writer.writerows(rows)
    f.close()
    return filename


if __name__ == "__main__":
    print("1 Create  2 Read  3 Above 75/count  4 Search  5 Highest")
    print("6 Append  7 Update  8 Delete  9 Add product  10 Search product")
    choice = input("Enter choice: ")
    actions = {
        "1": create_csv, "2": read_csv, "3": above_75_and_count,
        "4": search_by_roll, "5": highest_marks, "6": append_record,
        "7": update_record, "8": delete_record, "9": add_product,
        "10": search_product,
    }
    if choice in actions:
        actions[choice]()
    else:
        print("Invalid choice")
