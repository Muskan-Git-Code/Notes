r"""
Python: Python is a high-level, general-purpose programming language.

Run from the repository root:
    python3 src/main/java/Theory/Additional/pythonBasic.py

"""

import math

# Type hints describe the expected types. Python does not enforce them at runtime.
def score_summary(name: str, *scores: int, greeting: str = "Hello", **details: str) -> tuple[str, int]:
    """Collect extra positional arguments in a tuple and extra keywords in a dict."""
    subject = details.get("subject", "Python")
    return f"{greeting}, {name}! Subject: {subject}", sum(scores)


class User:
    def __init__(self, name: str, age: int):
        self.name = name  # self is the object being initialized.
        self.age = age

    def introduce(self) -> str:
        return f"I'm {self.name}, age {self.age}."


class Student(User):  # Student inherits introduce() from User.
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)  # Let User initialize the shared attributes.
        self.subject = subject


def main():
    print("=== Variables and strings ===")
    # Python determines variable type automatically.
    name= 5;    print(name, type(name))     # 5 <class 'int'>
    name= "Muskan";     print("Hello", name)    # Hello Muskan

    # Strings are immutable and methods such as upper() return a new string; they do not change the original.
    print(name.upper(), name.lower(), name.replace("s", "z"), name.split("k"), len(name))   # MUSKAN muskan Muzkan ['Mus', 'an'] 6

    print("\n=== Operators ===")
    print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)  # Division, floor division, remainder, power.

    print("\n=== loops and conditional statements ===")
    count = 0
    while count < 2:
        print("while:", count)
        count += 1

    for number in range(1, 5): # range(1, 5) produces 1, 2, 3, 4 (end is excluded).
        if number == 1: continue    # Skip this round of the loop.
        if number == 3: break       # Stop the loop.
        print("break / continue:", number)


    print("\n=== Collections ===")
    list = [10, 20, 30]       # list: ordered, changeable, allows duplicates.
    list.append(40);    list.remove(20);     list[0] = 5
    print("list:", list, "first:", list[0], "slice:", list[1:3])   # list: [5, 30, 40] first: 5 slice: [30, 40]

    point = (3, 5);     x, y= point     # tuple: ordered, but cannot be changed in place.
    print("tuple:", point, "unpacked to variables:", x, y)  # tuple: (3, 5) unpacked to variables: 3 5

    set = {1, 2, 2, 6}  # set: unique values; order is not guaranteed.
    set.add(4);     print("set:", sorted(set), "contains 3:", 3 in set)     # set: [1, 2, 4, 6] contains 3: False

    person = {"name": name, "age": 44}  # dictionary: key -> value.
    person["city"] = "London";  print("dict:", person, "name:", person.get("name", "not set"))   # dict: {'name': 'Muskan', 'age': 44, 'city': 'London'} name: Muskan


    print("\n=== Sorting and Useful built-in functions ===")
    sorted(list);   list.sort();    # sorted() returns a new list. sort() changes the original list in place.
    sum(list);   max(list);    min(list);   abs(-10);   len(list)    # sum: 75, max: 40, min: 5, abs: 10, len: 3


    print("\n=== Functions ===")
    print(score_summary("Sam", 10, 20))  # Uses the default greeting.
    message, total = score_summary("Sam", 10, 20, greeting="Welcome", subject="Math")
    print(message, total)  # Unpack the returned tuple. Functions without return give None.

    print("\n=== Classes and inheritance ===")
    student = Student("Taylor", 20, "Python")
    print(student.introduce(), "studies", student.subject)

    print("\n=== Errors and exceptions ===")
    try:
        print(10 / 0)
    except ZeroDivisionError as error:
        print("Caught:", error)
    finally:
        print("finally always runs.")


if __name__ == "__main__":  # Run the examples only when this file is run directly.
    main()
