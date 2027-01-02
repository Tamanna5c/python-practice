#Discount calculator
amt = int(input("Enter the amount:"))
if(amt>=5000):
    print("10% discount")
elif(amt>=2000 and amt>=4999):
    print("5% discount")
else:
    print("No discount")