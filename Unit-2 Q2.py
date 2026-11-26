
import keyword

# (a) Print all Python keywords
print("Python Keywords:")
print(keyword.kwlist)

# (b) Valid Identifiers
name = "Aditya"
age = 22
studentrollnumber  = 2626298
totalmarks = 450
course = "MCA"

print("\nValid Identifiers:")
print(name, age, studentrollnumber, totalmarks, course)

# Invalid Identifiers (with reasons)

# 1name = "Aditya"   # Cannot start with a number
# student-name = 10  # Hyphen is not allowed
# course = "MCA"      # course is a Python keyword
# my name = "A"      # Spaces are not allowed
# @marks = 90        # Special characters are not allowed

# (c) Multiple Assignment
a, b, c = 1, 2, 3
print("\nMultiple Assignment:")
print("a =", a, "b =", b, "c =", c)

# (d) Swap two variables
x = 10
y = 20

x, y = y, x

print("\nAfter Swapping:")
print("x =", x)
print("y =", y)

# (e) Delete a variable
number = 100
print("\nBefore Delete:", number)

del number

print("Variable deleted successfully")
