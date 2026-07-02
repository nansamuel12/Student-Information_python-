# student.py - Student Information Collector

print("=== Student Information System ===\n")

# Get student information
name = input("Enter student's full name: ").strip()
age = input("Enter student's age: ").strip()
university = input("Enter university name: ").strip()
department = input("Enter department: ").strip()

# Print the information neatly
print("\n" + "="*40)
print("          STUDENT INFORMATION")
print("="*40)
print(f"Name        : {name}")
print(f"Age         : {age}")
print(f"University  : {university}")
print(f"Department  : {department}")
print("="*40)