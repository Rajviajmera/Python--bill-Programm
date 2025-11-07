price=float(input("enter price:"))
quantity=int(input("enter quantity:"))
AWT=price*quantity
tax=(AWT*10)/100
BA=AWT+tax
print("Billing Amount",BA)


# self billing
name=["chip","coke","chocolate"]
rate=10
quan_of_chip=int(input("enter quantity:"))
quan_of_coke=int(input("enter quantity:"))
quan_of_choclate=int(input("enter quantity:"))
amount=rate*(quan_of_chip+quan_of_coke+quan_of_choclate)
print(amount)
cgst=(amount *5)/100
sgst=(amount*5)/100
total=(amount+cgst+sgst)
print(total)