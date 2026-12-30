l = [1,2,3,"apple","mango"]
print(l[0])#indexing
l.append(3)  # append(element)-> add one element at end of list
print(l)
l1 = [4,5,6]
#pop() or pop(index of element) - remove element using from list
l1.pop(0)
print(l1)
#remove(element)
l1.remove(5)
print(l1)
#insert(index,element) 
l1.insert(2,"a")
print(l1)
#count(element)
print(l1.count(6))
l2 = [8,9,10]
l1.extend(l2)
print(l1)