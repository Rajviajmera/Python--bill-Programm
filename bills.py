menu_item = ["Chips","Chocolate","Coke"]
bill = []

for i in menu_item: 
	print(i)
	quantity = int(input("Enter no. of item : "))
	rate = 10 
	amount = quantity * rate
	cgst =  float(input("enter %:")) 
	sgst = float(input("enter %:")) 
	c=amount*(cgst/100)
	s=amount*(sgst/100)
	total=c+s
	t_amount= amount+c+s
	item = [i,quantity,rate,amount,"cgst={},sgst={} ".format(cgst,sgst),total,t_amount]
	bill.append(item)
	print(bill)


total_amount = 0

for k in bill : 
	total_amount = total_amount	 + k[3]

'''cgst = (total_amount * (5 / 100))
sgst = (total_amount * (5 / 100))

payable_amount = total_amount + cgst + sgst

for j in bill :
	print(j)'''

print("Amount : ",total_amount)
'''print("CGST : ",cgst)
print("SGST : ",sgst)
print("Total : ",payable_amount)'''


