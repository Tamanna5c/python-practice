#check if any kew\ywords present in a comment is spam or not
p1= "make  lot of money"
p2="buy now" 
p3="subscribe this"
p4= "click this"
msg = input("Enter the comment:")
if((p1 in msg) or (p2 in msg) or (p3 in msg) or (p4 in msg)):
    print("This is a spam comment")
else:
    print("not a spam comment")