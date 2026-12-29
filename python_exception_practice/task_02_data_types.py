
"""
Task 2: Exception Handling with Different Data Types

Purpose:
To understand how Python handles exceptions when we
perform invalid operations on different data types.

Data types covered:
1. List
2. Tuple
3. Dictionary
4. Set
5. String
6. Integer
7. Float
8. Boolean
"""


# =====================================================
# 1. List - IndexError
# =====================================================

print("1. List Exception")

try:
    # A list stores multiple elements in an ordered manner.
    # List indexing starts from 0.
    # Here, the list contains only 3 elements.
    # Valid indexes are 0, 1, and 2.
    # We are trying to access index 5, which does not exist.
    # Therefore, Python raises IndexError.

    employee_names = ["Rahul", "Priya", "John"]
    print(employee_names[5])

except IndexError as error:
    # This block handles IndexError.
    # Solution: Access an existing index.
    # Example: employee_names[0]
    # We can also check the list length before accessing it.

    print("Invalid list index:", error)


# =====================================================
# 2. Tuple - IndexError
# =====================================================

print("\n2. Tuple Exception")

try:
    # A tuple stores multiple elements in an ordered manner.
    # Unlike lists, tuples cannot be modified after creation.
    # This tuple contains only 3 elements.
    # Valid indexes are 0, 1, and 2.
    # We are trying to access index 5.
    # Therefore, Python raises IndexError.

    employee_details = ("Rahul", 28, "Developer")
    print(employee_details[5])

except IndexError as error:
    # This block handles IndexError.
    # Solution: Access an existing tuple index.
    # Example: employee_details[0]

    print("Invalid tuple index:", error)


# =====================================================
# 3. Dictionary - KeyError
# =====================================================

print("\n3. Dictionary Exception")

try:
    # A dictionary stores data in key-value pairs.
    # Here, the dictionary contains three keys:
    # name, age, and department.
    # We are trying to access the "salary" key.
    # Since this key does not exist, Python raises KeyError.

    employee = {
        "name": "Rahul",
        "age": 28,
        "department": "IT"
    }

    print(employee["salary"])

except KeyError as error:
    # This block handles KeyError.
    # Solution: Access an existing dictionary key.
    # Alternatively, use employee.get("salary")
    # to return None when the key does not exist.

    print("Dictionary key does not exist:", error)


# =====================================================
# 4. Set - KeyError
# =====================================================

print("\n4. Set Exception")

try:
    # A set stores unique elements.
    # Sets are unordered and do not support indexing.
    # Here, the set contains 101, 102, and 103.
    # We are trying to remove element 105.
    # Since 105 does not exist, remove() raises KeyError.

    employee_ids = {101, 102, 103}
    employee_ids.remove(105)

except KeyError as error:
    # This block handles KeyError.
    # Solution 1: Check whether the element exists before removing.
    # Example: if 105 in employee_ids:
    #              employee_ids.remove(105)
    #
    # Solution 2: Use discard(105).
    # discard() does not raise an error if the element is missing.

    print("Element does not exist in the set:", error)


# =====================================================
# 5. String - IndexError
# =====================================================

print("\n5. String Exception")

try:
    # A string stores a sequence of characters.
    # String indexing starts from 0.
    # "Rahul" contains 5 characters.
    # Valid indexes are 0, 1, 2, 3, and 4.
    # We are trying to access index 10.
    # Therefore, Python raises IndexError.

    employee_name = "Rahul"
    print(employee_name[10])

except IndexError as error:
    # This block handles IndexError.
    # Solution: Access a valid character position.
    # Example: employee_name[0] returns "R".
    # We can also check len(employee_name) before accessing.

    print("Invalid string index:", error)


# =====================================================
# 6. Integer - TypeError
# =====================================================

print("\n6. Integer Exception")

try:
    # An integer stores whole numbers.
    # Integers do not support indexing.
    # Here, we are trying to access employee_id[0].
    # Since integers cannot be accessed using indexes,
    # Python raises TypeError.

    employee_id = 101
    print(employee_id[0])

except TypeError as error:
    # This block handles TypeError.
    # Solution: Use the integer directly.
    # If we need to access individual digits,
    # convert the integer into a string.
    # Example: str(employee_id)[0] returns "1".

    print("Integer cannot be accessed using an index:", error)


# =====================================================
# 7. Float - TypeError
# =====================================================

print("\n7. Float Exception")

try:
    # A float stores decimal numbers.
    # Float values do not support indexing.
    # Here, we are trying to access employee_salary[0].
    # Therefore, Python raises TypeError.

    employee_salary = 45000.50
    print(employee_salary[0])

except TypeError as error:
    # This block handles TypeError.
    # Solution: Use the float value directly.
    # If we need to access individual digits,
    # convert the float into a string first.
    # Example: str(employee_salary)[0].

    print("Float cannot be accessed using an index:", error)


# =====================================================
# 8. Boolean - TypeError
# =====================================================

print("\n8. Boolean Exception")

try:
    # A boolean stores either True or False.
    # Boolean values do not support indexing.
    # Here, we are trying to access is_active[0].
    # Therefore, Python raises TypeError.

    is_active = True
    print(is_active[0])

except TypeError as error:
    # This block handles TypeError.
    # Solution: Use the boolean value directly in conditions.
    # Example:
    # if is_active:
    #     print("Employee is active")
    #
    # If required, convert it into a string before indexing.

    print("Boolean cannot be accessed using an index:", error)


# =====================================================
# Program Completion
# =====================================================

# All the exceptions are handled using except blocks.
# Therefore, the program continues executing.

print("\nAll data type exception examples completed.")

    