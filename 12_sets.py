num = {2,3,4,5}
print(num)
#set methods
num.add(6)
print(num)
num.update([7,8,9])
print(num)
num.remove(2)
print(num)
num.pop()#remove element using index if not given index then remove oth value
print(num)
num.clear()
print(num)
#empty set
e = set()
#union
s1 = {1,2,3,4}
s2 = {4,5,6}
print(s1.union(s2))                      
print(s1.intersection(s2))                      
print(s1-s2)                      