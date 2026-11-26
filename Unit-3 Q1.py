
# Input student marks
marks = float(input("Enter your marks: "))

# Check absent condition
if marks < 0:
    print("Absent")

# Check pass or fail
elif marks >= 40:
    print("PASS")

else:
    print("FAIL")
