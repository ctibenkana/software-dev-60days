marks_text = input("Enter marks (0 to 100): ").strip()

#validity number check
try: 
    marks = float(marks_text)
except ValueError:
    print("Error: Please enter a valid number (e.g., 75 or 83.6).")
    raise SystemExit

# Validity range
if marks < 0 or marks > 100:
    print("Error: Marks must be between 0 and 100.")
    raise SystemExit

# Grade logic
if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >=50:
    grade = "D"
else:
    grade = "F"

status = "PASS" if marks >= 50 else "FAIL"
print(f"Status: {status}")
marks_text = input("Enter marks between(0 to 100): ").strip()

#validity number check
try: 
    marks = float(marks_text)
except ValueError:
    print("Error: Please enter a valid number (e.g., 75 or 83.6).")
    raise SystemExit

# Validity range
if marks < 0 or marks > 100:
    print("Error: Marks must be between 0 and 100.")
    raise SystemExit

# Grade logic
if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >=50:
    grade = "D"
else:
    grade = "F"

print(f"marks: {marks}, grade: {grade}")

status = "PASS" if marks >= 50 else "FAIL"
print(f"Status: {status}")
