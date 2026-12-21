# ATM Withdrawal Validation System 
name = input("Enter account holder name: ")
balance = float(input("Enter account balance: "))
amount = float(input("Enter withdrawal amount: "))
pin = int(input("Enter ATM PIN: "))

if pin != 1234:
    print("Invalid PIN")

elif amount <= 0:
    print("Invalid withdrawal amount")

elif amount > balance:
    print("Insufficient balance")

elif amount % 100 == 0:
    balance = balance - amount
    print("Withdrawal successful")

else:
    print("Please enter amount in multiples of 100")

print("\n----- ATM Transaction Details -----")
print(f"Account Holder: {name}")
print(f"Withdrawal Amount: Rs. {amount:.2f}")
print(f"Remaining Balance: Rs. {balance:.2f}")