P1 = input()
P1_price= int(input())
quantity_p1 = int(input())

P2 = input()
P2_price= int(input())
quantity_p2 = int(input())

P3 = input()
P3_price= int(input())
quantity_p3 = int(input())

P4 = input()
P4_price= int(input())
quantity_p4 = int(input())

P5 = input()
P5_price= int(input())
quantity_p5 = int(input())

total = (quantity_p1 * P1_price) + (quantity_p2 * P2_price) + (quantity_p3 * P3_price) + (quantity_p4 * P4_price) + (quantity_p5 * P5_price)
print(f"\n{P1} : {P1_price} : {quantity_p1} \n{P2} : {P2_price} : {quantity_p2} \n{P3} : {P3_price} : {quantity_p3} \n{P4} : {P4_price} : {quantity_p4} \n{P5} : {P5_price} : {quantity_p5} \n")
print("Total Bill Amount : ", total)