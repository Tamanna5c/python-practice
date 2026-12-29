#string functions
name = "Tamanna"
#len
print(len(name))
#capitalize -> ist chr of string
print(name.capitalize())
#count -> count no. of occurences of a char
s = name.count("n")
print(s)
#title -> capitalise ist char of each word
string = "i am a good girl"
print(string.title())
#upper -> capitalise all char
print(string.upper())
#lower -> small all char
#find ->find the word and returns index of ist occurence of that word in string
print(string.find("good"))
#replace 
print(string.replace("good","bad"))
#rfind -> find char from right side and return index of last occurence of that string
print(name.rfind("n"))
#swapcase -> converts all lowercse to uppercase and vice versa
s = "taNu"
print(s.swapcase())
#islower -> check whether char in lower case
print(string.islower())
print(string.isupper())
fruit = "my Favourite fruit is mango"
print(len(fruit))
print(fruit.upper())
print(fruit.lower())
print(fruit.capitalize())
print(fruit.title())
print(fruit.find("fruit"))
print(fruit.swapcase())