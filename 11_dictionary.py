d = { "name" : "tanu",
       "age" : 18 ,
       "marks" : 50 }
print(d)
# dict functions
#items()- return key and values tuple
a = d.items()
print(a)
#keys -> return all keys
print(d.keys())
print(d.values())
#get(key) -> return key value
a = d.get("name")
print(a)
#update(key:value) -> add new keys
d.update({"address" : "hisar"})
print(d)
#pop(any key) -> removes specified key
d.pop("name")
print(d)
#popitem() -> removes last inserted key-value pair
d.popitem()
print(d)
#copy()-> creates shallow copy of dictionary
new_d = d.copy()
print(new_d)
#clear()-> removes all items from dictionary
print(d.clear())