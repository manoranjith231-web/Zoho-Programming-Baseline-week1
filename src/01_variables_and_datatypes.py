"""Demonstrate common Python data types and variables."""

student_name = "Student"       # str
completed_exercises = 5        # int
average_score = 0.0            # float (replace after your assessment)
submitted = False              # bool

print("Name:", student_name)
print("Exercises planned:", completed_exercises)
print("Baseline score:", average_score)
print("Assessment completed:", submitted)

print("\nData types:")
for label, value in [
    ("student_name", student_name),
    ("completed_exercises", completed_exercises),
    ("average_score", average_score),
    ("submitted", submitted),
]:
    print(f"{label}: {type(value).__name__}")
