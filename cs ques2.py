#check whether a student pass or fail if it requires total 40%and atleast 33% to pass
sub1 = int(input("Enter marks of sub1:"))
sub2 = int(input("Enter marks of sub2:"))
sub3 = int(input("Enter marks of sub3:"))
per =  (100*(sub1+sub2+sub3))/300
if(per>=40 ):
    print("Pass")
else:
    print("fail")