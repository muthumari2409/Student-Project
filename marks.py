name = "Arun"

maths = 90
science = 85
english = 80

total = maths + science + english
average = total / 3

print("===== STUDENT REPORT =====")
print("Student Name:", name)
print("Maths:", maths)
print("Science:", science)
print("English:", english)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
else:
    print("Grade: C")