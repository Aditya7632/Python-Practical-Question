
from collections import Counter

file_path = "data/students.txt"

# 1. read() - Read complete file
with open(file_path, "r") as file:
    print("1. read():")
    print(file.read())

# 2. read(n) - Read first n characters
with open(file_path, "r") as file:
    print("\n2. read(10):")
    print(file.read(10))

# 3. readline() - Read one line
with open(file_path, "r") as file:
    print("\n3. readline():")
    print(file.readline())

# 4. readlines() - Read all lines into a list
with open(file_path, "r") as file:
    print("\n4. readlines():")
    print(file.readlines())

# 5. Line-by-line iteration
print("\n5. Line by Line:")
with open(file_path, "r") as file:
    for line in file:
        print(line.strip())

# 6. File Statistics
with open(file_path, "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
characters = len(content)

print("\nFile Statistics:")
print("Number of Lines:", len(lines))
print("Number of Words:", len(words))
print("Number of Characters:", characters)

# 7. Five Most Frequent Words
word_count = Counter(word.lower() for word in words)

print("\nTop 5 Frequent Words:")
for word, count in word_count.most_common(5):
    print(word, ":", count)

# 8. seek() and tell()
with open(file_path, "r") as file:
    print("\nCurrent Position:", file.tell())

    file.read(10)
    print("Position after reading:", file.tell())

    file.seek(0)
    print("Position after seek(0):", file.tell())

    print("Re-reading from start:")
    print(file.read())
