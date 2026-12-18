# Project: Student Marks & Performance Analyzer

print("=== STUDENT PERFORMANCE ANALYZER ===")
name = input("Enter Student Name: ")

subjects = ["Maths", "Computer Science", "Physics", "English", "Telugu"]
marks = []

# 5 సబ్జెక్టుల మార్కులు తీసుకోవడం
for sub in subjects:
    score = int(input(f"Enter {sub} marks (out of 100): "))
    marks.append(score)

# లెక్కలు (Calculations)
total = sum(marks)
percentage = total / len(subjects)
highest = max(marks)
lowest = min(marks)

# గ్రేడ్ నిర్ణయించడం (Grade Logic)
if percentage >= 75:
    grade = "Distinction (A+)"
elif percentage >= 60:
    grade = "First Class (A)"
elif percentage >= 50:
    grade = "Second Class (B)"
elif percentage >= 35:
    grade = "Pass (C)"
else:
    grade = "Fail (F)"

# రిపోర్ట్ ప్రింట్ చేయడం (Output)
print("\n--- PERFORMANCE REPORT ---")
print("Student Name :", name)
print("Total Marks  :", total, "/ 500")
print("Percentage   :", round(percentage, 2), "%")
print("Result/Grade :", grade)
print("Highest Score:", highest)
print("Lowest Score :", lowest)
  
