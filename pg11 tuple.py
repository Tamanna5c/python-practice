t = (1,2,3,4)
print("ist element:",t[:1])
print("last element:",t[-1:])
print(t.count(1))
print(t.index(3)) # to find a particular element index
#convert tuple into list
t1 = (6,7,8)
l = list(t1)
print(l,type(l))
l.append(10)
print(l)