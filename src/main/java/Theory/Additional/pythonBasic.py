r"""
Python basics: a small, runnable guide to the concepts used most often.

Run from the repository root:
    py .\src\main\java\Theory\Additional\pythonBasic.py

Memory hints:
- Indentation creates code blocks; Python does not use { } for them.
- Variables get their type from their value; you do not declare the type.
- Lists change, tuples stay fixed, sets keep unique values, dictionaries map keys to values.
- A function gives a result with return; without return, its result is None.
"""

import math


# A function: def, parameters, colon, indented body.
# Type hints describe intended types, but Python does not enforce them at runtime.
def calculate(a: int, b: int) -> tuple[int, int]:
    """Return two values; Python packs them into a tuple."""
    return a + b, a * b


def greet(name: str, greeting: str = "Hello") -> str:
    """The default is used when greeting is not supplied."""
    return f"{greeting}, {name}!"


def say_hello() -> None:
    """A function without return implicitly returns None."""
    print("This function has no return statement.")


def sum_all(*numbers: int) -> int:
    """*args collects any number of positional arguments into a tuple."""
    return sum(numbers)


def describe_person(**details: str) -> str:
    """**kwargs collects named arguments into a dictionary."""
    return f"{details['name']} is a {details['job']}."


def squares(limit: int):
    """yield makes a generator: it produces values one at a time."""
    for number in range(limit):
        yield number * number


class User:
    """A class describes objects; __init__ initializes each new object."""

    def __init__(self, name: str, age: int):
        self.name = name  # self refers to this object (similar to this in Java).
        self.age = age

    def introduce(self) -> str:
        return f"I'm {self.name}, age {self.age}."


class Student(User):
    """A class can inherit attributes and methods from another class."""

    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)  # Initialize the parent class.
        self.subject = subject


def main():
    print("=== Variables and types ===")
    name = "Alex"                 # str: text
    age = 25                      # int: whole number
    height = 1.72                 # float: decimal number
    is_learning = True            # bool: True or False (capitalized)
    nothing = None                # None means no value; similar to null.
    print(name, age, height, is_learning, nothing)
    print(type(age).__name__, isinstance(height, float))

    print("\n=== Operators and strings ===")
    print("7 / 2 =", 7 / 2, "| 7 // 2 =", 7 // 2, "| 7 % 2 =", 7 % 2)
    print("2 ** 3 =", 2 ** 3)      # ** means exponent; ^ is not exponentiation.
    print(f"{name} is {age} years old.")  # f-string inserts values inside { }.
    print("Python"[0], "Python"[1:4], "Python"[-1])  # Indexing starts at 0.
    print("py" in "python", "Python".lower())

    print("\n=== Conditions ===")
    if age < 13:
        age_group = "child"
    elif age < 18:
        age_group = "teenager"
    else:
        age_group = "adult"
    print("if / elif / else:", age_group)
    print("None check:", nothing is None)  # Use `is None` for None checks.
    print("Truthy values:", bool("text"), bool(0))  # Empty/zero values are false.

    print("\n=== Loops ===")
    for number in range(1, 4):   # range(1, 4) produces 1, 2, 3 (end is excluded).
        print("for:", number)
    count = 0
    while count < 2:
        print("while:", count)
        count += 1
    for number in range(5):
        if number == 1:
            continue             # Skip this round of the loop.
        if number == 3:
            break                # Stop the loop.
        print("break / continue:", number)

    print("\n=== Collections ===")
    numbers = [10, 20, 30]       # list: ordered, changeable, allows duplicates.
    numbers.append(40)
    numbers[0] = 5
    print("list:", numbers, "first:", numbers[0], "slice:", numbers[1:3])

    point = (3, 5)                # tuple: ordered, but cannot be changed in place.
    x, y = point                  # Unpacking assigns tuple values to variables.
    print("tuple:", point, "unpacked:", x, y)

    unique_numbers = {1, 2, 2, 3}  # set: unique values; order is not guaranteed.
    unique_numbers.add(4)
    print("set:", sorted(unique_numbers), "contains 3:", 3 in unique_numbers)

    person = {"name": name, "age": age}  # dict: key -> value.
    person["city"] = "London"
    print("dict:", person, "name:", person["name"])
    print("safe lookup:", person.get("country", "not set"))

    print("\n=== Looping through collections ===")
    for index, value in enumerate(numbers):
        print(f"index {index}: {value}")
    for number, letter in zip([1, 2], ["a", "b"]):
        print("zip:", number, letter)

    print("\n=== Functions ===")
    total, product = calculate(2, 3)  # Multiple return values are unpacked.
    print("sum and product:", total, product)
    print(greet("Sam"), greet("Sam", greeting="Welcome"))
    print("arbitrary arguments:", sum_all(1, 2, 3))
    print("keyword arguments:", describe_person(name="Sam", job="developer"))
    result = say_hello()
    print("function result:", result)

    print("\n=== Comprehensions and generators ===")
    even_squares = [number * number for number in range(6) if number % 2 == 0]
    print("list comprehension:", even_squares)
    print("generator values:", list(squares(4)))

    print("\n=== Classes and inheritance ===")
    user = User("Jordan", 30)
    student = Student("Taylor", 20, "Python")
    print(user.introduce())
    print(student.introduce(), "studies", student.subject)

    print("\n=== Errors and exceptions ===")
    try:
        result = 10 / 0
    except ZeroDivisionError as error:
        print("except handles an expected error:", error)
    finally:
        print("finally runs whether there was an error or not.")

    print("\n=== Modules ===")
    print("Import a module, then use module.function:", math.sqrt(16))


# A module can be imported without running its examples. This block runs only
# when this file is executed directly.
if __name__ == "__main__":
    main()

