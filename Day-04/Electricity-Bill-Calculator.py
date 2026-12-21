# Electricity bill calculator
name = input("Enter customer name: ")
customer_id = int(input("Enter customer ID: "))
units = int(input("Enter electricity units consumed: "))

if units <= 100:
    bill = units * 2

elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3

elif units <= 300:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5

else:
    bill = (100 * 2) + (100 * 3) + (100 * 5) + (units - 300) * 7

print("\n----- Electricity Bill -----")
print(f"Customer Name: {name}")
print(f"Customer ID: {customer_id}")
print(f"Units Consumed: {units}")
print(f"Total Electricity Bill: Rs. {bill}")