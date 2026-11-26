
# Create a list
subjects = ["Python", "DBMS", "Java", "Cloud"]

print("Original List:", subjects)

# 1. append() - Add one element
subjects.append("Maths")
print("Append:", subjects)

# 2. extend() - Add multiple elements
subjects.extend(["English", "OS"])
print("Extend:", subjects)

# 3. insert() - Add element at specific position
subjects.insert(1, "C Programming")
print("Insert:", subjects)

# 4. remove() - Remove specific element
subjects.remove("Java")
print("Remove:", subjects)

# 5. pop() - Remove element by index
subjects.pop(2)
print("Pop:", subjects)

# 6. index() - Find element position
print("Index of Python:", subjects.index("Python"))

# 7. count() - Count occurrences
subjects.append("Python")
print("Count of Python:", subjects.count("Python"))

# 8. sort() - Sort original list
subjects.sort()
print("Sort:", subjects)

# Sort in reverse order
subjects.sort(reverse=True)
print("Reverse Sort:", subjects)

# 9. sorted() - Create a new sorted list
new_list = sorted(subjects)
print("Sorted New List:", new_list)

# 10. reverse() - Reverse original list
subjects.reverse()
print("Reverse:", subjects)

# 11. clear() - Remove all elements
subjects.clear()
print("Clear:", subjects)
