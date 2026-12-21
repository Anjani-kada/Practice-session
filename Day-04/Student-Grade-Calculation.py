# Student Grade Calculation System 
name = input("Enter student name: ")

m1 = int(input("Enter subject 1 marks: "))
m2 = int(input("Enter subject 2 marks: "))
m3 = int(input("Enter subject 3 marks: "))
m4 = int(input("Enter subject 4 marks: "))
m5 = int(input("Enter subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

if percentage >= 90:
    grade = "A"

elif percentage >= 80:
    grade = "B"

elif percentage >= 70:
    grade = "C"

elif percentage >= 60:
    grade = "D"

elif percentage >= 40:
    grade = "E"

else:
    grade = "Fail"

print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Percentage: {percentage}%")
print(f"Grade: {grade}")