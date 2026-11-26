
# Q14: File Handling

import os

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

file_path = "data/students.txt"

# Student Database (Q48 example)
students = [
    "101, Aditya, MCA",
    "102, Rahul, BCA",
    "103, Aman, BSc"
]

# 1. Write mode (w)
file = open(file_path, "w")

for student in students:
    file.write(student + "\n")

file.close()

print("Data written successfully!")

# 2. Append mode (a)
file = open(file_path, "a")
file.write("104, Priya, BCA\n")
file.close()

print("New student appended!")

# 3. Read mode (r)
file = open(file_path, "r")

print("\nStudent Database:")
print(file.read())

file.close()

# 4. Using with statement
print("Reading using with statement:")

with open(file_path, "r") as file:
    print(file.read())

print("File automatically closed.")
