
import sys

# Different Python data types
a = 100                 # int
b = 10.5                # float
c = 2 + 3j               # complex
d = True                 # bool
e = "Aditya"             # str
f = None                 # NoneType

# Store variables
variables = [
    ("a", a),
    ("b", b),
    ("c", c),
    ("d", d),
    ("e", e),
    ("f", f)
]

# Print formatted table
print(f"{'Name':<8} {'Value':<12} {'Type':<15} {'ID':<15} {'Size'}")
print("-" * 70)

for name, value in variables:
    print(f"{name:<8} {str(value):<12} "
          f"{type(value).__name__:<15} "
          f"{id(value):<15} {sys.getsizeof(value)} bytes")
