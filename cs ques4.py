#program to find whether a given useranme contains less than 10 char or not
username = input("Enter the username:")
if(len(username)<10):
    print("contain less than 10 characters")
else:
    print("not less than 10")
#check whether a given name present in list or not
list = ["tanu","rahul","tina","ajo"]
name = input("enter the name:")
if(name in list):
    print("Given name is present in list")
else:
    print("Not present in list")