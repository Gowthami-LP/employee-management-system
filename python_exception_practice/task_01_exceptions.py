
"""
Task 1: Understanding Python Exceptions

Purpose:
This program demonstrates 12 commonly occurring
Python exceptions, why they occur, and how to handle them.

Exception:
An exception is an error that occurs while a Python
program is executing and interrupts the normal flow.
"""


# =====================================================
# 1. ZeroDivisionError
# =====================================================

print("\n1. ZeroDivisionError")

try:
    # Here, we are dividing 10 by 0.
    # Python does not allow division by zero.
    # Therefore, it raises ZeroDivisionError.

    result = 10 / 0

except ZeroDivisionError as error:
    # This block handles the ZeroDivisionError.
    # We can solve this by checking whether the
    # denominator is zero before performing division.

    print(f"Cannot divide by zero: {error}")


# =====================================================
# 2. ValueError
# =====================================================

print("\n2. ValueError")

try:
    # int() converts a valid numeric string into an integer.
    # Here, "hello" is not a valid numeric string.
    # Therefore, Python raises ValueError.

    number = int("hello")

except ValueError as error:
    # This block handles the ValueError.
    # Solution: Provide a valid numeric value such as "100".
    # We can also validate user input before conversion.

    print(f"Invalid value: {error}")


# =====================================================
# 3. TypeError
# =====================================================

print("\n3. TypeError")

try:
    # Here, we are adding a string ("10") and an integer (20).
    # Python does not allow direct addition between
    # a string and an integer.
    # Therefore, Python raises TypeError.

    result = "10" + 20

except TypeError as error:
    # This block handles the TypeError.
    # Solution: Convert both values into the same data type.
    # Example: int("10") + 20 = 30.

    print(f"Invalid data type operation: {error}")


# =====================================================
# 4. IndexError
# =====================================================

print("\n4. IndexError")

try:
    # This list contains only three elements.
    # Valid indexes are 0, 1, and 2.
    # Here, we are trying to access index 5.
    # Since index 5 does not exist, Python raises IndexError.

    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError as error:
    # This block handles the IndexError.
    # Solution: Access only indexes within the list range.
    # Example: numbers[0], numbers[1], or numbers[2].
    # We can also check len(numbers) before accessing an index.

    print(f"Invalid list index: {error}")


# =====================================================
# 5. KeyError
# =====================================================

print("\n5. KeyError")

try:
    # This dictionary contains only two keys:
    # "id" and "name".
    # Here, we are trying to access the "salary" key.
    # Since the key does not exist, Python raises KeyError.

    employee = {"id": 101, "name": "Rahul"}
    print(employee["salary"])

except KeyError as error:
    # This block handles the KeyError.
    # Solution: Access an existing dictionary key.
    # We can also use employee.get("salary")
    # to avoid an exception when the key is missing.

    print(f"Dictionary key does not exist: {error}")


# =====================================================
# 6. AttributeError
# =====================================================

print("\n6. AttributeError")

try:
    # Here, number is an integer.
    # The append() method belongs to Python lists.
    # Integers do not have an append() method.
    # Therefore, Python raises AttributeError.

    number = 100
    number.append(20)

except AttributeError as error:
    # This block handles the AttributeError.
    # Solution: Use append() with a list instead of an integer.
    # Example:
    # numbers = [10, 20, 30]
    # numbers.append(20)

    print(f"Attribute does not exist: {error}")


# =====================================================
# 7. NameError
# =====================================================

print("\n7. NameError")

try:
    # Here, employee_name has not been declared
    # or assigned any value before using it.
    # Therefore, Python raises NameError.

    print(employee_name)

except NameError as error:
    # This block handles the NameError.
    # Solution: Define the variable before using it.
    # Example:
    # employee_name = "Rahul"
    # print(employee_name)

    print(f"Variable is not defined: {error}")


# =====================================================
# 8. FileNotFoundError
# =====================================================

print("\n8. FileNotFoundError")

try:
    # Here, we are trying to open a file named
    # "missing_file.txt" in read mode.
    # If the file does not exist at the specified location,
    # Python raises FileNotFoundError.

    with open("missing_file.txt", "r") as file:
        print(file.read())

except FileNotFoundError as error:
    # This block handles the FileNotFoundError.
    # Solution: Check whether the file exists.
    # Provide the correct file path or create the file
    # before attempting to read it.

    print(f"File does not exist: {error}")


# =====================================================
# 9. ImportError
# =====================================================

print("\n9. ImportError")

try:
    # The math module exists in Python.
    # However, it does not contain a function named
    # unknown_function.
    # Therefore, Python raises ImportError.

    from math import unknown_function

except ImportError as error:
    # This block handles the ImportError.
    # Solution: Import an existing function from the module.
    # Example:
    # from math import sqrt

    print(f"Unable to import function: {error}")


# =====================================================
# 10. ModuleNotFoundError
# =====================================================

print("\n10. ModuleNotFoundError")

try:
    # Here, we are trying to import a module named
    # unknown_module.
    # Since this module is not installed or available
    # in the Python environment, Python raises
    # ModuleNotFoundError.

    import unknown_module

except ModuleNotFoundError as error:
    # This block handles the ModuleNotFoundError.
    # Solution: Check the module name.
    # If it is an external package, install it using pip.
    # Example:
    # pip install requests
    # import requests

    print(f"Module does not exist: {error}")


# =====================================================
# 11. AssertionError
# =====================================================

print("\n11. AssertionError")

try:
    # assert is used to check whether a condition is true.
    # Here, 10 < 5 is False.
    # Therefore, Python raises AssertionError.
    # The message explains why the assertion failed.

    assert 10 < 5, "Condition is false"

except AssertionError as error:
    # This block handles the AssertionError.
    # Solution: Correct the condition according to
    # the expected requirement.
    # Example:
    # assert 10 > 5, "Condition is false"

    print(f"Assertion failed: {error}")


# =====================================================
# 12. RecursionError
# =====================================================

print("\n12. RecursionError")


def calculate_recursively():
    """
    This function calls itself repeatedly.

    Since there is no stopping condition (base case),
    the function continues calling itself.

    Python has a maximum recursion depth.
    Once that limit is reached, Python raises RecursionError.
    """

    return calculate_recursively()


try:
    # Calling this function starts repeated function calls.
    # Since there is no base condition, Python eventually
    # raises RecursionError.

    calculate_recursively()

except RecursionError as error:
    # This block handles the RecursionError.
    # Solution: Add a base condition to stop recursion.
    # Example:
    #
    # def calculate_recursively(number):
    #     if number == 0:
    #         return 0
    #     return number + calculate_recursively(number - 1)

    print(f"Maximum recursion depth exceeded: {error}")


# =====================================================
# Program Completion
# =====================================================

# Since all exceptions are handled using except blocks,
# the program continues executing instead of terminating.

print("\nAll exception examples completed.")
