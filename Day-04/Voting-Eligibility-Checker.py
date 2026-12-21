# Voting Eligibility Checker 
name = input("Enter your name: ")
age = int(input("Enter your age: "))
country = input("Enter your country: ")

if age >= 18:
    print(f"{name}, you are eligible to vote in {country}.")
else:
    print(f"{name}, you are not eligible to vote in {country}.")