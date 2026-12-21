# Online Shopping Discount and Delivery System 
name = input("Enter customer name: ")
product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
membership = input("Enter membership type (Regular/Silver/Gold): ")
location = input("Enter delivery location (Local/Other City): ")

original_amount = price * quantity

# Membership discount
if membership == "Gold":
    membership_discount = original_amount * 10 / 100

elif membership == "Silver":
    membership_discount = original_amount * 5 / 100

else:
    membership_discount = 0

# Additional discount
if original_amount >= 5000:
    additional_discount = original_amount * 5 / 100
else:
    additional_discount = 0

total_discount = membership_discount + additional_discount

final_amount = original_amount - total_discount

# Delivery charges
if final_amount >= 5000:
    delivery_charges = 0

elif location == "Local":
    delivery_charges = 50

else:
    delivery_charges = 100

final_payable = final_amount + delivery_charges

print("\n----- Shopping Bill -----")
print(f"Customer Name: {name}")
print(f"Product Name: {product}")
print(f"Original Amount: Rs. {original_amount:.2f}")
print(f"Membership Discount: Rs. {membership_discount:.2f}")
print(f"Additional Discount: Rs. {additional_discount:.2f}")
print(f"Total Discount: Rs. {total_discount:.2f}")
print(f"Delivery Charges: Rs. {delivery_charges:.2f}")
print(f"Final Payable Amount: Rs. {final_payable:.2f}")