"""Text file handling: write, read, count and copy.

Class XII concepts: open() with r/w/a modes; read(), readline(),
readlines() and write().
"""


def write_lines(filename="data.txt"):
    f = open(filename, "w")
    n = int(input("Enter number of lines: "))
    for i in range(n):
        line = input("Enter line: ")
        f.write(line + "\n")
    f.close()
    print("Data written successfully")


def read_file(filename="data.txt"):
    f = open(filename, "r")
    data = f.read()  # read() reads the whole file
    print(data)
    f.close()
    return data


def count_lines_words(filename="data.txt"):
    f = open(filename, "r")
    lines = words = 0
    for line in f:  # one line at a time
        lines += 1
        words += len(line.split())
    f.close()
    print("Number of lines:", lines)
    print("Number of words:", words)
    return lines, words


def count_characters(filename="data.txt"):
    f = open(filename, "r")
    vowels = consonants = digits = spaces = special = 0
    for ch in f.read():
        if ch.isalpha():
            if ch.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    f.close()
    print("Vowels:", vowels, "Consonants:", consonants)
    print("Digits:", digits, "Spaces:", spaces)
    print("Special characters:", special)
    return vowels, consonants, digits, spaces, special


def long_words(filename="data.txt"):
    result = []
    f = open(filename, "r")
    for line in f:
        for word in line.split():
            if len(word) >= 5:
                print(word)
                result.append(word)
    f.close()
    return result


def char_frequency(filename="data.txt"):
    f = open(filename, "r")
    ch = input("Enter character: ")
    count = f.read().lower().count(ch.lower())
    f.close()
    print("Frequency:", count)
    return count


def copy_lines(source="data.txt", destination="new.txt"):
    f1 = open(source, "r")
    f2 = open(destination, "w")
    for line in f1:
        if line.startswith("A") or line.startswith("T"):
            f2.write(line)
    f1.close()
    f2.close()
    print("Lines copied successfully")


def lines_with_python(filename="data.txt"):
    result = []
    f = open(filename, "r")
    for line in f:
        if "Python" in line:
            print(line, end="")
            result.append(line)
    f.close()
    return result


if __name__ == "__main__":
    print("1 Write  2 Read  3 Count lines/words  4 Count characters")
    print("5 Long words  6 Character frequency  7 Copy A/T lines  8 Lines with Python")
    choice = input("Enter choice: ")
    actions = {
        "1": write_lines, "2": read_file, "3": count_lines_words,
        "4": count_characters, "5": long_words, "6": char_frequency,
        "7": copy_lines, "8": lines_with_python,
    }
    if choice in actions:
        actions[choice]()
    else:
        print("Invalid choice")
