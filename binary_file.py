"""Binary file handling with pickle.

Each student record is a list: [roll number, name, marks].
pickle.dump() writes an object, pickle.load() reads it, and
EOFError marks the end of the file.
Modes: wb = write binary, rb = read binary, ab = append binary.
"""
import pickle


def _read_all(filename="student.dat"):
    records = []
    f = open(filename, "rb")
    try:
        while True:
            records.append(pickle.load(f))
    except EOFError:
        pass
    f.close()
    return records


def _write_all(records, filename="student.dat"):
    f = open(filename, "wb")
    for record in records:
        pickle.dump(record, f)
    f.close()


def create_records(filename="student.dat"):
    f = open(filename, "wb")  # wb = write binary
    n = int(input("Enter number of students: "))
    for i in range(n):
        rno = int(input("Enter roll number: "))
        name = input("Enter name: ")
        marks = float(input("Enter marks: "))
        pickle.dump([rno, name, marks], f)
    f.close()
    print("Records saved successfully.")


def read_records(filename="student.dat"):
    records = _read_all(filename)
    for record in records:
        print(record)
    return records


def search_by_roll(filename="student.dat"):
    rno = int(input("Enter roll number to search: "))
    for record in _read_all(filename):
        if record[0] == rno:
            print(record)
            return record
    print("Record not found")
    return None


def search_by_name(filename="student.dat"):
    name = input("Enter name to search: ")
    found = None
    for record in _read_all(filename):
        if record[1].lower() == name.lower():
            print(record)
            found = record
    if not found:
        print("Record not found")
    return found


def count_records(filename="student.dat"):
    records = _read_all(filename)
    above = 0
    for record in records:
        if record[2] > 75:
            print(record)
            above += 1
    print("Number of records:", len(records))
    print("Students scoring above 75:", above)
    return len(records), above


def names_starting_with_a(filename="student.dat"):
    result = [r for r in _read_all(filename) if r[1].upper().startswith("A")]
    for record in result:
        print(record)
    return result


def highest_marks(filename="student.dat"):
    student = None
    highest = -1
    for record in _read_all(filename):
        if record[2] > highest:
            highest = record[2]
            student = record
    if student:
        print("Student with highest marks:")
        print(student)
    return student


def update_marks(filename="student.dat"):
    # Pattern: read all, modify, rewrite the file.
    records = _read_all(filename)
    rno = int(input("Enter roll number: "))
    new_marks = float(input("Enter new marks: "))
    for record in records:
        if record[0] == rno:
            record[2] = new_marks
    _write_all(records, filename)
    print("Record updated successfully.")


def delete_record(filename="student.dat"):
    # Pattern: read all, filter out, rewrite the file.
    rno = int(input("Enter roll number to delete: "))
    records = [r for r in _read_all(filename) if r[0] != rno]
    _write_all(records, filename)
    print("Record deleted successfully.")


def dictionary_records(filename="employee.dat"):
    f = open(filename, "wb")
    n = int(input("Enter number of employees: "))
    for i in range(n):
        emp = {}
        emp["ID"] = int(input("Enter employee ID: "))
        emp["Name"] = input("Enter employee name: ")
        emp["Salary"] = float(input("Enter salary: "))
        pickle.dump(emp, f)
    f.close()


def grade_records(filename="student.dat"):
    f = open(filename, "wb")
    n = int(input("Enter number of students: "))
    for i in range(n):
        sid = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        grade = input("Enter Grade: ")
        percentage = float(input("Enter Percentage: "))
        pickle.dump([sid, name, grade, percentage], f)
    f.close()


if __name__ == "__main__":
    print("1 Create  2 Read  3 Search by roll  4 Search by name  5 Count/above 75")
    print("6 Names starting with A  7 Highest  8 Update  9 Delete")
    choice = input("Enter choice: ")
    actions = {
        "1": create_records, "2": read_records, "3": search_by_roll,
        "4": search_by_name, "5": count_records,
        "6": names_starting_with_a, "7": highest_marks,
        "8": update_marks, "9": delete_record,
    }
    if choice in actions:
        actions[choice]()
    else:
        print("Invalid choice")
