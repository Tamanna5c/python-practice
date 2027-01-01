#finding greatest no.
a = int(input("Enter the ist number:"))
b = int(input("Enter the 2nd number:"))
c = int(input("Enter the 3rd number:"))
d = int(input("Enter the 4th number:"))
if(a>b and a>c and a>d):
    print("a is greatest:",a)
elif(b>a and b>c and b>d):
    print("b is greatest:",b)
elif(c>a and c>b and c>d):
    print("c is greatest:",c)
else:
    print("d is greatest:",d)
