# Student profiles
# Stores student records in a dictionary and shows them sorted
# by roll number, name or marks.
#
# The dictionary looks like this:
# students = {
#     1: {"name": "Asha", "branch": "AIML", "marks": 88.0},
#     2: {"name": "Ravi", "branch": "CSE", "marks": 75.0},
# }
# The key is the roll number. The value is another dictionary
# that holds that student's details.

students = {}


def get_roll_number():
    """Keep asking until the user types a whole number above 0."""
    while True:
        text = input("Roll number: ").strip()
        if text.isdecimal() and int(text) > 0:
            return int(text)
        print("Roll number must be a whole number above 0.")


def get_marks():
    """Keep asking until the user types marks from 0 to 100."""
    while True:
        try:
            marks = float(input("Marks (0 to 100): "))
        except ValueError:
            print("That is not a number. Try again.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("Marks must be from 0 to 100.")


def add_student():
    roll = get_roll_number()
    if roll in students:
        print("That roll number is already taken.")
        return

    name = input("Name: ").strip()
    branch = input("Branch: ").strip().upper()
    marks = get_marks()
    students[roll] = {"name": name, "branch": branch, "marks": marks}
    print("Added", name)


def print_student(roll):
    student = students[roll]
    print(roll, "|", student["name"], "|", student["branch"], "|", student["marks"])


# These two functions tell sorted() what to compare.
def name_of(roll):
    return students[roll]["name"].lower()


def marks_of(roll):
    return students[roll]["marks"]


def show_sorted():
    if not students:
        print("No students yet.")
        return

    choice = input("Sort by (roll/name/marks): ").strip().lower()
    if choice == "roll":
        order = sorted(students)
    elif choice == "name":
        order = sorted(students, key=name_of)
    elif choice == "marks":
        order = sorted(students, key=marks_of, reverse=True)  # highest first
    else:
        print("Please type roll, name or marks.")
        return

    print("Roll | Name | Branch | Marks")
    for roll in order:
        print_student(roll)


def find_student():
    roll = get_roll_number()
    if roll in students:
        print_student(roll)
    else:
        print("No student with that roll number.")


def main():
    while True:
        print()
        print("1. Add a student")
        print("2. Show students, sorted")
        print("3. Find a student")
        print("4. Quit")
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_sorted()
        elif choice == "3":
            find_student()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
