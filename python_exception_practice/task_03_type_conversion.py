
"""
Task 3: Exception Handling in Type Conversion

Purpose:
To understand Python type conversion and how to handle
exceptions when converting values from one data type to another.

Concepts covered:
1. String to Integer
2. String to Float
3. Valid String to Integer
4. Valid String to Float
5. Integer to String
6. Float to Integer
"""


# =====================================================
# 1. Convert String to Integer - ValueError
# =====================================================

print("1. String to Integer Conversion")

try:
    # int() converts a valid numeric string into an integer.
    # Here, "twenty-eight" is a text value, not a numeric string.
    # Python cannot convert this text into an integer.
    # Therefore, it raises ValueError.

    employee_age = int("twenty-eight")
    print("Employee Age:", employee_age)

except ValueError as error:
    # This block handles ValueError.
    # Solution: Provide a valid numeric string.
    # Example: int("28") returns 28.

    print("Invalid integer value:", error)


# =====================================================
# 2. Convert String to Float - ValueError
# =====================================================

print("\n2. String to Float Conversion")

try:
    # float() converts a valid numeric string into a decimal number.
    # Here, "forty thousand" is not a valid numeric string.
    # Python cannot convert this text into a float.
    # Therefore, it raises ValueError.

    employee_salary = float("forty thousand")
    print("Employee Salary:", employee_salary)

except ValueError as error:
    # This block handles ValueError.
    # Solution: Provide a valid numeric string.
    # Example: float("40000.50") returns 40000.5.

    print("Invalid float value:", error)


# =====================================================
# 3. Convert Valid String to Integer
# =====================================================

print("\n3. Valid String to Integer Conversion")

try:
    # Here, "101" is a valid numeric string.
    # int() successfully converts the string into an integer.
    # No exception occurs because the input is valid.

    employee_id = int("101")
    print("Employee ID:", employee_id)

except ValueError as error:
    # This block executes only if the conversion fails.
    # Solution: Make sure the input contains a valid integer.

    print("Invalid employee ID:", error)


# =====================================================
# 4. Convert Valid String to Float
# =====================================================

print("\n4. Valid String to Float Conversion")

try:
    # Here, "45000.50" is a valid numeric string.
    # float() successfully converts it into a float value.
    # No exception occurs because the input is valid.

    salary = float("45000.50")
    print("Salary:", salary)

except ValueError as error:
    # This block handles invalid float conversions.
    # Solution: Provide a valid numeric decimal value.

    print("Invalid salary:", error)


# =====================================================
# 5. Convert Integer to String
# =====================================================

print("\n5. Integer to String Conversion")

try:
    # employee_number is initially an integer.
    # str() converts the integer into a string.
    # This conversion is valid and does not raise an exception.
    # type() helps us verify the converted data type.

    employee_number = 101
    employee_text = str(employee_number)

    print("Employee Number:", employee_text)
    print("Data Type:", type(employee_text))

except TypeError as error:
    # This block handles a TypeError if an incompatible
    # operation is performed during conversion or processing.
    # str() normally accepts integers without raising TypeError.

    print("Conversion error:", error)


# =====================================================
# 6. Convert Float to Integer
# =====================================================

print("\n6. Float to Integer Conversion")

try:
    # employee_salary is initially a float value.
    # int() converts the float into an integer.
    # Important: int() removes the decimal portion.
    # It does not round the value.
    # Therefore, 45000.75 becomes 45000.

    employee_salary = 45000.75
    salary_amount = int(employee_salary)

    print("Salary Amount:", salary_amount)

except TypeError as error:
    # This block handles TypeError if an incompatible
    # value is provided for conversion.
    # int() normally accepts a float without raising TypeError.

    print("Conversion error:", error)


# =====================================================
# Program Completion
# =====================================================

# All examples have been executed.
# Invalid conversions are handled using except blocks.
# Valid conversions execute successfully.

print("\nAll type conversion examples completed.")

