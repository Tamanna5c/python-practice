#if-elif-else statement
age = int(input("Enter the age:"))
if(age>=18):
    print("eligible to vote")
elif(age==0):
    print("age cannot be zero")
else:
    print("Not eligible")
print("program ends")