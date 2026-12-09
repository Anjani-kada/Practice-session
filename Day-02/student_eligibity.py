print("Student Scholarship Eligibility Checker")

age = int(input("Enter student age: "))
percentage = float(input("Enter student percentage: "))
income = int(input("Enter family annual income: "))

if age >= 18 and age <= 25 and percentage >= 85 and income < 300000:
    print("Student is eligible for scholarship")
else:
    print("Student is not eligible for scholarship")
