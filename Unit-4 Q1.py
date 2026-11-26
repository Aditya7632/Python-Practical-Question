
# Create a list
marks = [78, 92, 45, 66, 88]

print("Original List:", marks)

# Positive Indexing
print("Positive Indexing:", marks[0])
print("Positive Indexing:", marks[2])

# Negative Indexing
print("Negative Indexing:", marks[-1])
print("Negative Indexing:", marks[-2])

# Slicing
print("marks[1:4]:", marks[1:4])
print("marks[:3]:", marks[:3])
print("marks[::2]:", marks[::2])
print("marks[::-1]:", marks[::-1])

# Slice Assignment
marks[1:3] = [95, 85]
print("After Slice Assignment:", marks)

# Built-in Functions
print("Length:", len(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))
print("Sum:", sum(marks))

# Trigger IndexError
try:
    print(marks[10])
except IndexError:
    print("IndexError: List index out of range")
